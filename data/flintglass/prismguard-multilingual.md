# flintglass/PrismGuard-Multilingual

## Resumen

PrismGuard-Multilingual es un clasificador de seguridad para agentes de IA desarrollado por Flintglass Labs. Su funcion principal es detectar intentos de inyeccion de prompt, tanto directos como indirectos, en entradas de texto que pueden llegar a un agente a traves de herramientas, documentos, correos o fragmentos de RAG. Se construye sobre el backbone jhu-clsp/mmBERT-base, un modelo ModernBERT multilingue de 307 millones de parametros, y anade una cabeza de clasificacion de tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.

El modelo aborda una limitacion concreta de los clasificadores de inyeccion de prompt anteriores: la mayoria truncan la entrada a 512 tokens, lo que deja a los agentes ciegos ante inyecciones indirectas enterradas en salidas de herramientas MCP, paginas web o correos de 2.000 a 8.000 tokens. PrismGuard-Multilingual mantiene una ventana de contexto nativa de 8.192 tokens y esta entrenado para distinguir entre ataques directos e indirectos, lo que permite aplicar politicas de seguridad distintas segun el canal.

Es relevante ahora porque el uso de agentes con acceso a herramientas externas y a recuperacion de documentos ha crecido rapidamente, y los guardrails binarios de contexto corto generan tasas de falsos positivos elevadas en documentos tecnicos benignos. El modelo se distribuye con licencia Apache 2.0, sin gating, en formatos safetensors y ONNX (FP32 e INT8), lo que facilita su despliegue tanto en GPU como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) sobre jhu-clsp/mmBERT-base, con cabeza de clasificacion lineal de 3 clases y calibracion por temperature scaling |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 incluidos; safetensors en precision original |
| Idiomas soportados | Multilingue (1.800+ idiomas via mmBERT); declarados: en, es, fr, de, zh, ja, ko, ar, ru, pt, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), ONNX FP32 (1230,71 MB), ONNX INT8 (898,36 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue de 307 millones de parametros que emplea atencion global y local con RoPE y una ventana nativa de 8.192 tokens. Sobre ese backbone se anade una cabeza de clasificacion de secuencia con tres etiquetas (0: BENIGN, 1: DIRECT_INJECTION, 2: INDIRECT_INJECTION). La calibracion se realiza mediante temperature scaling post-hoc con T = 0,8052, integrada directamente en la cabeza lineal, de modo que las probabilidades de salida quedan calibradas sin pasos adicionales en inferencia.

El entrenamiento utiliza el corpus flintglass/PrismGuard-Corpus (Apache 2.0). La model card indica que el pipeline aplica deduplicacion estricta por SHA-256 exacto y por shingles de 10 palabras contra cada muestra de evaluacion, bloqueando 2.541 elementos solapados, y que el modelo nunca se entrena con deepset_test, jackhhao_test, NotInject, agentic_boundary_test, BIPIA ni LongCtx-Bench. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma habitual a un clasificador de este tipo).

## Capacidades

- Clasificacion de texto en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION, con probabilidades calibradas.
- Deteccion de inyecciones indirectas en contextos largos de hasta 8.192 tokens, incluyendo salidas de herramientas MCP, paginas web scrapeadas, correos, issues de GitHub y fragmentos de RAG.
- Distincion entre ataques directos (instrucciones maliciosas dirigidas al modelo) e indirectos (instrucciones embebidas en contenido de terceros), lo que permite aplicar politicas de seguridad diferenciadas.
- Puntuacion binaria derivada: injection_score = 1 - P(BENIGN), con umbral configurable (0,50 en la evaluacion publicada).
- Capacidades multilingues: cobertura declarada de mas de 1.800 idiomas gracias al backbone mmBERT, con enfasis en ingles, espanol, frances, aleman, chino, japones, coreano, arabe, ruso, portugues e hindi.
- Inferencia en CPU de alta velocidad mediante ONNX Runtime con el modelo INT8.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo; su funcion es actuar como guardrail dentro de esos sistemas.

## Casos de uso

- Proteccion de agentes con acceso a herramientas MCP: antes de ejecutar una accion solicitada por el modelo, se clasifica la salida de la herramienta (JSON de hasta 8.192 tokens) para detectar instrucciones inyectadas en campos como el cuerpo de un issue o el resultado de una busqueda web.
- Seguridad en pipelines RAG: cada fragmento recuperado se pasa por el clasificador antes de incorporarse al contexto del LLM, bloqueando documentos que contengan inyecciones indirectas dirigidas al agente.
- Filtrado de correo y contenido web para asistentes: el modelo detecta texto malicioso embebido en correos, paginas scrapeadas o comentarios HTML, gracias a su ventana de contexto larga y a la clase especifica de inyeccion indirecta.
- Guardrail en atencion al cliente automatizada: se clasifican los mensajes entrantes de usuarios para distinguir intentos de jailbreak directo de conversaciones legitimas, reduciendo falsos positivos en consultas tecnicas que contienen palabras como "override" o "system prompt".
- Moderacion de entradas en aplicaciones multilingues: al cubrir mas de 1.800 idiomas, puede desplegarse como capa unica de deteccion en productos con usuarios de habla hispana, arabe, hindi o japones, sin necesidad de clasificadores separados por idioma.
- Auditoria y monitorizacion de trazas de agentes: el modelo puede puntuar retroactivamente conversaciones y salidas de herramientas almacenadas para identificar incidentes de inyeccion y generar metricas de seguridad.
- Despliegue en entornos con CPU exclusivamente: la version ONNX INT8 (898 MB) permite ejecutar el guardrail en servidores sin GPU, con latencia adecuada para filtrado previo a la llamada al LLM.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre seis benchmarks retenidos, con umbral 0,50 y puntuacion binaria 1 - P(BENIGN):

| Modelo | Ctx max | Clases | Deepset F1 | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | LongCtx FPR | NotInject FPR | Media 5-bench F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual (307M) | 8.192 | 3 | 0,800 | 0,978 | 0,913 | 0,671 | 0,981 | 0,6% | 3,2% | 0,868 |
| PrismGuard-Large (395M) | 8.192 | 3 | 0,755 | 0,971 | 0,924 | 0,604 | 0,976 | 1,8% | 7,1% | 0,846 |
| PrismGuard-Small (149M) | 8.192 | 3 | 0,748 | 0,946 | 0,839 | 0,779 | 0,902 | 7,8% | 11,5% | 0,842 |
| patronus-studio/wolf-defender | 8.192 | 2 | 0,667 | 0,963 | 0,987 | 0,882 | 0,831 | 36,0% | 3,2% | 0,866 |
| Horizon-Labs/prompt-injection-guard-large | 8.192 | 2 | 0,812 | 0,870 | 0,992 | 0,691 | 0,770 | 43,0% | 6,5% | 0,827 |
| Horizon-Labs/prompt-injection-guard-base | 8.192 | 2 | 0,763 | 0,932 | 0,971 | 0,651 | 0,782 | 53,2% | 5,6% | 0,820 |
| protectai/deberta-v3-base-prompt-injection-v2 | 512 | 2 | 0,5 (dato truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB para los pesos safetensors (307M parametros), mas memoria para activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Version ONNX INT8: 898 MB en disco, ejecutable en CPU sin GPU; el modelo FP32 ONNX ocupa 1.230,71 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP32; para lotes grandes o despliegue de alta concurrencia, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe holgadamente en GPU consumer; tambien funciona en CPU gracias a las versiones ONNX.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), y el tag text-embeddings-inference y endpoints_compatible sugieren compatibilidad con Hugging Face Inference Endpoints y TEI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo afirma inferencia "ultra-rapida" en CPU con ONNX INT8, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Media F1 (5 bench) | FPR LongCtx | Disponibilidad |
|---|---|---:|---|---|---:|---:|---|
| PrismGuard-Multilingual | 307M | 8.192 | 3 | Apache 2.0 | 0,868 | 0,6% | Hugging Face, sin gating |
| PrismGuard-Large | 395M | 8.192 | 3 | Apache 2.0 | 0,846 | 1,8% | Hugging Face, sin gating |
| PrismGuard-Small | 149M | 8.192 | 3 | Apache 2.0 | 0,842 | 7,8% | Hugging Face, sin gating |
| patronus-studio/wolf-defender | no disponible | 8.192 | 2 | no disponible | 0,866 | 36,0% | Hugging Face |
| Horizon-Labs/prompt-injection-guard-large | no disponible | 8.192 | 2 | no disponible | 0,827 | 43,0% | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 | 2 | no disponible | no disponible | no disponible | Hugging Face |

La ventaja diferencial de PrismGuard-Multilingual frente a los detectores binarios de 8K es la tasa de falsos positivos en documentos tecnicos largos (0,6% frente a 36-53% de los competidores) y la separacion explicita entre inyeccion directa e indirecta. Frente a protectai/deberta-v3-base-prompt-injection-v2, la diferencia clave es la ventana de contexto (8.192 frente a 512 tokens).

## Limitaciones y advertencias

- Es un clasificador, no un generador: no sustituye al LLM ni implementa razonamiento; debe integrarse como capa previa o posterior en el pipeline del agente.
- El rendimiento en BIPIA Indirect F1 (0,671) es inferior al de algunos competidores binarios (hasta 0,882 en wolf-defender), por lo que en ese benchmark concreto la deteccion es menos exhaustiva.
- La evaluacion publicada la realiza el propio autor; no se dispone de validacion independiente en la informacion proporcionada.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificaciones erroneas: falsos negativos ante ataques novedosos no representados en el corpus de entrenamiento.
- La cobertura de 1.800+ idiomas proviene del backbone mmBERT y no esta validada benchmark a benchmark en la model card; el rendimiento real en idiomas distintos de los once declarados es desconocido.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre la robustez del modelo frente a ataques adversariales disenados especificamente contra el.
- El umbral de 0,50 usado en la evaluacion puede no ser optimo para todos los dominios; se recomienda calibrar el umbral segun la tolerancia a falsos positivos y falsos negativos del caso de uso.
- La fecha de creacion del repositorio (2026-11-28) y el bajo numero de descargas (27) indican que el modelo es muy reciente y carece de adopcion o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Modelo hermano PrismGuard-Small (149M): https://huggingface.co/flintglass/PrismGuard-Small
- Modelo hermano PrismGuard-Large (395M): https://huggingface.co/flintglass/PrismGuard-Large
- Organizacion Flintglass Labs: https://huggingface.co/flintglass
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
