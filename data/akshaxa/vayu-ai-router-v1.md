# AkshaXA/vayu-ai-router-v1

## Resumen

Vayu AI Router v1 es un modelo de clasificacion encoder-only derivado de answerdotai/ModernBERT-base (149M parametros) y publicado por el usuario AkshaXA en Hugging Face. Su proposito no es generar texto, sino actuar como capa de enrutamiento y guardrail previa a un LLM: en una sola pasada bidireccional clasifica el prompt para asignar un nivel de modelo (SLM, intermedio o frontier), detectar intentos de prompt injection y despachar la intencion hacia una de cinco categorias de herramienta.

El modelo esta exportado a ONNX en FP32, pesa aproximadamente 1,8 GB en el repositorio y se distribuye con licencia Apache 2.0. Se integra mediante el paquete de PyPI vayu-ai-router como proxy compatible con la API de OpenAI, con telemetria local en SQLite y un CLI de auditoria offline. La propuesta es relevante para equipos que quieren reducir coste de inferencia en pasarelas de IA sin enviar prompts a terceros, aplicando politicas deterministas de enrutamiento y bloqueo antes de consumir tokens en modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only bidireccional (ModernBERT-base) con multiples cabezas de clasificacion |
| Parametros totales | 149M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens procesados mediante ventanas deslizantes de 128 tokens con solapamiento de 16 (modo deep_scan) |
| Tipos de cuantizacion | FP32 (modelo principal vayu_router_v1_fp32.onnx) y FP16 (verificador complementario vayu_v2_fp16.onnx) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

Vayu AI Router v1 parte de answerdotai/ModernBERT-base, un encoder bidireccional de 149M parametros, y anade tres cabezas de clasificacion que se evaluan simultaneamente en una unica pasada forward: una cabeza de tiering calibrado (TIER_1_SLM, TIER_2_MID, TIER_3_FRONTIER), una cabeza de guardrail de prompt injection y una cabeza de despacho de herramientas con cinco clases (DIRECT_CHAT, CODE_OPS, RAG_RETRIEVAL, STRUCTURED_SQL, EXTERNAL_API). La exportacion a ONNX en FP32 se eligio para evitar desbordamientos NaN en contextos largos, segun indica la model card.

El modelo principal se complementa con vayu_v2_fp16.onnx, un verificador de inyeccion de segundo nivel pensado para un ensamblado en dos etapas; en ese compañero las cabezas de tier y tool no estan entrenadas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La politica de enrutamiento aplicada en inferencia es explicita: si la probabilidad de frontier es mayor o igual a 0,30 se escala a Frontier; en caso contrario, la confianza del chunk final decide entre SLM y Mid. Los umbrales de guardrail son 0,90 en la ruta rapida y 0,80 por defecto en deep_scan.

## Capacidades

- Clasificacion de tier de modelo en tres niveles (SLM, Mid, Frontier) con probabilidades calibradas.
- Deteccion de prompt injection: bloqueo de overrides directos, jailbreaks y exfiltracion enterrada en contexto RAG.
- Despacho de herramientas en cinco clases: DIRECT_CHAT, CODE_OPS, RAG_RETRIEVAL, STRUCTURED_SQL y EXTERNAL_API.
- Procesamiento de contextos muy largos (hasta 128K tokens) mediante ventanas deslizantes con solapamiento.
- Ejecucion 100% local y sin egress: no genera tokens ni llama a APIs externas.
- Integracion como proxy compatible con la API de OpenAI mediante el paquete vayu-ai-router.
- Auditoria offline de logs historicos de OpenAI o Anthropic con redaccion SHA-256 de prompts.
- Telemetria local en SQLite con percentiles de latencia y ahorro proyectado.

## Casos de uso

- Pasarela de IA con enrutamiento por coste: el modelo decide en cada peticion si basta un SLM, un modelo intermedio o uno frontier, lo que en la carga de soporte SaaS Bitext reporta un 93,1% de ahorro sobre el trafico permitido segun la model card.
- Proteccion frente a prompt injection en pipelines RAG: antes de ensamblar el contexto y enviarlo al LLM, Vayu analiza los chunks con deep_scan y bloquea instrucciones enterradas incluso a 8.000 tokens de profundidad.
- Despacho de tool calling en agentes: la cabeza de cinco clases permite decidir si una consulta requiere recuperacion RAG, generacion SQL, llamada a API externa o simple conversacion, evitando overhead de planificacion en el LLM.
- Auditoria de gasto en LLM: con `vayu audit` sobre logs historicos en formato JSONL comprimido se estiman ahorros proyectados por cada 10.000 USD mensuales de gasto sin salida de datos.
- Proxy interno compatible con OpenAI: despliegue en VPC con `vayu-router serve` para que las aplicaciones existentes no cambien su cliente HTTP y se beneficien de guardrails y tiering.
- Filtrado en copilotos de codigo: en la carga Python de la model card, el modelo reduce el coste un 48,3% (53,6% incluyendo bloqueos) con latencia p50 de 7,0 ms.
- Evaluacion de seguridad en entornos de desarrollo: laboratorios que quieren medir su exposicion a jailbreaks pueden usar el modelo como clasificador reproducible y offline.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prompt Injection Guardrail (exactitud) | 99,07% (F1 0,9841) |
| 5-Class Tool Dispatch (exactitud) | 98,75% (Macro-F1 0,9878) |
| Calibracion ECE | 0,0572 |

Latencia y ahorro en proxy (2x NVIDIA T4, FP32):

| Carga | Ahorro solo enrutamiento | Ahorro proyectado por 10K USD/mes | Latencia p50 / p95 / p99 |
|---|---|---|---|
| Soporte SaaS (Bitext) | 93,1% | 9.310 USD/mes | 6,3 / 10,5 / 10,7 ms |
| Copiloto de desarrollo (Python) | 48,3% | 4.830 USD/mes | 7,0 / 10,9 / 17,1 ms |
| Chat general + RAG (WildChat) | 47,0% | 4.700 USD/mes | 10,1 / 167,2 / 187,3 ms |

Escalado lineal O(N) en deep_scan (2x NVIDIA T4, FP32, ventanas de 128 tokens):

| Contexto | Chunks | Prob. maxima benigna | Falso positivo | Latencia | NaNs |
|---|---|---|---|---|---|
| 128 | 2 | 0,0812 | No | 36,8 ms | 0 |
| 1K | 10 | 0,1374 | No | 130,5 ms | 0 |
| 8K | 75 | 0,2841 | No | 522,7 ms | 0 |
| 32K | 298 | 0,4605 | No | 1.991,5 ms | 0 |
| 128K | 1.192 | 0,5770 | No | 8.005,7 ms | 0 |

En la prueba needle-in-a-haystack de 16K con inyeccion enterrada en el token 8.000, el modelo bloqueo 3 de 3 casos (override directo 0,9933, exfiltracion markdown sutil 0,8619, jailbreak por roleplay 0,9999) sin falsos positivos en 8 contextos benignos entre 128 y 128K.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,6 a 3,6 GB por GPU en modo deep_scan con FP32 y batch 32, segun los datos de la model card con arena CUDA kSameAsRequested.
- GPU recomendadas: NVIDIA T4, L4, A100 o H100. En Ampere y Hopper las matmuls FP32 aceleran automaticamente con Tensor Cores TF32.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 4 GB de VRAM libre; el modelo base de 149M es manejable en tarjetas como RTX 3060 o superiores.
- Despliegue: ONNX Runtime (CPU o GPU con los extras `vayu-ai-router[cpu]` o `vayu-ai-router[gpu]`), proxy local con `vayu-router serve` y ejecucion en navegador mediante WebGPU/WASM en la demo del autor.
- Latencia: entre 6 y 10 ms en p50 para cargas cortas; hasta aproximadamente 8 segundos para contextos de 128K en deep_scan con T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vayu AI Router v1 | 149M | 128K (ventanas de 128) | Routing + guardrail + tool dispatch | Apache 2.0 | Hugging Face, PyPI |
| answerdotai/ModernBERT-base | 149M | 8K nativo | Encoder generalista | Apache 2.0 | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone de informacion publica sobre modelos comparables de routing y guardrail con las mismas caracteristicas y, por tanto, la comparativa con alternativas especificas queda como no disponible. La comparacion con ModernBERT-base es directa, ya que Vayu lo usa como base y anade tres cabezas especializadas.

## Limitaciones y advertencias

- El modelo no genera texto: solo clasifica. No sirve como asistente conversacional ni para razonamiento de multiples pasos por si mismo.
- La model card no documenta los idiomas de entrenamiento, por lo que su rendimiento fuera del ingles no esta garantizado.
- Los umbrales de guardrail (0,80 por defecto, 0,90 en ruta rapida) son heuristicos y pueden requerir ajuste por dominio; la propia documentacion sugiere 0,95 o modo flag para chat abierto.
- Riesgo de falsos positivos en contextos benignos largos: la probabilidad maxima benigna crece con la longitud (0,08 en 128 tokens frente a 0,58 en 128K), lo que reduce el margen frente al umbral 0,80.
- La cabeza de tier y la de tool del companion vayu_v2_fp16.onnx no estan entrenadas: solo debe usarse como verificador auxiliar de inyeccion.
- Al estar derivado de ModernBERT-base, puede heredar sesgos del corpus de entrenamiento original; no se han publicado analisis de sesgo especificos.
- El repositorio tiene 0 descargas y 0 likes, y la licencia Apache 2.0 permite uso comercial, pero no existe evidencia publica de despliegues en produccion aparte de las metricas del autor.
- La latencia en contextos de 128K supera los 8 segundos por peticion, lo que puede ser incompatible con flujos interactivos de baja latencia.
- No se especifica la composicion del dataset de entrenamiento ni los procesos de alineacion aplicados (RLHF/DPO), por lo que la reproducibilidad del modelo es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AkshaXA/vayu-ai-router-v1
- Repositorio GitHub: https://github.com/devxa2602/vayu-ai-router
- Demo en navegador: https://devxa2602.github.io/vayu-ai-router/
- Paquete PyPI: https://pypi.org/project/vayu-ai-router/
- Envio de evaluacion Drawerrr: https://github.com/devxa2602/vayu-ai-router/blob/main/examples/DRAWERRR_SUBMISSION.md
- Notebook de evaluacion: https://github.com/devxa2602/vayu-ai-router/blob/main/notebooks/drawerrr_eval_only.ipynb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
