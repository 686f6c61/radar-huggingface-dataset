# acoyfellow/spore-triage

## Resumen

`acoyfellow/spore-triage` es un modelo de clasificacion de texto basado en `answerdotai/ModernBERT-base` (arquitectura encoder-only, ~149,6 M de parametros) afinado por el usuario acoyfellow para una tarea muy concreta: enrutar la causa raiz de fallos en llamadas a herramientas MCP (Model Context Protocol). Clasifica cada fallo en una de cinco categorias: configuracion de usuario, falta de scope OAuth, deriva de especificacion de la API upstream, bug del harness MCP o error del propio modelo.

El modelo se entrena sobre 1.528 documentos contrafactuales emparejados, con separacion estricta por `group_id` y cero solapamientos entre train, validacion y test. El checkpoint v0.1 esta pensado como una prueba de concepto de senal rapida y calibracion (temperatura 1,2605, umbrales a 1 % y 0,1 % de FPR), no como un sistema de produccion endurecido. Su relevancia actual radica en que aborda un problema emergente en pipelines de agentes: distinguir de forma automatica si un fallo de tool calling es culpa del usuario, del proveedor, del harness o del LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only, transformer con atencion de contexto largo) |
| Parametros totales | 149.608.709 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (ModernBERT-base soporta hasta 8.192 tokens; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos en fp16; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de ~149,6 M de parametros con soporte de contexto largo y atencion optimizada para secuencias extensas. Sobre esa base se anade una cabeza de clasificacion de secuencias con cinco clases (`user_config`, `oauth_scope`, `upstream_spec`, `mcp_harness`, `model_mistake`).

El conjunto de entrenamiento consta de 1.528 documentos contrafactuales emparejados (1.102 train, 213 validacion, 213 test), generados de forma sintetica y aumentados con Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). La particion se realiza por `group_id` contrafactual, con verificacion de `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. Se aplica calibracion de temperatura (1,2605) para fijar umbrales operativos a 1 % y 0,1 % de FPR. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo encoder de clasificacion.

## Capacidades

- Clasificacion de texto en cinco clases de causa raiz para fallos de llamadas a herramientas MCP.
- Entrada estructurada de facto: el ejemplo de uso combina bloques `TOOL_CALL`, `ERROR` y `REPORT` en un unico texto.
- Deteccion de errores de configuracion de cuenta o plan (por ejemplo, HTTP 403 con codigo 10023 de Cloudflare Durable Objects en plan gratuito).
- Deteccion de problemas de OAuth y scopes.
- Deteccion de deriva de especificacion upstream (5xx o respuestas divergentes del esquema OpenAPI).
- Deteccion de bugs del harness MCP (caidas de isolate, truncado de JSON, wrappers rotos).
- Deteccion de errores del propio modelo (argumentos invalidos pese a un esquema claro).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutado automatico de incidencias en plataformas de agentes: al recibir un fallo de tool calling, el modelo asigna la categoria en ~17 ms (p50 en Apple Silicon MPS) y dirige el ticket al equipo correspondiente (usuario, seguridad/OAuth, proveedor upstream, plataforma MCP o ingenieria de prompts).
- Monitorizacion de salud de integraciones MCP en produccion: cada error se clasifica en tiempo real para construir metricas por causa raiz y detectar picos de deriva de especificacion upstream antes de que afecten a los usuarios.
- Triaje previo en soporte tecnico: el clasificador etiqueta el fallo antes de que un humano lo lea, reduciendo el tiempo de primera respuesta y evitando escalados erroneos.
- Analisis post-mortem de incidentes en pipelines de agentes: sobre lotes historicos de logs, permite agregar causas raiz y cuantificar que porcentaje de fallos son atribuibles al modelo frente a la infraestructura.
- Control de calidad en evaluaciones de agentes: al ejecutar suites de pruebas con tool calling, el modelo separa los fallos genuinos del LLM de los fallos del entorno, mejorando la fidelidad de las metricas.
- Filtrado previo a sistemas de alerta: con umbrales calibrados a 1 % o 0,1 % de FPR, se puede usar como compuerta para decidir si un error merece alerta automatica o solo registro.
- Clasificacion de feedback de desarrolladores: los informes de errores de integradores se etiquetan automaticamente para priorizar el backlog del equipo MCP.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del dataset | 1.528 documentos (train=1.102, val=213, test=213) |
| Solapamientos train/val/test | exact=0, group=0, near-dup=0 |
| Macro-F1 en test held-out | 1,0000 |
| Accuracy en test held-out | 1,0000 |
| TPR calibrado @ 1 % FPR | 1,0000 (umbral 0,0013688440364368895) |
| TPR calibrado @ 0,1 % FPR | 1,0000 (umbral 0,0013688440364368895) |
| Temperatura de calibracion | 1,2605 |
| Latencia p50 por muestra (Apple Silicon MPS) | 17,0 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |

No se han publicado comparaciones con modelos similares en la informacion disponible. Los valores perfectos (1,0000) deben interpretarse con cautela dado el caracter sintetico y contrafactual del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB en fp16 (289 MB de pesos mas activaciones y overhead); menos de 0,5 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en CPU sin problemas.
- Cabe en GPU de consumo: si, en cualquier RTX moderna (incluso GTX 1650), en Apple Silicon via MPS y en CPU.
- Opciones de despliegue: Hugging Face `transformers` (ejemplo oficial), `text-embeddings-inference` de Hugging Face, ONNX Runtime, o exportacion a otros runtimes de clasificacion. No se documenta soporte especifico para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: p50 de 17,0 ms por muestra en Apple Silicon MPS segun el autor; throughput en GPU dedicada no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `acoyfellow/spore-triage` | 149,6 M | no disponible (base ModernBERT hasta 8.192) | Clasificacion de fallos MCP en 5 clases | MIT | Hugging Face |
| `answerdotai/ModernBERT-base` | 149,6 M | 8.192 tokens | Encoder generalista (clasificacion, retrieval) | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-large` | ~395 M | 8.192 tokens | Encoder generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros clasificadores especificos de fallos MCP en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint v0.1 se entrena sobre datos sinteticos y aumentados con Workers AI (~1,2k-1,5k documentos); el propio autor advierte de que para produccion con FPR estricto (0,1 %) hay que ampliar con trafico real y recalibrar sobre al menos 2.000 ejemplos de validacion limpios.
- Las metricas perfectas (Macro-F1 y TPR de 1,0000) en un dataset contrafactual sintetico no garantizan generalizacion a trafico real; es probable sobreajuste al patron de generacion de los datos.
- No hay informacion sobre sesgos ni sobre el idioma de entrenamiento; la model card no documenta idiomas soportados.
- Riesgo de alucinacion bajo en un clasificador, pero la asignacion de clase puede ser erronea ante errores ambiguos o fuera de las cinco categorias definidas.
- La longitud de contexto efectiva en inferencia no esta documentada; el ejemplo oficial trunca a 256 tokens, lo que puede perder informacion en logs largos.
- El modelo no genera texto ni ejecuta acciones: solo clasifica; cualquier uso como router de agentes requiere un componente adicional que actue sobre la prediccion.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo base ModernBERT-base tiene su propia licencia Apache 2.0 que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad; el mantenimiento futuro no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acoyfellow/spore-triage
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
