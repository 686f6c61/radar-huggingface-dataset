# divergentlabs/alderson

## Resumen

Alderson v3 es un clasificador de telemetría en streaming desarrollado por Divergent Labs, pensado para entornos de seguridad (WAF, SIEM, cloud security y detección de inyección en agentes). No es un modelo de lenguaje generativo: es un encoder compacto de 2,48 millones de parámetros activos (sin contar embeddings) que clasifica eventos de red, HTTP, cloud, host y agentes en tiempo real. Se distribuye como bundle ONNX y como archivos SafeTensors, con un sidecar en Rust (`aldersond`) y un runtime en Python.

Su relevancia radica en que ofrece inferencia en CPU sin GPU ni PyTorch, con latencias de milisegundos y throughput de decenas de miles de peticiones por segundo. Según la model card, alcanza un 99,6 % de balanced accuracy en SOCBench Detection Protocol A (1.205 unidades NetFlow), con cero falsos positivos sobre 543 unidades benignas, y bloquea el 94,6 % de ataques en tráfico HTTP de alta concurrencia con un 0,22 % de falsos positivos.

Es un *research preview* bajo licencia Apache-2.0, por lo que el propio autor recomienda desplegarlo primero en modo sombra antes de activar bloqueos en línea en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ONNX con estado por entidad (stateful step); no es un transformer de lenguaje generativo, aunque el README no detalla el tipo exacto de encoder |
| Parametros totales | No disponible (el repo declara 2,48 M de parametros no-embedding activos) |
| Parametros activos | 2,48 M (no-embedding) |
| Longitud de contexto | No disponible como contexto de lenguaje; la ventana de tokens del encoder llega a 128 tokens por evento (benchmarks en 64 y 128 tokens) |
| Tipos de cuantizacion | FP16 embeddings + FP32 compute (encoder.onnx); INT8 MatMul (encoder_int8.onnx); FP16 weights (stage1_prefilter.bin); FP32 (state_step.onnx) |
| Idiomas soportados | No disponibles (clasificador de eventos, no multilingue en sentido estricto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, SafeTensors y binario (stage1_prefilter.bin) |

## Arquitectura y entrenamiento

Alderson v3 se presenta como un encoder que convierte un evento de telemetría tokenizado en una decisión de clasificación (con niveles de *tier* y hallazgos OCSF). Incluye un módulo de prefiltro (`stage1_prefilter.bin`, 131 KB, FP16) para filtrado rápido en línea en HTTP y un paso con estado por entidad (`state_step.onnx`, 1,65 MB, FP32) con 2 KB de estado FP16 por entidad, lo que permite mantener contexto entre eventos websociados a una misma entidad (tenant, IP, etc.). El README no detalla el número de capas, dimensiones internas ni el esquema completo del encoder.

No se documenta la composición del dataset de entrenamiento, el número de tokens, ni el uso de RLHF/DPO (no aplica a un clasificador). Sí se describen evaluaciones sobre SOCBench y corpus específicos (HTTP, cloud/IAM, host/OS, agentes/MCP). El runtime verifica checksums SHA-256 al arrancar y no emplea pickle en ningún formato, lo que reduce la superficie de riesgo en despliegue.

## Capacidades

- Clasificación de eventos de seguridad en streaming: HTTP/WAF, NetFlow, Cloud/IAM, Host/OS y agentes.
- Detección de inyección SQL en payloads HTTP, incluyendo evasión adversarial mutada y SQL embebido en prosa.
- Detección de inyección en agentes y herramientas MCP (`Agent / MCP tool-active injection stream`).
- Inferencia en CPU vía ONNX Runtime sin GPU ni PyTorch.
- Estado por entidad (2 KB/entidad) para clasificación contextual entre eventos de una misma entidad.
- Salida con nivel de *tier* y conversión a hallazgos OCSF (`decision.to_ocsf_finding()`), integrable en SIEM.
- Prefiltro HTTP rápido embebible en Envoy para respuestas 403 automáticas.
- No soporta generación de texto, tool calling de tipo LLM, visión, audio ni razonamiento multi-step en el sentido de un modelo de lenguaje.

## Casos de uso

- Protección perimetral HTTP con Envoy: el prefiltro (`stage1_prefilter.bin`) y el encoder ONNX permiten decidir en 0,052 ms de mediana y 0,82 ms en p99 sobre tráfico mixto, sosteniendo 16.512 req/s en un Apple M5 Pro, por lo que es adecuado como capa adicional a un WAF existente.
- Detección de SQLi evasiva en producción: la evaluación sobre 400 ataques mutados logra 98,5 % de TPR y 1,06 % de FPR, útil para cubrir evasiones que reglas estáticas no capturan.
- Correlación en SIEM: la salida OCSF permite alimentar pipelines existentes (Splunk, Elastic, Sentinel) con hallazgos ya estructurados, reduciendo trabajo de normalización.
- Observabilidad de NetFlow: con 99,2 % de TPR y 100 % de TNR en SOCBench Protocol A sobre 1.205 unidades, puede usarse como clasificador de primera línea en flujos de red sin exigir GPUs.
- Seguridad cloud/IAM: en 10.000 eventos de auditoría cloud retenidos produce cero auto-bloqueos y una tasa de alertas del 1,15 %, adecuado para monitorización de identidad y permisos sin saturar de alertas al SOC.
- Detección de inyección en agentes LLM y herramientas MCP: la evaluación reporta 100 % de balanced accuracy en esa superficie, por lo que puede colocarse delante de orquestadores de agentes para filtrar prompt/tool payloads.
- Auditoría de host/OS como señal complementaria: el rendimiento cae en esta superficie (82,2 % de balanced accuracy, 35,63 % de FPR en la evaluación publicada), por lo que solo es fiable como señal auxiliar, no como único control.
- Despliegue en edge o entornos sin GPU: la inferencia en CPU con 36,2 MB (FP32 compute) o 28,8 MB (INT8) encaja en contenedores, appliances o nodos edge con presupuesto de memoria muy ajustado (2 KB por entidad rastreada).

## Benchmarks y rendimiento

Todos los datos provienen de la model card del autor para el bundle ONNX v3 en CPU:

| Benchmark / superficie | Balanced accuracy | TPR | TNR | FPR |
|---|---:|---:|---:|---:|
| SOCBench Detection Protocol A (1.205 unidades NetFlow) | 99,6 % | 99,2 % | 100,0 % | 0,00 % |
| Flujo HTTP/WAF de alto tráfico (16.579 benignos, 336 ataques) | 97,2 % | 94,6 % | 99,78 % | 0,22 % |
| Corpus WAF retenido (36.959 ataques, 112 benignos) | 98,2 % | 98,2 % | 98,2 % | 1,79 % |
| Matriz HTTP & API con bloqueo 403 en Envoy (242 ataques, 94 benignos) | 95,3 % | 91,7 % | 98,9 % | 1,06 % |
| Suite de evasión SQLi adversarial (400 ataques mutados, 94 benignos) | 98,7 % | 98,5 % | 98,9 % | 1,06 % |
| SQL en prosa y contrabando (120 casos) | 100,0 % | 100,0 % | 100,0 % | 0,00 % |
| Stream de inyección en agentes/MCP | 100,0 % | 100,0 % | 100,0 % | 0,00 % |
| Stream retenido Cloud/IAM | 100,0 % | 100,0 % | 100,0 % | 0,00 % |
| Stream retenido Host/OS | 82,2 % | 100,0 % | 64,4 % | 35,63 % |

Rendimiento en CPU (Apple M5 Pro, binario Rust `aldersond`):

| Carga | Perfil | p50 | p99 | Throughput |
|---|---|---:|---:|---:|
| Tráfico HTTP real mixto (95 % benigno, 5 % ataque, modo Envoy) | 2 workers, 4 hilos | 0,052 ms | 0,82 ms | 16.512 req/s |
| Encoder completo, 64 tokens, batch 1 | 1 worker, 4 hilos | 0,27 ms | 0,37 ms | — |
| Encoder completo, 128 tokens, batch 1 | 1 worker, 4 hilos | 0,44 ms | 0,58 ms | — |
| Encoder completo, 128 tokens, batch 1 | 1 worker, 1 hilo | 0,48 ms | 0,51 ms | — |
| Encoder completo, batch 32 | 1 worker, 4 hilos | — | — | 12.605 ev/s |
| Encoder completo, batch 32 | 1 worker, 1 hilo | — | — | 10.043 ev/s |

Adicionalmente, sobre 1.000 peticiones HTTP benignas retenidas no se produjo ningún bloqueo y sí dos páginas de alerta.

## Requisitos de hardware

- VRAM: ninguno; el modelo corre en CPU vía ONNX Runtime y no requiere GPU ni PyTorch.
- Memoria: el bundle ONNX completo ocupa 36,2 MB (FP32 compute) o 28,8 MB (INT8); cada entidad rastreada consume 2 KB de estado FP16.
- GPUs: no aplica ni es necesaria; el benchmark se ejecutó en un Apple M5 Pro.
- Idoneidad consumer: encaja en cualquier CPU para portátil, contenedor o appliance edge; el tamaño de binario y modelo no exige una GPU consumer.
- Despliegue: sidecar Rust `aldersond` (puertos HTTP 8080 y gRPC 50051), runtime Python (`alderson.AldersonSidecar`), integración con Envoy (bloqueo 403 automático) y salida OCSF para SIEM.
- Latencia y throughput: 0,052 ms de mediana y 0,82 ms de p99 en HTTP mixto a 16.512 req/s; 0,44-0,48 ms para el encoder completo sobre 128 tokens en batch 1; 10.043-12.605 ev/s en batch 32.

## Comparativa con modelos similares

No se han publicado comparativas contra otros clasificadores en la información suministrada. La model card solo compara Alderson v3 con versiones anteriores del propio modelo (v1 y v2 se incluyen como SafeTensors, pero sin métricas ni número de parámetros desglosado). Como referencia de categoría, se puede contrastar con reglas estáticas tipo WAF/ModSecurity (no son modelos) y con clasificadores textuales genéricos de seguridad, pero no se dispone de datos de benchmarks públicos de esos sistemas en esta información. Se indica por tanto "no disponible" en cuanto a comparativa cuantitativa.

## Limitaciones y advertencias

- Es un *research preview*: los pesos, esquemas de manifiesto y umbrales pueden cambiar entre versiones, por lo que conviene fijar la versión en producción.
- El autor recomienda desplegarlo en modo sombra antes de activar bloqueos en línea y siempre junto a los controles de seguridad existentes.
- Rendimiento desigual en Host/OS: 35,63 % de FPR y 64,4 % de TNR en el stream retenido, por lo que no debe usarse como único control en esa superficie.
- FPR del 1,79 % en el corpus WAF retenido y 1,06 % en la matriz HTTP & API y en la suite SQLi adversaria, cifras asumibles pero relevantes para flujos de gran volumen; en HTTP de alta concurrencia el FPR baja a 0,22 %.
- El modelo es un clasificador: no genera texto, no sigue instrucciones ni mantiene conversación; cualquier uso como LLM o agente sería un mal uso.
- No hay datos sobre sesgos por idioma o región, ni sobre comportamiento con contenido no inglés; la model card no documenta composición del dataset ni sesgos específicos.
- No hay información sobre robustez frente a ataques adversariales de tipo god-mode, intoxicación de prompt o cambios en la distribución de tráfico más allá de la suite SQLi reportada.
- Licencia Apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; al ser un research preview, no hay compromiso de soporte.
- Requiere verificación de checksums SHA-256 al arrancar; usarlo sin el manifiesto o con archivos modificados anula las garantías del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divergentlabs/alderson
- Repositorio del proyecto (Rust sidecar y evals): https://github.com/divergentlabsxyz/alderson
- Metodología SOCBench: https://github.com/divergentlabsxyz/alderson/blob/main/evals/SOCBENCH.md
- Sitio de SOCBench: https://socbench.org
