# compustar/highlighter-en-v1

## Resumen

El modelo `compustar/highlighter-en-v1` es un extractor de spans condicionado por consulta (query-conditioned span extraction), disenado especificamente para tareas de generacion aumentada por recuperacion (RAG). Dado un par pregunta-documento, el modelo devuelve, para cada token del documento, una probabilidad de que forme parte de la respuesta, ademas de una senal global de "answerability" que indica si el documento contiene o no la respuesta. Lo desarrolla el usuario compustar y se distribuye bajo licencia MIT.

Se construye sobre `jhu-clsp/mmBERT-small`, un modelo encoder de la familia mmBERT, y se exporta a ONNX para ejecutarse integramente en el navegador mediante `onnxruntime-web`, sin necesidad de servidor ni de subir datos. Esta orientacion a cliente hace que sea relevante para aplicaciones de busqueda documental y RAG con requisitos de privacidad, ya que el documento nunca abandona el dispositivo del usuario.

La variante `en` esta entrenada sobre el conjunto D3 (130.700 consultas, 43.000 articulos, mas de 11 idiomas, con negativos de mismo articulo) y aplica una poda de vocabulario BPE de 256.000 a 189.274 tokens sin perdida para ingles y alfabeto latino. El resultado es un modelo compacto (117,8 MB en INT8) con una F1 por token de 0,9673 en la exportacion INT8, pensado para despliegue en navegador con latencia de cientos de milisegundos por contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con cabeceras de token y clasificacion |
| Parametros totales | no disponible (repo de 0,3 GB; modelo INT8 de 117,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens maximos en la secuencia formateada |
| Tipos de cuantizacion | INT8 (WASM), Q4 MatMulNBits (WebGPU), FP32 (referencia ONNX) |
| Idiomas soportados | Ingles (variante `en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), tokenizer en JSON |
| Modelo base | jhu-clsp/mmBERT-small |
| Vocabulario | BPE podado a 189.274 tokens (desde 256.000) |
| Salidas | `token_logits` (B, L) y `cls_logits` (B,) |
| Formato de secuencia | `[BOS=2] + q_ids (<=120) + [EOS=1] + ctx_ids + [EOS=1]` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/mmBERT-small`, con dos cabeceras: una de clasificacion por token que produce la probabilidad de que cada token del documento pertenezca a un span de respuesta, y otra de clasificacion a nivel de secuencia que estima la answerability del par pregunta-documento. La secuencia de entrada sigue un formato fijo con tokens especiales BOS y EOS delimitando la consulta y el contexto, con la consulta limitada a 120 tokens y la secuencia total a 8192.

El entrenamiento se realizo sobre el conjunto D3, compuesto por 130.700 consultas y 43.000 articulos en mas de 11 idiomas, con negativos de mismo articulo (pares donde la consulta y el documento pertenecen al mismo articulo pero no contienen la respuesta), lo que ensena al modelo a discriminar entre documentos tematicamente proximos. La innovacion tecnica principal es la poda de vocabulario BPE de 256.000 a 189.274 tokens, descrita como sin perdida para ingles y alfabeto latino, que reduce el tamano del modelo y mejora la precision en navegador. No se detalla en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Extraccion de spans condicionada por consulta: marca las porciones del documento que responden a la pregunta.
- Clasificacion de answerability: indica si el documento contiene o no la respuesta.
- Ejecucion integra en navegador mediante `onnxruntime-web` (WASM y WebGPU), sin servidor.
- Soporte de post-procesado por frases: `sentence_boundary_ids.json` permite ajustar los spans a limites de frase.
- Umbrales de referencia incluidos en `web_meta.json` para el pipeline de decision.
- Capacidad multilingue limitada: la variante `en` esta pensada para ingles; para otros idiomas existe `highlighter-multilingual-v1`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es un componente de extraccion, no un LLM generativo.

## Casos de uso

- RAG en navegador con privacidad: el documento se procesa localmente en el cliente, de modo que el texto sensible no se envia a ningun servidor; el modelo resalta el pasaje exacto que responde a la consulta del usuario.
- Resaltado de respuestas en buscadores documentales: dado un resultado de busqueda y una pregunta, se marcan las frases relevantes para que el usuario localice la respuesta sin leer el documento entero.
- Verificacion de grounding en asistentes: antes de mostrar una respuesta generada, el modelo comprueba si el contexto recuperado contiene realmente la respuesta (gate de answerability) y resalta la evidencia.
- Filtrado de contexto para pipelines RAG: se usa como etapa de preprocesado que recorta el documento a los spans relevantes antes de pasarlo a un LLM, reduciendo el numero de tokens enviados.
- Extension de navegador o aplicacion web offline: al ejecutarse con `onnxruntime-web`, puede integrarse en una extension que resalte respuestas en paginas o PDFs sin backend.
- Anotacion asistida de datasets: el modelo propone spans de respuesta sobre pares pregunta-documento para acelerar el etiquetado humano en la construccion de conjuntos de evaluacion de RAG.
- Control de calidad de recuperacion: la senal de answerability permite detectar recuperaciones fallidas (documento recuperado que no contiene la respuesta) y activar una nueva busqueda.

## Benchmarks y rendimiento

Datos de paridad y latencia publicados en la model card (CPU, exportaciones compatibles con onnxruntime-web):

| Metrica | PyTorch | ONNX FP32 | ONNX INT8 | ONNX WebGPU Q4 |
|---|---|---|---|---|
| F1 por token | 0,9821 | 0,9821 | 0,9673 | 0,8921 |
| Latencia (ms por contexto) | 798,0 | 668,1 | 378,4 | 679,0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; estos no aplican a un modelo de extraccion de spans.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de navegador; en servidor, el modelo INT8 ocupa 117,8 MB y el Q4 WebGPU 169,5 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para la variante Q4; la variante INT8 funciona en CPU via WASM.
- Cabe en GPU consumer: si, con margen amplio (menos de 200 MB de pesos).
- Opciones de despliegue: `onnxruntime-web` (WASM o WebGPU) en navegador; ONNX Runtime en servidor; compatible con `@huggingface/transformers` para el tokenizer.
- Latencia: 378,4 ms por contexto en INT8/WASM y 679,0 ms en Q4/WebGPU segun la model card; el throughput no se especifica.
- Advertencia de emparejamiento: el modelo INT8 solo funciona con el proveedor WASM y el Q4 solo con WebGPU; en onnxruntime-web 1.21.0 los operadores INT8 en WebGPU producen logits corruptos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| compustar/highlighter-en-v1 | no disponible (117,8 MB INT8) | 8192 tokens | Extraccion de spans condicionada por consulta | MIT | Navegador (ONNX) |
| compustar/highlighter-multilingual-v1 | no disponible | no disponible | Extraccion de spans multilingue | MIT (segun repo del autor) | Navegador (ONNX) |
| Modelos de QA extractiva tipo BERT (p. ej. SQuAD) | 100-300 M tipico | 512 tokens tipico | QA extractiva clasica | variable | Servidor |

La comparativa con modelos de QA extractiva genericos es orientativa: el highlighter esta especializado en resaltado multi-span y answerability para RAG, no en devolver una unica respuesta corta. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente para ingles; para documentos en otros idiomas debe usarse la variante multilingue.
- La ventana de contexto es de 8192 tokens en la secuencia formateada, con la consulta limitada a 120 tokens; documentos mas largos deben truncarse o dividirse.
- La variante Q4/WebGPU pierde precision de forma notable (F1 0,8921 frente a 0,9673 en INT8), por lo que no es recomendable para produccion si se necesita maxima calidad.
- El emparejamiento incorrecto de proveedor de ejecucion (INT8 en WebGPU) produce logits invalidos sin aviso; hay que respetar la configuracion documentada.
- Riesgo de alucinacion estructural bajo, ya que el modelo solo selecciona spans del documento y no genera texto; el riesgo se traslada a falsos positivos de resaltado y a errores del gate de answerability.
- No se han publicado analisis de sesgos en la informacion disponible.
- Uso comercial permitido por la licencia MIT, sin restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; su madurez en produccion no esta validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compustar/highlighter-en-v1
- Variante multilingue: https://huggingface.co/compustar/highlighter-multilingual-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Demo en navegador: https://compustar-highlighter-journey.static.hf.space/#/playground
- Documentacion de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Repositorio de ONNX Runtime: https://github.com/microsoft/onnxruntime
