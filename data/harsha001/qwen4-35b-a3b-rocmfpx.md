# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es una cuantización GGUF del modelo Qwen4-35B-A3B de Qwen, en su variante sin mecanismos de rechazo (uncensored) publicada por OpenUncensored. El modelo original es un transformer de mezcla de expertos (MoE) con 256 expertos, 8 activos por token y unos 3.000 millones de parámetros activos, pensado para generación de texto, razonamiento, código y entrada de imágenes, con una ventana de contexto de hasta 1 millón de tokens. Esta ficha concreta la publica el usuario Harsha001 y está empaquetada para el fork de llama.cpp llamado ROCmFPX, que añade tipos de peso de baja precisión orientados a GPUs AMD (Vulkan y HIP/ROCm).

La relevancia de esta publicación es doble. Por un lado, ofrece cuantizaciones optimizadas para hardware AMD y equipos de memoria unificada como Strix Halo o DGX Spark, con una tabla de n-gramas (per_layer_token_embd) que puede residir en GPU, RAM o SSD, lo que permite ejecutar un modelo de 56.400 millones de pesos totales en GPUs de 16 o 24 GB. Por otro, incorpora la eliminación de rechazos mediante ablación direccional sobre 78 tensores en las capas 8 a 33, lo que cambia el comportamiento del modelo frente a solicitudes que el original rechazaría.

Conviene subrayar que no es una versión oficial de Qwen, que los ficheros requieren una rama específica del fork (qwen4) y que, según la propia model card, solo se han verificado en CPU: las nuevas operaciones de Qwen4 podrían no funcionar aún en Vulkan o HIP. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos con 8 activos por token |
| Parámetros totales | 56.376.711.040 (según safetensors); 35B en la denominación comercial |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (modelo base) |
| Tipos de cuantización | Q8_0, Q6_0_ROCMFPX (etiquetado Q6_K), Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ; torre de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf), más mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, lo que da unos 3.000 millones de parámetros activos sobre un total de 56.400 millones. Incorpora modos de razonamiento (thinking), entrada de imágenes y una ventana de contexto de 1 millón de tokens. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación principal de esta publicación es el formato de cuantización ROCmFPX, que añade tipos de peso de baja precisión para GPUs AMD en Vulkan y HIP/ROCm. La peculiaridad estructural es la tabla de n-gramas (per_layer_token_embd), que ocupa 20.500 millones de los 56.400 millones de pesos (41 GB en BF16) y cuyas filas son de 128 valores, lo que fuerza a los tipos K-quant a caer en Q8_0, Q5_1 o Q5_0 para esa parte. Esa tabla puede mantenerse fuera de la GPU (en RAM o SSD) y solo se leen las filas usadas por token. La variante uncensored se obtuvo mediante ablación direccional sobre 78 tensores en las capas 8 a 33. Las cuantizaciones se evaluaron con 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF BF16 sin censura, en CPU.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activable o desactivable.
- Generación de código: la model card verifica respuestas correctas a una función Python `merge_sorted(a, b)` y a un one-liner de bash.
- Entrada de imágenes mediante el fichero mmproj F16 cargado con `--mmproj`.
- Contexto largo de hasta 1 millón de tokens en el modelo base.
- Comportamiento sin rechazos: responde a las 8 solicitudes de prueba que los modelos con ajuste de seguridad suelen rechazar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no documentado en la información proporcionada.

## Casos de uso

- Inferencia local en equipos de memoria unificada: en Strix Halo o DGX Spark se carga el fichero completo; con Q8 (59,0 GB) o Q6 (51,6 GB) encaja en máquinas de 128 GB y queda cerca de BF16 (divergencia KL de 0,028 y 0,032).
- Despliegue en GPU de 24 GB: con `Q4_0_ROCMFP4_Q8BASE` (21,6 GB de modelo sin la tabla de n-gramas) y la tabla en RAM o SSD mediante `-ot per_layer_token_embd=CPU`, se ejecuta un MoE de 56.400 millones de pesos totales en una GPU de gama alta de consumo.
- Despliegue en GPU de 16 GB: con `IQ2_XXS_ROCMIQ` (12,2 GB) y la tabla fuera de la GPU; la model card confirma respuestas correctas en las tres pruebas, aunque la divergencia KL sube a 0,369.
- Procesamiento de documentos con imágenes: la torre de visión F16 (0,90 GB) permite pasar imágenes junto al texto en tareas de extracción o descripción, aprovechando el contexto largo para documentos extensos.
- Asistencia de código en local: las pruebas de función Python y de one-liner de bash confirman utilidad para generación de código en entornos sin conexión, con el modo thinking para razonamiento paso a paso.
- Experimentación con alineación y seguridad: al estar sin censura, sirve para estudiar el efecto de la ablación direccional sobre el comportamiento de rechazo, comparando con el modelo original.
- Investigación sobre cuantización de MoE: la separación entre tabla de n-gramas y resto del modelo, con métricas de KL y coincidencia de token top frente a BF16, permite evaluar el impacto de distintos tipos de cuantización por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta métricas de calidad de cuantización medidas en CPU sobre WikiText-2:

| Fichero | Tamaño total | Tabla de n-gramas | Resto del modelo | KL vs BF16 | Mismo token top que BF16 | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2 % | 6,58 | 0/8 |
| Q6_K_ROCMFPX | 51,6 GB | 21,8 GB | 29,9 GB | 0,032 | 92,5 % | 6,57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4 % | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4 % | 7,30 | 0/8 |
| mmproj F16 | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia: la perplejidad del BF16 es 6,60. Los cuantizados estándar de llama.cpp con la misma matriz de importancia dieron Q8_0 en 60,0 GB con KL 0,030 (93,0 %) y Q4_K_M en 36,1 GB con KL 0,111 (86,4 %), de modo que el Q4 de ROCmFPX queda claramente más cerca de BF16 que el Q4_K_M estándar a tamaño similar.

## Requisitos de hardware

- VRAM estimada: depende de si la tabla de n-gramas va en GPU o no. Con la tabla en GPU hace falta el tamaño total del fichero; con la tabla fuera, solo el "resto del modelo" más unos pocos GB de contexto.
- GPU de 16 GB: cabe `IQ2_XXS_ROCMIQ` (12,2 GB de modelo) con la tabla en RAM o SSD.
- GPU de 24 GB: cabe `Q4_0_ROCMFP4_Q8BASE` (21,6 GB de modelo) con la tabla en RAM o SSD.
- Equipos de memoria unificada de 128 GB (Strix Halo, DGX Spark): carga completa de Q8 o Q6.
- GPUs recomendadas: la model card no especifica modelos concretos (A100, H100, RTX 4090); el fork está orientado a AMD (Vulkan y HIP/ROCm), aunque los ficheros solo se han verificado en CPU.
- Opciones de despliegue: exclusivamente la rama `qwen4` del fork HarshaVardhan3002/ROCmFPX. llama.cpp estándar, LM Studio y Ollama no cargan estos ficheros.
- Estrategias de memoria: `-ngl 99` para tabla en GPU; `-ot per_layer_token_embd=CPU --no-mmap` para tabla en RAM; `-ot per_layer_token_embd=CPU` con carga mapeada para tabla en SSD.
- Latencia y throughput: no disponibles; la model card solo indica que la tabla en SSD es más lenta, sobre todo en los primeros tokens y con poca RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPX (esta ficha) | 56,4B totales, ~3B activos | 1M tokens | GGUF para fork ROCmFPX | Apache 2.0 | Sin censura; requiere rama qwen4 del fork |
| Qwen4-35B-A3B (original) | 56,4B totales, ~3B activos | 1M tokens | safetensors, GGUF | Apache 2.0 | Con rechazos; cuantizaciones estándar de llama.cpp |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales, ~3B activos | 1M tokens | safetensors, GGUF | Apache 2.0 | Modelo base de esta cuantización, sin rechazos |
| Q4_K_M estándar de llama.cpp (mismo modelo) | 56,4B totales, ~3B activos | 1M tokens | GGUF | Apache 2.0 | 36,1 GB, KL 0,111, 86,4 % de coincidencia top |

No se dispone de datos de benchmarks comparativos de rendimiento frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: responde a solicitudes que el original rechaza; la responsabilidad de uso recae en quien lo despliega.
- Los ficheros solo se han comprobado en CPU; las nuevas operaciones de Qwen4 podrían no ejecutarse en Vulkan o HIP hasta que se validen en GPU AMD.
- No funcionan en llama.cpp estándar, LM Studio ni Ollama; requieren la rama `qwen4` del fork ROCmFPX.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad de 6,58 a 7,30 según cuantización da una referencia, pero no sustituye a una evaluación de tareas.
- La cuantización IQ2_XXS se aleja notablemente de BF16 (KL 0,369, 76,4 % de coincidencia top), con mayor degradación esperable en tareas exigentes.
- Idiomas soportados no documentados; no se puede confirmar el rendimiento en castellano.
- Sesgos conocidos: no documentados en la información proporcionada.
- El nombre de fichero Q6_K no refleja el tipo real de los pesos de expertos (Q6_0_ROCMFPX); puede confundir en auditorías de despliegue.
- El fichero Q8 ocupa 59,0 GB y el repositorio completo 346,9 GB; el almacenamiento y la descarga son un coste relevante.
- No es una versión oficial de Qwen; el soporte y las garantías dependen del autor del fork y de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización OpenUncensored: https://huggingface.co/OpenUncensored
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
