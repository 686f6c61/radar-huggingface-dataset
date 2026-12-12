# axium-lab/prompt-router-es

## Resumen

prompt-router-es es un clasificador de texto de pequeno tamano desarrollado por axium-lab que lee un prompt de usuario en castellano y predice el nivel (tier) de LLM mas economico que lo responderia con calidad suficiente. Se usa como capa previa a una API de LLM para enrutar peticiones faciles a modelos baratos y peticiones dificiles a modelos potentes, reduciendo costes sin degradar la calidad de las respuestas.

El modelo se construye sobre distilbert-base-multilingual-cased (135,3 millones de parametros) y se afina como clasificador de secuencias de tres clases: low, middle y high. La entrada admite hasta 512 tokens (los prompts mas largos se truncan) y la salida son probabilidades para cada tier. Incluye una regla de escalado (escalation rule): si la probabilidad maxima queda por debajo de un umbral de 0,7, el prompt sube un nivel para evitar enviar consultas dificiles a modelos demasiado debiles.

Su relevancia practica esta en el coste y la latencia: con cuantizacion int8 corre en CPU en 1-18 ms por prompt (Node.js), lo que permite desplegarlo en el navegador o en el borde sin GPU. La licencia Apache 2.0 y los formatos ONNX y safetensors facilitan su integracion tanto en pipelines de Python como en aplicaciones JavaScript mediante Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), clasificacion de secuencias de 3 clases |
| Parametros totales | 135.326.979 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (prompts mas largos se truncan) |
| Tipos de cuantizacion | int8 (ONNX quantized, 137 MB) y float32 (ONNX, 542 MB) |
| Idiomas soportados | es (castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-multilingual-cased, un encoder transformer destilado de BERT multilingue con 135 millones de parametros, y se afina como clasificador de secuencias con tres etiquetas de salida (low, middle, high). La capa de clasificacion produce logits que se normalizan con softmax para obtener probabilidades por tier. El tokenizador es el multilingue con casing del modelo base, con truncacion a 512 tokens.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La evaluacion se realizo sobre un conjunto de test retenido de 575 prompts sinteticos. La innovacion destacable no esta en la arquitectura sino en la logica de enrutamiento: la regla de escalado sube un tier cuando la confianza es inferior a 0,7, priorizando el coste de una respuesta mala sobre el coste de una respuesta mas cara. El repositorio incluye router_config.json con las etiquetas, max_length y el umbral de escalado.

## Capacidades

- Clasificacion de prompts en castellano en tres niveles de dificultad: low, middle y high.
- Prediccion de probabilidades por clase, lo que permite aplicar umbrales de confianza y reglas de escalado.
- Enrutamiento de coste: asignacion de cada prompt al modelo mas barato que probablemente lo resuelva bien.
- Regla de escalado integrada: si la probabilidad maxima es menor que 0,7, el prompt sube un tier (sin superar high).
- Ejecucion en CPU y en navegador mediante Transformers.js con cuantizacion int8.
- Integracion en Python con transformers y en JavaScript con @huggingface/transformers.
- No realiza generacion de texto, razonamiento, codigo ni vision: es exclusivamente un clasificador.
- No soporta tool calling ni razonamiento multi-paso por si mismo; su funcion es decidir a que modelo derivar.

## Casos de uso

- Enrutamiento de costes en una API de LLM: colocar el clasificador delante del endpoint para enviar consultas triviales (saludos, conversiones de unidades, traducciones cortas) al modelo low y reservar el modelo high para matematicas no triviales o diseno de sistemas.
- Atencion al cliente automatizada: clasificar cada mensaje entrante y derivar las consultas simples a un modelo economico, manteniendo el modelo potente para reclamaciones complejas o casos con matices legales.
- Asistentes de codigo en produccion: distinguir peticiones de codigo trivial (correcciones de sintaxis) de tareas de depuracion sutil o diseno de arquitectura, y asignar el modelo correspondiente en el pipeline.
- Reduccion de latencia en aplicaciones web: ejecutar el router en el navegador con Transformers.js (int8, 1-18 ms) antes de llamar a la API, de modo que la decision de enrutamiento no anada latencia perceptible.
- Control de gasto en plataformas multiusuario: aplicar la regla de escalado para limitar el porcentaje de peticiones que llegan al tier mas caro (segun la model card, el coste relativo frente a enviar todo a high es del 61% con el umbral por defecto).
- Clasificacion previa en pipelines de agentes: etiquetar la dificultad de cada subtarea generada por un agente y asignar modelos distintos a cada paso, reservando el tier alto para los pasos de planificacion o razonamiento.
- Filtrado y priorizacion de colas de soporte: ordenar tickets por dificultad estimada para asignar recursos humanos o modelos automaticos segun la carga.

## Benchmarks y rendimiento

Resultados medidos sobre un conjunto de test retenido de 575 prompts sinteticos, con el modelo ONNX int8. Clasificador sin umbral:

| Clase | Precision | Recall | F1 | Prompts |
|---|---|---|---|---|
| low | 0,839 | 0,845 | 0,842 | 148 |
| middle | 0,692 | 0,695 | 0,693 | 200 |
| high | 0,831 | 0,824 | 0,827 | 227 |
| Global | no disponible | no disponible | 0,787 (macro) | Exactitud 78,4% |

Matriz de confusion (filas: tier real; columnas: tier predicho):

| | low | middle | high |
|---|---|---|---|
| low | 125 | 23 | 0 |
| middle | 23 | 139 | 38 |
| high | 1 | 39 | 187 |

Router con regla de escalado:

| Umbral | Exactitud | Infra-enrutados | high a low | Sobre-enrutados | Coste frente a todo high |
|---|---|---|---|---|---|
| ninguno | 78,4% | 11,0% | 0,2% | 10,6% | 57% |
| 0,6 | 78,3% | 9,0% | 0,2% | 12,7% | 59% |
| 0,7 (por defecto) | 77,2% | 8,0% | 0,2% | 14,8% | 61% |
| 0,8 | 75,1% | 7,3% | 0,2% | 17,6% | 63% |

Latencia declarada: 1-18 ms por prompt en CPU (Node.js, int8). No se han publicado comparaciones con otros modelos de enrutamiento en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: viable con el modelo int8 (137 MB), sin GPU.
- Memoria: aproximadamente 137 MB para int8 y 542 MB para float32 en ONNX; los pesos safetensors ocupan el resto del repositorio de 1,2 GB.
- GPU: no necesaria; para WebGPU se usa la variante float32 (dtype fp32).
- Cabe en cualquier GPU de consumo e incluso en navegador; no requiere A100 ni H100.
- Despliegue: Transformers.js (Node.js y navegador con WASM o WebGPU), transformers en Python, y servidores de inferencia compatibles con ONNX.
- Latencia: 1-18 ms por prompt en CPU con int8 (Node.js). El throughput no esta disponible en la informacion proporcionada.
- Recomendacion de produccion: fijar una revision concreta (por ejemplo, v1.0) para que una nueva release no cambie silenciosamente el enrutamiento del trafico.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de enrutamiento de prompts en la informacion proporcionada. Como referencia estructural, el modelo base distilbert-base-multilingual-cased tiene 135 millones de parametros y arquitectura encoder; este modelo anade una cabeza de clasificacion de tres clases y la logica de escalado. Las alternativas de enrutamiento basadas en heurísticas (longitud del prompt, palabras clave) no requieren modelo, pero no ofrecen probabilidades calibradas; no hay datos publicados para comparar su precision con la de este clasificador.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prompt-router-es | 135,3 M | 512 tokens | Clasificacion de dificultad (3 clases) | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| distilbert-base-multilingual-cased | 135 M | 512 tokens | Modelo base multilingue | Apache 2.0 | Hugging Face |
| Alternativas de enrutamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado solo con prompts en castellano; no se garantiza su comportamiento en otros idiomas.
- La evaluacion se hizo sobre 575 prompts sinteticos, no sobre trafico real; los resultados pueden no generalizar a produccion.
- La clase middle es la mas dificil (F1 de 0,693) por estar en la frontera entre low y high; se observan 38 casos de middle enviados a high y 23 enviados a low.
- Con el umbral por defecto (0,7) el 8,0% de los prompts se infra-enrutan, lo que puede producir respuestas de peor calidad; el 14,8% se sobre-enrutan, con el consiguiente coste extra.
- Los prompts de mas de 512 tokens se truncan, de modo que la decision puede basarse en informacion parcial.
- Riesgo de alucinacion no aplicable al clasificador en si, pero si a la consecuencia de un enrutamiento incorrecto: un prompt dificil enviado a un modelo debil puede generar respuestas erroneas.
- Posibles sesgos heredados del corpus de entrenamiento sintetico y del modelo base multilingue; no se documentan analisis de sesgo en la model card.
- Licencia Apache 2.0, que permite uso comercial, pero conviene fijar la revision en produccion para evitar cambios de comportamiento por nuevas releases.
- No apto para generacion, razonamiento ni tareas multimodales; su unico proposito es la clasificacion de dificultad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axium-lab/prompt-router-es
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Libreria Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Documentacion de transformers (Python): https://huggingface.co/docs/transformers
