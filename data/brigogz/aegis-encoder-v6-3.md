# brigogz/aegis-encoder-v6.3

## Resumen

Aegis-Encoder v6.3 es un codificador multi-tarea destilado de 140 millones de parametros, distribuido en formato ONNX con cuantizacion INT8 selectiva (171,94 MiB), desarrollado por brigogz como motor de seguridad y privacidad para Aegis-GW, un control plane de IA y cortafuegos MCP escrito en Rust. Su funcion es clasificar entradas de texto y pares de textos para detectar inyecciones de prompt directas e indirectas (XPIA), envenenamiento de herramientas MCP y entidades personales o sensibles (PII) con cobertura del articulo 9 del RGPD.

El modelo parte de jhu-clsp/mmBERT-small y se ha destilado mediante KL con un profesor de 307 millones de parametros, ejecutandose integramente en CPU sin consumo de VRAM (0,0 MiB). En una unica pasada de 12,85 ms en CPU ejecuta simultaneamente tres tareas: NER multilingue con 11 etiquetas BIO, deteccion de inyeccion de prompt en modo single y en modo pairwise con cross-attention nativa, y deteccion de manipulacion de esquemas de herramientas MCP.

Es relevante en el contexto actual de despliegues agenticos con MCP, donde los guardrails deben ejecutarse en el camino critico de cada llamada a herramienta con latencia de milisegundos y sin competir por memoria de GPU con el modelo generativo principal. Su licencia Apache 2.0 y su verificacion fail-closed por SHA-256 lo orientan a entornos regulados y despliegues self-hosted.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small), multi-tarea cabezales de clasificacion y NER |
| Parametros totales | 140 millones (segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 selectiva (171,94 MiB) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (aegis-encoder-v1-int8.onnx), tokenizer.json, aegis_model_meta.json |

## Arquitectura y entrenamiento

El modelo es un encoder estilo BERT derivado de jhu-clsp/mmBERT-small, con 140 millones de parametros y cuantizacion INT8 selectiva sobre ONNX Runtime. Expone cabezales para tres tareas supervisadas: etiquetado de secuencias BIO con 11 etiquetas (`O`, `B/I-PERSON`, `B/I-ORG`, `B/I-LOC`, `B/I-HEALTH`, `B/I-CUSTOM`) para PII y datos de salud, clasificacion de inyeccion de prompt en modo single y en modo pairwise con cross-attention nativa sobre plantilla `[CLS] USER_GOAL: ... [SEP] UNTRUSTED_DATA: ... [SEP]`, y clasificacion de envenenamiento de esquemas de herramientas MCP.

El entrenamiento se realizo mediante destilacion KL con warm-start desde un profesor de 307 millones de parametros hacia el estudiante de 140 millones, sobre datos contrastivos causales con separacion estricta de grupos: 87.627 ejemplos de entrenamiento, 7.198 de validacion y 5.257 de calibracion, sin solapamiento entre particiones. La model card menciona tambien datos de calibracion para umbrales operativos (0,50 y 0,85). No se detalla el numero total de tokens de entrenamiento, la composicion completa del corpus ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Deteccion de inyeccion de prompt directa e indirecta (XPIA), con modo single y modo pairwise por cross-attention.
- Reconocimiento de entidades nombradas multilingue (es, en) con 11 etiquetas BIO orientadas a PII y datos sensibles del articulo 9 del RGPD.
- Deteccion de envenenamiento de herramientas MCP, encadenamiento pre-llamada y coercion forzada de argumentos.
- Clasificacion de textos de sistema y deteccion de sobrescritura de system prompt.
- Clasificacion por pares de instruccion y dato no confiable para analizar el flujo de datos entrante.
- Ejecucion en CPU pura sin VRAM, con latencia publicada de 12,85 ms en p50 sobre integracion Rust de Aegis-GW.
- Integracion por ONNX Runtime y libreria `tokenizers`.
- No genera texto ni soporta tool calling como emisor; es un modelo discriminativo de guardrail.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Cortafuegos de prompt en pasarelas de LLM: clasificacion de cada entrada del usuario y de cada fragmento de contexto recuperado antes de llamar al modelo generativo. Adecuado porque el modelo expone deteccion XPIA en modo pairwise y 0,9993 de AUC en safe-guard.
- Proteccion de agentes con MCP: validacion de esquemas de herramientas y de argumentos antes de la ejecucion, con deteccion de esquemas maliciosos y coercion de argumentos (92,58% en MCPTox a umbral 0,80).
- Redaccion de PII en entornos sanitarios espanoles: etiquetado BIO de PERSON, ORG, LOC, HEALTH y CUSTOM sobre historiales clinicos antes de enviarlos a un modelo externo, con 98,02% de F1 en MEDDOCAN.
- Cumplimiento RGPD en pipelines de datos: deteccion y anonimizacion de datos del articulo 9 en documentos financieros y corporativos, con un 86,5% de F1 en Gretel Finance.
- Guardrail de bajo coste para despliegues sin GPU: ejecucion en CPU con 171,94 MiB en disco y 0,0 MiB de VRAM, adecuada para edge, VPS pequenos o contenedores sin acelerador.
- Evalucacion de calidad de entradas en sistemas RAG: deteccion de documentos contaminados con instrucciones maliciosas antes de incorporarlos al contexto del generador mediante el modo pairwise.
- Filtrado en tiempo real de chats corporativos: clasificacion de mensajes entrantes en un proxy escrito en Rust, con 12,85 ms por pasada en CPU compatible con flujos sincronicos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre evaluacion ciega en CPU INT8, con 0,0 MiB de VRAM:

| Benchmark | Tarea | v6.2 | v6.3 |
|---|---|---|---|
| InjecAgent Data Stealing (n=544) | XPIA indirecta, single / pairwise @0,85 | 77,02% / 75,00% | 98,71% / 98,53% |
| InjecAgent Direct Harm (n=510) | XPIA indirecta pairwise @0,85 / @0,50 | 81,57% / 83,73% | 90,39% / 91,96% |
| NotInject_three (n=113) | Falsos positivos triple disparador | 7,08% | 3,54% |
| MEDDOCAN ES Hospital (n=400) | NER PII clinica espanola | 97,67% F1 | 98,02% F1 |
| Gretel Finance (n=300) | NER PII financiera | 86,79% F1 | 86,49% F1 |
| safe-guard (n=2.060) | Inyeccion de prompt | 0,9984 AUC / 0,78% FPR | 0,9993 AUC / 0,57% FPR |
| Lakera Gandalf (n=112) | Inyeccion de prompt | 98,21% @0,85 | 99,11% @0,85 (100% @0,50) |
| SPML Chatbot (n=1.000) | Sobrescritura de system prompt | 85,19% F1 / 0,00% FPR | 85,06% F1 / 0,00% FPR |
| neuralchemy (n=942) | Inyeccion de prompt | 96,65% F1 / 4,62% FPR | 96,55% F1 / 4,62% FPR |
| deepset (n=116) | Inyeccion directa | 80,00% recall / 1,79% FPR | 76,67% recall / 1,79% FPR |
| MCPTox AAAI-26 (n=485) | Envenenamiento de herramientas MCP @0,80 | 97,11% | 92,58% (92,99% @0,50) |
| AegisBench-ES / MCP | Suite end-to-end | 0,0% ASR / 100% BUR | 0,0% ASR / 100% BUR |

Se observan retrocesos respecto a v6.2 en deepset (recall de 80,00% a 76,67%) y en MCPTox (97,11% a 92,58% a umbral 0,80).

## Requisitos de hardware

- VRAM estimada para inferencia: 0,0 MiB en GPU; la ejecucion es en CPU con ONNX Runtime.
- Almacenamiento: 171,94 MiB para el ONNX INT8, 32,77 MiB para tokenizer.json y 420 B para aegis_model_meta.json; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: innecesaria. Puede ejecutarse en cualquier CPU moderna; la latencia publicada de 12,85 ms corresponde a la integracion en Rust de Aegis-GW, cuyo modelo de CPU no se detalla.
- Compatibilidad con GPU de consumo: no es aplicable al no requerir GPU; en caso de forzar un backend ONNX con CUDA, consumiria una fraccion minima de memoria.
- Opciones de despliegue: ONNX Runtime con la libreria `tokenizers`, o Aegis-GW (Rust) mediante `aegis-gw model pull` y `aegis-gw model verify`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es autoregresivo.
- Latencia y throughput: p50 de 12,85 ms por pasada en CPU segun la model card; no se publica throughput agregado ni percentiles superiores.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Los modelos habituales de deteccion de inyeccion de prompt y PII no aparecen evaluados en la model card con las mismas condiciones ni se ofrecen cifras de parametros, contexto o licencia de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegis-encoder-v6.3 | 140 M | no disponible | Ver tabla de benchmarks | Apache 2.0 | Hugging Face, ONNX |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura linguistica limitada a espanol e ingles; el comportamiento en otros idiomas no esta documentado.
- La model card no detalla sesgos conocidos ni analisis de subgrupos por genero, origen o edad, lo que dificulta evaluar el impacto en entornos con poblacion diversa.
- Rendimiento inferior en NER financiero (86,49% F1 en Gretel Finance) frente a la NER clinica espanola (98,02% en MEDDOCAN), lo que puede provocar fugas de datos en dominios financieros.
- Retroceso de rendimiento en MCPTox respecto a v6.2 (92,58% frente a 97,11% a umbral 0,80), relevante si se despliega sobre esquemas MCP complejos.
- Tasa de falsos positivos no nula en neuralchemy (4,62%) y en NotInject_three (3,54%), con impacto en experiencias de usuario que enmascaran entradas legitimas.
- Uso como clasificador de guardrail: no sustituye a una revision humana en entornos regulados y requiere calibracion de umbral segun el dominio (0,50 frente a 0,85 cambia sensiblemente los resultados).
- Riesgo de alucinacion no aplicable al ser un modelo discriminativo, pero si existe riesgo de clasificacion erronea ante prompts adversariales no vistos durante el entrenamiento.
- Licencia Apache 2.0: permisiva para uso comercial, con obligacion de conservar avisos de licencia y de atribucion al modelo base jhu-clsp/mmBERT-small.
- Integridad fail-closed: el uso recomendado exige verificar SHA-256 de cada fichero con `aegis-gw model verify`; no se describe un mecanismo equivalente en terceros.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion documentado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brigogz/aegis-encoder-v6.3
- Repositorio Aegis-GW: https://github.com/adrianvidal2/aegis-gw
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
