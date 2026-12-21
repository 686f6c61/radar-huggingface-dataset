# MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP

## Resumen

INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP es una conversión cuantizada para Apple Silicon (formato MLX) del modelo PrimeIntellect/INTELLECT-4, un transformer MoE de 284.000 millones de parámetros totales con 13.000 millones activos por token, 43 capas con atención MLA comprimida/dispersa y 256 expertos por capa. El autor de la conversión, MrKingLollipop, aplica una cuantización mixta denominada `oQ2.5e` que combina MXFP8 sin pérdida, 8-bit afín, 3-bit afín y 2-bit afín con optimización Lloyd-Max/ALS, con el objetivo de que los ~284B parámetros quepan íntegramente en 128 GB de memoria unificada de Apple Silicon (~89,6 GiB en disco, ~90 GiB de pico de RAM, sin swap).

La innovación principal es el injerto de una cabeza de predicción multi-token (MTP-3) procedente de deepseek-ai/DeepSeek-V4-Flash-Base, destilada on-policy con KL contra las distribuciones del tronco de INTELLECT-4. Esto permite decodificación especulativa adaptativa con profundidad 3, acelerando la decodificación un 64 % a 1K y un 54,4 % a 8K frente a MTP zero-shot en un M5 Max de 128 GB. El modelo está orientado a tareas de código y agentes con ventanas de contexto de hasta 1M tokens, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`DeepseekV4ForCausalLM`) con atención MLA comprimida/dispersa y 256 expertos por capa |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Mixta `oQ2.5e`: MXFP8 (group_size=32, 8 bits), 8-bit afín (group_size=64), 3-bit afín (group_size=64), 2-bit afín Lloyd-Max/ALS (group_size=128), BF16/FP32/INT32 para routers, norm y KV-pooling |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (repo de 1,1 GB; tamaño en disco tras carga ~89,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 43 capas `DeepseekV4ForCausalLM`, atención MLA (Multi-head Latent Attention) comprimida y dispersa, 256 expertos enrutados por capa y expertos compartidos (`shared_experts`). La conversión MLX preserva en precisión nativa MXFP8 las proyecciones de atención (`wq_a`, `wq_b`, `wkv`, `wo_b`) y los expertos compartidos; mantiene en BF16/FP32/INT32 los routers, RMSNorms, attention sinks, tablas hash `tid2eid` de las capas 0-2 y los parámetros de `HyperConnection` (`hc_mult=4`). Los expertos enrutados usan 3-bit en capas frontera/ancla (0, 1, 2, 42 y `mtp.0`) y 2-bit con optimización Lloyd-Max/ALS en las capas intermedias, lo que según el autor mejora el SNR de reconstrucción en +2,06 dB (-38 % MSE) respecto a cuantización min-max estándar de 2 bits. Los 256 expertos por capa se pre-apilan en formato `SwitchGLU` para cargas `mmap` en menos de 3 s.

La cabeza MTP-3 (`mtp.0.*`) proviene de DeepSeek-V4-Flash-Base (`e_proj`/`h_proj` + `DeepseekV4Block`), comparte `embed_tokens` y `lm_head` con INTELLECT-4 y se destila on-policy con KL contra el tronco de 43 capas sin modificar pesos del tronco. Tras la destilación, la divergencia KL baja de 1,4810 a 0,5103 (-65,5 %), la aceptación top-1 a profundidad 1 sube de 71,17 % a 81,94 % y la aceptación condicional a profundidad 2 pasa de 44,79 % a 69,69 % (2,39 tokens esperados por paso). El repositorio incluye además un `chat_template.jinja` puro en Jinja2 verificado contra `Intellect4Renderer`, que soporta `<｜environment｜>`, `<｜metadata｜>`, `<｜tool｜>`, `<｜arg｜>`, `<｜system｜>` intermedio y `<｜return｜>` (id 128016) con estabilidad de caché de prefijo multi-turno.

## Capacidades

- Generación de texto conversacional y razonamiento con presupuesto de profundidad configurable (`reasoning_effort`: `max` con depth=128, `high` con depth=32, `low` con depth=16).
- Programación y tareas de código, etiquetado explícito del autor (`coding`, `agentic`).
- Soporte de tool calling / function calling mediante el formato `<｜tool｜>` y `<｜arg｜>` del template, con argumentos como dict o como cadena JSON estilo OpenAI.
- Razonamiento multi-paso y agentes, con ventana de contexto de 1M tokens y caché de prefijo estable entre turnos.
- Recursive Language Model (RLM) con bloques `<｜environment｜>` y `<｜metadata｜>` para sesiones de profundidad recursiva.
- Decodificación especulativa MTP adaptativa hasta profundidad 3 (compatible con `oMLX`; `mlx_lm` ignora `mtp.0.*` limpiamente).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: con 1M de contexto y tool calling nativo, el modelo puede mantener el estado de un repositorio completo, invocar herramientas de edición y ejecutar bucles de razonamiento multi-paso sin perder el hilo entre turnos.
- Asistentes de programación locales en Mac de 128 GB: la cuantización `oQ2.5e` permite ejecutar un MoE de 284B en memoria unificada sin swap, con 42,3 tok/s a 1K y 28,7 tok/s a 8K, suficiente para autocompletado y refactorización interactiva.
- Sesiones RLM (Recursive Language Model): el formato `<｜environment｜>` y `<｜metadata｜>{"depth": 128}` permite anidar subproblemas con presupuesto de profundidad controlado, útil para análisis de documentos largos o depuración de pipelines.
- Atención al cliente técnica multi-turno: la caché de prefijo estable con `<｜return｜>` como token de fin de turno reduce el coste de reprocesar el historial en conversaciones largas sobre documentación técnica.
- Generación de código en CI/CD: integrado vía `mlx_lm` o `oMLX` en un runner Apple Silicon, el modelo puede revisar diffs, generar parches y validar con herramientas invocadas mediante `<｜tool｜>`.
- Evaluación y prototipado de modelos MoE en investigación: al ser una conversión MLX reproducible con pesos mixtos documentados (MXFP8/8/3/2-bit), sirve para estudiar el impacto de la cuantización agresiva en calidad de razonamiento y código.
- Decodificación especulativa de bajo coste: la cabeza MTP destilada permite acelerar la inferencia un 64 % a 1K y un 54,4 % a 8K sin modelo borrador externo, útil en entornos con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de rendimiento de inferencia en un M5 Max de 128 GB con `oMLX`:

| Modelo | Disco | Pico RAM | Decode 1K | Decode 8K | Prefill 8K |
|---|---:|---:|---:|---:|---:|
| INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP | 89,6 GiB | 90,0 GiB | 42,3 tok/s | 28,7 tok/s | 901,7 tok/s |

Métricas de la cabeza MTP tras destilación KL: divergencia KL 1,4810 -> 0,5103 (-65,5 %); `d1_top1` 71,17 % -> 81,94 %; `d2|d1` 44,79 % -> 69,69 %; 2,39 tokens esperados por paso a profundidad 2.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~89,6 GiB en disco y ~90,0 GiB de pico en RAM para carga completa con la cuantización `oQ2.5e`; el autor indica ~35+ GiB de margen en 128 GB para sesiones largas.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (validado en M5 Max). No hay datos de ejecución en A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en Mac de 64 GB; requiere un Mac de 128 GB o superior.
- Opciones de despliegue: `mlx_lm` (ignora `mtp.0.*` limpiamente) y `oMLX` con decodificación especulativa adaptativa (`mtp_enabled=true`, `mtp_adaptive_max_depth=3`).
- Latencia y throughput: 42,3 tok/s a 1K, 28,7 tok/s a 8K y 901,7 tok/s de prefill a 8K en M5 Max de 128 GB.
- Ajustes recomendados: `eos_token_id=[1, 128016]`, `temperature=1.0`, `top_p=0.95`, `reasoning_effort` en `max`, `high` o `low`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP | 284B totales / 13B activos | 1M | MIT | Hugging Face (MLX, Apple Silicon) |
| PrimeIntellect/INTELLECT-4 (base) | 284B totales / 13B activos | 1M | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4-Flash-Base | no disponible | no disponible | MIT | Hugging Face (donante del bloque MTP) |

No se dispone de datos de rendimiento comparativo en benchmarks de calidad entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización agresiva (2-bit en la mayoría de expertos enrutados) puede degradar la calidad frente al modelo base en tareas sensibles; el autor solo reporta métricas de reconstrucción (SNR, KL) y de velocidad, no de precisión en benchmarks.
- El repositorio tiene 0 descargas y 0 likes: es una conversión reciente sin validación comunitaria publicada.
- Requiere Apple Silicon con 128 GB de memoria unificada; no es desplegable en GPUs NVIDIA ni en Mac de menor capacidad.
- La decodificación especulativa MTP solo se aprovecha en `oMLX`; en `mlx_lm` la cabeza `mtp.0.*` se ignora y se pierde la aceleración.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe más allá del inglés implícito en el modelo base.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base es de tipo agente/código y no se han publicado evaluaciones de fiabilidad.
- El `chat_template.jinja` incluido es una adición del autor de la conversión, no del modelo base; conviene validar su comportamiento en producción con el renderer oficial.
- La licencia MIT permite uso comercial, pero las obligaciones de atribución deben respetarse tanto para INTELLECT-4 como para DeepSeek-V4-Flash-Base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Donante del bloque MTP: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Renderer de referencia: https://github.com/PrimeIntellect-ai/renderers/blob/main/renderers/intellect4.py
