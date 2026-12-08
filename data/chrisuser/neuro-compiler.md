# chrisuser/neuro-compiler

## Resumen

NeuroCompiler 0.6.0 es un compilador de C híbrido (neuronal y simbólico) desarrollado por el usuario chrisuser, publicado en Hugging Face bajo licencia Apache 2.0. Su objetivo no es generar texto ni mantener conversaciones, sino compilar un subconjunto acotado de C17 a código máquina nativo x86-64 y a PTX para GPU, empleando un modelo neuronal afinado sobre Qwen2.5-Coder-0.5B como parte del frontend y de las políticas de optimización. El hito que anuncia esta versión es la autocompilación en tres generaciones: el compilador puede reconstruir su propia implementación nativa, regenerar su código CUDA y enlazar sus ejecutables mediante NeuroLinker, tanto en un entorno de referencia de CPU como en una NVIDIA GeForce RTX 2060 SUPER física.

El modelo subyacente es pequeño (0.5B parámetros, derivado de Qwen2.5-Coder-0.5B) y actúa como componente de un sistema mayor, no como modelo de propósito general. La relevancia actual reside en que demuestra que un pipeline neuronal puede producir objetos ELF nativos funcionalmente equivalentes a los de un compilador convencional en componentes reales de bibliotecas C de uso extendido (xxHash, MDAnalysis, Cephes, GNU Libtool), aunque sobre un subconjunto deliberadamente acotado del lenguaje.

Es una release de investigación: el autor advierte explícitamente que no sustituye a GCC ni a LLVM y que el runtime de compilación nativa cualificado no requiere Python, PyTorch, LLVM/Clang, NVCC, ensamblador ni enlazador convencionales. El repositorio ocupa 0.1 GB y acumula 254 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer decoder-only (Qwen2.5-Coder-0.5B) integrado en un compilador híbrido neuronal/simbólico con backend nativo x86-64 y emisor PTX |
| Parametros totales | 0.5B (modelo base); parámetros del sistema compilador completo: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (librería `neuro_compiler`; repo de 0.1 GB) |

## Arquitectura y entrenamiento

El sistema es un compilador híbrido: combina un frontend neuronal y simbólico para un subconjunto acotado de C17 con un backend que emite código máquina x86-64 nativo (objetos ELF) y, para el subconjunto de kernels soportado, PTX propio que luego pasa por el JIT del driver de NVIDIA. La parte neuronal se apoya en Qwen2.5-Coder-0.5B, empleado para inferencia y operaciones de búsqueda del compilador, con representaciones de programa tensor-nativas y políticas aprendidas. El modelo card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El rasgo técnico distintivo es la autocompilación cualificada en tres generaciones sobre CPU y sobre una RTX 2060 SUPER física, junto con la integración de NeuroLinker para el enlazado de ejecutables. El autor describe además un emisor PTX nativo con optimizaciones experimentales post-emisión (investigación PTXO20) comparado contra cubins generados por NVCC. No se especifican innovaciones como decodificación especulativa ni atención lineal; el foco está en la generación de código y la optimización, no en la inferencia de lenguaje.

## Capacidades

- Generación de código nativo: compila un subconjunto acotado de C17 a objetos ELF x86-64 ejecutables en Linux y WSL2 compatible.
- Emisión de código de dispositivo: genera PTX para el subconjunto de kernels CUDA soportado, con JIT posterior por el driver de NVIDIA.
- Autocompilación: reconstruye su propia implementación nativa y regenera su código CUDA (tres generaciones cualificadas).
- Enlazado: integra NeuroLinker para producir ejecutables a partir de los objetos generados.
- Compilación de componentes reales de bibliotecas C: rutinas de cadena y memoria, aritmética de punteros, estado de hash en streaming, formatos binarios, callbacks y algoritmos numéricos en coma flotante.
- Optimización con políticas aprendidas y representaciones de programa tensor-nativas.
- Aceleración por GPU de operaciones seleccionadas de inferencia y búsqueda del compilador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del modelo; el sistema es un compilador, no un agente.
- Capacidades multilingües: solo inglés en la documentación y metadatos.
- Capacidades especiales: modo thinking, visión o audio: no disponible.

## Casos de uso

- Compilación de rutinas de cadena y memoria en C: se usaría para traducir unidades como `lt__strl.c` de GNU Libtool a objetos nativos y verificar su comportamiento funcional; es adecuado porque el autor documenta que el ejecutable nativo superó sus comprobaciones funcionales.
- Verificación de algoritmos de hash: compilar XXH32 y XXH64 (incluido streaming, copia de estado y conversión canónica) y comparar resultados contra libxxhash instalada; encaja porque los resultados fueron idénticos en las entradas, semillas y alineaciones probadas.
- Procesamiento de formatos binarios científicos: compilar los componentes de E/S de trayectorias TRR y XTC de MDAnalysis, con indexación y búsqueda de frames y el núcleo XDR; es adecuado porque los 18 ficheros de trayectoria generados (14.556 bytes) coincidieron byte a byte con la referencia convencional.
- Cálculo numérico en coma flotante: compilar `incbet.c` de Cephes (función beta incompleta) y contrastar precisión; encaja porque los 576 resultados finitos coincidieron con la compilación convencional a 17 dígitos impresos y las comprobaciones de NaN en dominio inválido también pasaron.
- Investigación en compiladores neuronales: usar el sistema como banco de pruebas para políticas aprendidas y representaciones tensor-nativas de programas, dado que es una release de investigación con autocompilación reproducible.
- Generación de kernels CUDA en entornos sin NVCC: emitir PTX propio para el subconjunto de kernels soportado y dejar que el driver de NVIDIA haga el JIT, útil en flujos donde no se quiere depender del toolchain CUDA completo.
- Aceleración de la fase de compilación en GPU: emplear la ruta CUDA del compilador para acelerar inferencia y búsqueda; en la medición histórica de la serie 0.5 pasó de 2,878 s (CPU) a 0,813 s (CUDA) en 24 unidades de traducción pequeñas.

## Benchmarks y rendimiento

El model card incluye una comparativa histórica de la serie 0.5 sobre 24 unidades de traducción C pequeñas, con compilador en caliente y RTX 2060 SUPER para la ruta CUDA. El autor advierte que no es un benchmark de la release 0.6.0 ni de las bibliotecas anteriores, y que los tiempos excluyen la inicialización del modelo y el enlazado del ejecutable.

| Compilador | Tiempo fuente a objeto | Unidades de traducción/s |
|---|---:|---:|
| NeuroCompiler CPU | 2,878 s | 8,34 |
| NeuroCompiler CUDA | 0,813 s | 29,54 |
| Clang `-O2`, serie | 0,786 s | 30,55 |
| Clang `-O2`, cuatro workers | 0,205 s | 116,90 |

Resultados funcionales de compilación de bibliotecas (no son benchmarks de rendimiento):

| Biblioteca | Componente compilado | Comparación con implementación convencional |
|---|---|---|
| GNU Libtool | `lt__strl.c` (rutinas de cadena) | El ejecutable nativo pasó sus comprobaciones funcionales |
| xxHash 0.8.3 | XXH32 y XXH64, con streaming, copia de estado y conversión canónica | Resultados idénticos a libxxhash en las entradas, semillas y alineaciones probadas |
| MDAnalysis 2.10.0 | E/S de trayectorias TRR y XTC, indexación y búsqueda de frames, núcleo XDR | Los 18 ficheros generados (14.556 bytes) coincidieron byte a byte con la referencia |
| Cephes (fuente vendorizada en PyTensor) | `incbet.c` (función beta incompleta) | Los 576 resultados finitos coincidieron a 17 dígitos impresos; NaN en dominio inválido correctos |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni métricas equivalentes de modelos de lenguaje en la información disponible. El autor tampoco aporta benchmarks comparativos de tiempo de compilación, tamaño de ejecutable ni runtime para las bibliotecas anteriores.

## Requisitos de hardware

- El modelo base es de 0.5B parámetros, por lo que la inferencia neuronal cabe holgadamente en GPU de consumo; el model card no publica cifras de VRAM.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU empleada en la cualificación: NVIDIA GeForce RTX 2060 SUPER (8 GB), tanto para la ruta CUDA del compilador como para la ejecución de kernels.
- El sistema cualificado funciona también en un entorno de referencia solo CPU, sin GPU.
- Opciones de despliegue: el runtime de compilación nativa cualificado no requiere Python, PyTorch, LLVM/Clang, NVCC, ensamblador ni enlazador convencionales; la librería declarada es `neuro_compiler`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: la única cifra publicada es la comparativa histórica de compilación (0,813 s para 24 unidades de traducción en la ruta CUDA frente a 2,878 s en CPU); no hay datos de throughput de inferencia del modelo.

## Comparativa con modelos similares

La categoría no es la de modelos de lenguaje generales, sino la de compiladores. Se compara con los toolchains convencionales según la propia tabla del autor.

| | NeuroCompiler | GCC / LLVM (Clang) | NVIDIA NVCC |
|---|---|---|---|
| Compilación de bibliotecas C | Frontend neuronal/simbólico y backend nativo x86-64; subconjunto acotado | Toolchains C maduras con amplio soporte de ecosistema | La compilación de C/C++ de host se delega a un compilador anfitrión; es principalmente un toolchain CUDA |
| Uso de GPU | Acelera operaciones seleccionadas de inferencia y búsqueda del compilador | Normalmente compilación en host para estas cargas C | Compila código de dispositivo CUDA; no es una comparación directa de frontend C acelerado por GPU |
| Generación de código de dispositivo | Emisor PTX nativo propio para el subconjunto de kernels soportado, con JIT del driver de NVIDIA | Compilación CUDA disponible con soporte adecuado de target/toolchain | Toolchain maduro de CUDA C++ y código de dispositivo NVIDIA |
| Ventaja actual | Autocompilación reproducible con políticas aprendidas y representaciones tensor-nativas | Velocidad de compilación, optimización a nivel de instrucción, cobertura y madurez de herramientas | Optimización de código de dispositivo y soporte más amplio del lenguaje CUDA |

Comparación con modelos de lenguaje de tamaño similar (Qwen2.5-Coder-0.5B como base): no disponible en la información proporcionada, ya que NeuroCompiler no se evalúa con métricas de lenguaje.

## Limitaciones y advertencias

- Es una release de investigación y no un reemplazo de propósito general de GCC o LLVM; el autor lo declara explícitamente.
- Solo cubre un subconjunto acotado de C17 sobre Linux x86-64 y WSL2 compatible.
- Las configuraciones probadas están deliberadamente limitadas: Libtool usó solo su unidad de traducción de rutinas de cadena, no el sistema de build completo; xxHash excluyó XXH3; Cephes requirió una capa de compatibilidad de cabeceras hosted.
- MDAnalysis necesitó cabeceras ABI de Linux curadas y dos pequeños cambios de compatibilidad en el código fuente (inicializar un puntero local de TRR y añadir un retorno tras el `abort()` de XDR); XTC no se modificó.
- No se ha demostrado la compilación completa y sin modificar de estos proyectos upstream, incluidas las extensiones Python/Cython de MDAnalysis.
- Los experimentos con bibliotecas se hicieron mayoritariamente en CPU o con un doble de pruebas CUDA en CPU; no son nuevos benchmarks de bibliotecas en GPU física.
- No se aportan comparaciones separadas de build con GCC y con Clang para cada biblioteca, ni benchmarks de tiempo de compilación, tamaño de ejecutable o runtime para esas bibliotecas.
- La ventaja de velocidad de compilación no está establecida: en la medición histórica, Clang paralelo fue unas cuatro veces más rápido y el código optimizado de NeuroCompiler seguía siendo mayor que el de Clang.
- Sesgos conocidos del modelo base y riesgo de alucinación en la generación de código: no cuantificados en la información disponible.
- Idiomas: solo inglés en documentación y metadatos.
- Licencia Apache 2.0, que permite uso comercial, pero el estado de investigación y la cobertura limitada desaconsejan su uso en producción como compilador general.
- No hay datos publicados de cuantización, formato de pesos ni contexto, lo que dificulta planificar el despliegue del componente neuronal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisuser/neuro-compiler
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
