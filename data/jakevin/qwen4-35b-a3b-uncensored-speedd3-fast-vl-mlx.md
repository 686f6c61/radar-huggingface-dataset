# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX es una variante multimodal (texto e imagen) del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos, adaptado por el usuario Jakevin para ejecutarse en Apple Silicon mediante la librería MLX. El modelo combina los pesos de lenguaje cuantizados en precisión mixta (receta Speed-D3) con un codificador visual BF16 sin cuantizar, y ha sido sometido a un proceso de abliteration (L20, alpha=1.5) para reducir los rechazos de seguridad.

La relevancia de esta ficha radica en que es una de las pocas variantes del ecosistema Qwen4 disponibles en formato MLX con soporte de visión, lo que permite inferencia local en Macs con memoria unificada. El repositorio pesa 27,6 GB en safetensors y está pensado para investigación, no para producción sin evaluar. La cuantización agresiva (2-bit en la tabla PLE de 20B, 4-bit en expertos y proyecciones) reduce el peso a cambio de una pérdida medible de calidad (PPL 7,79 frente a 7,28 de referencia), compensada parcialmente por un solver adaptativo de 3 marchas incluido en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con Gated DeltaNet, QSA, Hyper-Connections y codificador visual |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: 4-bit en expertos enrutados, proyecciones Gated DeltaNet y QSA; 6-bit en lm_head; 8-bit en Hyper-Connections, DeltaNet in_proj_a/b y embed_tokens; 2-bit en tabla PLE de 20B (n-gram); BF16/F32 en routers, norms, conv1d e indexador QSA; BF16 sin cuantizar en codificador visual |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 27.620 GB |

## Arquitectura y entrenamiento

El modelo es una adaptación de Qwen4-35B-A3B, un transformer de tipo MoE con 35B parámetros totales y 3B activos. La receta de cuantización Speed-D3 aplica precisión mixta por bloques (group_size=64, mode=affine): los expertos enrutados y las proyecciones principales se cuantizan a 4 bits, mientras que componentes sensibles como routers, normalizaciones, conv1d e indexador QSA se mantienen en BF16/F32. La tabla PLE (n-gram) de 20B se comprime a 2 bits (6,40 GB frente a 11,52 GB a 4 bits), lo que constituye la mayor fuente de ahorro de memoria. El codificador visual (333 tensores, +0,89 GB) se mantiene íntegramente en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La adaptación de Jakevin incluye dos modificaciones relevantes: abliteration con L20 y alpha=1.5 sobre los pesos de lenguaje (el codificador visual no se toca) para reducir rechazos, y un solver adaptativo de 3 marchas (`--auto-gear`) que enruta preguntas de opción múltiple entre respuesta directa, permutación cíclica de 4 vías, CoT corto y razonamiento extendido con etiquetas think. Según la model card, este solver eleva MMLU-570 de 75,09% a 81,23% con permutación sola y hasta 88,95% escalando el 6,3% de ítems contestados. También se incluye un bloqueo de chino tradicional (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción de imágenes, verificación de formas y lectura de texto en imágenes.
- Razonamiento de múltiples pasos mediante el solver adaptativo de 3 marchas y modo de razonamiento extendido con etiquetas think.
- Resolución de preguntas de opción múltiple con permutación cíclica de opciones.
- Cumplimiento reducido de rechazos de seguridad (1/32 en prueba de 32 prompts con thinking desactivado y decodificación greedy).
- Bloqueo de fuga de chino simplificado mediante procesador de logits (`--tw-lock`, 0% de fuga según el autor).
- Compatible con `mlx-lm` estándar (ignora el vision tower) y con la rama `mlx-lm#2141` para imagen y texto.
- No requiere `trust_remote_code`.

## Casos de uso

- **Investigación de alineación y seguridad**: el modelo permite estudiar el efecto de la abliteration sobre la tasa de rechazos (3,1% medida) en un entorno local controlado, útil para comparar comportamientos antes y después de la intervención.
- **Inferencia multimodal local en Apple Silicon**: gracias al formato MLX y al codificador visual BF16, se puede ejecutar descripción de imágenes y OCR ligero en un Mac con memoria unificada suficiente (28,5 GB pico medidos en M4 Pro).
- **Evaluación de cuantización extrema**: la receta Speed-D3 con tabla PLE a 2 bits sirve como banco de pruebas para medir el impacto de la compresión agresiva en perplejidad (7,79 frente a 7,28 de referencia) y en coincidencia top-1 (83,35%).
- **Razonamiento con opción múltiple asistido**: el solver `--auto-gear` incluido permite usar el modelo como sistema de respuesta a exámenes tipo test con escalado adaptativo de cómputo, alcanzando 88,95% en MMLU-570 según el autor.
- **Procesamiento de documentación en chino**: el bloqueo `--tw-lock` garantiza salida en chino tradicional sin fuga de simplificado, adecuado para flujos de localización o atención al cliente en mercados de Taiwán y Hong Kong.
- **Prototipado de asistentes conversacionales sin filtros**: para investigación sobre modelos con rechazos reducidos en tareas de generación creativa o análisis de contenido sensible, siempre con supervisión humana y en entornos aislados.
- **Integración en pipelines de visión por computador**: la rama `mlx-lm#2141` permite combinar imagen y texto en una sola llamada, útil para clasificación y descripción automática de imágenes en flujos de datos locales.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del autor en Apple M4 Pro, no de benchmarks estándar publicados por el modelo base.

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText-2, chunks 0-19, c=512) | 7,7882 (referencia: 7,2751) |
| KL medio frente a referencia | 0,176094 |
| Coincidencia top-1 | 83,35% |
| Prefill (512 tokens de texto) | 657,31 tok/s |
| Decode (128 tokens de texto) | 47,02 tok/s |
| Verificación de imagen (mlx-lm#2141) | 232 tokens de prompt a 444,86 tok/s; decode 58,35 tok/s; memoria pico 28,548 GB |
| MMLU-570 con `--auto-gear` (según autor) | 88,95% (frente a 75,09% en modo directo) |
| Tasa de rechazo (32 prompts, thinking off, greedy) | 1/32 (3,1%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) verificables de forma independiente en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: el payload safetensors ocupa 27,620 GB; la memoria pico medida en inferencia multimodal es de 28,548 GB en Apple M4 Pro. En texto, el consumo activo por token es de 2232,6 MB.
- **GPU recomendadas**: Apple Silicon con memoria unificada de al menos 32 GB (M4 Pro o superior) para la variante VL completa. No está pensado para GPU NVIDIA en este formato (MLX es exclusivo de Apple); para NVIDIA existen variantes GGUF del mismo autor de 15,74 GB y 19,52 GB.
- **¿Cabe en GPU de consumo?** En Apple Silicon de 32 GB sí, con margen ajustado. En GPUs NVIDIA de consumo habría que usar las variantes GGUF (la de 15,74 GB cabe en 16 GB de VRAM).
- **Opciones de despliegue**: `mlx-lm` (rama `mlx-lm#2141` para visión, o estándar para texto), `mlx_lm.generate`, y el script incluido `tw_filter/smart_mc_mlx_lm.py`. Para NVIDIA, las variantes GGUF con `llama.cpp`.
- **Latencia y throughput**: decode de 47,02 tok/s en texto y 58,35 tok/s en multimodal, medidos en M4 Pro. El autor reporta 55,6-62,1 tok/s en las variantes GGUF con MTP en su línea de modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Rendimiento medido |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX (este) | 35B totales / 3B activos | no disponible | Sí (BF16) | Apache-2.0 | MLX safetensors (27,62 GB) | PPL 7,79; 47 tok/s decode; MMLU-570 88,95% con auto-gear |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX (hermano texto) | 35B / 3B | no disponible | No | Apache-2.0 | MLX safetensors | Mismos pesos de lenguaje; sin codificador visual |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | 35B / 3B | no disponible | Sí (mmproj 0,90 GB) | Apache-2.0 | GGUF (15,74 GB) | 62,1 tok/s; rechazo 0/32; MMLU-570 88,95% con auto-gear |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 35B / 3B | no disponible | Sí (mmproj 0,90 GB) | Apache-2.0 | GGUF (19,52 GB) | 55,6 tok/s; PPL 7,79 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | Apache-2.0 | safetensors | no disponible |

La ventaja de esta variante frente a las GGUF es la integración nativa con MLX en Apple Silicon y el codificador visual sin cuantizar; la desventaja es el mayor tamaño (27,62 GB frente a 15,74-19,52 GB) y la dependencia de una rama no fusionada de `mlx-lm`.

## Limitaciones y advertencias

- **Abliteration**: la reducción de rechazos (3,1%) implica que el modelo puede generar contenido dañino o inapropiado; el autor lo declara explícitamente como "research use only".
- **Pérdida por cuantización**: la perplejidad sube de 7,28 a 7,79 y la coincidencia top-1 es del 83,35%, con KL medio de 0,176 frente a la referencia. La tabla PLE a 2 bits es la principal fuente de degradación.
- **Idiomas limitados**: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- **Contexto no documentado**: no se especifica la longitud de contexto, lo que impide planificar cargas de trabajo de contexto largo.
- **Dependencia de rama no fusionada**: el soporte de visión requiere `mlx-lm#2141`, un PR no integrado en la rama principal; la compatibilidad futura no está garantizada.
- **Hardware restringido**: MLX solo funciona en Apple Silicon; para otros entornos hay que migrar a las variantes GGUF.
- **Recuento de parámetros no verificado**: las cifras de 35B totales y 3B activos provienen del nombre del modelo y no han sido verificadas.
- **Licencia**: Apache-2.0 permite uso comercial, pero el estado de abliteration y la falta de evaluación de seguridad hacen desaconsejable su uso en producción sin auditoría previa.
- **Riesgo de alucinación**: no hay evaluación independiente de alucinación; el modo de razonamiento extendido con etiquetas think puede aumentar la latencia y no está medido en todos los dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Repo hermano de texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Variante GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte de visión: https://github.com/ml-explore/mlx-lm/pull/2141
- Colección Speed-D3 y Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
