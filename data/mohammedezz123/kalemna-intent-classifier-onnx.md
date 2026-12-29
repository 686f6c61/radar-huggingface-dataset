# Mohammedezz123/kalemna-intent-classifier-onnx

## Resumen

Kalemna Intent Classifier (ONNX) es un modelo de clasificacion de intenciones para atencion al cliente, derivado de `distilbert-base-uncased` afinado y exportado a ONNX mediante Optimum. Lo desarrolla Mohammedezz123 como componente del proyecto Kalemna AI Customer Support, una plataforma multiagente construida con LangGraph, FastAPI y vLLM. Su funcion es asignar una consulta en ingles a una de 17 categorias de intencion (seguimiento de pedidos, devoluciones, quejas, saludos, etc.) para enrutar la conversacion dentro del sistema.

El modelo destaca por su despliegue en CPU: la version cuantizada en INT8 ocupa unos 64,2 MB y promedia 1,92 ms por inferencia en CPU, frente a 12,76 ms de la version PyTorch FP32, lo que supone una aceleracion de 6,63x. La version ONNX O2 sin cuantizar ocupa unos 255,5 MB y promedia 5,76 ms. No requiere GPU, lo que lo hace adecuado para clasificacion ligera en produccion o en entornos con recursos limitados.

Es relevante ahora porque demuestra un flujo completo de optimizacion (fine-tuning -> exportacion ONNX O2 -> cuantizacion dinamica INT8 -> runtime CPU) para una tarea acotada de NLP, con numeros medidos de latencia y fidelidad. El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado), tarea de clasificacion de secuencias con 17 clases |
| Parametros totales | No disponible de forma explicita (base `distilbert-base-uncased`, aproximadamente 66 M; el articulo no lo confirma) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso trunca a `max_length=128` tokens |
| Tipos de cuantizacion | FP32 (PyTorch original), ONNX O2 sin cuantizar, INT8 dinamica via Optimum (`model_quantized.onnx`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`model.onnx`, `model_quantized.onnx`); requiere `config.json`, `ort_config.json`, `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `vocab.txt` |

## Arquitectura y entrenamiento

El modelo se basa en `distilbert-base-uncased`, un transformer encoder destilado de BERT, afinado para clasificacion de intenciones en 17 categorias. La combustion se exporta a ONNX en nivel de optimizacion O2 mediante Optimum y se genera ademas una version con cuantizacion dinamica INT8 (`model_quantized.onnx`), que es la que el autor indica como usada en produccion. El runtime es ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.

No se proporcionan detalles sobre el dataset de entrenamiento (numero de ejemplos, composicion, proceso de etiquetado), hiperparametros, ni si se aplico RLHF/DPO. Tampoco se indica el preentrenamiento del modelo base. La unica informacion de evaluacion disponible es un conjunto de casos limite ("Edge-Case Evaluation Set") con resultados de accuracy y fidelidad entre variantes, descritos en la seccion de benchmarks.

## Capacidades

- Clasificacion de texto en una de 17 intenciones de soporte al cliente: `place_order`, `get_invoice`, `track_order`, `get_refund`, `contact_customer_service`, `delivery_options`, `complaint`, `change_shipping_address`, `check_cancellation_fee`, `track_refund`, `delivery_period`, `check_refund_policy`, `change_order`, `cancel_order`, `review`, `greeting`, `needing guidance`.
- Inferencia en CPU sin GPU, con latencia media de 1,92 ms en la variante INT8 (promedio de 100 ejecuciones).
- Ejecucion via ONNX Runtime (`ORTModelForSequenceClassification` de Optimum) con `CPUExecutionProvider`.
- Soporte de tokenizacion estandar con `AutoTokenizer` y truncado/padding configurable (el ejemplo usa `max_length=128`).
- No dispone de tool calling, agentes, generacion de texto, vision, audio ni modo de razonamiento: es un clasificador discriminativo exclusivamente.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Enrutamiento de tickets en soporte al cliente: dado un mensaje del usuario en ingles, el modelo predice la intencion y el orquestador (LangGraph/FastAPI) despacha la conversacion al subagente o flujo correspondiente. Su latencia sub-2 ms en CPU lo hace apto para clasificacion previa en cada turno.
- Preprocesado en pipelines de agentes LLM: antes de invocar un LLM costoso, el clasificador decide si la consulta Tobe trata de un pedido, una devolucion o un saludo, evitando llamadas innecesarias al modelo generativo.
- Despliegue en contenedores sin GPU: al ejecutarse con `CPUExecutionProvider` y pesar 64,2 MB en INT8, cabe en servicios Docker Compose con recursos minimos, como indica el proyecto Kalemna.
- Clasificacion de correos o formularios web: procesar en lote mensajes de clientes para segmentarlos por intencion antes de almacenarlos o asignarlos a colas.
- Sistemas de analitica de conversaciones: etiquetar historicos de chat para construir informes de volumen por tipo de solicitud (quejas, seguimientos, cancelaciones).
- Filtrado y moderacion previa: identificar mensajes de queja o solicitudes criticas (`complaint`, `cancel_order`) para priorizarlos en la cola de atencion.
- Prototipado de chatbots: integracion rapida en aplicaciones de bajo trafico o entornos de desarrollo donde no hay GPU disponible.

## Benchmarks y rendimiento

Resultados de latencia en CPU (promedio de 100 ejecuciones) publicados por el autor:

| Variante | Latencia media | Aceleracion vs PyTorch | Aceleracion vs ONNX O2 |
|---|---|---|---|
| PyTorch (FP32) | 12,76 ms | 1,00x | no aplica |
| `model.onnx` (ONNX O2) | 5,76 ms | 2,22x | 1,00x |
| `model_quantized.onnx` (INT8) | 1,92 ms | 6,63x | 2,99x |

Resultados de precision y fidelidad en el conjunto de casos limite del autor:

| Variante | Accuracy |
|---|---|
| PyTorch (FP32) | 48,9 % |
| `model.onnx` (ONNX O2) | 48,9 % |
| `model_quantized.onnx` (INT8) | 55,6 % (77,8 % de coincidencia con PyTorch) |

No se han publicado resultados en benchmarks estandar (MMLU, GLUE, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el runtime usa `CPUExecutionProvider`.
- Memoria en disco de los pesos: entorno a 64,2 MB para la variante INT8 y 255,5 MB para ONNX O2 sin cuantizar.
- GPU recomendadas: no aplica (ejecucion en CPU). Podria ejecutarse en GPU si se cambia el provider, pero no esta documentado.
- Cabe en cualquier equipamiento consumer, incluidos portatiles sin GPU dedicada, al utilizarse en CPU con una huella de ~64 MB en INT8.
- Opciones de despliegue: ONNX Runtime via `optimum.onnxruntime.ORTModelForSequenceClassification`; descarga con `huggingface-cli`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (vLLM se menciona en el proyecto Kalemna para los modelos generativos, no para este clasificador).
- Latencia: 1,92 ms de media por inferencia en CPU con la variante INT8; 5,76 ms con ONNX O2; 12,76 ms con PyTorch FP32. Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kalemna Intent Classifier (ONNX) | ~66 M (base DistilBERT, no confirmado) | No disponible (ejemplo con `max_length=128`) | 55,6 % accuracy en el conjunto de casos limite del autor; 1,92 ms en CPU (INT8) | No disponible | Hugging Face (Optimum / ONNX) |
| `distilbert-base-uncased` | ~66 M | 512 tokens (segun el modelo base) | No disponible para esta tarea | Apache 2.0 (segun el modelo base) | Hugging Face |
| BERT-base-uncased | ~110 M | 512 tokens | No disponible en la informacion dada | Apache 2.0 (segun el modelo base) | Hugging Face |

La comparativa con alternatives de clasificacion de intenciones especificas no esta disponible en la informacion proporcionada. Los datos de rendimiento del propio modelo corresponden a un conjunto de casos limite interno de solo 48,9-55,6 % de accuracy, por lo que no son comparables con benchmarks publicos de terceros.

## Limitaciones y advertencias

- Licencia no declarada: no se indica permisos de uso comercial, modificacion ni redistribucion; conviene contactar con el autor antes de un despliegue productivo.
- Accuracy baja y contradictoria en el conjunto de evaluacion del autor: 48,9 % en FP32/ONNX O2 y 55,6 % en INT8, con solo un 77,8 % de coincidencia entre las predicciones de PyTorch y la variante INT8. Son numeros insuficientes para un uso critico sin reevaluar sobre un dataset propio.
- El conjunto de evaluacion es de "casos limite" y no se describe su composicion ni tamano, por lo que los resultados pueden no ser representativos.
- Solo soporta ingles (`en`); cualquier consulta en otro idioma puede degradar la clasificacion o producir etiquetas incorrectas.
- Es un clasificador discriminativo de 17 categorias fijas: no puede ampliar categorias ni generar texto sin reentrenar.
- Riesgo de sesgo por el corpus de entrenamiento: no se documenta la composicion del dataset ni estrategias de mitigacion.
- Riesgo de sobreajuste a dominios de soporte al cliente concretos; no se documenta generalizacion a otros dominios.
- La variante INT8 puede introducir divergencias frente a FP32 (77,8 % de agreement); se recomienda validar en produccion y monitorizar cambios de predicciones.
- No se menciona ninguna limitacion de longitud de entrada en la ficha; el ejemplo trunca a 128 tokens, lo que puede descartar informacion de mensajes largos.
- En el proyecto Kalemna se referencia un sistema multiagente con vLLM; este clasificador es solo un componente de enrutamiento y no sustituye al LLM generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohammedezz123/kalemna-intent-classifier-onnx
- Repositorio del proyecto Kalemna: https://github.com/mo-ezz-eldin/Kalemna
- Documentacion de Optimum: https://huggingface.co/docs/optimum
