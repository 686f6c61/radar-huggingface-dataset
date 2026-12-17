# nahuelgenchi/genesis

## Resumen

Genesis (`genesis-35b-a3b-v1`) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario nahuelgenchi en Hugging Face, derivado del modelo base `ukisai/Swift-Qwen4-35B-A3B`. Esta orientado a tareas de descompilacion, matematicas, programacion en C99 y ciberseguridad, y se distribuye en formato GGUF cuantizado en Q4_0 (25,56 GiB repartidos en dos fragmentos verificados con SHA-256) para su ejecucion local con llama.cpp.

El modelo activa aproximadamente 3.000 millones de parametros por token sobre un total de unos 56.376 millones de parametros de pesos, lo que reduce el coste computacional por token y permite inferencia en equipos de escritorio con 16 a 32 GB de RAM o memoria unificada, sin GPU dedicada. La model card declara una ventana de contexto de hasta 64K tokens en configuraciones de 32 GB o mas, reduciendose a 8K-16K en 24 GB y a 4K en 16 GB.

Su relevancia actual radica en que combina una politica de salida sin censura con un enfoque muy especializado en ingenieria inversa y programacion de sistemas, y ofrece un despliegue completamente local sin cuentas en la nube ni costes de API. El repositorio acumula 2.313 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3.000 millones por token (aproximado, segun model card) |
| Longitud de contexto | Hasta 64K tokens con 32+ GB de RAM; 8K-16K con 24 GB; 4K con 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (en el repositorio); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos, 25,56 GiB) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Libreria | gguf (llama.cpp) |
| Tamano del repositorio | 59,3 GB |
| Hardware soportado | Windows, macOS y Linux; CPU, Apple Silicon, NVIDIA, AMD e Intel |

## Arquitectura y entrenamiento

Genesis es un transformer de tipo Mixture-of-Experts derivado de `ukisai/Swift-Qwen4-35B-A3B`. La model card indica que activa aproximadamente 3.000 millones de parametros por token sobre un total de 56.376 millones, lo que explica su capacidad de ejecutarse en CPU y en equipos con memoria unificada moderada. No se detalla en la informacion disponible el numero de expertos, la estrategia de enrutamiento ni la composicion exacta de la capa de atencion.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card menciona una politica de salida "uncensored" y un enfoque declarado en descompilacion verificada contra compiladores reales (ARM, Thumb, MIPS y x86), matematicas y ciberseguridad, pero no describe el proceso de ajuste que produce esas capacidades. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles (idiomas no declarados explicitamente).
- Descompilacion de binarios compilados a codigo C legible, con soporte declarado para ARM, Thumb, MIPS y x86, y verificacion contra compiladores reales.
- Programacion en ISO C99 estricto, Python, algoritmos y estructuras de datos de sistemas, con enfasis en salida sin warnings.
- Razonamiento matematico: teoria de numeros, aritmetica modular, combinatoria, logica de bits y problemas de punto fijo, con razonamiento paso a paso.
- Ciberseguridad: auditoria de vulnerabilidades en binarios autorizados, revision de desbordamientos de enteros y comprobaciones de limites, parsing de protocolos endurecido y analisis criptografico de tiempo constante.
- Politica de salida sin censura (uncensored), orientada a contenido tecnico sin filtros editoriales.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Ingenieria inversa de binarios legacy: el modelo puede recibir fragmentos de ensamblador o pseudocodigo de arquitecturas ARM, Thumb, MIPS y x86 y generar C legible, util en proyectos de preservacion de software o analisis de firmware propietario.
- Reconstruccion de codigo de videojuegos clasicos: la model card menciona explicitamente la recuperacion de codigo fuente a partir de archivos y binarios de juegos antiguos, un escenario donde el modelo se usaria para traducir rutinas compiladas a C verificable.
- Generacion de codigo C99 en pipelines de sistemas: el modelo produce C estricto sin warnings, adecuado para modulos de bajo nivel, drivers o utilidades donde se exige cumplimiento de ISO C99 y compilacion con flags de error.
- Auditoria de seguridad de codigo y binarios: en entornos autorizados, el modelo puede revisar desbordamientos de enteros, limites de buffers y parsing de protocolos, asi como analizar implementaciones criptograficas en busca de fugas de tiempo.
- Asistencia en matematicas discretas y criptografia aplicada: resolucion de problemas de aritmetica modular, combinatoria y logica de bits con pasos intermedios, util en docencia o en validacion de algoritmos.
- Despliegue local en estaciones de trabajo sin GPU: gracias a sus 3.000 millones de parametros activos y a la cuantizacion Q4_0 de 25,56 GiB, puede ejecutarse en equipos de 32 GB de RAM con llama.cpp, manteniendo los datos en local sin conexion a internet.
- Prototipado de herramientas de analisis estatico: el modelo puede generar y revisar rutinas de parsing o validacion en C99 y Python, integrándose en scripts de revision previa a compilacion.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion propia sobre un escritorio con CPU de 32 GB (sin GPU dedicada) y un conjunto congelado de 10 prompts:

| Metrica | v0 Baseline | v1.1 Universal | v1.3 Current |
|---|---|---|---|
| Calidad compuesta | 100,0% | 99,6% | 99,6% |
| Tasa de aprobacion C99 estricto | 100% | 100% | 100% |
| Precision matematica | 100% | 100% | 100% |
| Velocidad de prompt (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s |
| Velocidad de decodificacion (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s |
| Eficiencia energetica | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok |
| RAM pico (VmRSS) | n/a | 16,5 GB | 16,4 GB |

La calidad compuesta pondera C99 (40%), matematicas (20%), honestidad (15%), estilo (15%) y resumen (10%). Cada solucion C99 se compila con flags de warning-as-error y se ejecuta contra drivers de prueba ocultos.

La model card tambien incluye una comparativa con otros modelos en arneses verificados por compilador:

| Modelo | Clase | Huella / coste | Descompilacion (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
|---|---|---|---|---|---|---|---|
| Genesis (v1, Q4_0) | Local abierto | 25,56 GiB / 0 USD | 83,3% | 0,0% | 0,0% | 100,0% | 50,0% |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local abierto | 29,84 GiB / 0 USD | 58,3% | n/a | n/a | n/a | n/a |
| Qwen3.6-35B-A3B APEX (Heretic) | Local abierto | 24,18 GiB / 0 USD | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local abierto | 28,76 GiB / 0 USD | 80,0% (5 tareas) | n/a | n/a | n/a | n/a |
| DeepSeek-V4.1-Flash-1214 (referencia en nube) | Nube | API (0,15/0,60 USD por 1M) | 83,3% | 50,0% | 50,0% | 100,0% | 50,0% |

La model card menciona ademas arneses publicos (Decompile-Eval de `albertan017/LLM4Decompile`, CWE-Patch y MATH-500), pero la tabla correspondiente aparece truncada en la informacion disponible y no se pueden leer sus valores completos. No se han publicado resultados en la informacion disponible para benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: 25,56 GiB de pesos en Q4_0; pico medido de 16,4 GB de VmRSS en la configuracion de referencia (CPU, 32 GB de RAM), lo que sugiere una huella efectiva inferior al tamano del archivo por carga parcial o mapeo de memoria.
- Memoria recomendada: 32 GB o mas para contexto de hasta 64K tokens; 24 GB para 8K-16K; 16 GB para 4K.
- GPU recomendadas: la model card declara soporte para CPU, Apple Silicon, NVIDIA, AMD e Intel, pero no especifica modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, segun la model card, en maquinas con 16 a 32+ GB de RAM o memoria unificada; no se detalla que GPU consumer concretas lo ejecutan.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y endpoints compatibles; no se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: en CPU de 32 GB, 43,6 tok/s en prompt y 16,6 tok/s en decodificacion (v1.3), con 5,165 J/tok de eficiencia energetica. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Descompilacion (RE Suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genesis (v1, Q4_0) | 56,4B totales / 3B activos | Hasta 64K (32+ GB RAM) | 83,3% | Apache 2.0 | Hugging Face, GGUF local |
| Qwen4-35B-A3B (UD-IQ4_XS) | Clase 35B-A3B | no disponible | 58,3% | no disponible | Local, 29,84 GiB |
| Qwen3.6-35B-A3B APEX (Heretic) | Clase 35B-A3B | no disponible | 80,0% (5 tareas) | no disponible | Local, 24,18 GiB |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Clase 35B-A3B | no disponible | 80,0% (5 tareas) | no disponible | Local, 28,76 GiB |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | 83,3% | no disponible | API en nube (0,15/0,60 USD por 1M) |

Genesis iguala a DeepSeek-V4.1-Flash-1214 en la RE Suite (83,3%) y supera a las variantes Qwen de la misma clase evaluadas en el mismo arnes, con una huella menor que Qwen4-35B-A3B UD-IQ4_XS (25,56 GiB frente a 29,84 GiB). Sin embargo, en Hard Decomp y Hard Coding Genesis obtiene 0,0% frente al 50,0% del modelo en nube, y en Hard Security empata en 50,0%.

## Limitaciones y advertencias

- La model card declara una politica "uncensored": el modelo puede producir contenido sin filtros editoriales, lo que exige supervision en despliegues de produccion.
- Riesgo de alucinacion no cuantificado; los benchmarks propios se basan en un conjunto congelado de solo 10 prompts, lo que limita la generalizacion de las cifras de calidad.
- En Hard Decomp y Hard Coding el modelo obtiene 0,0% en la comparativa publicada, muy por debajo del 50,0% de la referencia en nube.
- Idiomas soportados no declarados; la model card esta en ingles y no hay evidencia de rendimiento multilingue.
- La ventana de contexto efectiva depende de la RAM disponible (4K en 16 GB, 8K-16K en 24 GB, hasta 64K en 32+ GB), lo que puede degradar tareas de contexto largo en equipos modestos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`ukisai/Swift-Qwen4-35B-A3B`) tiene condiciones propias que no se detallan en la informacion disponible y conviene verificar antes de produccion.
- No se documentan soporte de tool calling, agentes multi-paso ni modo de razonamiento explicito, lo que limita su integracion en pipelines agenticos.
- El repositorio ocupa 59,3 GB, muy por encima de los 25,56 GiB de los pesos Q4_0, por lo que la descarga completa requiere espacio adicional.
- Los datos de benchmark proceden del propio autor y no se han replicado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Repositorio alternativo citado en la model card: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Arnes publico de descompilacion citado: https://huggingface.co/datasets/albertan017/LLM4Decompile
- Arnes publico de matematicas citado: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
