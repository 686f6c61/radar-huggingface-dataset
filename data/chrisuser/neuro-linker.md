# chrisuser/Neuro-Linker

## Resumen

NeuroLinker 0.6.0 es un enlazador neuronal experimental (neural linker) desarrollado por el usuario chrisuser que combina una red neuronal de grafos compacta con algoritmos deterministas de enlazado para producir ejecutables ELF (Linux x86-64) y PE (Windows x64) a partir de ficheros objeto nativos. La red neuronal propone el orden de colocación de secciones de código máquina, mientras que el enlazado exacto (resolución de símbolos, cálculo de direcciones, relocaciones y emisión del binario) lo realizan algoritmos deterministas: el modelo guía la optimización, pero no adivina los bytes necesarios para la corrección.

El proyecto es el complemento de Neuro-Compiler y puede consumir objetos generados por compiladores convencionales como Clang. Su hito principal es el autoenlazado reproducible: el enlazador puede enlazarse a sí mismo desde sus propios objetos C17 y producir generaciones sucesivas byte-idénticas (SHA-256 de las etapas 1, 2 y 3 iguales), tanto en ELF como en PE mapeado. No es un compilador de C, sino un enlazador.

La relevancia actual reside en que demuestra que una red neuronal pequeña (100.007 parámetros entrenados en total) puede integrarse en una herramienta de sistema crítica sin comprometer el determinismo, y que el enlazador puede ejecutarse en modo freestanding sin Python, PyTorch, libc ni libm en su build estático para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network (message passing, pointer-style decoding); 3 capas de message passing |
| Parametros totales | 100.007 entrenados en total (3 checkpoints independientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoints en `neurold/`) |

Desglose de checkpoints:

| Modelo | Fichero | Parametros | Rol |
|---|---|---:|---|
| ELF placement GNN | `neurold/placement.safetensors` | 59.011 | Ordenación de secciones SysV ELF; anchura 64, tres capas |
| PE placement GNN | `neurold/placement_pe.safetensors` | 33.507 | Ordenación de secciones Win64 PE; anchura 48, tres capas |
| Linux runtime ranker | `neurold/runtime_linux.safetensors` | 7.489 | Ranking experimental de layouts por características de runtime medidas |

## Arquitectura y entrenamiento

Los dos modelos de colocación usan graph message passing con decodificación de estilo pointer. Los nodos representan secciones de código movibles y las aristas representan relaciones de relocación. La política propone un orden de secciones; una puntuación exacta de distancia alineada compara los layouts candidatos y se conserva el orden identidad cuando es preferible o cuando las comprobaciones de validez rechazan un candidato. Una puntuación mejor no garantiza una ejecución más rápida del programa.

El modelo ELF se entrenó con objetivos sintéticos de colocación de grafos usando un proxy de distancia ponderada. El modelo PE se entrenó de forma independiente durante 20 épocas en CPU sobre 91 hojas de grafo jerárquicas procedentes de 48 (el texto de la model card se corta en este punto). El ranker de runtime de Linux es experimental y ordena layouts según características de runtime medidas. Los tres checkpoints están congelados e son independientes. La versión incluye el handoff de bootstrap del compilador N8I.1, con una implementación acotada de preparación de fuentes, definiciones LP64 freestanding y emisión directa de código máquina/ELF para dos objetos de arranque.

## Capacidades

- Enlazado nativo de ficheros objeto, bibliotecas estáticas y tensores generados por compilador a código máquina ejecutable para Linux x86-64 (ELF) y Windows x64 (PE).
- Colocación de secciones guiada por red neuronal de grafos, con búsqueda multi-candidato de colocación de código.
- Eliminación de secciones muertas (dead-section elimination) en ELF estático y plegado conservador de código idéntico (ICF).
- Autoenlazado reproducible: enlaza sus propios objetos C17 y produce generaciones byte-idénticas (verificado en O0 y O2).
- Inferencia neuronal nativa en el enlazador C17 freestanding para Linux: sin Python, PyTorch, libc ni libm en runtime en el build estático de CPU.
- Aceleración SIMD opcional.
- Interfaces de tensor directas para integración con compiladores neuronales.
- Ruta independiente en C17 para despliegue sin framework de machine learning.
- Consumo de objetos generados por compiladores convencionales como Clang.
- Soporte de ejecución en CPU y CUDA con el backend Python.

## Casos de uso

- Autoenlazado reproducible en pipelines de build: el enlazador puede enlazarse a sí mismo desde sus objetos C17 y verificar que las etapas 1, 2 y 3 producen binarios con el mismo SHA-256, lo que permite auditar la cadena de build de herramientas críticas.
- Optimización de colocación de secciones en proyectos ELF: la GNN de 59.011 parámetros propone un orden de secciones que se evalúa con puntuación exacta de distancia alineada, útil para reducir distancias de salto en código con muchas relocaciones.
- Enlazado de programas con bibliotecas C reales en Windows: se han enlazado y ejecutado con el backend Python en CPU y CUDA cinco programas de bibliotecas conocidas (xxHash, LZ4, zlib, Lua y SQLite).
- Integración en compiladores neuronales: las interfaces de tensor directas permiten que un compilador neuronal pase sus objetos o tensores al enlazador sin pasar por un formato intermedio convencional.
- Despliegue en entornos sin framework de ML: el build estático freestanding en C17 para Linux no requiere Python, PyTorch, libc ni libm, lo que facilita su uso en sistemas embebidos o entornos restringidos.
- Investigación en enlazado guiado por aprendizaje: el proyecto sirve como banco de pruebas para estudiar cómo una GNN pequeña puede guiar decisiones de layout manteniendo corrección determinista, con workloads sintéticos de 65.536 funciones en ELF.
- Evaluación de layouts con el ranker de runtime: el modelo de 7.489 parámetros ordena layouts según características de runtime medidas, útil para experimentos de selección de layout en Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento cualitativos presentes en la model card son:

| Prueba | Resultado |
|---|---|
| Autoenlazado ELF (etapas 1, 2, 3) | Byte-idénticas, configuraciones O0 y O2 |
| Autoenlazado PE mapeado en Linux | Byte-idéntico en harness Win64 ABI restringido |
| Carga sintética ELF de 65.536 funciones | Enlazada y ejecutada con salida repetible |
| Programas reales en Windows (xxHash, LZ4, zlib, Lua, SQLite) | Enlazados y ejecutados con backend Python en CPU y CUDA |
| Gate de referencia N8I.1 | 16 pasos de enlace/ejecución superados, tres generaciones byte-idénticas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los tres checkpoints suman 100.007 parámetros entrenados, por lo que el peso en memoria de los pesos es del orden de cientos de kilobytes en precisión estándar; la memoria adicional depende de los grafos de secciones a procesar.
- GPU recomendadas: no disponible. La model card indica ejecución en CPU y CUDA con el backend Python, sin especificar modelos de GPU.
- Cabe en GPU consumer: sí, por el tamaño reducido de los checkpoints; no se detallan modelos concretos.
- Opciones de despliegue: backend Python/PyTorch (CPU y CUDA) y build estático freestanding en C17 para Linux sin Python, PyTorch, libc ni libm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de enlazado neuronal con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un enlazador, no un compilador de C: no compila fuentes C, solo enlaza objetos y bibliotecas.
- La versión es un snapshot de desarrollo experimental (`0.6.0rc2.dev5`), no una release estable; la baseline de compatibilidad es `0.6.0rc1`.
- El autoenlazado PE se ha probado bajo un harness Win64 ABI restringido en Linux; la cualificación nativa en Windows real sigue pendiente.
- El autoenlazado reproducible no equivale a auto-compilación ni a auto-hospedaje completo de la cadena de herramientas: la compilación C del gate de referencia N8I.1 todavía usa Clang, y el gate candidato de Neuro-Compiler está incompleto.
- La implementación nativa en C17 es un backend adicional, no un reemplazo completo del backend Python/PyTorch.
- La puntuación de colocación es un proxy: una puntuación mejor no garantiza una ejecución más rápida del programa.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta soporte de idiomas.
- Sesgos conocidos y riesgo de alucinación: no disponibles; el diseño determinista de relocaciones y emisión reduce el riesgo de errores de corrección, pero la política de colocación es aprendida y puede proponer layouts subóptimos.
- No se especifican requisitos de contexto ni de cuantización, lo que limita la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chrisuser/Neuro-Linker
