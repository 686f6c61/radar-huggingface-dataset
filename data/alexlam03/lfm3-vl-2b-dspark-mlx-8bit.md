# alexLam03/LFM3-VL-2B-DSpark-MLX-8bit

## Resumen

LFM3-VL-2B-DSpark-MLX-8bit es una conversión no oficial a MLX en cuantización de 8 bits del modelo borrador (draft model) LFM3-VL-2B-DSpark de Liquid AI, desarrollada por el usuario alexLam03. No es un modelo autónomo: se trata de un drafter de 348 MB que se usa junto al modelo objetivo LFM3-VL-2B para acelerar la decodificación especulativa en Apple Silicon, generando hasta 9 tokens por pasada que el modelo objetivo verifica de una sola vez.

La relevancia de esta ficha radica en que permite ejecutar inferencia multimodal (image-text-to-text) sobre Mac con chips Apple M4 y superiores a velocidades hasta 2,4 veces mayores que la decodificación estándar, según las mediciones del autor. El repositorio incluye un script `generate.py` autocontenido para Python con `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificación especulativa, basado en la arquitectura del modelo base LFM3-VL-2B de Liquid AI (no especificada en detalle en la información disponible) |
| Parametros totales | No disponible (el repo ocupa 0,3 GB; el autor indica 348 MB para los pesos en 8 bits) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (grupo de 64) en capas lineales y cabeza Markov; normas y cabeza de confianza en BF16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other"; restringe uso comercial a empresas con ingresos anuales de 10 millones de dólares o más) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa que acompaña al modelo objetivo LFM3-VL-2B (familia LFM3 de Liquid AI). En cada pasada propone hasta 9 tokens candidatos, que el modelo objetivo valida simultáneamente; los tokens rechazados se descartan, de modo que el drafter afecta a la velocidad pero no a la calidad de las respuestas. La cuantización se realizó con redondeo afín estándar de MLX (`mx.quantize`) sin calibración, manteniendo nombres de tensores sin cambios en `model.safetensors` y añadiendo los parámetros de cuantización en `config.json`.

El repositorio deriva de `LiquidAI/LFM3-VL-2B-DSpark` (revisión `443e8b24c83b3d04af543f42e3a6f8d25de08e51`). El autor indica que la conversión es no oficial y no está respaldada por Liquid AI. No se dispone de datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes (pipeline image-text-to-text).
- Aceleración de decodificación especulativa: hasta 9 tokens propuestos por pasada, con verificación paralela por el modelo objetivo.
- Modo de razonamiento ("thinking") activable o desactivable; el autor reporta mayores ganancias de velocidad con thinking activado en tareas de gráficas.
- Procesamiento de múltiples imágenes por prompt (la opción `--image` puede repetirse en `generate.py`).
- Procesamiento de texto sin imagen (aunque el autor indica que en ese caso la aceleración es prácticamente nula).
- No soporta vídeo en el script incluido.

## Casos de uso

- Aceleración de inferencia multimodal en Mac: usar este drafter junto a LFM3-VL-2B-MLX-8bit para responder preguntas sobre imágenes en chips Apple M4 o superiores, donde el autor mide hasta 2,4x de ganancia en gráficas con thinking activado.
- Análisis de gráficas y documentos visuales: el caso con mayor ganancia reportada (271 tokens/s frente a 115 sin drafter en M4 Pro de 24 GB), adecuado para pipelines de extracción de datos de ChartQA o informes.
- Descripción de fotografías en aplicaciones locales: con ganancia de 1,4x en fotos (167 tokens/s frente a 116), útil en herramientas de accesibilidad o catalogación de imágenes que deban ejecutarse sin conexión.
- Prototipado de aplicaciones MLX en Swift: el autor desarrolló un port en Swift sobre `mlx-swift-lm`, lo que permite integrar la decodificación especulativa en apps nativas de macOS.
- Evaluación comparativa de builds de cuantización: el repositorio incluye métricas de aceptación y velocidad para 8, 6 y 4 bits, útil para elegir el equilibrio entre memoria (de 3,40 a 3,57 GB de pico) y rendimiento.
- Despliegue en dispositivos con cómputo limitado: el autor señala DSpark como la opción de Liquid AI para dispositivos con menos cómputo, como los Apple M4.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Pro con 24 GB, usando LFM3-VL-2B-MLX-8bit como objetivo (tokens por segundo; entre paréntesis, ganancia frente al objetivo sin drafter):

| Build | Tamano | Graficas, thinking on | Graficas, thinking off | Fotos | Solo texto | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Sin drafter | - | 115 | 116 | 116 | 116 | 3,22 GB |
| 8-bit (este repo) | 348 MB | 271 (x2,4) | 206 (x1,8) | 167 (x1,4) | 116 (x1,0) | 3,57 GB |
| 6-bit | 266 MB | 275 (x2,4) | 206 (x1,8) | 154 (x1,3) | 121 (x1,0) | 3,49 GB |
| 4-bit | 184 MB | 261 (x2,3) | 196 (x1,7) | 153 (x1,3) | 114 (x1,0) | 3,40 GB |

Tasa de aceptación (tokens por pasada del objetivo, thinking off; entre paréntesis, cambio frente a BF16):

| Build | Tamano | Graficas | Fotos | Solo texto |
|---|---:|---:|---:|---:|
| BF16 original | 655 MB | 3,79 | 2,88 | 2,18 |
| 8-bit (este repo) | 348 MB | 3,79 (+0,1%) | 2,91 (+1,2%) | 2,18 (+0,1%) |
| 6-bit | 266 MB | 3,86 (+1,8%) | 2,90 (+0,9%) | 2,17 (-0,4%) |
| 4-bit | 184 MB | 3,72 (-1,7%) | 2,88 (-0,1%) | 2,10 (-3,8%) |

Metodología declarada: 10 prompts por columna (ChartQA para gráficas, COCO para fotos, IFEval para texto), hasta 256 tokens nuevos con thinking y 160 sin él, muestreo con temperatura 0,1, top-k 50 y penalización de repetición 1,1, máximo 6 tokens redactados por pasada. Las tasas de aceptación se midieron con 24 prompts por columna, greedy, y el autor recomienda tratar diferencias del 1-3% como aproximadas.

## Requisitos de hardware

- VRAM/memoria unificada: el drafter ocupa 348 MB; la memoria pico total con el objetivo en 8 bits es de 3,57 GB en el test del autor (frente a 3,22 GB sin drafter).
- GPU recomendadas: Apple Silicon; el autor menciona Apple M4 Pro (24 GB) en sus mediciones y señala DSpark para dispositivos con menos cómputo como los Apple M4.
- GPU consumer: diseñado específicamente para chips Apple; no se reportan resultados en GPUs NVIDIA.
- Despliegue: MLX mediante `mlx-vlm` (probado con 0.8.6) y script `generate.py` incluido; el autor dispone de un port en Swift sobre `mlx-swift-lm` que no forma parte del repositorio.
- Latencia/throughput: hasta 271 tokens/s en gráficas con thinking (M4 Pro, 24 GB); 116 tokens/s en texto sin imagen, igual que sin drafter.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Ganancia maxima | Memoria pico | Licencia |
|---|---|---:|---:|---:|---|
| LFM3-VL-2B-DSpark-MLX-8bit (este) | Drafter 8-bit | 348 MB | x2,4 | 3,57 GB | LFM Open License v1.0 |
| LFM3-VL-2B-DSpark-MLX-6bit | Drafter 6-bit | 266 MB | x2,4 | 3,49 GB | LFM Open License v1.0 |
| LFM3-VL-2B-DSpark-MLX-4bit | Drafter 4-bit | 184 MB | x2,3 | 3,40 GB | LFM Open License v1.0 |
| LFM3-VL-2B-DFlash2-MLX-8bit | Drafter alternativo para chips mas nuevos | No disponible | No disponible | No disponible | No disponible |

El autor indica que para chips más recientes existe DFlash2 (en 8, 6 y 4 bits), pero no se proporcionan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre un modelo objetivo LFM3-VL-2B y no puede usarse solo.
- Conversión no oficial: no está respaldada por Liquid AI, que creó el drafter original.
- Licencia restrictiva: LFM Open License v1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.
- Sin ganancia en texto puro: en prompts sin imagen la velocidad es prácticamente igual a la decodificación sin drafter.
- Exclusivo de Apple Silicon (MLX); no hay soporte reportado para CUDA, vLLM ni llama.cpp.
- El script incluido no soporta vídeo.
- El port en Swift usado en las mediciones no está incluido en el repositorio.
- Riesgo de alucinación: no disponible en la información proporcionada; el autor indica que el drafter no altera la calidad de las respuestas porque los tokens rechazados se descartan.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-8bit
- Modelo base (drafter original): https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Modelo objetivo LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Objetivo en MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Variante DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-6bit
- Variante DSpark 4-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-4bit
- Variante DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit
- Variante DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit
- Variante DFlash2 4-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit
- Repositorio mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
