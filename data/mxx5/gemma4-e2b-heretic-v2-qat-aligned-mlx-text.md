# Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text

## Resumen

Gemma 4 E2B-it Heretic v2 — QAT-Aligned MLX (Text-Only) es una cuantizacion en formato MLX de Apple del modelo `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16`, a su vez derivado de `google/gemma-4-E2B-it-qat-q4_0-unquantized`. El autor, Mxx5, ha aplicado una ablacion de rechazo (abliteration mediante Arbitrary-Rank Ablation, Heretic v2.1.0) sobre el checkpoint oficial de Google y ha eliminado las torres de vision y audio para dejar unicamente el modelo de lenguaje con Per-Layer Embeddings (PLE).

El resultado es un checkpoint de 3,35 GB (3,12 GiB) en disco, pensado para ejecutarse con `mlx-lm` en iPhone, iPad y Macs Apple Silicon de 8 GB. La innovacion principal es que preserva la reticula QAT de 4 bits de Google (mapeo exacto a la representacion affine de MLX con `group_size=32`) en lugar de recuantizar con min/max generico, y promociona automaticamente a 8 bits los 40 tensores modificados por la ablacion. Segun el autor, mantiene paridad de perplejidad con BF16 en WikiText-2 (64,44 frente a 64,51) y reduce los rechazos de 99/100 a 0/100 en `mlabonne/harmful_behaviors`.

Es relevante porque combina tres cosas poco habituales: un modelo de la familia Gemma 4 en version cuantizada alineada con QAT, una version "decensored" sin rechazos y un empaquetado especifico para el stack MLX de Apple, lo que permite inferencia local en hardware de consumo con un peso de solo 3,35 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Per-Layer Embeddings (PLE); torres de vision y audio eliminadas (text-only) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT-aligned 4-bit (`group_size=32`) en 237 tensores; 8-bit protegido (`group_size=32`) en 41 tensores; `bfloat16` en normas y escalas de capa |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 de la variante E2B con cuantizacion consciente del entrenamiento (QAT) en 4 bits. Sobre el se aplico una ablacion de rechazo con Heretic v2.1.0 usando Arbitrary-Rank Ablation (ARA) directamente en `bfloat16`, con renormalizacion de filas que preserva magnitudes. Solo se modificaron 40 tensores (`self_attn.o_proj.weight` y `mlp.down_proj.weight` en las capas 14 a 33, el 9,58 % de los parametros del modelo de lenguaje); los 1911 tensores restantes de los 1951 originales quedan identicos bit a bit al checkpoint de Google. Los hiperparametros de la ablacion incluyen `lora_rank=64`, `neighbor_count=2`, `preserve_good_behavior_weight=0.1787`, `steer_bad_behavior_weight=0.0012` y `overcorrect_relative_weight=0.8695`.

La conversion a MLX es la parte tecnicamente mas interesante: en lugar de recuantizar con `mlx_lm.convert -q` (que usa escalado min/max generico y pierde la reticula QAT), se mapea la reticula simetrica de 4 bits de Google (`w ≈ s · (q - 8)`, `q ∈ {0..15}`) a la representacion affine de MLX (`w = scales · q + biases`) fijando `scales = s` y `biases = -8 · s`. Esto coloca los 237 modulos lineales y PLE intactos sobre la reticula original con un `rel_RMSE` de 0,0016 a 0,0020. Los 40 tensores alterados por la ablacion (con `rel_RMSE > 0,01`) y `embed_tokens` se promocionan automaticamente a 8 bits para evitar doble cuantizacion. Ademas se eliminaron 1096 tensores de vision y audio (`vision_tower`, `audio_tower`, `embed_vision`, `embed_audio`) para que `mlx-lm` cargue directamente el modelo de lenguaje con minima sobrecarga de memoria.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card muestra el uso de `apply_chat_template` con roles `user`/`assistant`).
- Razonamiento y generacion de codigo: no hay evaluacion especifica publicada, pero al derivar de Gemma 4 E2B-it hereda las capacidades del modelo base.
- Modo "sin rechazos" (abliterated/decensored): 0/100 rechazos en `mlabonne/harmful_behaviors` frente a 99/100 del original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: **no soportados** en esta variante text-only (existe una build multimodal separada del mismo autor).
- Compatibilidad con servidor OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Inferencia local en iPhone, iPad y Macs Apple Silicon de 8 GB: el checkpoint ocupa 3,35 GB en disco y esta disenado para cargarse con `mlx-lm` sin las torres de vision y audio, lo que permite ejecutar un modelo Gemma 4 cuantizado en dispositivos con memoria unificada limitada.
- Aplicaciones de escritorio o moviles con requisitos de privacidad: al ejecutarse integramente en el dispositivo via MLX, los datos no salen del equipo, lo que encaja en asistentes personales o herramientas internas con datos sensibles.
- Generacion de texto conversacional en produccion ligera: el servidor `mlx_lm.server` expone una API compatible con OpenAI, util para prototipos y servicios internos en Macs Apple Silicon.
- Investigacion sobre ablacion de rechazos: el modelo sirve como referencia reproducible para estudiar el efecto de ARA sobre modelos QAT, con metricas publicadas (0/100 rechazos, KL 0,0345, perplejidad 64,44 en WikiText-2).
- Evaluacion de tecnicas de cuantizacion alineada con QAT: el mapeo exacto de la reticula de 4 bits a formato affine de MLX es un caso de estudio para quien quiera preservar checkpoints QAT sin recuantizar.
- Base para fine-tuning ligero o experimentacion con LoRA en MLX: al ser un modelo de ~3,35 GB en 4/8 bits, es viable ajustarlo en un Mac de 24 GB (el autor reporta 100,3 tok/s de generacion en un M4 Pro).
- Prototipado de chat sin restricciones de contenido: para casos donde se requiere un asistente que no aplique filtros de rechazo (con las advertencias legales y eticas correspondientes).

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (`google/gemma-4-E2B-it-qat-q4_0-unquantized`) |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, 100 prompts) | 0/100 | 99/100 |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0,0345 | 0 (por definicion) |

| Modelo | Tamano | Perplejidad WikiText-2 | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia sin cuantizar) | 10,21 GB (9,51 GiB) | 64,51 | 0,00 % |
| Este modelo (QAT-MLX text-only, 4-bit + 8-bit) | 3,35 GB (3,12 GiB) | 64,44 | -0,11 % (paridad BF16) |

Rendimiento en Apple M4 Pro 24 GB con `mlx-lm 0.32.2` y Metal: 404,7 tok/s de procesamiento de prompt y 100,3 tok/s de generacion de tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~3,35 GB en disco; con overhead de runtime, cabe holgadamente en 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El autor ha medido en un M4 Pro de 24 GB.
- Cabe en GPU de consumo: si, en cualquier Mac Apple Silicon con 8 GB o mas; no es compatible con CUDA (formato MLX).
- Opciones de despliegue: `mlx-lm` (libreria Python), `mlx_lm.server` (API compatible con OpenAI). No hay GGUF en este repositorio (existe una build GGUF separada del mismo autor).
- Latencia y throughput: 404,7 tok/s de prompt processing y 100,3 tok/s de generacion en M4 Pro 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gemma4-E2B-heretic-v2-QAT-aligned-MLX-text`) | no disponible | no disponible | 4-bit QAT-aligned + 8-bit protegido | apache-2.0 | Hugging Face, MLX |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX` (multimodal) | no disponible | no disponible | 4-bit + 8-bit | apache-2.0 | Hugging Face, MLX; 4,30 GB |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF` | no disponible | no disponible | QAT-Q4_0, Q8_0, mmproj-f16 | apache-2.0 | Hugging Face, llama.cpp |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16` | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face, 10,21 GB |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | no disponible | no disponible | QAT 4-bit sin cuantizar | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de terceros para establecer una comparativa cuantitativa con modelos de otras familias.

## Limitaciones y advertencias

- Modelo abliterated: la ablacion elimina los rechazos (0/100), lo que implica que puede generar contenido danino o inapropiado. No es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 2B efectivos (E2B) y cuantizado a 4/8 bits, la fiabilidad factica puede ser limitada.
- Perdida de capacidades multimodales: esta variante es text-only; vision y audio requieren la build multimodal separada.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto.
- Restricciones de licencia: la model card declara `apache-2.0`, pero al derivar de `google/gemma-4-E2B-it-qat-q4_0-unquantized` conviene verificar los terminos de la licencia original de Gemma antes de uso comercial.
- Compatibilidad: formato MLX, solo ejecutable en Apple Silicon; no funciona en CUDA ni en CPU x86 sin conversion previa.
- El modelo base es un checkpoint derivado de terceros (Mxx5); no hay garantia de soporte ni mantenimiento.
- La ablacion modifica solo 40 tensores, pero puede degradar sutilmente capacidades no medidas (razonamiento, codigo, matematicas) mas alla de la divergencia KL de 0,0345 medida en `harmless_alpaca`.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Build multimodal MLX: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX
- Build GGUF: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
