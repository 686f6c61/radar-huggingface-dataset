# dariurs/dl-ner-bert-softmax

## Resumen

dl-ner-bert-softmax es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante ajuste fino de google-bert/bert-base-cased, publicado por el usuario dariurs en Hugging Face. Emplea la arquitectura BERT base (encoder transformer con 12 capas y 768 dimensiones ocultas) y una cabeza de clasificacion de tokens con softmax para etiquetar secuencias a nivel de token (token-classification). El modelo tiene 107.732.753 parametros y un repositorio de 0,4 GB en formato safetensors, compatible con la libreria transformers y con endpoints de inferencia.

El problema que resuelve es la extraccion de entidades nombradas en texto: identificar y clasificar fragmentos de una secuencia (por ejemplo, personas, organizaciones o lugares, aunque el conjunto exacto de etiquetas no se documenta). Su relevancia es limitada pero practica: es un modelo pequeno, ligero y con licencia Apache 2.0, adecuado para pipelines de extraccion de informacion en produccion donde se prioriza el coste computacional y la latencia baja sobre el rendimiento de vanguardia. El autor reporta en la evaluacion final un F1 de 0,8434, precision de 0,8395 y recall de 0,8474, con un F1 macro de 0,6328, lo que sugiere un buen rendimiento en las clases mayoritarias y un rendimiento mas debil en las clases minoritarias.

La model card esta generada automaticamente por el Trainer y carece de descripcion del dataset, del esquema de etiquetas y de los usos previstos, por lo que la ficha refleja unicamente los datos disponibles y marca como no disponible todo lo que el autor no documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer, 12 capas, 768 dimensiones ocultas) con cabeza de clasificacion de tokens softmax |
| Parametros totales | 107.732.753 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT base admite habitualmente hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google-bert/bert-base-cased, un encoder transformer bidireccional preentrenado con enmascaramiento de tokens y prediccion de siguiente frase, y le anade una cabeza de clasificacion de tokens con activacion softmax para la tarea de token-classification. El ajuste fino se realizo con el Trainer de transformers sobre un dataset no identificado en la model card ("unknown dataset"). Los hiperparametros documentados son: learning rate de 5e-05, batch de entrenamiento de 16, batch de evaluacion de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 10 % de pasos de calentamiento, 3 epocas y entrenamiento con precision mixta nativa (AMP).

El entrenamiento consta de 7137 pasos (2379 pasos por epoca). La perdida de entrenamiento descendio de 0,1967 en la epoca 1 a 0,0452 en la epoca 3, mientras que la perdida de validacion alcanzo su minimo en la epoca 2 (0,0871) y subio ligeramente en la epoca 3 (0,0929), lo que apunta a un leve sobreajuste en la ultima epoca. El autor reporta tambien 197 "transiciones invalidas" en la evaluacion final, un indicador propio de esquemas de etiquetado con restricciones de transicion (como BIO), aunque no se documenta el mecanismo que las contabiliza. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de tokens para reconocimiento de entidades nombradas (NER) sobre texto en minusculas y mayusculas (el modelo base es cased).
- Extraccion de entidades a nivel de token, con salida compatible con el pipeline `token-classification` de transformers.
- Procesamiento de secuencias de entrada propias de BERT base (hasta 512 tokens segun la arquitectura del modelo base; el dato no se explicita en la model card).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte multimodal (vision, audio) ni capacidades multilingues especificas; el modelo base es principalmente ingles.
- No se documenta el conjunto de etiquetas NER que predice el modelo.

## Casos de uso

- Extraccion de entidades en documentos empresariales: el modelo puede procesar contratos, facturas o informes y etiquetar fragmentos como entidades, integrándose en un pipeline de transformers para alimentar bases de datos estructuradas. Su tamano reducido (108 millones de parametros) permite ejecutarlo en CPU o GPU de gama media con latencia baja.
- Enriquecimiento de registros en CRM: clasificar menciones de personas, organizaciones o ubicaciones en notas de clientes y correos para poblar campos estructurados, aprovechando el F1 de 0,84 reportado en la evaluacion del autor.
- Preprocesado para motores de busqueda y analitica: etiquetar entidades en corpus de texto para construir indices facetados o grafos de conocimiento; el modelo es ligero y puede desplegarse en contenedores pequenos.
- Moderacion y anonimizacion de datos: detectar entidades sensibles en textos antes de almacenarlos o compartirlos, como paso previo a la seudonimizacion, aunque requiere validar el esquema de etiquetas porque no esta documentado.
- Clasificacion de tickets de soporte: extraer nombres de productos, clientes o localizaciones de descripciones de incidencias para enrutar automaticamente los tickets al equipo adecuado.
- Investigacion academica y prototipado: servir como linea base de NER ajustada sobre BERT base para comparar con modelos mayores o con enfoques basados en LLM, gracias a su licencia Apache 2.0 y a su integracion directa con transformers.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluacion (epoca 3, paso 7137):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0929 |
| Precision | 0,8395 |
| Recall | 0,8474 |
| F1 | 0,8434 |
| Macro F1 | 0,6328 |
| Strict F1 | 0,8484 |
| Transiciones invalidas | 197 |

Evolucion por epoca segun la model card:

| Epoca | Paso | Validation Loss | Precision | Recall | F1 | Macro F1 | Strict F1 | Transiciones invalidas |
|---|---|---|---|---|---|---|---|---|
| 1.0 | 2379 | 0,0949 | 0,8161 | 0,8355 | 0,8257 | 0,5894 | 0,8338 | 359 |
| 2.0 | 4758 | 0,0871 | 0,8298 | 0,8428 | 0,8363 | 0,6132 | 0,8417 | 207 |
| 3.0 | 7137 | 0,0929 | 0,8395 | 0,8474 | 0,8434 | 0,6328 | 0,8484 | 197 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,43 GB solo para pesos (107,7 millones de parametros), mas memoria para activaciones y el tokenizador; en la practica, menos de 1 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline `token-classification`), Hugging Face Inference Endpoints (el modelo esta marcado como `endpoints_compatible`), y exportacion a ONNX o a formatos GGUF mediante herramientas de la comunidad (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dariurs/dl-ner-bert-softmax | 107,7 M | no disponible (BERT base hasta 512 tokens) | F1 0,8434 en evaluacion del autor | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased (base sin ajuste) | 108,3 M | 512 tokens | no aplica (no es NER) | Apache 2.0 | Hugging Face |
| dbmdz/bert-large-cased-finetuned-conll03-english | 335 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el esquema de etiquetas, por lo que no se puede saber que tipos de entidad reconoce ni en que dominio fue entrenado.
- El F1 macro de 0,6328 es notablemente inferior al F1 global de 0,8434, lo que indica un rendimiento desigual entre clases y un posible sesgo hacia las entidades mas frecuentes.
- Las 197 transiciones invalidas reportadas en la evaluacion sugieren que el modelo puede generar secuencias de etiquetas incoherentes (por ejemplo, etiquetas de continuacion sin inicio), lo que exige postprocesado o validacion en produccion.
- La perdida de validacion empeora en la tercera epoca respecto a la segunda, indicio de sobreajuste leve; conviene evaluar el checkpoint de la epoca 2 si se dispone de el.
- El modelo base es principalmente ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos en la deteccion de entidades, especialmente en clases minoritarias; se recomienda validacion humana en dominios sensibles.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero al ser un ajuste fino sobre BERT base conviene revisar tambien las condiciones del modelo base (tambien Apache 2.0).
- No se documentan sesgos conocidos ni evaluaciones de robustez; el modelo tiene solo 18 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dariurs/dl-ner-bert-softmax
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Documentacion del pipeline token-classification de transformers: https://huggingface.co/docs/transformers/tasks/token_classification
