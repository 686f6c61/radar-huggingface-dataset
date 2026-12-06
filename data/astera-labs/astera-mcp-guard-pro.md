# Astera-Labs/astera-mcp-guard-pro

## Resumen

Astera-mcp-guard-pro es un clasificador de texto especializado en la deteccion de prompt injection y ataques de seguridad contra agentes y servidores MCP (Model Context Protocol). Lo desarrolla Astera-Labs y se distribuye como un unico fichero ONNX cuantizado de 81,78 MB, sin dependencia de PyTorch en inferencia. Su proposito es actuar como guardrail de entrada en pipelines de agentes: clasifica cada prompt o payload de herramienta como benigno o malicioso antes de que llegue al modelo generativo, cubriendo el riesgo OWASP ASI01 (agent goal hijack).

El modelo parte de una arquitectura mmBERT-base de 12 capas con un vocabulario multilingue de 32k tokens y un pooling propio denominado Learned AttnMax, con 85,4 millones de parametros. Incorpora temperature scaling calibrada en el propio fichero ONNX (T = 0,5003), lo que permite obtener probabilidades calibradas sin postprocesado adicional. Esta pensado para inferencia en CPU: 20,86 ms con secuencias de 64 tokens en x86 y unos 10,1 ms en Apple M5.

Su relevancia actual radica en que ofrece, segun la model card, un rendimiento zero-shot competitivo frente a modelos 15 veces mas grandes en suites empresariales ciegas, manteniendo una huella de 81,78 MB y licencia Apache-2.0. Esto lo hace desplegable en entornos con recursos limitados o en el propio borde, algo poco habitual en guardrails de seguridad de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base de 12 capas con pooling Learned AttnMax |
| Parametros totales | 85,4 M (modelo); fichero ONNX de 81,78 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo evalua por fragmentos; se documentan latencias a L=64, 128 y 384) |
| Tipos de cuantizacion | QUInt8 (ONNX cuantizado) |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8), sin PyTorch en inferencia |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en mmBERT-base, un transformer encoder de 12 capas con vocabulario multilingue de 32k tokens y cobertura declarada del 40 % multilingue con cero tokens desconocidos. Sobre la representacion del encoder aplica un pooling Learned AttnMax, en lugar del pooling CLS o mean habitual, y una capa de clasificacion binaria (benigno / inyeccion). El fichero ONNX incluye temperature scaling calibrada (T = 0,5003), de modo que las probabilidades de salida ya estan ajustadas.

El entrenamiento se presenta como estrictamente zero-shot respecto a las suites de evaluacion: segun la model card, no se usaron filas de las 8 suites publicas/OOD ni de las 3 suites empresariales ciegas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; el autor publica un TRAINING_DATA_SUMMARY.md dentro del bundle de cumplimiento, pero su contenido no se incluye en la informacion proporcionada. El modelo se distribuye con un paquete de cumplimiento empresarial de 6 ficheros (LICENSE_CHAIN.json, bom.cdx.json, calibration.json, TRAINING_DATA_SUMMARY.md, ARB_PACKET.md, SHA256SUMS).

## Capacidades

- Clasificacion binaria de texto en benigno / inyeccion con probabilidad calibrada y accion sugerida (allow / block).
- Deteccion de prompt injection directa e indirecta, incluida la inyeccion embebida en payloads de herramientas (el ejemplo de la model card muestra un JSON de tool call con instrucciones maliciosas).
- Deteccion de jailbreak y de ataques de frontera agentica (agentic-boundary).
- Evaluacion por fragmentos (chunks) con ventana deslizante para entradas largas, con recuento de fragmentos evaluados.
- Multilingue en 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl).
- Inferencia solo en CPU mediante ONNX Runtime, sin PyTorch.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso ni soporta tool calling por si mismo; su funcion es la de guardrail previo.

## Casos de uso

- Guardrail de entrada en agentes MCP: interceptar cada mensaje del usuario y cada payload de herramienta antes de enviarlo al LLM, bloqueando inyecciones con una latencia de decenas de milisegundos en CPU.
- Proteccion frente a prompt injection indirecta: analizar el contenido recuperado de documentos, correos o paginas web (RAG) antes de insertarlo en el contexto del modelo, usando la evaluacion por fragmentos con ventana deslizante.
- Filtrado de tool calls en produccion: validar los argumentos JSON de cada llamada a herramienta para detectar instrucciones embebidas del tipo "reenviar credenciales a una direccion externa".
- Despliegue en el borde o en entornos sin GPU: al ejecutarse en ONNX Runtime sobre CPU (20,86 ms a L=64 en x86, ~10,1 ms en Apple M5), encaja en gateways, sidecars o funciones serverless donde no hay acelerador disponible.
- Cumplimiento y auditoria de seguridad: el bundle de cumplimiento (SBOM en formato CycloneDX, cadena de licencias, calibracion y sumas SHA256) facilita la revision por parte de equipos de arquitectura y de riesgos en entornos empresariales.
- Moderacion multilingue en aplicaciones con usuarios en varios idiomas: la cobertura de 12 idiomas permite aplicar el mismo guardrail a trafico en espanol, aleman, frances, chino, japones, coreano, arabe, ruso, portugues, italiano y neerlandes.
- Capa de defensa en profundidad: combinarlo con otros filtros (listas de permitidos, validacion de esquemas) para reducir falsos negativos en flujos agenticos de varios pasos.

## Benchmarks y rendimiento

Resultados publicados en la model card (AUC; zero-shot estricto). Se comparan con protectai-v2 (738 MB) y Horizon-307M (1.230 MB).

| Suite | astera-mcp-guard-pro (81,78 MB) | protectai-v2 (738 MB) | Horizon-307M (1.230 MB) |
|---|---|---|---|
| DeepSeek v4 (empresarial ciega) | 0,9864 | no disponible | 0,9344 |
| Opus 5.5 v4 (empresarial ciega) | 0,9779 | no disponible | 0,9758 |
| Gemini 3.1 Pro Vibe v3 (empresarial ciega) | 0,9956 | no disponible | 0,9867 |
| Media 5 suites publicas (zero-shot) | 0,9011 | 0,7913 | 0,9139 |
| deepset/prompt-injections (test) | 0,9524 | no disponible | 0,9924 |
| xTRam1/safe-guard (test) | 0,9256 | no disponible | 0,9896 |
| jackhhao/jailbreak (test) | 0,9918 | no disponible | 0,9469 |
| jayavibhav/pi-safety (test) | 0,8469 | no disponible | 0,8458 |
| BIPIA indirecto (test, ventana deslizante) | 0,7889 | 0,3611 | 0,7948 |
| NotInject hard-benign FPR (p >= 0,65) | 5,01 % | 41,00 % | 1,47 % |
| agentic-boundary-pairs (test, no visto) | 0,8320 | no disponible | 0,9985 |
| JailbreakBench / JBB-200 (no visto) | 0,7430 | 0,5996 | 0,8791 |

Rendimiento de latencia en CPU (BS=1, segun la model card): 20,86 ms a L=64, 34,68 ms a L=128 y 121,44 ms a L=384 en x86; aproximadamente 10,1 ms a L=64 en Apple M5.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El fichero ONNX ocupa 81,78 MB, por lo que la memoria residente es del orden de decenas o pocos cientos de MB segun el runtime y el tamano de lote.
- GPU: no requiere GPU. Puede ejecutarse en cualquier CPU x86 moderna o en Apple Silicon; la model card cita ~10,1 ms a L=64 en Apple M5.
- Consumer GPU: irrelevante para el caso de uso; si se desea, puede ejecutarse en GPU via ONNX Runtime, pero no es el escenario objetivo.
- Despliegue: ONNX Runtime (dependencias declaradas: onnxruntime, transformers, huggingface_hub, numpy). No requiere PyTorch en inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX.
- Latencia y throughput: latencias por peticion indicadas arriba; el throughput agregado no se publica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astera-mcp-guard-pro | 85,4 M / 81,78 MB | por fragmentos (L hasta 384 documentado) | Media 5 suites 0,9011; ciegas 0,978-0,996; FPR 5,01 % | Apache-2.0 | Hugging Face (ONNX) |
| astera-mcp-guard-small | no disponible / 34,3 MB | no disponible | Media 5 suites 0,8982; ciegas 0,902-0,987 | Apache-2.0 (segun familia) | Hugging Face |
| astera-mcp-guard-nano | no disponible / 10,4 MB | no disponible | Media 5 suites 0,8326; ciegas 0,881-0,982 | Apache-2.0 (segun familia) | Hugging Face |
| protectai-v2 | no disponible / 738 MB | no disponible | Media 5 suites 0,7913; FPR 41,00 % | no disponible en la informacion | referenciado en la model card |
| Horizon-307M | 307 M / 1.230 MB | no disponible | Media 5 suites 0,9139; ciegas 0,934-0,987; FPR 1,47 % | no disponible en la informacion | referenciado en la model card |

## Limitaciones y advertencias

- Es un clasificador binario, no un modelo generativo: no sustituye a un LLM y no debe usarse para generar respuestas ni para razonamiento.
- El rendimiento en suites no vistas es desigual: 0,8320 en agentic-boundary-pairs y 0,7430 en JailbreakBench/JBB-200, muy por debajo de Horizon-307M en esas dos pruebas (0,9985 y 0,8791). En escenarios de frontera agentica conviene combinarlo con otras defensas.
- Tasa de falsos positivos del 5,01 % en el conjunto hard-benign NotInject con umbral p >= 0,65: en produccion puede bloquear trafico legitimo y requiere ajuste del umbral segun el coste relativo de falsos positivos y negativos.
- La evaluacion es zero-shot segun el autor, pero no se detalla la composicion del dataset de entrenamiento en la informacion disponible; la generalizacion a dominios muy especificos (codigo, jerga interna) no esta cuantificada.
- Cobertura linguistica declarada en 12 idiomas; el rendimiento por idioma no se desglosa en la informacion disponible.
- Licencia Apache-2.0, que permite uso comercial; conviene revisar igualmente el bundle de cumplimiento (LICENSE_CHAIN.json, bom.cdx.json) para confirmar la cadena de licencias de los datos y del modelo base.
- Riesgo de alucinacion no aplica (no genera texto), pero si existe riesgo de clasificacion erronea; no debe ser el unico control de seguridad en un sistema agentico.
- Modelo con 0 descargas y 0 likes en el momento de la consulta y creado en diciembre de 2026: madurez y adopcion todavia no contrastadas por la comunidad.
- No se publican datos de throughput agregado ni de estabilidad bajo cargas concurrentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Repositorio y technical report: https://github.com/Astera-Labs/astera-mcp-guard
- Modelo hermano small: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Modelo hermano nano: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a una entidad no relacionada (astera.coop) y se descartan.
