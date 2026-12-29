# Ahmedzone/nesga-camelbert-intent-experimental

## Resumen

Nesga CAMeLBERT intent classifier (experimental) es un modelo de clasificacion de texto en arabe desarrollado por el usuario Ahmedzone en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, orientado a la clasificacion de intenciones de cliente en tres categorias: track_order, refund y complaint. No genera respuestas ni procesa audio: su unica funcion es asignar una etiqueta de intencion a un texto de entrada.

El modelo se entrena sobre un subconjunto sintetico derivado del dataset LoayAltyar/arabic-customer-intent, filtrado a las tres intenciones mencionadas. Con 109.083.651 parametros y una arquitectura BERT base, el checkpoint se presenta explicitamente como una demostracion experimental y no como un sistema listo para produccion. Su relevancia actual es limitada: se trata de un ejercicio de fine-tuning con un dataset pequeno y sintetico, sin licencia especificada para el checkpoint resultante y sin evaluacion sobre conversaciones reales de clientes.

La longitud de contexto efectiva durante el entrenamiento fue de 96 tokens, lo que restringe su uso a fragmentos cortos de texto. El modelo esta etiquetado como experimental y cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base) |
| Parametros totales | 109.083.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (longitud maxima usada en entrenamiento; no disponible la ventana nativa del modelo base en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | No disponible para el checkpoint; modelo base Apache 2.0; dataset CC BY 4.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BERT base heredada de CAMeL-Lab/bert-base-arabic-camelbert-mix, un transformer encoder preentrenado para arabe. El fine-tuning se realizo con semilla 42, longitud maxima de 96 tokens, tasa de aprendizaje 2e-5, tamano de batch 8 y cuatro epocas. El checkpoint de la epoca 2 se selecciono en funcion del macro-F1 de validacion (1.0000), no sobre el conjunto de test.

Los datos de entrenamiento proceden de candidatos sinteticos derivados del dataset LoayAltyar/arabic-customer-intent, filtrados a tres intenciones (track_order, refund, complaint) y con eliminacion de terminos de producto y moneda. Los splits contienen 571 ejemplos de entrenamiento, 102 de validacion y 122 de test. Se comprobo que no existia solapamiento de texto ni de plantillas entre splits. El propio autor advierte que este dataset sintetico y pequeno no permite establecer el rendimiento sobre conversaciones reales de clientes. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de texto en arabe en tres etiquetas: track_order, refund y complaint.
- Salida de una unica etiqueta de intencion por texto de entrada.
- No genera respuestas ni texto libre.
- No procesa audio.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al arabe (etiqueta de idioma: ar).
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Clasificacion de solicitudes de seguimiento de pedido: el modelo asigna la etiqueta track_order a mensajes breves de clientes en arabe, adecuado para enrutar tickets en un sistema de atencion al cliente piloto, siempre que los textos no superen los 96 tokens.
- Deteccion de peticiones de reembolso: puede usarse para etiquetar como refund mensajes que solicitan devolucion de dinero, como paso preliminar de triaje en una bandeja de entrada, aunque el propio autor documenta fallos con negaciones.
- Identificacion de quejas: clasifica como complaint mensajes de queja, util para priorizar tickets en un entorno controlado y con validacion humana posterior.
- Filtrado y etiquetado de datos sinteticos: sirve como herramienta de anotacion automatica en pipelines de generacion de datasets en arabe, dado que fue entrenado sobre datos sinteticos.
- Prototipado de clasificadores de intencion: sirve como punto de partida para experimentos academicos de fine-tuning sobre BERT arabe con conjuntos pequenos.
- Enrutamiento de correos o formularios cortos: al operar sobre fragmentos de hasta 96 tokens, puede integrarse en un preprocesador que recorta el texto antes de la clasificacion en un flujo de demostracion.
- Evaluacion comparativa de modelos base arabes: util como referencia experimental para comparar CAMeLBERT-Mix con otros encoders en tareas de clasificacion de intencion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test sintetico (122 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9344 (114/122) |
| Macro-F1 | 0.9279 |
| F1 track_order | 1.0000 (48 ejemplos) |
| F1 refund | 0.8889 (32 ejemplos) |
| F1 complaint | 0.8947 (42 ejemplos) |
| Recall complaint | 0.8095 |

Ocho ejemplos de complaint fueron predichos como refund. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la inferencia en precision completa (fp32) de un BERT base de 109 millones de parametros requiere aproximadamente 0,4-0,5 GB de memoria, y menos en fp16 o cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, por el tamano del checkpoint (109 millones de parametros, repositorio de 0,4 GB).
- Opciones de despliegue: no se documentan opciones especificas; al ser un modelo BERT en safetensors, es compatible con frameworks de inferencia estandar de transformers, aunque no se ha verificado su despliegue en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural, se compara con su modelo base y con alternativas de la misma categoria:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ahmedzone/nesga-camelbert-intent-experimental | 109.083.651 | 96 tokens (entrenamiento) | Accuracy 0.9344 y macro-F1 0.9279 en test sintetico | No disponible (base Apache 2.0) | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros clasificadores de intencion en arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre un dataset sintetico y filtrado limita la representatividad frente a conversaciones reales.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea; se documenta un fallo de negacion en el que un ejemplo que negaba una peticion de reembolso y pedia quejarse del servicio fue predicho como refund con un 75,7%.
- Limitaciones de contexto o idioma: solo arabe; la longitud maxima usada en entrenamiento es de 96 tokens. No se han evaluado entradas fuera de dominio, ambiguas, con multiples intenciones ni dialectales.
- Recall de complaint limitado: 0,8095, con ocho quejas clasificadas como refund.
- Restricciones de licencia para uso comercial: la licencia del checkpoint no esta especificada; el modelo base es Apache 2.0 y el dataset CC BY 4.0, lo que implica obligaciones de atribucion sobre los datos. Antes de uso comercial debe aclararse la licencia del checkpoint.
- Caveat para produccion: el autor lo describe explicitamente como una demostracion experimental y no como un sistema de produccion; el dataset sintetico no permite garantizar rendimiento en conversaciones reales.
- El modelo no genera respuestas ni procesa audio, por lo que no debe integrarse en flujos que esperen generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahmedzone/nesga-camelbert-intent-experimental
- Modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-Mix
- Dataset LoayAltyar/arabic-customer-intent: https://huggingface.co/datasets/LoayAltyar/arabic-customer-intent
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Archivo SOURCES.txt del repositorio: no disponible como enlace directo en la informacion proporcionada; se referencia en la model card.
