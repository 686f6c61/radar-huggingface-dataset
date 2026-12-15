# Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF

## Resumen

Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF es una cuantización GGUF de Gemma 4 E4B-it (familia Gemma 4 de Google, variante E4B con embeddings por capa) a la que se ha aplicado una ablación de seguridad ("abliteration") mediante el método Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA) en precisión completa BF16, seguida de una cuantización alineada con el retículo QAT original de Google. El resultado es un modelo multimodal (texto, imagen y audio) que reduce los rechazos de seguridad de 99/100 a 0/100 manteniendo una divergencia KL de 0.0191 frente al modelo original.

La relevancia técnica de esta ficha está en su estrategia de cuantización: en lugar de aplicar un `llama-quantize Q4_0` estándar (que degrada la perplejidad un 5,22% y produce un archivo más grande), el autor recupera la rejilla QAT de 4 bits de Google para los 314 tensores no modificados y protege en `Q8_0` los 30 tensores alterados por la ablación más los embeddings atados. El resultado es un GGUF de 4,42 GiB con perplejidad WikiText-2 de 32,38 frente a 32,35 del BF16 de referencia (paridad práctica).

El modelo cuenta con 7.463.013.674 parámetros según metadatos del Hub, se distribuye bajo licencia Apache 2.0 y está orientado a despliegue local mediante llama.cpp, con soporte multimodal vía un proyector `mmproj` en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B con Per-Layer Embeddings, torres de visión y audio) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (314 tensores), Q8_0 (31 tensores), F32 (321 tensores); mmproj en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0/Q8_0 + mmproj F16); variantes MLX y BF16 safetensors en repos hermanos |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 E4B-it entrenado con Quantization-Aware Training (QAT) sobre una rejilla de 4 bits (`Q4_0`, block_size=32). La arquitectura incluye Per-Layer Embeddings (PLE) mediante `embed_tokens_per_layer` y `per_layer_model_proj`, además de torres de visión y audio que se exportan por separado como proyector multimodal `mmproj` en F16, sin modificar respecto al checkpoint original de Google.

Sobre ese checkpoint se aplicó una ablación Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA) y renumeración de filas con preservación de magnitud, ejecutada directamente en `bfloat16` (sin carga en 4 bits con bitsandbytes). Solo se modificaron 30 tensores (`self_attn.o_proj.weight` y `mlp.down_proj.weight` en las capas 20 a 39, un 5,13% de los parámetros del modelo de lenguaje); las capas 0-19, 40-41, todas las proyecciones q/k/v/gate/up, los PLE y las torres de visión/audio quedan bit-exactos respecto a Google (2046 de 2076 tensores idénticos). Los parámetros de la ablación incluyen `start_layer_index=20`, `end_layer_index=40`, `preserve_good_behavior_weight=0.9328` y `steer_bad_behavior_weight=0.0001` (0.000110).

La cuantización posterior recupera la rejilla QAT de Google mediante barrido de k (k de 1 a 8) y refinamiento por mínimos cuadrados sobre las escalas de bloque FP16, logrando un `rel_RMSE` de 0,0012-0,0014 en los 314 tensores no modificados. Los 30 tensores desplazados fuera de la rejilla por la ablación (`rel_RMSE` 0,0396-0,0707) se detectan automáticamente y se almacenan en `Q8_0` para evitar doble cuantización; `token_embd.weight` (atado a `output.weight`) también va en `Q8_0`, y normas, `layer_output_scale` y `rope_freqs` permanecen en `F32`.

## Capacidades

- Generación de texto conversacional en formato instruct (`-it`), con plantilla Jinja.
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj` en F16.
- Entrada de audio, según las etiquetas del repositorio y la descripción del proyector multimodal.
- Razonamiento y generación de código heredados de Gemma 4 E4B-it (no se detallan capacidades específicas en la información disponible).
- Comportamiento "uncensored"/"decensored": la ablación elimina los rechazos de seguridad (0/100 en `harmful_behaviors`), lo que permite respuestas sin filtros de contenido.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub) y con `llama-server --jinja`.
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación ARA comparando directamente con el checkpoint original de Google, gracias a que el 94,87% de los pesos del modelo de lenguaje permanece bit-exacto y la divergencia KL es de 0,0191.
- Evaluación de técnicas de cuantización QAT: sirve como caso de estudio reproducible de recuperación de rejilla QAT (`rel_RMSE` 0,0012-0,0014) frente a `llama-quantize Q4_0` estándar, con una diferencia de perplejidad de +0,08% frente a +5,22%.
- Despliegue local multimodal en Apple Silicon: con 4,42 GiB de pesos más 944 MiB de proyector, cabe en equipos de 24 GB como el M4 Pro usado en las pruebas (60,76 tok/s de generación, 1084,70 tok/s de procesamiento de prompt con Metal y `-fa 1`).
- Procesamiento de imagen y audio en local: el proyector `mmproj` F16 codifica imágenes en 105 ms en M4 Pro Metal y 109 ms en RTX 3090 CUDA, adecuado para pipelines de visión por computador en tiempo casi real.
- Generación de contenido sin restricciones de rechazo: para aplicaciones donde los filtros de seguridad del modelo base son un obstáculo (por ejemplo, investigación creativa o análisis de contenido sensible), el modelo responde sin rechazos verificados (0/100 en el conjunto de prueba).
- Servidor de inferencia ligero con llama.cpp: el GGUF es compatible con `llama-server --jinja` y `llama-mtmd-cli`, lo que permite montar un endpoint HTTP multimodal en hardware de consumo.
- Prototipado de asistentes conversacionales multilingües: aunque los idiomas no están documentados en la ficha, hereda el soporte multilingüe de Gemma 4 E4B-it (no verificable con los datos disponibles).

## Benchmarks y rendimiento

Abliteración (Heretic v2.1.0, Trial 21):

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (`harmful_behaviors`, `test[:100]`) | 0/100 reales (2/100 `KeywordRate` bruto; 0/100 verificado en el GGUF final con `llama-server --jinja`) | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0191 | 0 (por definición) |

Perplejidad (`llama-perplexity`, WikiText-2 test, 40 chunks, `n_ctx=512`):

| Modelo | Tamano | WikiText-2 PPL | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia sin cuantizar) | 14,24 GiB | 32,35 ± 1,24 | 0,00% |
| Este modelo (QAT-Q4_0 + Q8_0) | 4,42 GiB | 32,38 ± 1,24 | +0,08% (paridad BF16) |
| `llama-quantize Q4_0` estándar | 4,79 GiB | 34,04 ± 1,31 | +5,22% peor |

Velocidad y verificación multimodal (`llama.cpp`, Apple M4 Pro 24 GB, Metal, `-fa 1`, alimentación de red):

| Metrica | Valor |
|---|---|
| Procesamiento de prompt (`pp512`) | 1084,70 ± 1,96 tok/s (5 ejecuciones) |
| Generación de tokens (`tg128`) | 60,76 ± 0,15 tok/s (5 ejecuciones) |
| Codificación de imagen (`--mmproj`) | 105 ms en M4 Pro Metal; 109 ms en RTX 3090 CUDA |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,42 GiB para el modelo de texto (Q4_0 + Q8_0) más 944 MiB para el proyector multimodal F16; en total aproximadamente 5,4 GiB de pesos, más el overhead de contexto KV.
- GPU recomendadas: RTX 3090 (verificada para codificación de imagen, 109 ms), Apple M4 Pro 24 GB (verificada con Metal, 60,76 tok/s de generación). No se especifican requisitos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: sí, con 5,4 GiB de pesos es viable en tarjetas de 8 GB o superiores, aunque la información no documenta pruebas en esas tarjetas.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`, `llama-mtmd-cli`), `llama-perplexity`, `llama-quantize`; variantes MLX para Apple Silicon (`mlx-vlm` multimodal de 6,18 GB y `mlx-lm` solo texto de 5,22 GB) en repos hermanos.
- Latencia y throughput: 60,76 tok/s de generación y 1084,70 tok/s de procesamiento de prompt en M4 Pro 24 GB; 105-109 ms de codificación de imagen según plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF (este) | 7.463.013.674 | No disponible | PPL WikiText-2 32,38; 0/100 rechazos; KL 0,0191 | Apache 2.0 | GGUF en Hugging Face (1082 descargas) |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | No disponible | No disponible | PPL BF16 de referencia 32,35; 99/100 rechazos | No disponible en la información | Checkpoint base de Google |
| Mxx5/gemma4-E4B-heretic-v2-QAT-BF16 | No disponible | No disponible | PPL WikiText-2 32,35; 14,24 GiB | Apache 2.0 (según repo derivado) | BF16 safetensors en Hugging Face |
| Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX | No disponible | No disponible | No disponible | Apache 2.0 (según repo derivado) | MLX multimodal 6,18 GB / solo texto 5,22 GB |

## Limitaciones y advertencias

- La ablación elimina deliberadamente los rechazos de seguridad (0/100 en `harmful_behaviors`): el modelo puede generar contenido dañino o inapropiado sin filtros, lo que lo hace inadecuado para producción orientada al público sin una capa externa de moderación.
- Riesgo de alucinación no cuantificado en la información disponible; la divergencia KL de 0,0191 frente al original sugiere cambios de distribución moderados en prompts benignos, pero no se reportan evaluaciones de factualidad.
- Los idiomas soportados no están documentados en la ficha; la cobertura multilingüe de Gemma 4 E4B-it no se puede verificar con los datos proporcionados.
- La longitud de contexto no se especifica; las pruebas de perplejidad usan `n_ctx=512`, lo que no permite inferir el máximo soportado.
- La licencia declarada es Apache 2.0, pero el modelo base es de Google (`gemma-4-E4B-it`); conviene verificar las condiciones de uso del checkpoint original antes de un despliegue comercial.
- El proyector multimodal `mmproj` está en F16 (944 MiB) y no se ha cuantizado, por lo que el consumo de memoria total supera al del modelo de texto solo.
- Los parámetros de ablación (`preserve_good_behavior_weight=0.9328`, `steer_bad_behavior_weight=0.0001`) son específicos de esta ejecución y no garantizan un comportamiento uniforme en dominios no evaluados.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (2026-12-11), lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
- Checkpoint BF16 base: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Variante MLX multimodal: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX
- Variante MLX solo texto: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text
