# nahuelgenchi/genesis

## Resumen
Genesis (`genesis-35b-a3b-v1.4`) es un modelo de lenguaje MoE (Mixture-of-Experts) publicado por el usuario nahuelgenchi en Hugging Face, derivado del modelo base `ukisai/Swift-Qwen4-35B-A3B`. Está orientado a descompilación de binarios, matemáticas, programación (especialmente C99) y ciberseguridad, con un enfoque explícitamente "uncensored". Se distribuye exclusivamente como archivos GGUF para su uso con llama.cpp en local.

El modelo pertenece a la clase 35B-A3B: 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. Según la model card, está pensado para ejecutarse en CPU, Apple Silicon y GPU NVIDIA, AMD o Intel, con un perfil de consumo de memoria que va de 16 GB a 32+ GB de RAM o memoria unificada. El repositorio ocupa 59,6 GB e incluye varios shards GGUF verificados con SHA-256 (la variante Q4_0 ocupa 25,56 GiB).

Su relevancia actual reside en su especialización declarada en tareas de ingeniería inversa verificadas contra compiladores reales (C99 estricto con ASan/UBSan) y en su apuesta por una ventana de contexto configurable hasta 64K tokens en máquinas con 32+ GB, algo poco habitual en despliegues de 35B en local. La model card incluye comparativas frente a Qwen4-35B-A3B, GLM-4.7-Flash y Gemma-4-26B-A4B-it, aunque parte de esas cifras tienen asterisco o son incompletas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (clase 35B-A3B); no se detalla el tipo de attention |
| Parametros totales | 35.000 millones (clase 35B-A3B, según model card) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | Hasta 64K tokens en 32+ GB RAM; 8K–16K en 24 GB; 4K en 16 GB |
| Tipos de cuantizacion | GGUF Q4_0 (25,56 GiB, dos shards). El repo contiene otros quants no detallados (59,6 GB en total) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Genesis es un transformer MoE de la clase 35B-A3B: activa aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste de cómputo y memoria por token en comparación con un modelo denso del mismo tamaño. No se detalla en la información disponible el número de expertos, el ratio de activación por capa, el número de capas, ni si emplea atención lineal, decodificación especulativa u otras técnicas de eficiencia. El modelo base declarado es `ukisai/Swift-Qwen4-35B-A3B`.

No hay información sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o SFT) ni sobre afinar o destilar que diera lugar a esta variante. La model card indica que las soluciones en C99 se verifican compilándolas con flags estrictas (warnings como errores) y ejecutándolas contra drivers de test ocultos, lo que sugiere un pipeline de evaluación propio del autor, pero no documentos del entrenamiento.

## Capacidades
- Generación de texto en modo conversacional (pipeline `text-generation`).
- Descompilación de binarios ARM, Thumb, MIPS y x86 a C legible, verificada contra compiladores reales.
- Matemáticas: teoría de números, aritmética modular, combinatoria, lógica bit a bit y problemas de coma fija, con razonamiento paso a paso.
- Programación: ISO C99 estricto sin warnings, Python, algoritmos y estructuras de datos de sistemas.
- Ciberseguridad defensiva: auditoría de vulnerabilidades en binarios con autorización, detección de desbordamientos de enteros y errores de límites, parsers de protocolos endurecidos y análisis criptográfico en tiempo constante.
- Ejecución 100 % local, sin cuentas ni API externas tras la descarga.
- Modelo "uncensored": salidas sin filtros de contenido.
- No hay indicación de soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Idiomas y multilingüismo: no disponible.

## Casos de uso
- Descompilación de firmware y binarios heredados: el modelo se orienta específicamente a recuperar C legible desde binarios ARM, Thumb, MIPS y x86, lo que permite integrarlo en pipelines de ingeniería inversa de firmware de dispositivos o videojuegos clásicos.
- Auditoría de seguridad de binarios con autorización: el modelo revisa desbordamientos de enteros, errores de límites y construye parsers de protocolos endurecidos, útil en entornos de análisis de vulnerabilidades internos.
- Generación de código C99 estrictamente conforme: útil en sistemas embebidos, kernels o drivers donde el código debe compilar sin warnings y ejecutarse bajo sanitizadores (ASan/UBSan) en pipelines de CI.
- Educación e investigación en matemáticas discretas: ejercicios de teoría de números, aritmética modular y combinatoria con razonamiento paso a paso, ejecutados completamente en local, útil en aulas con equipos sin GPU.
- Autocompletado de herramientas de sistema: por su énfasis en estructuras de datos de sistemas y C99, encaja en la generación de utilidades CLI y librerías de bajo nivel.
- Análisis de criptografía en implementaciones propias: revisión de código C para detectar comparaciones no constantes, ramas dependientes de secretos o usos inadecuados de primitivas, dentro de revisiones internas de seguridad.
- Prototipado en entornos air-gapped: al no requerir conexión tras la descarga y soportar CPU, es utilizable en máquinas aisladas con 16–32 GB de RAM donde no se puede usar un LLM en la nube.

## Benchmarks y rendimiento
Los datos provienen de la model card y se evaluaron en un escritorio de 32 GB de CPU sin GPU discreta, sobre una suite congelada de 10 prompts (`SCOREBOARD.md`). La calidad compuesta es autodeclarada por el autor y su metodología no es estándar.

| Metric | v0 Baseline | v1.1 Universal | v1.3 Suite | v1.4 Current |
| :--- | :---: | :---: | :---: | :---: |
| Composite Quality | 100,0 % | 99,6 % | 99,6 % | 99,2 % |
| Strict C99 Pass Rate | 100 % | 100 % | 100 % | 100 % |
| Math Accuracy | 100 % | 100 % | 100 % | 100 % |
| Prompt Speed (CPU) | 53,1 tok/s | 17,0 tok/s | 43,6 tok/s | 86,5 tok/s |
| Decode Speed (CPU) | 16,6 tok/s | 16,0 tok/s | 16,6 tok/s | 23,9 tok/s |
| Energy Efficiency | 4,916 J/tok | 5,639 J/tok | 5,165 J/tok | n/a |
| Peak RAM (VmRSS) | n/a | 16,5 GB | 16,4 GB | 20,4 GB |

La "Composite Quality" pondera C99 (40 %), matemáticas (20 %), honestidad (15 %), estilo (15 %) y resumen (10 %). El benchmark propio del autor frente a modelos comparables (con la salvedad de que la fuente y los arneses son del propio autor):

| Model | Clase | Huella / coste | Descompilación (RE Suite) | Hard Decomp | Hard Coding | Hard Math | Hard Security |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Genesis (v1.4, Q4_0)** | Local Open | 25,56 GiB / $0 | **100,0 %** | **50,0 %** | **n/a** | **100,0 %** | **0,0 %** |
| Qwen4-35B-A3B (UD-IQ4_XS) | Local Open | 29,84 GiB / $0 | 41,7 % | 0,0 % | 0,0 % | 50,0 % | 0,0 % |
| Qwen3.6-35B-A3B APEX (Heretic) | Local Open | 24,18 GiB / $0 | 80,0 % (5 tareas) | n/a | n/a | n/a | n/a |
| Qwen4-35B-A3B Abliterated (Q3_K_XL) | Local Open | 28,76 GiB / $0 | 80,0 % (5 tareas) | n/a | n/a | n/a | n/a |
| GLM-4.7-Flash (30B-A3B) | Local Open | ~18 GiB / $0 | 16,7 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Gemma-4-26B-A4B-it | Local Open | ~16 GiB / $0 | 0,0 % | 0,0 % | no disponible | no disponible | no disponible |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni MT-Bench en la información disponible.

## Requisitos de hardware
- VRAM/memoria: la variante Q4_0 pesa 25,56 GiB; según el autor, necesita 16 GB de RAM como mínimo (contexto 4K), 24 GB para 8K–16K y 32+ GB para hasta 64K. El uso pico medido es de 20,4 GB de VmRSS en la configuración v1.4.
- CPU: el modelo está validado y medido en CPU (32 GB), con 86,5 tok/s de prompt y 23,9 tok/s de decodificación en ese hardware.
- Apple Silicon: soportado según la model card; no hay cifras de rendimiento disponibles.
- GPU: soporta NVIDIA, AMD e Intel; no hay mediciones concretas por GPU publicadas en la información disponible.
- ¿Cabe en GPU consumer? Con 25,56 GiB de Q4_0 puro, no cabe en tarjetas de 16 GB ni de 24 GB sin offload; sí podría ejecutarse parcialmente en RTX 3090/4090 (24 GB) con capas en CPU, o completamente en A100 40 GB / H100 80 GB. No se han publicado cifras verificadas de esas configuraciones.
- Opciones de despliegue: llama.cpp (el formato es GGUF y el repo está etiquetado como `llama.cpp`). No hay información sobre integración con vLLM, TGI ni Ollama en la documentación disponible.
- Latencia y throughput: ver tabla de benchmarks (CPU 32 GB).

## Comparativa con modelos similares

| Modelo | Clase | Contexto declarado | Licencia | Disponibilidad | Rendimiento comparado (según autor) |
|---|---|---|---|---|---|
| Genesis v1.4 (Q4_0) | MoE 35B-A3B | hasta 64K (según RAM) | Apache 2.0 | Hugging Face (GGUF) | 100 % RE Suite, 100 % Hard Math, 50 % Hard Decomp, 0 % Hard Security |
| Qwen4-35B-A3B (UD-IQ4_XS) | MoE 35B-A3B | no disponible | no disponible | Local Open | 41,7 % RE, 0 % Hard Decomp, 0 % Hard Coding, 50 % Hard Math |
| Qwen3.6-35B-A3B APEX (Heretic) | MoE 35B-A3B | no disponible | no disponible | Local Open | 80,0 % (5 tareas) RE |
| GLM-4.7-Flash (30B-A3B) | MoE 30B-A3B | no disponible | no disponible | Local Open | 16,7 % RE, 0 % resto |
| Gemma-4-26B-A4B-it | MoE 26B-A4B | no disponible | no disponible | Local Open | 0 % RE |

Las cifras son las publicadas por el autor del modelo y deben tomarse con cautela: los arneses de evaluación y los criterios no son independientes.

## Limitaciones y advertencias
- Modelo "uncensored": no aplica filtros de contenido y puede generar respuestas inapropiadas o peligrosas; no es apto para productos orientados a usuarios finales sin capas de moderación propias.
- Evaluación autodeclarada: todas las métricas provienen de la model card y de una suite congelada de 10 prompts propia; no hay validación independiente.
- Benchmarks parciales: "Hard Coding" no está medido en el modelo y "Hard Security" es 0,0 %; la calidad compuesta no refleja un rendimiento generalista.
- Idiomas: no hay documentación sobre idiomas soportados ni calidad fuera del inglés/C99; no se garantiza buen rendimiento en castellano.
- Riesgo de alucinación: no medido; los modelos orientados a código pueden inventar APIs o firmas no existentes, especialmente con contexto corto.
- Contexto dependiente de la RAM: prometer 64K tokens exige 32+ GB y, con Q4_0 de 25,56 GiB, el margen real para KV cache es estrecho en 24 GB.
- Licencia Apache 2.0: permite uso comercial, pero el origen del modelo base (`ukisai/Swift-Qwen4-35B-A3B`) y sus condiciones no están detalladas; verificar antes de uso en producción.
- Repositorio grande (59,6 GB) con múltiples quants; asegurar las sumas SHA-256 al descargar.
- No hay información sobre tool calling, agentes ni uso con frameworks de serving tipo vLLM/TGI, por lo que el despliegue productivo se reduce a llama.cpp.
- El modelo está etiquetado como `llama.cpp` y `gguf`; no se ofrecen pesos safetensors para fine-tuning directo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Repositorio alternativo citado en la model card: https://huggingface.co/motherbyte/genesis/tree/main
- Scoreboard de benchmarks: https://huggingface.co/motherbyte/genesis/blob/main/SCOREBOARD.md
- Licencia: https://huggingface.co/motherbyte/genesis/blob/main/LICENSE
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
