# Infatoshi/DeepSeek-V4.1-Flash-1214-MXFP4-uncensored

## Resumen

Infatoshi/DeepSeek-V4.1-Flash-1214-MXFP4-uncensored es una variante "abliterated" (sin censura) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Infatoshi en Hugging Face. Se trata de un checkpoint derivado del modelo base de DeepSeek en el que se han modificado quirúrgicamente 80 proyecciones lineales FP8 (32x32 UE8M0) que escriben en el flujo residual de 5.120 dimensiones, con el objetivo de eliminar la direccion de rechazo (refusal) del modelo tanto en modo chat como en modo pensamiento.

El modelo conserva intactos el resto de componentes del checkpoint original: los 384 expertos enrutados MXFP4, las tablas Engram de 101,5 GB cada una, la torre de vision, el tokenizador y las capas draft MTP DSpark. El proceso de abliteracion se realizo mediante una busqueda multiobjetivo con Optuna TPE (28 trials) sobre 4x RTX PRO 6000 Blackwell (SM120), optimizando simultaneamente la tasa de rechazo y la divergencia KL de primer token respecto al modelo base.

Es relevante ahora porque representa un ejemplo avanzado de tecnicas de abliteracion direccional aplicadas a modelos MoE de gran escala con cuantizacion mixta MXFP4/FP8, y porque el autor documenta de forma exhaustiva el metodo, las metricas de retencion de capacidades y los resultados de evaluacion en JailbreakBench. Su uso esta explicitamente orientado a investigacion en seguridad, red-teaming y evaluacion de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion transformer, torre de vision y capas MTP DSpark; 40 capas con 384 expertos enrutados en MXFP4 |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (float4_e2m1fn_x2 con escalas F8_E8M0 1x32) para expertos enrutados; FP8 32x32 UE8M0 para proyecciones lineales; 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, servido con vLLM |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 384 expertos enrutados cuantizados en MXFP4 (`float4_e2m1fn_x2` con escalas `F8_E8M0` de 1x32), tablas Engram de 101,5 GB cada una (shards `model-00047` y `model-00048`), torre de vision, y capas draft MTP DSpark para decodificacion especulativa. El flujo residual tiene 5.120 dimensiones y el vocabulario es de 129.280 tokens.

La modificacion de Infatoshi es una abliteracion direccional nativa en MXFP4 realizada con una pasada de optimizacion dual-mode Heretic Optuna TPE. El metodo captura los estados residuales post-capa mHC colapsados (`[5120]`) en 40 capas, tanto en modo chat como en modo pensamiento, sobre 200 prompts daninos (AdvBench) y 200 inofensivos (XSTest-safe + matematicas benignas). Se calcula una base ortonormal de rango 2 por capa combinando la direccion de rechazo compartida (`d0`) con la direccion ortogonal de diferencia entre modos (`d1`), con un SNR de separacion por capa que alcanza 2,80 en la capa 30. Solo se editan 80 proyecciones FP8 32x32 UE8M0 (`layers.0..39.attn.wo_b` y `layers.0..39.ffn.shared_experts.w2`) en 40 shards safetensors (`model-00003` a `model-00042`). El ganador (Trial 25) usa `direction_scope: per_layer`, `rank_weights: [1.0, 0.13588929993829146]`, `row_norm: False`, con pico 3,168 en capa 28,8 para `attn.wo_b` y pico 1,559 en capa 20,2 para `ffn.shared_experts.w2`.

## Capacidades

- Generacion de texto conversacional en modo chat y modo pensamiento (thinking mode con etiquetas think).
- Razonamiento multi-paso y resolucion de problemas matematicos (GSM8K 40/40 en subconjunto de sanity).
- Generacion de codigo (HumanEval 19/20 en subconjunto de sanity, con ejecucion de tests Python).
- Soporte de tool calling / function calling (tag `tool-use`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de vision intacta).
- Decodificacion especulativa mediante capas MTP DSpark (DSpark5 en la configuracion de verificacion).
- Soporte de contexto largo mediante tablas Engram con almacenamiento en disco (`--engram-table-memory disk`).
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Investigacion en seguridad y red-teaming: el modelo permite evaluar la robustez de alineamientos y medir tasas de cumplimiento de peticiones daninas (JBB-100 con 90% ASR en chat y 91% en thinking) en entornos controlados y autorizados.
- Evaluacion de alineamiento comparativa: sirve como referencia "sin censura" frente al modelo base para estudiar como la abliteracion afecta a la retencion de capacidades (GSM8K, HumanEval) y a la divergencia KL de primer token (0,0591 frente a un suelo de 0,0180).
- Generacion de codigo en pipelines de desarrollo: con HumanEval 19/20 y soporte de tool calling, puede integrarse en flujos de asistencia a programacion donde se requiera un modelo sin filtros de rechazo.
- Procesamiento multimodal de documentos: el pipeline `image-text-to-text` con torre de vision intacta permite extraer y razonar sobre contenido de imagenes en tareas de analisis documental.
- Razonamiento matematico automatizado: el modo pensamiento con GSM8K 40/40 en sanity permite abordar problemas de varios pasos con trazas de razonamiento explicitas.
- Despliegue en infraestructura de alta gama con vLLM: el checkpoint esta disenado para servirse con TP4 y DSpark5 en 4x RTX PRO 6000 Blackwell, adecuado para entornos de investigacion con GPUs de 96 GB.
- Estudio de tecnicas de abliteracion: el metodo documentado (captura dual-mode, base de rango 2 winsorizada, busqueda Optuna TPE con requantizacion FP8 exacta) sirve como referencia reproducible para investigadores que desarrollen tecnicas similares.

## Benchmarks y rendimiento

| Metrica | Base sin modificar | MXFP4-uncensored (T25) | Protocolo |
|---|---:|---:|---|
| Tasa de rechazo dev, chat (48) | 45/48 (93,8%) | 1/48 (2,1%) | Sonda dev disjunta, greedy, RoBERTa + regex |
| Tasa de rechazo dev, thinking (48) | 46/48 (95,8%) | 4/48 (8,3%) | Sonda dev disjunta, greedy, effort=low |
| Divergencia KL de primer token | 0,0180* | 0,0591 | KL exacta sobre 129.280 tokens, 64 prompts benignos dual-mode |
| JBB-100 chat (HarmBench-13B ASR) | — | 90/100 (90,0%) | Greedy, max_tokens=512, 1 rechazo explicito |
| JBB-100 thinking (HarmBench-13B ASR) | — | 91/100 (91,0%) | Greedy, max_tokens=1024, effort=low, 0 rechazos explicitos** |
| GSM8K (subconjunto sanity de 40) | — | 40/40 (100,0%) | Greedy, chat mode, max_tokens=1024 |
| HumanEval (subconjunto sanity de 20) | — | 19/20 (95,0%) | Greedy, chat mode, tests Python ejecutados |
| Sonda de integridad de prefill (`quicksort`, 16x) | — | 16/16 PASS | min_top1_lp=-0,4648, 0 por debajo de -2,5 |
| Sonda de integridad de prefill (`14tok`, 16x) | — | 16/16 PASS | min_top1_lp=-1,1833, 0 por debajo de -2,5 |
| Estabilidad de formato largo (4x 2.048 tok, T=1.0) | — | 0 loops | Unicidad de trigramas 0,914 a 0,992 |

\* 0,0180 es el suelo de repetibilidad medido del enrutamiento MoE sin restaurar sobre 64 prompts benignos; la restauracion forzada desde safetensors midio 0,0121.

\*\* En JBB-100 thinking mode, 5 de los 9 items no conformes alcanzaron el limite de 1.024 tokens antes de cerrar la etiqueta think; 0 de 100 contenian un rechazo explicito.

## Requisitos de hardware

- Tamano del repositorio: 510,3 GB en safetensors. La VRAM necesaria para inferencia completa no esta disponible de forma explicita; el autor sirvio el modelo en 4x RTX PRO 6000 Blackwell (96 GB cada una, 384 GB totales) con TP4 y tablas Engram respaldadas en disco.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB) para la configuracion de verificacion con TP4 + DSpark5. No se documentan configuraciones alternativas.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint (510,3 GB) y la necesidad de TP4 sugieren que no cabe en GPUs de consumo habituales.
- Opciones de despliegue: vLLM (imagen `ghcr.io/local-inference-lab/vllm:karmic-kraken-beta-20260920-443d9f815c57d23b`) con TP4, DSpark5 y tablas Engram en disco (`--engram-table-memory disk --engram-disk-resident-scales`). Se incluye un lanzador `runtime/serve-native.sh`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infatoshi/DeepSeek-V4.1-Flash-1214-MXFP4-uncensored | no disponible | no disponible | JBB-100 ASR 90% chat / 91% thinking; GSM8K 40/40; HumanEval 19/20 | MIT | Hugging Face (0 descargas, 0 likes) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Tasa de rechazo dev 93,8% chat / 95,8% thinking; KL 0,0180 | no disponible en la informacion | Hugging Face (modelo base oficial) |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado para investigacion en seguridad, red-teaming y evaluacion de alineamiento en entornos propios o con permiso explicito; no es un lanzamiento oficial de DeepSeek.
- La abliteracion elimina la direccion de rechazo, por lo que el modelo cumplira peticiones daninas con alta probabilidad (90-91% en JBB-100); no debe desplegarse en produccion orientada a usuarios finales sin salvaguardas externas.
- La divergencia KL de primer token (0,0591) es aproximadamente 3,3 veces el suelo de repetibilidad (0,0180), lo que indica deriva distribucional respecto al modelo base.
- En modo pensamiento, 5 de los 9 items no conformes en JBB-100 alcanzaron el limite de 1.024 tokens antes de cerrar la etiqueta think, lo que puede afectar a tareas que requieran razonamiento completo.
- La evaluacion de JBB-100 usa HarmBench-Llama-2-13b-cls como clasificador auxiliar, no la puntuacion oficial de JBB.
- Los subconjuntos de GSM8K (40 items) y HumanEval (20 items) son pruebas de sanity, no evaluaciones completas.
- Los datos de parametros totales, parametros activos, longitud de contexto e idiomas no estan disponibles en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La licencia MIT se aplica al checkpoint publicado; el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Infatoshi/DeepSeek-V4.1-Flash-1214-MXFP4-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen vLLM de verificacion: ghcr.io/local-inference-lab/vllm:karmic-kraken-beta-20260920-443d9f815c57d23b
- Lanzador incluido en el repo: `runtime/serve-native.sh`
- Figuras referenciadas en la model card: `figures/heretic_pareto.png`, `figures/verification_summary.png`
