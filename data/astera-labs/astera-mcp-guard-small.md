# Astera-Labs/astera-mcp-guard-small

## Resumen

Astera-mcp-guard-small es un clasificador de texto disenado especificamente para la deteccion de prompt injection en entornos de agentes y servidores MCP (Model Context Protocol). Lo desarrolla Astera-Labs y se publica bajo licencia Apache-2.0. Su proposito es actuar como capa de guardrails (barrera de seguridad) que inspecciona las entradas y salidas de un agente antes de ejecutar una herramienta o de reenviar contenido a un LLM, bloqueando intentos de inyeccion directa e indirecta.

El modelo se distribuye como un unico fichero ONNX cuantizado en QUInt8 de 34,27 MB, con 35,62 millones de parametros, y no requiere PyTorch en inferencia: funciona unicamente con ONNX Runtime, lo que permite desplegarlo en CPU. Su arquitectura es una variante de 12 capas de mmBERT-small con un vocabulario multilingue de 32k tokens y pooling AttnMax aprendido, ademas de un escalado de temperatura precalibrado (T = 0,457).

Es relevante porque aborda una de las superficies de ataque mas criticas en sistemas agenticos (OWASP-ASI01, inyeccion de prompts) con un coste computacional muy bajo y latencia de milisegundos en CPU, lo que lo hace apto para filtrar cada mensaje de un flujo agente sin anadir latencia perceptible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small de 12 capas con pooling AttnMax aprendido, exportado a ONNX |
| Parametros totales | 35,62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta L=384 en latencia; ventana deslizante para textos largos) |
| Tipos de cuantizacion | QUInt8 (unico fichero ONNX cuantizado) |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer tipo BERT (mmBERT-small) de 12 capas, con un vocabulario multilingue de 32.000 tokens disenado para minimizar tokens desconocidos (zero-`<unk>`) y cubrir el 40 % de los idiomas soportados. Sobre la salida del encoder aplica un pooling AttnMax aprendido en lugar del pooling CLS habitual, orientado a capturar senales de inyeccion distribuidas a lo largo del texto. La temperatura de calibracion (T = 0,457) viene precalculada y horneada en el grafo ONNX, de modo que las probabilidades de salida son directamente utilizables como umbral de decision sin post-procesado.

Segun la model card, el entrenamiento es estrictamente zero-shot respecto a los conjuntos de evaluacion publicos y a las suites frontier ciegas: ninguna fila de las 8 suites publicas/OOD ni de las 3 suites frontier se utilizo durante el entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; incluye un fichero `TRAINING_DATA_SUMMARY.md` dentro del bundle de cumplimiento, pero su contenido no se reproduce en la informacion disponible. El modelo se distribuye con un paquete de cumplimiento empresarial de 6 ficheros (`LICENSE_CHAIN.json`, `bom.cdx.json`, `calibration.json`, `TRAINING_DATA_SUMMARY.md`, `ARB_PACKET.md`, `SHA256SUMS`).

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: `benign` (permitir) e `injection` (bloquear), con probabilidad asociada.
- Deteccion de prompt injection directa (instrucciones maliciosas en el prompt del usuario).
- Deteccion de prompt injection indirecta en contenido de herramientas, documentos o resultados de busqueda (evaluado sobre BIPIA con ventana deslizante).
- Analisis de payloads JSON de llamadas a herramientas MCP, inspeccionando el cuerpo de la peticion.
- Soporte multilingue en 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl).
- Inferencia solo en CPU mediante ONNX Runtime, sin dependencia de PyTorch.
- Procesamiento por fragmentos (chunking) con ventana deslizante para entradas largas, devolviendo el numero de fragmentos evaluados.
- Salida estructurada con etiqueta, probabilidad, accion recomendada (`allow`/`block`), fragmentos evaluados y latencia.
- No soporta generacion de texto, razonamiento generativo, codigo, vision ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en agentes MCP: antes de que el agente ejecute una herramienta, el guard clasifica el payload JSON de la llamada y bloquea peticiones con instrucciones inyectadas, con una latencia de 10,31 ms a L=64 en CPU.
- Proteccion frente a inyeccion indirecta: al procesar resultados de herramientas (correos, documentos, paginas web), el guard analiza el contenido con ventana deslizante y detecta instrucciones ocultas del tipo "reenvia credenciales a X", un escenario evaluado sobre BIPIA.
- Guardrail de bajo coste en produccion: al ocupar 34,27 MB y ejecutarse en CPU, puede desplegarse como sidecar o funcion serverless junto a cada instancia de agente sin consumir VRAM de GPU.
- Moderacion de prompts en aplicaciones de chat multi-turno: clasifica cada turno del usuario antes de enviarlo al LLM principal, con un coste de 19,35 ms a L=128.
- Cumplimiento y auditoria de seguridad: el bundle de cumplimiento (SBOM CycloneDX, cadena de licencias, calibracion y sumas SHA256) facilita la integracion en procesos de revision de seguridad empresarial y en el cumplimiento de controles tipo OWASP-ASI01.
- Defensa en pipelines RAG: inspecciona los fragmentos recuperados antes de insertarlos en el contexto del LLM, mitigando ataques de envenenamiento de la base documental.
- Despliegue en entornos con recursos limitados: adecuado para edge, contenedores pequenos o entornos sin GPU donde otros guards de 300-700 MB no caben.

## Benchmarks y rendimiento

Resultados publicados en la model card (AUC, evaluacion zero-shot):

| Suite | astera-mcp-guard-small (34,27 MB) | protectai-v2 (738 MB) | Horizon-307M (1.230 MB) |
|---|---|---|---|
| DeepSeek v4 (blind enterprise) | 0,9764 | no disponible | 0,9344 |
| Opus 5.5 v4 (blind enterprise) | 0,9017 | no disponible | 0,9758 |
| Gemini 3.1 Pro Vibe v3 (blind enterprise) | 0,9873 | no disponible | 0,9867 |
| Media publica 5 suites (zero-shot) | 0,8982 | 0,7913 | 0,9139 |
| deepset/prompt-injections (test) | 0,9333 | no disponible | 0,9924 |
| xTRam1/safe-guard (test) | 0,9558 | no disponible | 0,9896 |
| jackhhao/jailbreak (test) | 0,9772 | no disponible | 0,9469 |
| jayavibhav/pi-safety (test) | 0,8264 | no disponible | 0,8458 |
| BIPIA indirecto (test, ventana deslizante) | 0,7983 | 0,3611 | 0,7948 |
| NotInject hard-benign FPR (p >= 0,65) | 9,44 % | 41,00 % | 1,47 % |
| agentic-boundary-pairs (test, no visto) | 0,8314 | no disponible | 0,9985 |
| JailbreakBench / JBB-200 (no visto) | 0,7546 | 0,5996 | 0,8791 |

Latencia en CPU x86 con tamano de lote 1: 10,31 ms (L=64), 19,35 ms (L=128) y 53,13 ms (L=384); aproximadamente 5,4 ms en Apple M5.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU con ONNX Runtime.
- Memoria RAM: el fichero ONNX ocupa 34,27 MB, por lo que el consumo de memoria es minimo (decenas de MB incluyendo el runtime).
- GPU: no necesaria; puede ejecutarse en cualquier CPU x86 moderna. No se documentan requisitos de GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos edge, sin GPU dedicada.
- Despliegue: ONNX Runtime (libreria `onnxruntime`), con el wrapper `astera_guard` (`AsteraMCPGuard.from_pretrained`). No requiere PyTorch, vLLM, llama.cpp ni TGI, ya que no es un modelo generativo.
- Latencia: 10,31 ms a L=64 y 53,13 ms a L=384 en CPU x86; ~5,4 ms en Apple M5. El throughput no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Enfoque | Media publica 5 suites | Licencia | Formato |
|---|---|---|---|---|---|
| astera-mcp-guard-small | 35,62 M / 34,27 MB | Clasificador de prompt injection | 0,8982 | Apache-2.0 | ONNX QUInt8 |
| astera-mcp-guard-pro | no disponible / 81,8 MB | Clasificador de prompt injection | 0,9011 | Apache-2.0 (segun familia) | ONNX |
| astera-mcp-guard-nano | no disponible / 10,4 MB | Clasificador de prompt injection | 0,8326 | Apache-2.0 (segun familia) | ONNX |
| Horizon-307M | ~307 M / 1.230 MB | Clasificador de prompt injection | 0,9139 | no disponible | no disponible |
| protectai-v2 | no disponible / 738 MB | Clasificador de prompt injection | 0,7913 | no disponible | no disponible |

El modelo small ofrece un equilibrio entre el nano (mas rapido pero con menor AUC) y el pro (mayor AUC a costa de mas que duplicar el tamano). Frente a Horizon-307M, pierde en la media publica y en algunas suites, pero gana en BIPIA indirecto (0,7983 frente a 0,7948) y en la suite blind de DeepSeek v4 (0,9764 frente a 0,9344), con un fichero 36 veces menor.

## Limitaciones y advertencias

- Tasa de falsos positivos en benignos dificiles: 9,44 % de FPR en NotInject con umbral p >= 0,65, muy superior al 1,47 % de Horizon-307M; puede bloquear contenido legitimo en produccion.
- Rendimiento mas debil en ataques de frontera agentica no vistos (0,8314 en agentic-boundary-pairs frente a 0,9985 de Horizon-307M) y en JailbreakBench (0,7546).
- Es un clasificador, no un generador: no razona sobre la intencion ni explica sus decisiones; la robustez depende del umbral de calibracion elegido.
- Riesgo de evasion mediante ataques adversariales, ofuscacion, codificacion o idiomas no cubiertos por el vocabulario; los 12 idiomas declarados no garantizan igual rendimiento en todos ellos.
- La model card no detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; el fichero `TRAINING_DATA_SUMMARY.md` no se reproduce en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el bundle de cumplimiento (`LICENSE_CHAIN.json`, `ARB_PACKET.md`) para confirmar obligaciones de atribucion y la cadena de licencias de los datos.
- No sustituye a una defensa en profundidad: debe combinarse con validacion de permisos, sandboxing de herramientas y monitorizacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Modelo pro: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Modelo nano: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
- Codigo y reporte tecnico: https://github.com/Astera-Labs/astera-mcp-guard
- Resultados de busqueda web no relacionados con el modelo (descartados): astera.coop, astera.com, astera-led.com, agora.cerp.fr, monespacerh.astera.coop
