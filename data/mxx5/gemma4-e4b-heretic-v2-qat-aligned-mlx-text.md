# Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text

## Resumen

`Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text` es una cuantizacion 4-bit alineada con QAT (Quantization-Aware Training) en formato Apple MLX del modelo Gemma 4 E4B-it, derivada del checkpoint `Mxx5/gemma4-E4B-heretic-v2-QAT-BF16`, que a su vez parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized`. La variante "heretic v2" aplica una ablacion de direcciones de rechazo (abliteration) mediante Arbitrary-Rank Ablation sobre 30 tensores del language model, con el objetivo de eliminar las respuestas de negativa del modelo base.

Esta build concreta es **solo texto**: se han eliminado las torres de vision y audio (`vision_tower`, `audio_tower`, `embed_vision`, `embed_audio`) para que el modelo cargue directamente en `mlx-lm` sobre iPhone, iPad y Macs Apple Silicon de 8 GB de RAM, conservando el language model y los Per-Layer Embeddings (PLE). El repositorio ocupa 5,22 GB (4,87 GiB) en disco y alcanza un pico de 5,36 GB de RAM en inferencia.

Su relevancia radica en que preserva la geometria QAT original de Google (mapeo exacto del lattice 4-bit simetrico al formato affine de MLX) en lugar de recuantizar con escalado min/max generico, consiguiendo paridad de perplejidad con BF16 (+0,13 % en WikiText-2) a un tercio del tamano. Es un modelo de nicho: orientado a despliegue local en hardware Apple y a casos donde se requiere un modelo sin rechazos, con las implicaciones de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Per-Layer Embeddings (PLE); torres de vision y audio eliminadas en esta build |
| Parametros totales | no disponible (la model card no declara el recuento; el identificador "E4B" sugiere ~4B efectivos, dato no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT-aligned 4-bit (`group_size=32`) en 314 tensores; 8-bit protegido (`group_size=32`) en 31 tensores; `bfloat16` en normas y escalas de capa |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B-it en su variante QAT `q4_0` de Google. Sobre ese checkpoint se aplico una ablacion de rechazo con Heretic v2.1.0 (trial 21), ejecutada directamente en `bfloat16` completo (sin carga en 4-bit con `bitsandbytes`) mediante Arbitrary-Rank Ablation (ARA) con renormalizacion de filas que preserva magnitudes. La ablacion afecta a 30 tensores —`self_attn.o_proj.weight` y `mlp.down_proj.weight` en las capas 20 a 39, un 5,13 % de los parametros del language model—, dejando 2046 de 2076 tensores de safetensors bit-identicos al checkpoint de Google. Los hiperparametros declarados incluyen `preserve_good_behavior_weight=0.9328`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9986`, `neighbor_count=12` y `lora_rank=64`.

La conversion a MLX es el elemento tecnico diferenciador. El checkpoint QAT de Google usa bloques simetricos de 4 bits con la forma `w ≈ s · (q - 8)` para `q ∈ {0..15}`; en MLX (`mode="affine"`) la desquantizacion es `w = scales · q + biases`. Fijando `scales = s` y `biases = -8 · s`, los 314 modulos lineales y PLE no modificados se mapean bit a bit al formato affine 4-bit de MLX (`rel_RMSE = 0.0016–0.0020`). Los 30 tensores modificados por la ablacion (`rel_RMSE > 0.01`) y `embed_tokens` se promueven automaticamente a 8-bit para evitar doble cuantizacion. Finalmente se eliminan 1355 tensores correspondientes a vision y audio. No se documenta en la informacion disponible el proceso de entrenamiento original de Gemma 4 (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 E4B-it, aunque sin datos de benchmarks propios en esta build.
- Per-Layer Embeddings (PLE) preservados, que forman parte del mecanismo de representacion del language model.
- Capacidades multilingues: no disponibles (no se listan idiomas en la model card).
- Vision y audio: **no disponibles en esta build** (torres eliminadas deliberadamente; existe una build multimodal separada).
- Tool calling y function calling: no disponible (no se documenta).
- Modo de razonamiento extendido: no disponible (no se documenta).
- Comportamiento sin rechazos: la model card reporta 0/100 rechazos reales en `mlabonne/harmful_behaviors` frente a 99/100 del original.

## Casos de uso

- **Inferencia local en iPhone, iPad y Macs Apple Silicon de 8 GB**: el modelo esta disenado expresamente para `mlx-lm` con 5,36 GB de pico de RAM y 5,22 GB en disco, lo que permite ejecutarlo en dispositivos donde un BF16 de 15,91 GB no cabe. Uso tipico: asistentes personales offline, prototipado en portatil.
- **Generacion de texto en aplicaciones macOS/iOS con MLX**: integracion directa via `mlx_lm.load()` y `generate()` con el chat template del tokenizer; adecuado para apps nativas que ya usan el stack MLX y quieren un modelo de ~5 GB con calidad cercana a BF16.
- **Investigacion sobre ablacion de rechazos**: el repositorio documenta de forma reproducible los hiperparametros ARA, la lista de tensores objetivo y las metricas de fidelidad (KL divergence 0,0191 en `mlabonne/harmless_alpaca`), lo que lo convierte en referencia para estudiar tecnicas de abliteration en modelos QAT.
- **Evaluacion de tecnicas de cuantizacion QAT-aligned**: el mapeo exacto del lattice 4-bit al formato affine de MLX y la promocion automatica a 8-bit de tensores fuera de rejilla sirven como caso de estudio para pipelines de conversion que quieran evitar error de doble cuantizacion.
- **Pruebas de robustez y red-teaming**: al eliminar los rechazos, el modelo puede emplearse en entornos controlados para evaluar filtros de seguridad, clasificadores de contenido o politicas de moderacion, comparando su comportamiento frente al original con 99/100 rechazos.
- **Prototipado de chat conversacional con sampling recomendado**: la model card fija `temperature=1.0`, `top_p=0.95`, `top_k=64` y `repeat_penalty=1.0`, configuracion lista para usar en demos de conversacion en local.
- **Benchmarking de rendimiento en Apple Silicon**: con 221,8 tok/s de prompt processing y 59,4 tok/s de generacion en un M4 Pro de 24 GB, es util como referencia para medir el impacto de la cuantizacion QAT-aligned frente a conversiones genericas.

## Benchmarks y rendimiento

| Metrica | Este modelo | Original (`google/gemma-4-E4B-it-qat-q4_0-unquantized`) |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, `test[:100]`) | 0/100 reales (2/100 `KeywordRate` bruto) | 99/100 |
| KL divergence (`mlabonne/harmless_alpaca`, 100 prompts) | 0.0191 | 0 (por definicion) |

| Modelo | Tamano | WikiText-2 PPL | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia sin cuantizar) | 15,91 GB (14,82 GiB) | 46.04 | 0,00 % |
| Este modelo (QAT-MLX text-only, 4-bit + 8-bit) | 5,22 GB (4,87 GiB) | 46.10 | +0,13 % (paridad BF16) |

Rendimiento medido con `mlx-lm 0.32.2` en Apple M4 Pro de 24 GB, Metal, con corriente alterna: 221,8 tok/s de prompt processing, 59,4 tok/s de generacion de tokens y 5,36 GB de memoria pico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: 5,36 GB de pico en inferencia con `mlx-lm` (5,22 GB / 4,87 GiB en disco). La build multimodal equivalente ocupa 6,18 GB / 5,76 GiB.
- **GPU recomendadas**: Apple Silicon con Metal; el autor cita iPhone, iPad y Macs Apple Silicon de 8 GB como objetivo. Las mediciones se hicieron en un Apple M4 Pro de 24 GB.
- **Cabe en consumer GPU**: si, en equipos Apple Silicon de 8 GB o mas. No esta pensado para GPUs NVIDIA (formato MLX, no GGUF ni safetensors estandar de PyTorch); para esas plataformas existe la build GGUF del mismo autor.
- **Opciones de despliegue**: `mlx-lm` (libreria declarada, version de referencia 0.32.2) y `mlx_vlm` (usada para la evaluacion de perplejidad). No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama en esta build concreta.
- **Latencia y throughput**: 221,8 tok/s de prompt processing y 59,4 tok/s de generacion en M4 Pro 24 GB.
- **Instalacion**: `pip install -U mlx mlx-lm`.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | PPL WikiText-2 | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (`gemma4-E4B-heretic-v2-QAT-aligned-MLX-text`) | 5,22 GB | 4-bit QAT-aligned + 8-bit protegido | 46.10 | 0/100 | apache-2.0 | MLX text-only |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX` | 6,18 GB | 4-bit QAT-aligned, multimodal | no disponible | 0/100 (misma ablacion) | apache-2.0 | MLX con vision y audio |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-BF16` | 15,91 GB | BF16 | 46.04 | 0/100 (misma ablacion) | apache-2.0 | BF16 sin cuantizar |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | no disponible | QAT q4_0 original | no disponible | 99/100 | licencia de Google (no disponible en la informacion) | checkpoint base |

No se dispone de datos comparativos frente a modelos de otros autores de tamano similar; no disponible.

## Limitaciones y advertencias

- **Eliminacion deliberada de rechazos**: la ablacion reduce los rechazos de 99/100 a 0/100. El modelo respondera a peticiones que el original rechazaria; no es apto para despliegue orientado al publico sin filtros externos.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de factualidad; al tratarse de un modelo de ~4B parametros en 4-bit, el riesgo es sustancialmente mayor que en modelos de mayor escala.
- **Perdida de capacidades multimodales**: esta build no procesa imagenes ni audio; si se necesitan, hay que usar la variante multimodal del mismo autor.
- **Restriccion de plataforma**: formato MLX, exclusivo del ecosistema Apple. No es directamente utilizable en CUDA, ROCm ni CPU x86 sin reconversion.
- **Licencia**: el repositorio declara apache-2.0, pero el modelo base es de Google; conviene verificar las condiciones de la licencia original de Gemma 4 antes de uso comercial, ya que la informacion disponible no detalla la licencia del checkpoint `google/gemma-4-E4B-it-qat-q4_0-unquantized`.
- **Idiomas y contexto no documentados**: no se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingue o ventanas largas en produccion.
- **Fidelidad de la ablacion**: solo 30 tensores fueron modificados y 2046 de 2076 permanecen bit-identicos; aun asi, la KL divergence de 0,0191 indica un desplazamiento medible de la distribucion respecto al original.
- **Adopcion muy baja**: 128 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las metricas declaradas por el autor.
- **Sampling recomendado obligatorio en la practica**: la model card fija `temperature=1.0`, `top_p=0.95`, `top_k=64` y `repeat_penalty=1.0`; desviarse puede degradar la coherencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Build multimodal MLX (vision y audio): https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX
- Build GGUF (QAT-Q4_0, Q8_0, mmproj-f16): https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
- Repositorio de referencia `mlx-lm`: no disponible en la informacion proporcionada
- Paper o blog de Heretic v2.1.0: no disponible en la informacion proporcionada
