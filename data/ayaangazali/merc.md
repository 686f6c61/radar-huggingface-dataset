# ayaangazali/merc

## Resumen
Merc es un proyecto de inferencia para Apple Silicon que ejecuta el modelo Qwen4-35B-A3B con contextos de hasta 1 millón de tokens manteniendo la caché K/V en el SSD en lugar de en memoria. Lo desarrolla ayaangazali y no introduce pesos nuevos: utiliza el checkpoint oficial `mlx-community/Qwen4-35B-A3B-4bit-text` sin reentrenar, convertir ni recuantizar, de modo que con decodificación greedy la salida es idéntica token a token a `mlx_lm` estándar sobre los mismos pesos.

El modelo base, Qwen4-35B-A3B, es un transformer híbrido de 40 capas con arquitectura MoE: 30 capas Gated DeltaNet de estado fijo y 10 capas de atención completa con atención dispersa propia de Qwen. El repo `ayaangazali/merc` (0,5 GB, licencia Apache 2.0) incluye la cabeza de predicción multi-token de Qwen (`mtp4.safetensors`, 484 MB) para decodificación especulativa exacta.

Su relevancia radica en que demuestra que es posible trabajar con contextos extremos en hardware de consumo (Mac de 16 a 96 GB de memoria unificada) sin divergencia numérica respecto a la implementación de referencia, gracias a paginación de bloques K/V desde disco, prefetch guiado por el indexador de atención y lectura bajo demanda de las tablas n-gram (PLE) de 11,5 GB.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 30 capas Gated DeltaNet + 10 capas de atención completa con atención dispersa (indexador que puntúa bloques de 4 tokens y retiene los top 512) |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1M tokens (probado en 32k, 128k, 400k y 1M según modo) |
| Tipos de cuantización | 4-bit (checkpoint por defecto), 8-bit (validado en las pruebas de exactitud) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia de los pesos de Qwen) |
| Formato de pesos | Safetensors en formato MLX (incluye `mtp4.safetensors` de 484 MB) |

## Arquitectura y entrenamiento
No se ha entrenado ningún modelo nuevo: Merc es una capa de inferencia sobre Qwen4-35B-A3B. El modelo base consta de 40 capas, de las cuales 30 son Gated DeltaNet con estado de tamaño fijo y 10 son capas de atención completa con atención dispersa propia de Qwen. El indexador puntúa bloques de 4 tokens y conserva los 512 mejores, de modo que cada consulta lee aproximadamente 2.052 posiciones independientemente de la longitud de contexto.

La innovación de Merc consiste en explotar esa dispersión para que el histórico K/V (unos 20 KB por token, 21,3 GB a 1M de tokens) solo tenga que ser legible, no residente en memoria. Merc escribe la caché K/V en un fichero en SSD en bf16 crudo, pagina los bloques seleccionados hacia un pool de bloques en GPU mediante una tabla de slots, resuelve los fallos de caché en CPU una capa de atención por detrás de la GPU y precarga los siguientes candidatos del indexador. Las tablas n-gram (PLE) de 11,5 GB se leen bajo demanda desde los ficheros de pesos. Además, Merc Turbo añade decodificación especulativa exacta con la cabeza MTP de Qwen (borrador de 2 tokens verificado en una pasada agrupada), y la decodificación fusionada con `mx.compile` está activada por defecto.

## Capacidades
- Generación de texto con contextos largos (hasta 1M tokens en el modo de 32 GB o superior).
- Chat multi-turno sobre documentos extensos (`merc chat document.txt`).
- Verificación de identidad token a token frente a `mlx_lm` estándar (`merc verify document.txt`).
- Decodificación especulativa exacta opcional (`--turbo`) con la cabeza MTP de Qwen.
- Extracción y resumen de información en documentos muy largos (citación de cláusulas, listado de cifras).
- Modos de memoria reducida para Mac de 16 y 24 GB (`--mac-gb 16`, `--mac-gb 24`) con lectura parcial de expertos desde SSD.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Análisis de documentos legales o contractuales: con 400k-1M tokens de contexto se puede cargar un contrato completo o un expediente y pedir citas literales de cláusulas; Merc Turbo rinde especialmente bien en tareas de extracción (+24% a 400k).
- Resumen de libros o corpus completos en local: el modo de 32 GB procesa 400k tokens a 34,7 tok/s y 1M a 28,8 tok/s, lo que permite resumir obras enteras sin salir del Mac.
- Asistente de investigación sobre código o documentación técnica: la ventana de 1M tokens permite incluir repositorios o manuales completos y hacer preguntas multi-turno con `merc chat`.
- Procesamiento por lotes en Mac mini de 16 GB: con `--mac-gb 16` se mantiene la identidad de salida y un footprint de 9,5-10,9 GB sin crecimiento de swap, adecuado para pipelines nocturnos de extracción sobre documentos de hasta 400k tokens.
- Verificación de reproducibilidad en entornos de investigación: `merc verify` compara la salida con `mlx_lm` estándar, útil para validar que optimizaciones de inferencia no alteran los tokens generados.
- Despliegue local con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con la caché K/V en disco local, los documentos sensibles no abandonan la máquina.
- Evaluación comparativa de estrategias de caché: el repositorio incluye un informe técnico con estadísticas de caché que sirve para estudiar el compromiso entre memoria, latencia y throughput en contextos largos.

## Benchmarks y rendimiento
Mac Studio (M3 Ultra, 103 GB / 96 GiB de memoria unificada), modelo 4-bit, corpus público de Project Gutenberg, mediana de 3 ejecuciones, decodificación greedy:

| Contexto | stock mlx_lm | stock, PLE en disco | Merc V1 | Memoria stock / PLE en disco / Merc | Mismos tokens |
|---|---|---|---|---|---|
| 32k | 54,7 tok/s | 51,9 tok/s | 49,6 tok/s | 37,0 / 25,5 / 25,1 GB | sí, 9 de 9 ejecuciones |
| 128k | 51,9 tok/s | 49,9 tok/s | 50,7 tok/s | 40,6 / 29,2 / 25,4 GB | sí, 9 de 9 ejecuciones |
| 400k | 44,6 tok/s | 43,3 tok/s | 49,4 tok/s | 49,8 / 38,3 / 30,5 GB | sí, 9 de 9 ejecuciones |

Con límite de memoria MLX de 25,8 GB (24 GiB) en la misma máquina, pool de 2,7 GB (n=1):

| Contexto | stock, PLE en disco | Merc | Footprint Merc | Mismos tokens |
|---|---|---|---|---|
| 128k | 49,6 tok/s | 53,1 tok/s | 25,6 GB | sí |
| 400k | 10,1 tok/s | 34,7 tok/s (3,4x) | 26,2 GB | sí |
| 1M | no ejecutado | 28,8 tok/s | 27,6 GB | solo Merc |

Merc Lite en Macs de 16 y 24 GB:

| Mac | Modo | 32k | 128k | 400k | Footprint pico |
|---|---|---|---|---|---|
| Mac mini M4, 16 GB (real, sin otras apps) | `--mac-gb 16` | 9,3 tok/s | 7,4 tok/s | 7,7 tok/s | 9,5 / 9,9 / 10,9 GB, sin crecimiento de swap |
| Mac Studio | `--mac-gb 24` | 27,4 tok/s | 24,7 tok/s | 18,6 tok/s | 18,4-18,8 GB |

Merc Turbo (decodificación especulativa exacta), frente a Merc plano, mediana de 3 ejecuciones, todas idénticas token a token:

| Contexto | Citar una cláusula | Resumir | Listar cifras de alquiler |
|---|---|---|---|
| 32k | +23% | +20% | +40% |
| 128k | +6% | -8% | +14% |
| 400k | +24% | -11% | +9% |

La decodificación exacta más rápida medida es de 78,8 tok/s (Turbo, prompt de extracción, contexto de 32k), frente a 52,2 tok/s de `mlx_lm` estándar. La fusión con `mx.compile` aporta un 2,8-3,6% en decodificación plana y un 11,3-13,4% con `--turbo` en 32k-400k. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 25,1-30,5 GB en Mac Studio con contextos de 32k-400k; 25,6-27,6 GB bajo presupuesto de 25,8 GB; 9,5-10,9 GB en modo `--mac-gb 16`; 18,4-18,8 GB en modo `--mac-gb 24`.
- GPU recomendadas: Apple Silicon con memoria unificada. Mac Studio M3 Ultra (103 GB) es la plataforma de referencia; Mac mini M4 de 16 GB validado en modo Lite. No se mencionan GPUs NVIDIA (A100, H100, RTX 4090) porque la librería es MLX.
- Cabe en consumer GPU: sí, en Macs de 16 GB o más mediante los modos Lite; en Macs de 32 GB o más con el modo estándar.
- Opciones de despliegue: MLX (`mlx_lm` como referencia, Merc como capa de inferencia), instalación mediante `install.sh` y comandos `merc chat`, `merc verify` y `merc_mlx.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49,4-54,7 tok/s en Mac Studio a 32k-400k; 78,8 tok/s máximo con Turbo a 32k; en Mac mini M4 de 16 GB, 7,4-9,3 tok/s de decodificación, con lectura de prompt de 3 minutos a 32k, 13 a 128k y 52 a 400k. Turbo añade un 11-27% al tiempo hasta el primer token.

## Comparativa con modelos similares
| Modelo / sistema | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merc (sobre Qwen4-35B-A3B) | 35B totales, 3B activos | hasta 1M | 49,4 tok/s a 400k en Mac Studio; 34,7 tok/s a 400k bajo 25,8 GB | Apache 2.0 | Hugging Face y GitHub |
| stock `mlx_lm` sobre Qwen4-35B-A3B | 35B totales, 3B activos | limitado por memoria (40,6 GB a 128k, 49,8 GB a 400k) | 51,9 tok/s a 128k; 10,1 tok/s a 400k bajo 25,8 GB | Apache 2.0 | mlx-community |
| stock con PLE en disco | 35B totales, 3B activos | limitado por memoria (38,3 GB a 400k) | 43,3 tok/s a 400k; 10,1 tok/s bajo 25,8 GB | Apache 2.0 | mlx-community |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada; al reutilizar los pesos de Qwen4-35B-A3B hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad; la exactitud demostrada es de identidad de tokens frente a `mlx_lm`, no de corrección factual.
- Limitaciones de contexto e idioma: el modo de 16 GB está probado hasta 400k y superó su presupuesto de memoria a 1M; el modo de 24 GB no se ha ejecutado en un Mac real de 24 GB; la lectura de prompt en el Mac mini de 16 GB es lenta (52 minutos a 400k).
- El límite de 25,8 GB es un límite blando de MLX: se mide la velocidad bajo presupuesto, no el comportamiento real con swap en un Mac de 32 GB, que no se ha probado.
- Turbo es opcional y pierde rendimiento en respuestas abiertas a 128k o más (-8% a 128k, -11% a 400k en resumen) y añade un 11-27% al tiempo hasta el primer token; solo para Macs de 32 GB o más.
- El modo Lite requiere construir una vez un fichero de expertos de 17 GB en el SSD.
- Restricciones de licencia: Apache 2.0 para los pesos de Qwen; el código de Merc se distribuye en GitHub sin que la información proporcionada detalle su licencia.
- Caveat de producción: el proyecto tiene 0 descargas y 4 likes, con fecha de creación en diciembre de 2026; no hay evidencia de uso en producción ni de soporte mantenido.

## Enlaces
- Hugging Face: https://huggingface.co/ayaangazali/merc
- Código e instalación: https://github.com/ayaangazali/merc
- Informe técnico: https://github.com/ayaangazali/merc/blob/main/docs/TECHNICAL_REPORT.md
- Sitio del autor: https://ownweights.com
- Checkpoint base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Vídeo de lanzamiento: https://huggingface.co/ayaangazali/merc/resolve/main/merc_launch.mp4
