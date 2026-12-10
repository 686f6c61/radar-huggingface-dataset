# bamnlp/emotionhub-xlmr-base-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y distribuido a traves del proyecto EmotionHub en Hugging Face. Se construye mediante fine-tuning del encoder multilingue FacebookAI/xlm-roberta-base sobre el corpus MMEmo en su variante de texto escrito ("writer"), derivado del trabajo de Khlyzova, Silberer y Klinger (WASSA 2022) sobre la complementariedad de imagenes y texto en la expresion de emociones en redes sociales.

El modelo resuelve una tarea de clasificacion de texto con ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust y none) aplicando una activacion sigmoide sobre los logits, de modo que cada emocion recibe una probabilidad independiente y pueden activarse varias a la vez. Incorpora umbrales calibrados por etiqueta (por ejemplo, 0.20 para anger y 0.45 para sadness y none) que se publican en el fichero card.json del repositorio.

Con 278 millones de parametros en formato float16 y un peso de repositorio de 0.6 GB, es un modelo compacto pensado para inferencia economica en pipelines de analisis de emociones. Su relevancia actual reside en que ofrece una linea base reproducible y abierta (licencia CC BY 4.0) para tareas de afecto en texto, con umbrales explicitos y un macro-F1 de validacion documentado de 0.403.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none |
| Umbrales calibrados | anger 0.20, disgust 0.30, fear 0.30, joy 0.30, sadness 0.45, surprise 0.35, trust 0.35, none 0.45 |
| Macro-F1 de validacion | 0.403 |
| Tamano del repositorio | 0.6 GB |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder con atencion bidireccional y vocabulario SentencePiece multilingue, sobre el que se anade una cabeza de clasificacion lineal con ocho salidas. La funcion de perdida es de tipo sigmoide independiente por etiqueta (multi-label), no softmax, lo que permite que un mismo texto active simultaneamente varias emociones. Los pesos se publican en float16 y el modelo se carga en el ejemplo oficial con `.float()` para operar en precision completa.

El entrenamiento se realizo sobre el corpus MMEmo (writer) en formato unificado, con semilla 13, segun indica la model card. La unica metrica reportada es el macro-F1 de validacion de 0.403. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. Tampoco se detalla el proceso de calibracion de los umbrales por etiqueta, aunque se publican junto con el modelo en card.json.

## Capacidades

- Clasificacion de emociones multi-etiqueta en texto en ingles con ocho categorias y probabilidad independiente por etiqueta.
- Deteccion simultanea de emociones coexistentes (por ejemplo, joy y trust) gracias al esquema sigmoide.
- Aplicacion de umbrales calibrados por etiqueta y regla de respaldo: si ninguna supera su umbral, se devuelve la emocion mas probable.
- Procesamiento por lotes con padding y truncamiento mediante el tokenizador de XLM-RoBERTa.
- Etiqueta "none" para textos sin carga emocional clara.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.
- No dispone de modo thinking, vision ni audio.
- Aunque el encoder base es multilingue, la model card declara unicamente ingles como idioma soportado para esta cabeza.

## Casos de uso

- Monitorizacion de redes sociales: clasificar publicaciones y comentarios en ingles para medir la distribucion de emociones (anger, joy, sadness, etc.) a lo largo del tiempo, aprovechando el esquema multi-etiqueta para capturar mensajes con emociones mixtas.
- Analisis de opinion a nivel de aspecto emocional: enriquecer pipelines de customer feedback con etiquetas afectivas que complementen la polaridad positiva/negativa clasica.
- Moderacion de comunidades: detectar mensajes con alta probabilidad de anger o disgust como senal de riesgo para revision humana, ajustando los umbrales segun la politica de la plataforma.
- Investigacion en psicologia computacional: usar el modelo como linea base reproducible (macro-F1 0.403, semilla 13) en estudios sobre expresion emocional en texto escrito.
- Etiquetado asistido de corpus: pre-anotar grandes volumenes de texto en ingles para su posterior revision por anotadores humanos, reduciendo el coste de creacion de datasets emocionales.
- Analisis de conversaciones de atencion al cliente: clasificar transcripciones por emocion para priorizar tickets con sadness o anger y medir la evolucion afectiva de una conversacion.
- Filtrado de contenido en foros y resenas: descartar o marcar textos con fear o disgust elevados en flujos de ingestion de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion (MMEmo writer, seed 13) | 0.403 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0.6 GB para los pesos, mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU con 2 GB o mas.
- En CPU es viable para lotes pequenos, dado el tamano de 278 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien A100 o H100 si se integra en un servicio compartido de mayor escala.
- Cabe en GPU consumer sin problema, incluidas tarjetas de gama baja con 4-6 GB.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el repo incluye el tag text-embeddings-inference y endpoints_compatible), y exportacion a ONNX o cuantizacion a int8 para reducir latencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en lote, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-mmemo-writer | 278 M | 512 tokens | Clasificacion multi-etiqueta de 8 emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Encoder base sin cabeza de tarea | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-mmemo-* (otras variantes del proyecto) | ~278 M | 512 tokens | Clasificacion de emociones sobre otras variantes del corpus | CC BY 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros clasificadores de emociones en la informacion proporcionada.

## Limitaciones y advertencias

- Macro-F1 de validacion de solo 0.403: el rendimiento es modesto y los umbrales calibrados pueden producir falsos positivos o negativos segun el dominio.
- Entrenado y evaluado unicamente en ingles; no debe asumirse buen rendimiento en castellano pese al encoder multilingue de base.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas por sesgos del corpus MMEmo (redes sociales, dominio acotado).
- Sesgos potenciales derivados de la distribucion del corpus de entrenamiento (plataformas y tematicas concretas) no documentados en la model card.
- La etiqueta "none" y los umbrales tuneados son especificos del corpus; en produccion conviene revalidarlos con datos propios.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card pide citar los papers de los corpus de entrenamiento.
- El truncamiento a 256 tokens en el ejemplo oficial implica que textos largos pierden informacion; el maximo del encoder es 512.
- No es un modelo generativo: no debe usarse para redactar respuestas ni para tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-mmemo-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Dataset MMEmo (writer): https://www.emotionanalysis.de/datasets/#mmemo@writer
- Paper de referencia: Khlyzova, Silberer, Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media", WASSA: https://aclanthology.org/2022.wassa-1.1/
