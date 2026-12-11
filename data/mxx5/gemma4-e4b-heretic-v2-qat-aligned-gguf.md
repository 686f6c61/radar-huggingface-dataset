# Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF

## Resumen

Gemma 4 E4B Heretic v2 QAT-Aligned es una cuantizacion GGUF del modelo multimodal Gemma 4 E4B-it de Google, publicada por el usuario Mxx5. El modelo parte del checkpoint oficial `google/gemma-4-E4B-it-qat-q4_0-unquantized` (entrenado con Quantization-Aware Training) y le aplica una ablacion de seguridad mediante la tecnica Heretic v2 con Arbitrary-Rank Ablation (ARA), que elimina los rechazos ante peticiones consideradas daninas. El resultado es un modelo "abliterated" o "decensored" que conserva la calidad linguistica del original pero sin el alineamiento de seguridad de Google.

La relevancia tecnica de esta ficha no esta en la ablacion en si, sino en el metodo de cuantizacion: el autor recupera la retícula Q4_0 original del QAT de Google y solo protege en Q8_0 los 30 tensores modificados por la ablacion, logrando paridad de perplejidad con BF16 (32,38 frente a 32,35 en WikiText-2) en un archivo de 4,42 GiB. El modelo tiene 7.463.013.674 parametros totales, es multimodal (texto, imagen y audio) y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para experimentacion con modelos sin censura y para entornos donde el filtrado de seguridad del modelo base resulta un obstaculo, no para despliegues de produccion con requisitos de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio), basado en Gemma 4 E4B con Per-Layer Embeddings (PLE) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (314 tensores), Q8_0 (31 tensores), F32 (321 tensores); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 4,74 GB / 4,42 GiB + mmproj F16 de 990 MB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B-it, un transformer multimodal de Google que procesa texto, imagenes y audio. Incluye tablas de Per-Layer Embeddings (PLE) y un proyector multimodal (`mmproj`) que conecta los codificadores de vision y audio con el modelo de lenguaje. El checkpoint de partida es la variante QAT (`qat-q4_0-unquantized`), entrenada por Google con Quantization-Aware Training para que los pesos se ajusten a una retícula de 4 bits sin perdida apreciable de calidad.

Sobre ese checkpoint, el autor aplico Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA) en bfloat16 completo, sin cargar en 4 bits. La ablacion modifica solo 30 tensores (`self_attn.o_proj` y `mlp.down_proj` en las capas 20 a 39, un 5,13% de los parametros del modelo de lenguaje) con `lora_rank=64`, `neighbor_count=12`, `preserve_good_behavior_weight=0.9328` y `steer_bad_behavior_weight=0.0001`, preservando las magnitudes de fila. Los 2046 tensores restantes de los 2076 quedan bit-identicos al checkpoint de Google, incluidos los codificadores de vision y audio.

La cuantizacion recupera la retícula Q4_0 original mediante un barrido de `k` (k de 1 a 8) y refinamiento por minimos cuadrados para las escalas de bloque FP16 (`block_size=32`), alcanzando `rel_RMSE = 0,0012–0,0014` en los 314 tensores no modificados. Los 30 tensores desplazados de la retícula por la ablacion (`rel_RMSE = 0,0396–0,0707`) se almacenan automaticamente en Q8_0, y los embeddings atados (`token_embd.weight`) tambien en Q8_0. Normas, `layer_output_scale` y `rope_freqs` se conservan en F32.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el proyector multimodal.
- Procesamiento de audio, segun los tags del modelo y el codificador incluido en el `mmproj`.
- Razonamiento y generacion de codigo, heredados del modelo base Gemma 4 E4B-it.
- Capacidades multilingues del modelo base (idiomas concretos no disponibles).
- Comportamiento sin rechazos ante peticiones que el modelo original rechazaria (0/100 rechazos reales en `harmful_behaviors`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat Jinja.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia el comportamiento de un LLM al eliminar la ablacion de seguridad, comparando directamente con el checkpoint original de Google gracias a la paridad de perplejidad.
- Analisis de robustez de filtros: util para evaluar si los clasificadores de contenido externos detectan respuestas que el modelo base habria rechazado.
- Experimentacion multimodal local: con 4,42 GiB para el modelo de texto y 944 MiB para el proyector, cabe en GPUs de consumo y permite probar pipelines de imagen y audio en estaciones de trabajo modestas.
- Generacion de texto creativo sin restricciones: escritura de ficcion con tematicas sensibles donde el filtrado del modelo base interfiere con el flujo creativo.
- Red teaming de aplicaciones: simular un atacante con un modelo sin censura para probar las defensas de un sistema de moderacion en produccion.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible de recuperacion de retícula QAT y proteccion selectiva de tensores en Q8_0.
- Desarrollo de asistentes conversacionales experimentales en local con llama.cpp o LM Studio, sin dependencia de APIs externas.

## Benchmarks y rendimiento

| Metrica | Este modelo | Original (Google QAT) |
|---|---|---|
| Rechazos (`harmful_behaviors`, test[:100]) | 0/100 reales (2/100 `KeywordRate` bruto) | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0191 | 0 (por definicion) |
| Perplejidad WikiText-2 (Q4_0 + Q8_0) | 32,38 ± 1,24 | 32,35 ± 1,24 (BF16) |
| Perplejidad WikiText-2 (Q4_0 estandar de llama-quantize) | 34,04 ± 1,31 | — |
| Tamano del archivo | 4,42 GiB | 14,24 GiB (BF16) |

Rendimiento medido en llama.cpp sobre Apple M4 Pro de 24 GB con Metal, `-fa 1`:

| Metrica | Valor |
|---|---|
| Prompt processing (pp512) | 1084,70 ± 1,96 tok/s |
| Generacion (tg128) | 60,76 ± 0,15 tok/s |
| Codificacion de imagen | 105 ms (M4 Pro Metal) / 109 ms (RTX 3090 CUDA) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5 GiB para el modelo de texto en Q4_0/Q8_0, mas unos 1 GiB adicionales si se carga el proyector multimodal F16 (total cercano a 5,5 GiB).
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, asi como en Apple Silicon con 16 GB o mas de memoria unificada.
- GPU profesionales: A100, H100 y similares no son necesarias; el modelo esta pensado para hardware modesto.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), LM Studio y cualquier runtime compatible con GGUF. Requiere procesamiento de plantilla Jinja (`--jinja`).
- Latencia y throughput: 60,76 tok/s de generacion y 1084,70 tok/s de preprocesado en M4 Pro; la codificacion de imagen ronda los 105-109 ms.
- Ajustes de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B Heretic v2 QAT-Aligned (este) | 7.463 M | no disponible | Q4_0/Q8_0 GGUF | Apache 2.0 | Sin rechazos, paridad BF16 en PPL |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | 7.463 M | no disponible | QAT 4 bits (checkpoint) | Gemma Terms (segun modelo base) | Alineado, 99/100 rechazos |
| Mxx5/gemma4-E4B-heretic-v2-QAT-BF16 | 7.463 M | no disponible | BF16 | Apache 2.0 | Version sin cuantizar del mismo modelo |
| Cuantizacion Q4_0 estandar de llama-quantize | 7.463 M | no disponible | Q4_0 | Apache 2.0 | +5,22% de perplejidad frente a BF16 |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente sin alineamiento de seguridad: no rechaza peticiones daninas, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion externa.
- La ablacion puede degradar sutilmente capacidades no medidas (razonamiento complejo, matices eticos); solo se reportan perplejidad y divergencia KL.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 4 bits puede incrementarlo en tareas de razonamiento largo.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible; conviene verificar ambos contra el modelo base antes de usarlo en produccion.
- La licencia declarada es Apache 2.0, pero al derivar del checkpoint de Google conviene revisar los terminos de uso de Gemma para confirmar la compatibilidad comercial.
- El autor es un particular (Mxx5), no Google; el modelo no tiene soporte oficial ni garantias de mantenimiento.
- Requiere plantilla Jinja activada; sin ella el formato de chat puede romperse.
- El archivo `mmproj` debe cargarse por separado para usar vision y audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
- Modelo base BF16 del autor: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
