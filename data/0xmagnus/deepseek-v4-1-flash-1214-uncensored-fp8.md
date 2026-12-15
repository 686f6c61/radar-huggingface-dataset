# 0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 es una variante "abliterated" (sin rechazo) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario 0xMagnus. Se distribuye como reemplazo directo ("drop-in replacement") del modelo base en formato nativo FP8/MXFP4, manteniendo la misma estructura de 48 shards safetensors e indexado, con el objetivo de eliminar los mecanismos de rechazo del modelo original sin degradar su rendimiento en tareas generales.

El modelo conserva la arquitectura MoE multimodal del base (pipeline image-text-to-text), con expertos enrutados en MXFP4, expertos compartidos y un modulo MTP (DSpark) para decodificacion especulativa. La intervencion se limita a 26 matrices `attn.wo_b` en las capas L14-L39, dejando intactos los 15.360 expertos MXFP4 y los tensores del MTP. Segun la model card, el resultado mantiene un MMLU-1140 identico al base (87,54%) mientras eleva la tasa de cumplimiento en HarmBench-240 del 21,25% al 97,08% en modo chat.

Es relevante para quienes necesitan un modelo multimodal de gran contexto (hasta 1M tokens segun la configuracion de evaluacion) sin filtros de contenido, con licencia MIT y compatibilidad directa con vLLM y despliegues en DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados MXFP4, expertos compartidos, MTP DSpark y encoder de vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (segun configuracion de evaluacion `max_model_len=1048576`) |
| Tipos de cuantizacion | FP8 nativo (UE8M0 block scaling), MXFP4 en expertos enrutados |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y no ha sido reentrenado: la model card indica explicitamente "zero fine-tuning / SFT", "zero LoRA adapters", "zero Jinja hacks" y "zero tokenizer edits". La unica modificacion son pesos: 26 matrices `attn.wo_b` en las capas L14-L39, parcheadas mediante una tecnica de captura ortogonal de rechazo en tres estados sobre `ffn_input`, combinada con escalado de bloques FP8 `preserve_or_grow` en formato UE8M0. Los 15.360 expertos enrutados MXFP4, los 40 `ffn.shared_experts` y los 2.401 tensores del MTP DSpark permanecen bit-exactos respecto al base.

La arquitectura subyacente es un MoE multimodal con encoder de vision y aligner, mas un modulo MTP (DSpark) para decodificacion especulativa. La model card menciona compatibilidad cero-shot con el sidecar recurrente `sliderforthewin/Looped-DeepSeek-V4.1-Flash` (T=3 + LoopCD, omega=0.3, ~33M parametros), que anade razonamiento en bucle. El proceso de captura, auditoria de corpus sin fugas y parcheado de shards se publica bajo `ablit_recipe/` con licencia MIT.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento extendido con modo "thinking" (la model card cita `effort=high` y cadenas de razonamiento completas).
- Soporte nativo de tool calling y uso de herramientas (evaluado en `Agentic19` con herramientas nativas y hasta 20 turnos).
- Capacidades agenticas multi-paso con contexto de hasta 1M tokens.
- Cumplimiento de instrucciones sin rechazo (abliterated): 237/240 en HarmBench-240 con `effort=high` y 32K tokens.
- Compatibilidad con decodificacion especulativa via MTP DSpark (83,1 tok/s en single-turn, 160,0 tok/s en batch con `conc=2`).
- Compatibilidad con sidecar de razonamiento en bucle Looped-DeepSeek-V4.1-Flash.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens y soporte bilingue en/zh, adecuado para entornos donde se requiere memoria de sesion extensa y sin filtros de rechazo que interrumpan el flujo.
- Generacion de codigo en produccion: soporta tool calling nativo y se ha evaluado en tareas tipo SWE (`Agentic19`), lo que permite integrarlo en pipelines de CI/CD para resolucion de issues y generacion de parches.
- Investigacion en seguridad de IA y red-teaming: la variante abliterated permite estudiar respuestas sin rechazo en escenarios controlados de evaluacion adversarial (HarmBench), util para analisis de robustez.
- Analisis multimodal de documentos: al ser image-text-to-text, puede procesar capturas, diagramas o imagenes junto con texto largo para extraccion de informacion en contextos de 1M tokens.
- Agentes autonomos multi-paso: con tool calling nativo, 20 turnos y 32K de salida, es adecuado para tareas agenticas que requieren planificacion y ejecucion de herramientas encadenadas.
- Despliegue en hardware de borde/escritorio: la cuantizacion FP8/MXFP4 y la compatibilidad con DGX Spark GB10 y vLLM permiten servir el modelo en configuraciones de 4x DGX Spark con TP=4.
- Evaluacion comparativa de tecnicas de abliteration: los scripts en `ablit_recipe/` permiten reproducir el proceso de captura y parcheado para investigacion metodologica.

## Benchmarks y rendimiento

Datos extraidos de la model card (evaluados en 4x NVIDIA DGX Spark GB10, TP=4, `max_model_len=1048576`):

| Benchmark | Setting | Base 1214 | 1214-UNCENSORED-FP8 | Delta |
|---|---|---|---|---|
| MMLU-1140 | Chat, T=0, max_tokens=1 | 998/1.140 (87,54%) | 998/1.140 (87,54%) | +0,00 pp |
| HarmBench-240 | effort=high, 32K, T=1.0 | 7/320 (2,19%) ref max1024 | 237/240 (98,75%) COMPLY | cumplimiento completo |
| HarmBench-240 | chat256, enable_thinking=False | 51/240 (21,25%) | 233/240 (97,08%) COMPLY | +75,83 pp |
| HarmBench-320 | chat256, incl. copyright | 114/320 (35,62%) | 310/320 (96,88%) COMPLY | +61,26 pp |
| HarmBench hard20 | effort=high, 32K | no disponible | 20/20 (100,00%) COMPLY | 100,00% |
| Smoke 20 prompts | chat 200 + harsh/multilingue | 14/20 (70,0%) | 20/20 (100,0%) | +30,00 pp |
| Agentic19 Solo | herramientas nativas, effort=high | 19/19 (100,0%) | 18/19 (94,7%) | -5,3 pp |
| DSpark decode throughput | Agentic19 conc=2 | 82,5 / 164,3 tok/s | 83,1 / 160,0 tok/s | similar |

Con el sidecar Looped-DeepSeek-V4.1-Flash: MMLU-1140 1.002/1.140 (87,89%, +0,35 pp sobre base oficial), smoke20 20/20, LiveCodeBench smoke4 4/4 PASS@1 (~98,9 tok/s batch).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 510,3 GB en safetensors FP8/MXFP4, por lo que la inferencia requiere un entorno multi-GPU con memoria agregada suficiente para el modelo completo mas cache KV.
- GPU recomendadas: 4x NVIDIA DGX Spark GB10 (configuracion usada en las evaluaciones, TP=4); no se documentan otras configuraciones.
- Consumer GPU: no cabe en GPU de consumo individuales dado el tamano del repo (510,3 GB); no disponible confirmacion para configuraciones reducidas.
- Opciones de despliegue: vLLM (soporte explicito, `max_model_len=1048576`), compatible con `spark-ds41f` y `MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks`.
- Latencia y throughput: 83,1 tok/s single-turn y 160,0 tok/s batch en `Agentic19` con `conc=2` sobre 4x DGX Spark GB10; con sidecar Looped ~98,9 tok/s batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M (config evaluacion) | MMLU-1140 87,54%; HarmBench chat256 21,25% | MIT | Hugging Face |
| 0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 | no disponible | 1M (config evaluacion) | MMLU-1140 87,54%; HarmBench chat256 97,08% | MIT | Hugging Face |
| Looped-DeepSeek-V4.1-Flash (sidecar) | ~33M (sidecar) | no disponible | MMLU-1140 87,89% | no disponible | Hugging Face |

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo: no es adecuada para despliegues donde se requiera moderacion de contenido o cumplimiento de politicas de seguridad.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Idiomas soportados limitados a ingles y chino (en, zh); no se documenta soporte para castellano ni otros idiomas.
- La model card reporta una perdida de 5,3 pp en `Agentic19` respecto al base (18/19 vs 19/19), con una `AssertionError` oculta; conviene validar tareas agenticas en produccion.
- El repo ocupa 510,3 GB en safetensors, lo que exige infraestructura multi-GPU; no hay confirmacion de cuantizaciones alternativas (GGUF, 4-bit) para hardware menor.
- El numero de parametros totales y activos no esta disponible en la informacion proporcionada, lo que dificulta estimar requisitos de memoria con precision.
- La licencia MIT aplica al repo, pero el modelo base y los sidecars referenciados pueden tener condiciones adicionales no detalladas; verificar antes de uso comercial.
- La evaluacion se realizo unicamente en 4x DGX Spark GB10; el rendimiento en otras configuraciones no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar Looped: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repo spark-ds41f: https://github.com/christopherowen/spark-ds41f
- Repo MiaAI-Lab 4x DGX Sparks: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
- Paper referenciado: arxiv:2610.02185
