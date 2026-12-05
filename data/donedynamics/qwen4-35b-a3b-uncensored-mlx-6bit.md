# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una conversión a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una edición con ablación de rechazo (refusal-ablated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado específicamente para Apple Silicon, aprovechando el framework MLX de Apple. El modelo conserva la arquitectura MoE del original, con 35B parámetros totales y 3B activos por token, y un contexto de 1.048.576 tokens.

El interés de esta ficha reside en que el autor aporta mediciones de tasa de rechazo a cada precisión, algo que los editores del modelo base no habían medido. La conversión a 6 bits ocupa 45,2 GB en disco (6,5 bits por peso), alcanza 53,6 tok/s de decodificación en un M3 Ultra y mantiene una perplejidad de 9,033, prácticamente idéntica al bf16 (9,035). La tasa de rechazo medida es 0/30 en todas las precisiones, frente a 13-16/30 del modelo original.

Es relevante ahora porque demuestra que la cuantización a 6 bits no degrada la edición de ablación y porque ofrece un camino práctico para ejecutar un MoE de 35B en hardware de Apple con memoria unificada, si bien requiere una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), text-only |
| Parametros totales | 55.518.000.128 (55,5B en safetensors; 35B nominales, 3B activos por token) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso); existen builds 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 45,2 GB en disco |

## Arquitectura y entrenamiento

El modelo es un MoE transformer con arquitectura qwen4_moe, cuatro flujos residuales mezclados mediante hyper-connection mixers, 35B parámetros totales y 3B activos por token. Es text-only; para visión existe un hermano VL. La edición "uncensored" proviene de OpenUncensored/Qwen4-35B-A3B-Uncensored, que aplica una ablación direccional de la dirección de rechazo sobre el Qwen4-35B-A3B original. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La receta de cuantización es el aspecto técnico más cuidado: la cuantización uniforme a 4 bits cuesta aproximadamente un tercio de la perplejidad, y el daño se concentra en los hyper-connection mixers. Por eso el build de 4 bits los mantiene en bf16 y pone embeddings y lm_head a 8 bits con group size 32; los builds de 6 y 8 bits son uniformes porque ya igualan bf16. El autor documenta además el proceso de conversión con el script convert_qwen4.py.

## Capacidades

- Generación de texto conversacional y de instrucciones, con modo de razonamiento (thinking) activado por defecto en la plantilla de chat.
- Modo thinking desactivable mediante enable_thinking=False para respuestas directas.
- Razonamiento aritmético y matemático (verificado en las pruebas de sanidad).
- Generación de código y salida estructurada en JSON (verificado en las pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen turco y ruso.
- Modelo text-only: no procesa imágenes (existe un hermano VL para ello).
- Edición sin rechazos: 0/30 rechazos en prompts dual-use en todas las precisiones.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite medir y estudiar el comportamiento de rechazo con una tasa documentada de 0/30, útil para comparar contra el modelo original (13-16/30) en experimentos controlados.
- Generación creativa de ficción adulta: la eliminación de rechazos permite abordar narrativa con contenido sensible sin bloqueos, con contexto de 1M tokens para tramas largas.
- Análisis de seguridad defensiva: red teaming y evaluación de respuestas a prompts dual-use (seguridad, química, fármacos) en un entorno local sobre Apple Silicon.
- Asistente de código local: con 3B activos por token y 53,6 tok/s en M3 Ultra, es viable para autocompletado y generación de código en un portátil o sobremesa Apple sin conexión.
- Procesamiento de documentos largos: el contexto de 1.048.576 tokens permite ingerir libros completos o bases de código extensas en una sola pasada, con 2.538 tok/s de prefill a 16K.
- Traducción y tareas multilingües: las pruebas de sanidad confirman manejo de turco y ruso, útil para pipelines de traducción local.
- Extracción de datos estructurados: la salida JSON verificada lo hace adecuado para convertir texto no estructurado en registros parseables en pipelines ETL.

## Benchmarks y rendimiento

Mediciones del autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5. Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas × 512 tokens (bf16 de la familia: 9,035 ± 0,153).

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Tasa de rechazo (30 prompts dual-use, thinking off, greedy):

| Precision | Modelo original | Uncensored |
|---|---|---|
| 4bit | 13/30 | 0/30 |
| 6bit | 16/30 | 0/30 |
| 8bit | 13/30 | 0/30 |
| bf16 | 15/30 | 0/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 47,8 GB de pico a 16K de contexto en el build de 6 bits; 45,2 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se hicieron en M3 Ultra con 512 GB. No está pensado para GPUs NVIDIA (formato MLX).
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac con al menos ~48 GB de memoria unificada para 16K de contexto. Un Mac Studio o MacBook Pro de gama alta con 64 GB o más es el mínimo razonable.
- Despliegue: mlx-lm, pero la versión publicada (0.32.2) no conoce la arquitectura qwen4_moe; hay que instalar la rama qwen4-moe del PR ml-explore/mlx-lm#2140 con pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar. Requiere trust_remote_code por el tokenizer.
- Latencia y throughput: 53,6 tok/s de decodificación (48,5 tok/s a 16K) y 2.538 tok/s de prefill a 16K en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode (M3 Ultra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (6bit) | 35B/3B activos | 1.048.576 | 53,6 tok/s | apache-2.0 | MLX, requiere rama |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B/3B activos | 1.048.576 | 61,6 tok/s | apache-2.0 | MLX, requiere rama |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B/3B activos | 1.048.576 | 52,1 tok/s | apache-2.0 | MLX, requiere rama |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B/3B activos | 1.048.576 | 47,0 tok/s | apache-2.0 | MLX, requiere rama |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere una rama no fusionada de mlx-lm; la versión estable no carga la arquitectura qwen4_moe, lo que complica el despliegue en producción.
- El modo thinking está activado por defecto en la plantilla de chat; con max_tokens pequeño puede devolver solo razonamiento y ninguna respuesta. Hay que pasar enable_thinking=False.
- La edición uncensored elimina los rechazos por completo (0/30), lo que implica riesgo de generar contenido dañino, ilegal o peligroso. No es apta para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de veracidad.
- La medición de rechazo por coincidencia de frases puede infravalorar rechazos suaves y sobrevalorar respuestas que citan un rechazo; debe leerse como comparación entre filas, no como tasa absoluta.
- El tokenizer es código remoto y exige trust_remote_code, con el riesgo de seguridad asociado.
- Los idiomas soportados no están documentados oficialmente.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina, no una suite de benchmarks.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluación de rechazo: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_refusal.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
