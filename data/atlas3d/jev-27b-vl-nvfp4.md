# Atlas3D/JEV-27B-VL-NVFP4

## Resumen

JEV-27B-VL-NVFP4 es un checkpoint cuantizado en NVFP4 (4 bits) del modelo multimodal `autotrust/JEV-27B-VL` (redirigido en Hugging Face a `autotrust/AutoTrust-Decider-Pro-Vision-27B`), publicado por Atlas3D. El modelo base es un transformer de 27.781 millones de parámetros con arquitectura híbrida: 64 capas, de las cuales 16 son de atención completa y 48 son bloques de atención lineal (`linear_attn`), además de una torre visual y un módulo MTP (multi-token prediction). El tag `qwen3_5` sugiere una base derivada de la familia Qwen3.5.

La relevancia de esta ficha está en que se trata de una cuantización selectiva: solo 256 módulos `Linear` del language model se almacenan en `nvfp4-pack-quantized` (W4A4, group size 16, escalas `float8_e4m3fn`), mientras que la torre visual, los 48 bloques de atención lineal, `embed_tokens`, `lm_head`, el módulo MTP y el adaptador de decisión permanecen en bf16. El objetivo declarado es servir el modelo en GPUs Blackwell con tensor cores FP4, reduciendo huella de VRAM a costa de una pérdida de fidelidad respecto a bf16.

El checkpoint está pensado para despliegue con vLLM (probado con `vllm 0.30.1rc1.dev557+gf7999d2e4` y `compressed-tensors 0.19.0`) e incluye un script `serve_decide.py` que expone un endpoint `/v1/decide` orientado a tareas de decisión estructurada (elección entre opciones, sí/no, puntuación 0-5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (16 de atención completa + 48 de atención lineal), torre visual, módulo MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, group size 16, escalas `float8_e4m3fn`) en 256 módulos Linear; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards `model-00001..00007` + `model_mtp.safetensors` + `adapter_vllm/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 64 capas que combina 16 capas de atención completa con 48 capas de atención lineal, una torre visual para entrada de imágenes y un módulo MTP (multi-token prediction) almacenado aparte en `model_mtp.safetensors` (15 claves, 0,85 GB). El checkpoint incluye además un adaptador de decisión (`adapter_vllm/` con `adapter_config.json`, `decision_head.json` y `adapter_model.safetensors`, 0,45 GB) que añade una cabeza de decisión sobre el modelo.

La cuantización se realizó con `llm-compressor` y `compressed-tensors`, aplicando NVFP4 de forma selectiva a los 256 módulos Linear del language model (64 capas × 3 proyecciones MLP + 16 capas de atención completa × 4 proyecciones de atención). La calibración usó 384 muestras de 2.048 tokens con semilla 7 (`calibration_sha256: 39d7c10f...`), aunque el corpus de calibración no está archivado ni nombrado en el repositorio. Los ficheros `calibration.json` (temperaturas por tipo de decisión, `fit_rows: 10954`) y el adaptador se copian sin cambios desde el checkpoint bf16 upstream (`source: checkpoints/s2_27b/best`), por lo que no se reajustaron a los logits NVFP4. No se documenta el número de tokens de entrenamiento del modelo base ni la composición del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y decodificación autoregresiva (System 2 free-text), aunque no evaluada en este checkpoint según la model card.
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con torre visual mantenida en bf16.
- Decisión estructurada vía endpoint `/v1/decide`: elección entre opciones (`choice`), sí/no (`noul`) y puntuación 0-5 (`score`).
- Soporte de etiquetas think y modo `thinking` adaptativo en el upstream (el `serve_decide.py` incluido es una instantánea anterior solo System 1 y no expone `thinking` ni las opciones `tournament`/`permute`).
- Decisión con etiquetas anchas (>16 opciones) según la definición del protocolo, aunque no verificada en paridad bf16.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente; el endpoint de decisión sugiere uso como componente de un pipeline de agentes.

## Casos de uso

- Enrutamiento y clasificación de decisiones en pipelines de agentes: el endpoint `/v1/decide` permite resolver elecciones entre opciones, sí/no y puntuaciones 0-5 con salida estructurada, adecuado para orquestadores que necesitan una decisión por paso con baja latencia (p50 de 1.130 ms para 24 decisiones en RTX PRO 6000 Blackwell).
- Moderación y filtrado con imagen: al conservar la torre visual en bf16, puede clasificar contenido imagen-texto en categorías predefinidas, aunque la paridad multimodal con bf16 no está verificada.
- Servicio de bajo footprint en GPU Blackwell: con 37,6 GB de VRAM en una RTX PRO 6000, encaja en despliegues de una sola GPU profesional donde un bf16 de 27B no cabría con margen para KV cache.
- Evaluación automática de respuestas: la cabeza de decisión con escala 0-5 permite puntuar salidas de otros modelos en pipelines de evaluación, con la advertencia de que la calibración de probabilidades NVFP4 (ECE/KL) no está testeada.
- Prototipado de asistentes multimodales con vLLM: al estar empaquetado para vLLM con `compressed-tensors`, se integra en despliegues existentes que ya usan ese servidor, sin necesidad de convertir pesos.
- Investigación sobre cuantización selectiva: el repositorio documenta explícitamente qué módulos se cuantizan y cuáles no, lo que lo convierte en un caso de estudio reproducible para medir el impacto de NVFP4 en atención lineal, visión y MTP.
- Clasificación documental con contexto largo: si el contexto del modelo base es amplio (no disponible en la información), podría usarse para decidir entre opciones sobre documentos extensos, aunque la ventana no está documentada aquí.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de paridad frente a bf16 en el endpoint `/v1/decide`, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Métrica | Valor | Contexto |
|---|---|---|
| Acuerdo top-choice con bf16 | 90,5% (266/294) | RTX PRO 6000 Blackwell, harness externo no archivado |
| Desviación máxima de probabilidad por opción | 0,164 | misma prueba |
| Sanity checks | 6/6 | misma prueba |
| VRAM | 37,6 GB | RTX PRO 6000 Blackwell |
| Latencia p50 (24 decisiones) | 1.130 ms | misma GPU |
| Comparativa FP8 (repo hermano) | 97,1% (299/308) | `Atlas3D/JEV-27B-VL-FP8` |
| Comparativa GGUF Q8_0 (repo hermano) | 99,0% | `Atlas3D/JEV-27B-VL-GGUF` |

## Requisitos de hardware

- VRAM estimada: 37,6 GB medidos en RTX PRO 6000 Blackwell con el stack indicado; el repo pesa 29,0 GB en disco (27,01 GiB).
- GPU recomendadas: RTX PRO 6000 Blackwell (única verificada). Otras GPUs Blackwell no están testadas.
- GPUs sin tensor cores FP4 (no Blackwell): no testadas; el rendimiento NVFP4 podría degradarse o no ser soportado por el kernel.
- Configuraciones multi-GPU: no testadas.
- Consumer GPU: no confirmado; 37,6 GB excede la VRAM de RTX 4090 (24 GB) y RTX 5090 (32 GB) según los datos disponibles, por lo que no cabría en esas tarjetas sin offload o sharding.
- Despliegue: vLLM (probado con `vllm 0.30.1rc1.dev557+gf7999d2e4`, `compressed-tensors 0.19.0`, `torch 2.14.0`); llama.cpp/Ollama no aplican al formato NVFP4; existe un repo GGUF Q8_0 hermano para esos entornos.
- Latencia: p50 de 1.130 ms para 24 decisiones; no se reportan p95/p99 ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Atlas3D/JEV-27B-VL-NVFP4 | 27,78B | no disponible | NVFP4 selectivo | Apache-2.0 | 90,5% acuerdo bf16 (266/294) |
| Atlas3D/JEV-27B-VL-FP8 | no disponible (mismo base) | no disponible | FP8 | Apache-2.0 | 97,1% (299/308) |
| Atlas3D/JEV-27B-VL-GGUF (Q8_0) | no disponible (mismo base) | no disponible | Q8_0 | Apache-2.0 | 99,0% |
| autotrust/AutoTrust-Decider-Pro-Vision-27B (bf16) | no disponible | no disponible | bf16 | Apache-2.0 | referencia de paridad |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No certifica paridad bf16 en prompts no vistos, otro hardware u otras builds de vLLM/FlashInfer.
- El harness de evaluación, los 294 estados de decisión, los logs por petición y los flags exactos de serving no están archivados: la tabla no es reproducible solo con este repositorio.
- No se verificó paridad en entradas de imagen/multimodal, decisiones `noul`, `score` ni `choice` con más de 16 opciones.
- La generación libre System 2, la calidad de razonamiento y los benchmarks upstream (ERQA, RewardBench) no se evaluaron en este checkpoint.
- El corpus de calibración no está archivado ni nombrado; las temperaturas por tipo de decisión se copiaron del bf16 sin reajustar a los logits NVFP4, y la calibración de probabilidades post-cuantización (ECE/KL) no está testeada.
- Todas las lecturas de VRAM y latencia provienen de una sola RTX PRO 6000 Blackwell; configuraciones multi-GPU y GPUs no Blackwell no están testadas.
- El `serve_decide.py` incluido es una instantánea antigua solo System 1 (`protocol: jev27-bare-v1`) que omite el modo `thinking` adaptativo y las opciones `tournament`/`permute` del upstream, e importa un módulo interno de vLLM, lo que lo hace frágil ante cambios de versión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero se distribuye con el `LICENSE` upstream sin cambios y con atribución a `autotrust/JEV-27B-VL` y `Qwen/Qwen3.8-27B`; conviene verificar obligaciones de atribución en producción.
- Para usuarios sensibles a precisión, la propia model card recomienda FP8 (97,1%) o GGUF Q8_0 (99,0%) sobre este checkpoint 4-bit.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/JEV-27B-VL-NVFP4
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Modelo base redirigido: https://huggingface.co/autotrust/AutoTrust-Decider-Pro-Vision-27B
- Repo hermano FP8: https://huggingface.co/Atlas3D/JEV-27B-VL-FP8
- Repo hermano GGUF: https://huggingface.co/Atlas3D/JEV-27B-VL-GGUF
- Referencia comunitaria citada en la model card: https://nulspec.com/questions/
