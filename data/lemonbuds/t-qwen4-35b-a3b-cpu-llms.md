# Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs

## Resumen

T-Qwen4-35B-A3B-CPU-LLMs es la ficha de un motor de inferencia (no de un conjunto de pesos) que permite ejecutar el modelo ternario T-Qwen4-35B-A3B de TernaryNet en CPU sin GPU. El modelo subyacente es una derivación cuantizada a pesos de tres valores (ternarios) de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, publicado por Alibaba Cloud y convertido por TernaryNet. El motor, desarrollado por Lemonbuds, reorganiza los pesos en memoria, comprime la tabla de embeddings de 8 a 4 bits y añade decodificación especulativa para acelerar la generación en procesadores convencionales.

Su relevancia radica en que demuestra inferencia práctica de un MoE de 35B en hardware de consumo y servidores sin acelerador gráfico: entre 38 y 44 tokens/s escribiendo prosa y 55 a 70 tokens/s escribiendo código sobre 4 núcleos virtuales de Xeon con AMX y 16 GB de RAM, frente a 6,9 y 7,2 tokens/s de llama.cpp sobre el mismo equipo. Además, soporta contexto largo (131.671 tokens probados) y permite reducir la huella de memoria hasta 4,4-4,6 GB descargando expertos a disco, a costa de velocidad. La página no contiene pesos: solo instrucciones, resultados y enlaces a los ficheros de TernaryNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 8 de 256 expertos activos por token y capa; decodificacion especulativa con capa de prediccion |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 131.671 tokens verificados en las pruebas del autor; maximo nativo no disponible |
| Tipos de cuantizacion | Pesos ternarios (valores de tres niveles) del fichero de TernaryNet; tabla de embeddings redondeada de 8 a 4 bits; capa de prediccion redondeada a 27 valores |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (motor y modelo) |
| Formato de pesos | Ficheros propios de TernaryNet/T-Qwen4-35B-A3B-GGUF, convertidos por el motor a su propia disposicion en memoria; llama.cpp no puede leer el fichero ternario |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos por capa, de los que se activan 8 por token, lo que da lugar a 35B parámetros totales y unos 3B activos. Sobre esa arquitectura, TernaryNet aplica una cuantizacion ternaria (pesos de tres valores) que reduce drásticamente el tamaño y permite ejecución en CPU. El motor de Lemonbuds no reentrena el modelo: conserva los valores de los pesos de TernaryNet y solo cambia su orden en memoria; redondea la tabla de grupos de palabras (embeddings) de 21,8 GB a 11,5 GB (de 8 a 4 bits) con un incremento de pérdida de 0,0005 ± 0,0033 en un artículo de 3.072 tokens; y emplea la capa de predicción publicada por Qwen para el modelo original, redondeada a 27 valores, para la decodificación especulativa (el modelo verifica cada predicción, por lo que no altera el texto generado).

La pérdida medida del motor frente a un cálculo en 32 bits es de 1,851-1,862 frente a 1,860 en código, y de 1,941-1,944 frente a 1,937 en un artículo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base Qwen4-35B-A3B, ni el proceso de destilación o cuantizacion de TernaryNet.

## Capacidades

- Generacion de texto en prosa y codigo con decodificacion especulativa integrada.
- Razonamiento con modo "pensamiento" configurable (`--effort low` o `high`); las etiquetas think del modelo se activan en esos modos.
- Razonamiento matematico y cientifico avanzado (AIME 2026, GPQA Diamond con pensamiento completo).
- Generacion de codigo y resolucion de tareas de programacion (HumanEval+, MBPP+, LiveCodeBench v6).
- Seguimiento de instrucciones complejas (IFBench).
- Procesamiento de contexto largo: respuestas correctas en 26 de 26 preguntas sobre un documento de 131.671 tokens.
- Ejecucion en CPU x86 (AMX, AVX-512, AVX2) y Apple Silicon (M1 Max) sin GPU.
- Gestion de memoria por descarga selectiva de expertos a disco (parametro `--experts`) manteniendo el resultado bit a bit.
- Guardado y recarga rapida del estado de contexto (en segundos tras leer 131.671 tokens en 7,5 minutos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Borradores de texto y documentacion tecnica: con 38-44 tokens/s en un Xeon de 4 nucleos virtuales, el modelo genera prosa a velocidad de lectura en equipos sin GPU, idoneo para redaccion asistida en portatiles y servidores antiguos.
- Generacion rapida de codigo en entornos de desarrollo sin acelerador: los 55-70 tokens/s en tareas de codigo (y 69,9 con AVX-512) permiten completar funciones y snippets dentro del IDE en hardware corporativo estandar.
- Analisis de documentos largos: con 131.671 tokens de contexto y 26/26 respuestas correctas sobre el documento de prueba, sirve para resumen, extraccion y preguntas sobre informes extensos o bases de codigo.
- Asistencia en tareas cientificas y matematicas: el 90,0% en GPQA Diamond y AIME 2026 con pensamiento completo lo hace adecuado para tutoria y resolucion de problemas academicos offline.
- Despliegue en servidores sin GPU con memoria limitada: usando `--experts 2.2` y unos 5,5 GB de RAM, se puede ejecutar en maquinas modestas delegando expertos a disco, con 16-38 tokens/s segun disco.
- Prototipado y evaluacion de modelos MoE ternarios: el motor permite comparar calidad y velocidad de un modelo ternario frente a cuantizaciones 1-bit convencionales en el mismo equipo, con scripts de benchmark incluidos (`checks/speed.py`).
- Inferencia local en Apple Silicon: en un M1 Max con 8 hilos alcanza 55 tokens/s en prosa y 75-83 en codigo, util para asistentes privados en portatiles Mac sin conexion.

## Benchmarks y rendimiento

Rendimiento en CPU (tokens/s, un usuario, 4 nucleos virtuales de Xeon con AMX, 16 GB), comparado con llama.cpp con el fichero 1-bit ordinario del modelo original:

| Tarea | Este motor | llama.cpp |
|---|---:|---:|
| Escritura de prosa | 38 a 44 | 6,9 |
| Escritura de codigo | 55 a 70 | 7,2 |
| Lectura de texto | 215 a 247 | 41 |
| Escritura tras 131.671 tokens de contexto | 46 a 47 (prosa 29-47, codigo 49-67) | no medido |

Rendimiento por procesador:

| Procesador | Prosa | Codigo | Lectura |
|---|---:|---:|---:|
| Xeon con AMX (4 nucleos virtuales) | 38-44 | 55-70 | 215-247 |
| AVX-512 sin AMX (Ice Lake, Zen 4) | 44,3 | 69,9 | 133 |
| Solo AVX2 | 30,5 | 43,2 | 75-82 |
| Xeon antiguo 2,8 GHz sin VBMI ni AMX (4 nucleos virtuales) | 16,1 | 20,3 | 49 |
| Apple M1 Max, 8 hilos | 55 | 75 y 83 | 183-185 |

Calidad del modelo (porcentajes):

| Test | Este motor | Rango | Cifras de TernaryNet | Lemon Drop 30B 3-bit |
|---|---:|---|---:|---:|
| GPQA Diamond (50 preguntas, pensamiento completo) | 90,0% | 79-96 | 83,8 | 88,0 |
| AIME 2026 (30) | 90,0% | 74-97 | 92,9 | 93,3 |
| MMLU-Pro (70) | 80,0% | 69-88 | 82,9 | 84,3 |
| LiveCodeBench v6 (40) | 57,5% | 42-72 | 67,4 | 82,5 |
| IFBench (131, sin ponderar) | 55,7% | 47-64 | 45,0 | 82,4 |
| HumanEval+ (164, pensamiento corto) | 86,0% | 80-91 | 87,3 | 93,9 |
| HumanEval+ (pensamiento completo) | 84,8% | 79-90 | no disponible | no disponible |
| HumanEval+ (sin pensamiento) | 82,9% | 76-88 | no disponible | no disponible |
| MBPP+ (378, sin pensamiento) | 70,6% | 66-75 | 69,5 | 78,6 (pensamiento corto) |

Tras el documento de 131.671 tokens: 26 de 26 preguntas correctas y 3 de 8 tareas de codigo resueltas sin pensamiento (5 con pensamiento corto). Las respuestas con pensamiento completo consumen de media 2.000 a 16.000 tokens y tardan de 36 a 336 segundos; el pensamiento se corto a 28.000 tokens en LiveCodeBench (17 veces, 3 tareas resueltas frente a 20 de 23 en el resto) y a 60.000 tokens en los otros cuatro tests con pensamiento completo.

## Requisitos de hardware

- VRAM estimada: 0 GB; la ejecucion es en CPU con memoria del sistema.
- Memoria: 12 GB libres o menos. Con todos los expertos en RAM: 11,8 GB. Con expertos a disco: 6,5-6,7 GB, 5,3-5,5 GB o 4,4-4,6 GB segun `--experts`.
- Disco: se descargan 32 GB y quedan 22,6 GB en disco, recomendado SSD. La tabla de embeddings ocupa 11,5 GB tras redondeo a 4 bits.
- Requisitos de software: Linux o macOS con Apple Silicon, compilador C++ (g++ 13, clang 18 o superior), Python 3.9 o superior, numpy y tokenizers.
- CPUs compatibles: x86 con AMX, AVX-512 (Ice Lake, Zen 4 o posteriores) o solo AVX2 (casi todos los x86 desde 2013); Apple Silicon (M1 Max medido con 8 hilos).
- GPUs recomendadas: no se requieren; no se proporcionan datos de ejecucion en GPU.
- Cabe en consumer: si; en Apple M1 Max y en portatiles o equipos de escritorio x86 con AVX2 y 12 GB de RAM. No se midio ningun procesador de escritorio.
- Opciones de despliegue: motor propio CPU-LLMs (`setup.py`, `chat.py`, `checks/speed.py`) incluido en el repositorio github.com/Lemonbuds/CPU-llms; llama.cpp no puede leer el fichero ternario (solo el 1-bit ordinario de Unsloth).
- Latencia y throughput: 38-44 tokens/s en prosa y 55-70 en codigo en Xeon con AMX; 16,1 y 20,3 en Xeon antiguo; pensamiento completo de 36 a 336 segundos por respuesta larga; lectura del documento de 131.671 tokens en 7,5 minutos; tiempo de conversion inicial de unos 15 minutos o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte medido | Licencia | Motores |
|---|---|---|---|---|---|
| T-Qwen4-35B-A3B (este motor) | 35B MoE (3B activos), ternario | 131.671 tokens probados | GPQA 90,0%, AIME 90,0%, MMLU-Pro 80,0%, HumanEval+ 86,0-84,8% | Apache 2.0 | Motor CPU-LLMs (CPU) |
| T-Qwen4-35B-A3B (cifras de TernaryNet) | 35B MoE, ternario | no disponible | GPQA 83,8, AIME 92,9, MMLU-Pro 82,9, LiveCodeBench 67,4, IFBench 45,0 | Apache 2.0 | ficheros GGUF ternarios propios |
| Lemon Drop 30B 3-bit (Muse Glimmer 1.5 30B) | 30B, 3 bits | no disponible | LiveCodeBench 82,5, IFBench 82,4, HumanEval+ 93,9 | no disponible en esta info | mismo motor CPU-LLMs |
| Qwen4-35B-A3B original en 1-bit ordinario (Unsloth) | 35B MoE | no disponible | 6,9-7,2 tokens/s en llama.cpp (calidad no evaluada) | Apache 2.0 | llama.cpp, vLLM y otros |

## Limitaciones y advertencias

- La pagina no contiene pesos: solo describe un motor; hay que descargar los ficheros de TernaryNet con el script de instalacion (32 GB).
- Calidad inferior a alternativas en codigo e instrucciones: LiveCodeBench 57,5% frente a 82,5% de Lemon Drop 30B; IFBench 55,7% frente a 82,4%. El autor recomienda no usarlo donde el codigo deba ser correcto o las instrucciones exactas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado mediciones especificas de tasas de alucinacion.
- Pensamiento con limite de tokens: el razonamiento se corto a 28.000 tokens en LiveCodeBench (17 veces) y a 60.000 en el resto de tests con pensamiento completo; las respuestas pueden tardar hasta 336 segundos.
- Idiomas: solo ingles declarado; no hay datos de rendimiento en castellano u otros idiomas.
- Velocidad dependiente del disco: con 4,4-4,6 GB de memoria y disco de 0,4-0,7 GB/s la generacion cae a 10 y 7 tokens/s (prosa y codigo).
- Sin GPU: no hay datos de rendimiento ni de despliegue en GPU; no se midieron procesadores de escritorio.
- Requiere compilador y entorno: g++ 13 o clang 18+, Python 3.9+, instalacion de unos 15 minutos o mas; el procedimiento solo esta probado en Linux y Apple Silicon.
- Licencia Apache 2.0 permite uso comercial, pero el autor indica que ni TernaryNet ni Qwen han creado ni aprobado el motor, por lo que no hay soporte oficial.
- Etiquetas think: el modo de pensamiento puede alargar las respuestas de 2.000 a 16.000 tokens, con el coste de latencia asociado.

## Enlaces

- Pagina del motor en Hugging Face: https://huggingface.co/Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs
- Pesos ternarios de TernaryNet: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Documentacion tecnica del motor ternario: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary/qwen4
- Resultados completos y condiciones: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Tablas de benchmarks: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Lemon Drop 30B 3-bit (comparativa): https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- GGUF 1-bit ordinario de Qwen4-35B-A3B (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
