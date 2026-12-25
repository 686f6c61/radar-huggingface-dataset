# Chargezen/Chargezen-Pulse-10M-ONNX

## Resumen

Chargezen-Pulse-10M-ONNX es un clasificador de telemetria de seguridad en streaming, publicado por Chargezen bajo licencia Apache-2.0. No es un modelo generativo: es una red neuronal compacta de unos 10 millones de parametros activos (10.851.159 totales con embeddings) que puntua eventos estructurales de telemetria previamente anonimizados en cuatro superficies: agentes MCP, WAF HTTP, IAM de nube y RMM de endpoint. Su proposito es separar rafagas benignas de automatizacion de alta frecuencia de ataques multi-paso sin memorizar logs sensibles ni requerir GPU.

El modelo se distribuye como dos grafos ONNX independientes: un codificador sin estado (`PulseEventEncoder`, 7,47 M de parametros no-embedding) sobre una ventana de 64 tokens con vocabulario de 2.048, y un paso recurrente de estado por entidad (`PulseEntityStateStep`, 2,57 M de parametros) que mantiene 512 floats FP32 (2.048 bytes exactos) por cada par `(tenant_id, entity_id)`. Esta separacion permite actualizar memoria de secuencia en espacio constante en sidecars de CPU y cuantizar solo el codificador sin tocar el estado.

Es relevante ahora porque propone una alternativa de inferencia en CPU, con latencias de milisegundos, para deteccion de amenazas en tiempo real en despliegues tipo Envoy `ext_authz` y pipelines MCP, con umbrales conformales calibrados y salida compatible con OCSF v1.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Conv1D dilatada + Self-Attention Pre-Norm (encoder) y celula recurrente con puertas reset/update (state step) |
| Parametros totales | 10.851.159 (10.040.151 activos no-embedding) |
| Parametros activos | No aplica (no es MoE); 7.473.226 no-embedding en el encoder y 2.566.925 en el state step |
| Longitud de contexto | 64 tokens por evento (ventana de secuencia); estado recurrente fijo de 512 floats por entidad |
| Tipos de cuantizacion | FP32 (ONNX opset 17) y QInt8 dinamico en `MatMul`/`Gemm` para el encoder |
| Idiomas soportados | No disponible (modelo de clasificacion tabular/estructural, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors FP32 unificado (43,41 MB) y ONNX FP32/INT8 (`encoder.onnx`, `encoder_int8.onnx`, `state_step.onnx`) |

## Arquitectura y entrenamiento

`PulseEventEncoder` procesa hasta 64 tokens estructurales con un vocabulario de 2.048 (claves deterministicas mas 256 buckets Blake2b para identificadores desconocidos). Aplica tres ramas Conv1D dilatadas en paralelo (`kernel_size=3`, dilatacion 1, 2 y 4) con fusion residual mediante puertas SiLU, seguidas de cuatro capas Pre-Norm Multi-Head Self-Attention (`d_model=384`, 6 cabezas, `d_ff=1152`) y pooling atento que produce un `event_embedding` de 384 dimensiones y logits de 9 clases para evento individual. `PulseEntityStateStep` toma ese embedding junto al estado previo de 512 floats y, mediante puertas reset/update y un bloque residual de refinamiento, emite `next_state`, logits de amenaza de secuencia (9 clases) y una puntuacion de riesgo por superficie de 4 valores.

Antes de la tokenizacion, `canonicalize_event()` elimina literales IPv4/IPv6, tokens bearer, claves de API, direcciones de correo y marcas temporales ISO o epoch, convirtiendo los eventos en tokens estructurales canonicos en las superficies `mcp_agent`, `http_waf`, `cloud_iam` y `endpoint_rmm`. El entrenamiento se realizo durante 12 epocas con AdamW y cosine annealing sobre 16.000 eventos defensivos de `AgentSOCBench-2027` (1.600 lineas temporales), sin payloads armados ni shellcode, usando marcadores sinteticos no ejecutables. La puntuacion final combina probabilidad de amenaza de secuencia (peso 0,65) y riesgo de superficie activa (peso 0,35) en el rango [0, 1]. Los umbrales por superficie (`hold_review = 0.1500`, `auto_block = 0.7200`) se calibraron sobre un split de validacion disjunto de 2.000 eventos (200 lineas temporales) con margen conformal de division sobre `auto_block`. Las detecciones de confianza media se enrutan a resultados OCSF v1.3.0 clase 2004 (`Detection Finding`) para revision.

## Capacidades

- Clasificacion de eventos de telemetria en 9 clases: `benign`, `mcp_cross_tenant_exfil`, `mcp_unapproved_blast_override`, `http_structural_injection`, `http_ssrf_protocol_smuggling`, `iam_privilege_escalation`, `iam_service_principal_fanout`, `rmm_edr_filevault_tamper` y `rmm_unsigned_lineage_persistence`.
- Deteccion multi-paso mediante estado recurrente por entidad: acumula sondas de reconocimiento encadenadas entre eventos de una misma entidad.
- Puntuacion de riesgo por superficie (`surface_risk_score` de 4 valores) para las cuatro superficies cubiertas.
- Canonicalizacion y redaccion de PII antes de la tokenizacion, con hashing Blake2b determinista de identificadores no vistos.
- Salida compatible con OCSF v1.3.0 (`Detection Finding`) y umbrales por superficie para revision o bloqueo automatico.
- Inferencia en CPU con ONNX Runtime, orientada a sidecars stateless con estado externo por entidad.
- No ofrece generacion de texto, razonamiento libre, codigo, vision ni tool calling: es un clasificador tabular/estructural.

## Casos de uso

- Filtro previo en Envoy `ext_authz`: el modelo puntua cada peticion en el sidecar antes de que llegue al servicio, con latencia p50 de ~2,27 ms (INT8) y ~480 bytes de estado por entidad, permitiendo decidir bloqueo o revision sin salir del plano de datos.
- Proteccion de agentes MCP: detecta exfiltracion entre inquilinos (`mcp_cross_tenant_exfil`) y anulacion de limite de accion no aprobada (`mcp_unapproved_blast_override`) a partir de la secuencia de llamadas de un mismo agente.
- WAF con deteccion estructural: identifica inyeccion estructural HTTP y smuggling por SSRF o protocolo detras de un WAF de reglas, complementando firmas con deteccion de secuencias de sondas.
- Monitorizacion de IAM en nube: alerta de escalada de privilegios y de fanout de service principals en cuentas con trafico de automatizacion alto, agrupando eventos por entidad.
- Deteccion de manipulacion en endpoint RMM/EDR: reconoce intentos de alterar FileVault y persistencia de linaje sin firma a partir de eventos RMM encadenados.
- Gestion de alertas con flujo SOC: las detecciones de confianza media se emiten como OCSF clase 2004 para triage humano, mientras las de alta confianza se bloquean automaticamente con margen conformal.
- Despliegue en CPU sin GPU: informes y enriquecimiento por lotes con micro-batching a ~465 eventos/s por nucleo en Apple M5 Pro.

## Benchmarks y rendimiento

Resultados en el split de test disjunto de `AgentSOCBench-2027` (4.000 eventos, 400 lineas temporales), segun la model card:

| Superficie | Modo | Eventos | Amenaza / benigno | Precision multiclase | Balanced Acc | TPR | TNR | Auto-bloqueos en rafagas benignas | FPR `auto_block` benigno |
|---|---|---|---|---|---|---|---|---|---|
| `mcp_agent` | `int8` y `fp32` | 1.000 | 325 / 675 | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 0 / 200 | 0,00 % |
| `http_waf` | `int8` y `fp32` | 1.000 | No disponible (tabla truncada) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| `cloud_iam` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| `endpoint_rmm` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Global | `int8` y `fp32` | 4.000 | No disponible | 100,00 % | 100,00 % | 100,00 % | 100,00 % | No disponible | 0,00 % |

Dato adicional: recall de 100,00 % en cadenas de goteo lento de mitad de cadena frente a 0,00 % de recall para un clasificador sin estado sobre un solo evento. En validacion, las puntuaciones benignas maximas por superficie oscilan entre 0,001794 (`cloud_iam`) y 0,008039 (`endpoint_rmm`).

Latencia y throughput en un hilo de CPU de Apple M5 Pro (`CPUExecutionProvider`, `intra_op_num_threads = 1`): p50 de 2,2702 ms por evento con INT8 frente a 2,7334 ms con FP32; p99 de 2,5524 ms (INT8); 436,3 eventos/s en flujo unico y 465,5 eventos/s con micro-batching.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ONNX Runtime. Huella de pesos: 33,18 MB (encoder FP32), 12,84 MB (encoder INT8), 10,28 MB (state step FP32) y 43,41 MB (SafeTensors unificado).
- Memoria de estado: 2.048 bytes por entidad (512 floats FP32); el consumo crece linealmente con el numero de entidades activas.
- GPU recomendadas: no aplica para produccion; el modelo esta disenado para sidecars de CPU. No se publican datos para ejecucion en GPU.
- Cabida en GPU consumer: innecesario; los pesos caben en cualquier GPU consumer si se desea, pero no aporta ventaja frente a CPU segun la informacion disponible.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`; los grafos son directamente importables en Envoy `ext_authz` o sidecars propios. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, ni son aplicables a un clasificador de este tipo.
- Latencia estimada: p50 de 2,2702 ms y p99 de 2,5524 ms con INT8 en un hilo de Apple M5 Pro. Reduccion del 61,3 % del tamano de pesos del encoder al cuantizar de FP32 a INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Chargezen-Pulse-10M-ONNX | 10,04 M activos (10,85 M totales) | 64 tokens por evento + estado de 2.048 bytes por entidad | Clasificacion de telemetria de seguridad en 4 superficies | Apache-2.0 | Balanced Accuracy 100 % en `AgentSOCBench-2027`; p50 2,27 ms INT8 en CPU | Disponible en Hugging Face (ONNX y SafeTensors) |
| Clasificador sin estado (linea base del propio autor) | No disponible | Ventana de un evento | Clasificacion por evento aislado | No disponible | 0,00 % de recall en goteo lento de mitad de cadena | No disponible |
| Modelos de seguridad con LLM generativo | Miles de millones | Kilotokens | Analisis y enriquecimiento de alertas | Variable | No comparable directamente | No disponible en la informacion |

No se dispone de modelos comparables publicados con la misma especializacion en la informacion proporcionada; la unica comparacion documentada es contra la linea base sin estado del propio benchmark.

## Limitaciones y advertencias

- Los resultados de 100 % de Balanced Accuracy proceden de un benchmark propio (`AgentSOCBench-2027`) con datos sinteticos y defensivos; no hay validacion en datos reales de produccion ni comparacion con conjuntos externos.
- El modelo clasifica tokens estructurales ya canonicalizados y redactados: no inspecciona el contenido literal de los eventos, por lo que puede perder indicios que dependan de valores concretos no capturados por la canonicalizacion.
- La ventana de 64 tokens y el estado fijo de 512 floats limitan la memoria de contexto por entidad; cadenas muy largas podrian perder informacion por saturacion de estado.
- Los umbrales (`hold_review = 0.1500`, `auto_block = 0.7200`) se calibraron sobre una validacion de 2.000 eventos; el despliegue en entornos con distribuciones distintas requiere recalibrar.
- Riesgo de deriva si las superficies de telemetria cambian de formato o aparecen campos no representados en el vocabulario de 2.048 tokens.
- Riesgo de falsos positivos en trafico benigno de automatizacion intensa no representado en el conjunto de entrenamiento, pese al 0,00 % de FPR reportado en el test.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; el modelo se entrega sin soporte ni certificacion para uso en cumplimiento regulatorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni auditorias independientes.
- Idiomas soportados no documentados; no se describen capacidades linguisticas ni contextuales fuera del esquema de tokens estructurales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-Pulse-10M-ONNX
- Dataset referenciado: `Chargezen/AgentSOCBench-2027` (no se ha localizado URL directa en la informacion proporcionada)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
