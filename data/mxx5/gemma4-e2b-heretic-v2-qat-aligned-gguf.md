# Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF

## Resumen

Gemma 4 E2B Heretic v2 QAT-Aligned GGUF es una cuantización GGUF del modelo `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16`, que a su vez deriva del checkpoint oficial `google/gemma-4-E2B-it-qat-q4_0-unquantized`. La intervención principal es una "abliteración" (eliminación de rechazos de seguridad) mediante la técnica Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA), aplicada directamente en `bfloat16` sobre 40 tensores de las capas 14 a 33. El resultado declarado es de 0/100 rechazos en el conjunto `harmful_behaviors`, frente a 99/100 del modelo original.

El autor publica dos ficheros GGUF: el modelo principal en `Q4_0` + `Q8_0` (3,04 GB) y el proyector multimodal en `F16` (986 MB) para entradas de visión y audio. La innovación técnica más destacable es la "recuperación de la retícula QAT": en lugar de recuantizar desde cero con `llama-quantize`, el autor recupera las escalas de bloque FP16 originales de Google mediante un barrido de `k` y refinamiento por mínimos cuadrados, logrando paridad de perplejidad con el modelo BF16 de referencia (48,25 frente a 48,36 en WikiText-2).

El modelo tiene 4.628.569.635 parámetros y está pensado para despliegue local con llama.cpp o LM Studio, con soporte multimodal (imagen-texto-a-texto y audio) y una licencia Apache 2.0 declarada. Es relevante para quienes necesitan un modelo Gemma 4 pequeño, multimodal y sin filtros de rechazo, ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con Per-Layer Embeddings (PLE) y torres de visión y audio |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | `Q4_0` (237 tensores), `Q8_0` (41 tensores), `F32` (263 tensores); proyector multimodal en `F16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Q4_0`/`Q8_0`/`F32` en el modelo principal; `F16` en el `mmproj`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B en su variante instruct con QAT (Quantization-Aware Training) de Google, publicada como `gemma-4-E2B-it-qat-q4_0-unquantized`. La arquitectura es un transformer multimodal con Per-Layer Embeddings (`embed_tokens_per_layer`, `per_layer_model_proj`, `per_layer_token_embd`), torres separadas de visión y audio, y un proyector multimodal extraído con `convert_hf_to_gguf.py --mmproj --outtype f16`. El checkpoint de referencia tiene 9,27 GB en BF16.

La modificación Heretic v2.1.0 (trial 59) aplica Arbitrary-Rank Ablation con `lora_rank=64`, `neighbor_count=2`, `preserve_row_magnitudes=true`, sobre `self_attn.o_proj` y `mlp.down_proj` de las capas 14 a 33 (`start_layer_index=14`, `end_layer_index=34`). Los pesos de preservación y direccionamiento son `preserve_good_behavior_weight=0.1787`, `steer_bad_behavior_weight=0.0012` y `overcorrect_relative_weight=0.8695`. Solo se modifican 40 tensores (9,58% de los parámetros del modelo de lenguaje); 1911 de 1951 tensores safetensors quedan bit-idénticos al checkpoint de Google.

La cuantización no usa `llama-quantize` estándar. Para cada tensor cuantizable no modificado (237 en total, incluidos los PLE), se recuperan las escalas de bloque FP16 (`block_size=32`) mediante barrido de `k ∈ {1..8}` y refinamiento por mínimos cuadrados, alcanzando `rel_RMSE = 0.0011–0.0014` respecto a la retícula QAT original. Los 40 tensores desplazados por la abliteración (`rel_RMSE = 0.0354–0.0776 > 0.01`) se detectan automáticamente y se almacenan en `Q8_0` para evitar doble cuantización. `token_embd.weight` (atado con `output.weight`) también va en `Q8_0`, y normas, `layer_output_scale` y `rope_freqs` en `F32`.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (requiere plantilla Jinja, `--jinja`).
- Comprensión de imágenes y audio mediante el proyector multimodal `mmproj` en `F16` (pipeline `image-text-to-text`).
- Razonamiento general y respuesta a instrucciones heredados de Gemma 4 E2B-it.
- Generación de código y matemáticas (capacidades del modelo base, sin benchmarks específicos publicados para esta variante).
- Comportamiento "uncensored": 0/100 rechazos declarados en `harmful_behaviors`, con divergencia KL de 0,0345 frente al modelo original en `harmless_alpaca`.
- Soporte de plantilla de chat con parámetros de muestreo recomendados (temperatura 1.0, top_p 0.95, top_k 64, sin penalización de repetición).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración ARA comparando directamente con el checkpoint QAT original de Google, ya que 1911/1951 tensores permanecen bit-idénticos y la divergencia KL está medida (0,0345) sobre `harmless_alpaca`.
- Despliegue local en hardware de consumo: con 3,04 GB en `Q4_0`/`Q8_0` y paridad de perplejidad con BF16, cabe en GPUs con 6-8 GB de VRAM y permite inferencia offline con llama.cpp o LM Studio.
- Aplicaciones creativas sin filtros: escritura de ficción, guiones o narrativa que requieran contenido sensible sin rechazos, usando la plantilla Jinja y los parámetros de muestreo recomendados.
- Procesamiento multimodal ligero en el borde: clasificación o descripción de imágenes y audio con el `mmproj` F16, útil en prototipos de visión por computador o transcripción asistida en local.
- Evaluación de cuantización QAT: referencia práctica para estudiar la recuperación de retículas QAT (`k-sweep` + mínimos cuadrados) y la protección automática de tensores fuera de retícula en `Q8_0`, comparando con `llama-quantize Q4_0` estándar (+10,10% de perplejidad).
- Chat multi-turno con contexto de hasta 32.768 tokens: atención al cliente o asistentes conversacionales internos donde se priorice la privacidad y el despliegue on-premise frente a APIs externas.
- Reproducción de experimentos de abliteración: los parámetros ARA (`lora_rank=64`, `neighbor_count=2`, pesos de preservación y direccionamiento) están documentados y permiten replicar el pipeline sobre otros checkpoints Gemma.

## Benchmarks y rendimiento

Abliteración (Heretic v2.1.0, trial 59):

| Métrica | Este modelo | Modelo original (Google QAT q4_0) |
|---|---|---|
| Rechazos (`harmful_behaviors`, 100 prompts) | 0/100 | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0345 | 0 (por definición) |

Perplejidad (`llama-perplexity`, WikiText-2 test, 40 chunks, `n_ctx=512`):

| Modelo | Tamaño | PPL WikiText-2 | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia sin cuantizar) | 9,27 GB | 48,36 ± 1,93 | 0,00% |
| Este modelo (`QAT-Q4_0` + `Q8_0`) | 3,04 GB | 48,25 ± 1,92 | -0,22% (paridad BF16) |
| `llama-quantize Q4_0` estándar | 3,33 GB | 53,24 ± 2,16 | +10,10% peor |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para el modelo principal en `Q4_0`/`Q8_0` (3,04 GB en disco) más 986 MB del proyector multimodal en `F16`; en total, en torno a 4-5 GB con contexto moderado.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El tamaño reducido permite incluso despliegue en iGPU con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `-ngl 99`, `-fa on`, `--ctx-checkpoints 1`), LM Studio, y cualquier runtime compatible con GGUF y `mmproj`. vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de `-ngl 99` y Flash Attention (`-fa on`) sugiere descarga completa en GPU para maximizar velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Heretic v2 QAT-Aligned GGUF) | 4.628.569.635 | 32.768 | Sí (visión y audio) | Apache 2.0 | GGUF `Q4_0`/`Q8_0`/`F32` | 0/100 rechazos, paridad PPL con BF16 |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16` | 4.628.569.635 | no disponible | Sí | Apache 2.0 | safetensors BF16 | Referencia sin cuantizar, 9,27 GB |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | 4.628.569.635 | no disponible | Sí | Apache 2.0 (según el autor) | safetensors | Modelo original con rechazos 99/100 |
| `llama-quantize Q4_0` estándar (sobre el mismo base) | 4.628.569.635 | 32.768 | Sí | Apache 2.0 | GGUF | +10,10% PPL, 3,33 GB |

## Limitaciones y advertencias

- Modelo "abliterado": los rechazos de seguridad y las barreras de alineación han sido eliminados deliberadamente (0/100 en `harmful_behaviors`). No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo elevado de generar contenido dañino, ofensivo o ilegal; la responsabilidad recae enteramente en el usuario según el descargo del autor.
- La divergencia KL de 0,0345 frente al original indica que el comportamiento en prompts benignos no es idéntico, aunque la magnitud es baja.
- El autor declara licencia Apache 2.0, pero el modelo base es Gemma de Google; conviene verificar los términos de uso de Gemma para uso comercial antes de desplegar en producción.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del que herede el checkpoint de Google.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados para esta variante; el rendimiento en razonamiento, código y matemáticas no está cuantificado.
- El contexto de 32.768 tokens es la configuración de ejemplo del autor, no necesariamente el máximo soportado por el modelo base.
- La recuperación de la retícula QAT es sensible al pipeline del autor; reproducir la cuantización con herramientas estándar degrada la perplejidad más de un 10%.
- El proyector multimodal se mantiene intacto respecto a Google, pero no se documentan evaluaciones de calidad de visión o audio para esta variante.
- Sin datos de latencia ni throughput; el rendimiento real dependerá del hardware y del backend.

## Enlaces

- Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Repositorio de Heretic (referencia de la técnica ARA): no disponible en la información proporcionada
- Paper o blog de Heretic v2.1.0: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
