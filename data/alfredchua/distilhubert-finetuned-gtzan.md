# AlfredChua/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido mediante fine-tuning del modelo preentrenado ntu-spml/distilhubert sobre el conjunto de datos GTZAN, un corpus de referencia para la clasificacion de generos musicales. Lo desarrolla AlfredChua y se publica bajo licencia Apache 2.0 a traves de Hugging Face, con la libreria transformers.

El modelo parte de la arquitectura HuBERT destilada, un transformer de 23,7 millones de parametros que procesa representaciones acusticas para tareas de comprension del habla y del audio. En este caso, la cabeza de clasificacion se ha reentrenado para asignar una de las diez etiquetas de genero musical del dataset GTZAN, alcanzando una precision declarada del 86 por ciento sobre el conjunto de evaluacion.

Su relevancia es practica: ofrece un clasificador de genero musical ligero, de apenas 23,7 millones de parametros, que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace util como componente en pipelines de etiquetado musical, recomendacion o analisis de catalogos. La model card es escasa en documentacion y no detalla usos previstos ni limitaciones, por lo que conviene tratarlo como un modelo experimental de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (transformer encoder) con cabeza de clasificacion de audio |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio; ventana dependiente del preprocesado de HuBERT) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en FP32/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en ntu-spml/distilhubert, una version destilada de HuBERT que reduce el coste computacional del encoder original manteniendo la capacidad de extraer representaciones acusticas. Sobre esa base se anade una cabeza de clasificacion para las diez clases de genero musical de GTZAN. El modelo resultante tiene 23,7 millones de parametros y se distribuye en formato safetensors dentro del ecosistema transformers.

El fine-tuning se realizo con los hiperparametros documentados en la model card: learning rate de 5e-05, batch de entrenamiento de 2 con 4 pasos de acumulacion (batch efectivo de 8), optimizador AdamW fused con betas (0.9, 0.999), scheduler lineal con 100 pasos de warmup, 10 epocas, semilla 42 y precision mixta nativa (AMP). No se documentan el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion de audio en diez generos musicales del dataset GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock).
- Extraccion de representaciones acusticas a partir de la entrada de audio mediante el encoder HuBERT destilado.
- Inferencia ligera: 23,7 millones de parametros permiten ejecucion en CPU y en GPUs de gama baja.
- Integracion con el pipeline audio-classification de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multimodal mas alla del audio.
- No se documentan capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Etiquetado automatico de catalogos musicales: dado un lote de pistas, el modelo asigna un genero entre las diez clases de GTZAN, lo que permite organizar bibliotecas musicales o enriquecer metadatos de forma masiva con un coste computacional bajo.
- Sistemas de recomendacion musical: el genero inferido puede actuar como senal auxiliar o filtro inicial en un motor de recomendacion, combinado con embeddings de audio o metadatos de usuario.
- Analisis de tendencias en plataformas de streaming: procesar lotes de canciones para agregar estadisticas de distribucion de generos por region, epoca o artista, gracias a la ligereza del modelo.
- Moderacion y curaduria de contenido: detectar generos asociados a determinadas politicas editoriales o clasificar contenido subido por usuarios en categorias musicales.
- Prototipado rapido en investigacion: servir como baseline reproducible para experimentos de clasificacion musical, ya que su licencia Apache 2.0 y su tamano permiten iterar en local sin infraestructura dedicada.
- Educacion y demos interactivas: integrar el modelo en una aplicacion web o notebook que clasifique fragmentos de audio en tiempo real, al poder ejecutarse en CPU con latencia aceptable.
- Preetiquetado en pipelines de anotacion humana: generar etiquetas iniciales que los anotadores revisen, reduciendo el esfuerzo manual en la construccion de datasets musicales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GTZAN (marsyas/gtzan, config all) | train | 0,86 |
| Loss (evaluacion) | GTZAN | evaluacion | 0,5653 |

Evolucion del entrenamiento por epoca (segun la model card):

| Epoca | Validation loss | Accuracy |
|---|---|---|
| 1 | 1,8414 | 0,49 |
| 2 | 1,2885 | 0,59 |
| 3 | 0,9811 | 0,72 |
| 4 | 0,7404 | 0,78 |
| 5 | 0,7022 | 0,83 |
| 6 | 0,5767 | 0,86 |
| 7 | 0,5661 | 0,86 |
| 8 | 0,6157 | 0,78 |
| 9 | 0,5724 | 0,86 |
| 10 | 0,5653 | 0,86 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (23,7 millones de parametros, aproximadamente 95 MB de pesos en FP32); el repo ocupa 2,4 GB por incluir artefactos del entrenador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU sin problema para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: pipeline audio-classification de transformers, Hugging Face Inference Endpoints (tag endpoints_compatible), ONNX Runtime tras conversion, o TorchScript. No se documenta soporte nativo en vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de decenas de milisegundos por fragmento en GPU y de orden de decimas de segundo en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilhubert-finetuned-gtzan (este) | 23,7 M | Clasificacion de genero musical (GTZAN) | Audio, ventana HuBERT | Apache 2.0 | Hugging Face |
| ntu-spml/distilhubert | no disponible | Extraccion de representaciones de audio (base) | Audio, ventana HuBERT | no disponible | Hugging Face |
| facebook/hubert-base-ls960 | ~95 M | Representaciones de habla / audio | Audio, ventana HuBERT | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables de otros clasificadores de GTZAN en la informacion proporcionada, por lo que la comparacion cuantitativa de precision queda como no disponible.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta usos previstos, limitaciones ni sesgos; se desconoce el comportamiento fuera del dominio de GTZAN.
- El accuracy de 0,86 esta declarado por el autor y no ha sido verificado de forma independiente; ademas, el split indicado en model-index es "train", lo que genera dudas sobre si la metrica corresponde realmente a evaluacion.
- GTZAN es un dataset pequeno (1000 pistas, 100 por genero) y con problemas conocidos de duplicados y ruido de etiquetas, lo que limita la generalizacion del clasificador.
- Solo cubre diez generos musicales; no reconoce subgeneros, generos fuera del conjunto ni tareas como deteccion de emocion o instrumentos.
- Puede presentar sesgos hacia los generos mejor representados o hacia las caracteristicas acusticas del corpus de entrenamiento, con riesgo de degradacion en musica no occidental o producciones recientes.
- No hay informacion sobre calibracion de probabilidades ni sobre umbrales de confianza; en produccion conviene validar con datos propios.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de distilhubert conviene revisar las condiciones del modelo base.
- No soporta tool calling, agentes ni generacion de texto; es exclusivamente un clasificador de audio.
- El repo incluye artefactos de entrenamiento (2,4 GB) que no son necesarios para inferencia; conviene descargar solo los pesos safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlfredChua/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
