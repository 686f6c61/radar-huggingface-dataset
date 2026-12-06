# CHAITANYABHARATHGOPU/mcp-guard-classifier-onnx

## Resumen

mcp-guard-classifier-onnx es un clasificador de texto destilado (distilbert) exportado a ONNX, disenado especificamente para la deteccion de ataques de tipo prompt injection y envenenamiento de herramientas (tool poisoning) en el protocolo MCP (Model Context Protocol). Lo desarrolla Chaitanya Bharath Gopu bajo el paraguas de omnigcloud, y su proposito es actuar como una barrera de seguridad determinista y de baja latencia en pasarelas que intermedian entre agentes LLM y servidores MCP.

El modelo resuelve un problema concreto y creciente: los agentes que invocan herramientas externas via MCP son vulnerables a instrucciones maliciosas inyectadas en las descripciones de las herramientas o en los resultados devueltos. Este clasificador etiqueta ese texto antes de que llegue al modelo principal, permitiendo bloquear o sanear la llamada. Su interes radica en que esta pensado para despliegue en Rust puro (mediante los crates `ort` o `candle`) sin dependencia de Python, con una latencia declarada inferior a 2 ms y un consumo de memoria de aproximadamente 8 MB.

La relevancia actual viene de la adopcion acelerada de MCP como estandar de facto para conectar modelos con herramientas, y de la ausencia de mecanismos de seguridad estandarizados en ese ecosistema. El modelo se publica como complemento del kit `mcp-trust-kit`, que ofrece un comando `serve-mcp` para integrar el guard en una pasarela con politica configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo distilbert (destilado de BERT), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`mcp-guard-classifier.onnx`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un clasificador de texto basado en distilbert y distribuido en formato ONNX. Distilbert es una variante destilada de BERT que reduce el numero de capas y parametros manteniendo una fraccion alta del rendimiento del modelo original, lo que explica el objetivo de latencia sub-2 ms y huella de memoria de ~8 MB declarado por el autor. El modelo esta pensado para ejecutarse con los crates de Rust `ort` (bindings a ONNX Runtime) o `candle`, sin necesidad de un runtime de Python.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo). La evaluacion declarada se realiza sobre el dataset `omnigcloud/mcp-tool-poisoning-eval`, orientado a detectar envenenamiento de herramientas MCP. La innovacion tecnica principal no esta en la arquitectura (que es estandar) sino en el empaquetado: un clasificador de seguridad determinista, de muy baja latencia, integrable en pasarelas escritas en Rust y en entornos edge.

## Capacidades

- Clasificacion de texto binaria o multiclase orientada a detectar prompt injection y tool poisoning en el contexto de MCP.
- Etiquetado de descripciones de herramientas y de resultados devueltos por servidores MCP antes de que lleguen al agente.
- Ejecucion determinista en Rust mediante `ort` o `candle`, sin dependencia de Python.
- Integracion en pasarelas MCP a traves del comando `serve-mcp` del kit `mcp-trust-kit`, con politica declarada en `gateway_policy.yaml`.
- Baja latencia (P99 inferior a 2 ms declarada) y huella de memoria reducida (~8 MB), adecuada para despliegue edge.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica; el modelo es un clasificador, no un generador.

## Casos de uso

- Pasarela de seguridad MCP: interceptar cada llamada a herramienta y clasificar la descripcion o los argumentos antes de reenviarlos al agente, bloqueando las que se detecten como envenenadas. Es el caso de uso principal y el que motiva el diseno del modelo.
- Filtrado de resultados de herramientas: clasificar el texto devuelto por un servidor MCP antes de insertarlo en el contexto del LLM, evitando inyecciones indirectas.
- Despliegue edge en Rust: integrar el clasificador en un servicio escrito en Rust con `ort` o `candle` para entornos con restricciones de memoria y latencia, sin runtime de Python.
- Auditoria y registro: etiquetar de forma masiva trazas de conversaciones y llamadas MCP para construir informes de intentos de inyeccion y ajustar politicas.
- Defensa en profundidad en pipelines de agentes: combinar el clasificador con otras comprobaciones (validacion de esquema, allowlists de herramientas) en una capa de seguridad previa al modelo principal.
- Prototipado de politicas de confianza: usar el clasificador como senal en un motor de politicas que decida permitir, sanear o rechazar una llamada segun el umbral configurado en `gateway_policy.yaml`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text classification | mcp-tool-poisoning-eval | F1 | 0,982 |
| Text classification | mcp-tool-poisoning-eval | Latencia (ms) | 1,4 |

Comparativa de runtime declarada por el autor:

| Runtime | Latencia P99 | Huella de memoria |
|---|---|---|
| Rust (`mcp-trust-kit` + ONNX) | < 2 ms | ~8 MB |
| Baseline Python FastAPI | ~42 ms | ~480 MB |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable al tratarse de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano declarado (~8 MB de huella en runtime Rust) cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU o edge. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) es sobradamente suficiente si se desea aceleracion.
- Cabe en GPU consumer: si, con margen amplio; tambien en CPU y en entornos embebidos.
- Opciones de despliegue: ONNX Runtime via `ort` (Rust), `candle` (Rust), y en general cualquier runtime compatible con ONNX. El autor proporciona el comando `mcp-trust-kit serve-mcp --policy gateway_policy.yaml --guard-onnx mcp-guard-classifier.onnx`.
- Latencia y throughput: latencia P99 declarada inferior a 2 ms en Rust; throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, los clasificadores de prompt injection basados en distilbert o modelos pequenos de sentence classification son la categoria natural de comparacion, pero no se aportan datos concretos de alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | F1 (tool poisoning) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcp-guard-classifier-onnx | no disponible | no disponible | 0,982 (declarado) | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de F1 y latencia son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El paper referenciado (`arxiv:2601.00000`) es un placeholder segun la propia model card; no hay publicacion tecnica revisada que respalde los resultados.
- No se detalla la composicion del dataset de entrenamiento ni el numero de ejemplos, lo que impide evaluar la robustez frente a ataques no vistos.
- El modelo es un clasificador, no un generador: no razona ni explica sus decisiones por si mismo; su utilidad depende de como se integre en la politica de la pasarela.
- Idiomas soportados no disponibles; es probable que el rendimiento se degrade en idiomas distintos del ingles, pero no se confirma.
- Riesgo de falsos positivos y negativos en produccion: un umbral mal calibrado puede bloquear llamadas legitimas o dejar pasar inyecciones; se recomienda validar con datos propios.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del kit `mcp-trust-kit` y de la web del autor, que pueden tener terminos distintos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; su madurez y soporte comunitario son limitados.
- No se especifican requisitos de version de ONNX Runtime ni compatibilidad con versiones concretas de `ort` o `candle`.

## Enlaces

- Hugging Face: https://huggingface.co/CHAITANYABHARATHGOPU/mcp-guard-classifier-onnx
- Web del autor: https://omnigcloud.com
- Paper (placeholder): arxiv:2601.00000
- Dataset de evaluacion: omnigcloud/mcp-tool-poisoning-eval (referenciado en la model card)
