# bamnlp/emotionhub-xlmr-base-full-po-emo-reader

## Resumen

PO-EMO (reader) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado a traves de la plataforma emotionanalysis.de. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus PO-EMO, un conjunto de poemas en aleman e ingles anotados con emociones esteticas. El modelo resuelve una tarea de clasificacion de texto con multiples etiquetas simultaneas: para cada fragmento de texto devuelve una probabilidad independiente por emocion, de modo que una misma entrada puede activar varias categorias a la vez.

La arquitectura es un transformer encoder XLM-RoBERTa en su variante base, con 278 millones de parametros totales y pesos almacenados en float16. El modelo esta especializado en el dominio literario (poesia) y no en texto general, lo que lo hace adecuado para analisis de afecto en corpus poeticos y estudios de humanidades digitales mas que para moderacion de contenido o analisis de sentimiento comercial.

Su relevancia actual es acotada: se trata de un modelo de investigacion con pocas descargas (13 en el momento de la consulta) y un rendimiento modesto (macro-F1 de 0,392 en validacion), pero resulta util como referencia reproducible dentro del ecosistema emotionanalysis.de, que unifica formatos de anotacion y etiquetas entre corpus de emociones en aleman e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.049.031 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base); el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no se publican cuantizaciones especificas; pesos en float16, compatible con cuantizacion estandar (int8, int4) via herramientas de terceros |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta |
| Etiquetas | anger, fear, joy, sadness, none, nostalgia, suspense |
| Umbrales ajustados | anger 0,30; fear 0,15; joy 0,25; sadness 0,70; none 0,50; nostalgia 0,10; suspense 0,10 |
| Tamano del repositorio | 0,6 GB |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingue preentrenado con enmascaramiento de tokens sobre corpus multilingues. Sobre esa base se anade una cabeza de clasificacion de secuencia con siete salidas, una por emocion, y se entrena con activacion sigmoide (no softmax), lo que permite la clasificacion multi-etiqueta: cada emocion se evalua de forma independiente y se predice si su probabilidad supera un umbral especifico ajustado por etiqueta.

El entrenamiento se realizo sobre el corpus PO-EMO (Haider, Eger, Kim, Klinger y Menninghaus, LREC 2020), que anota emociones esteticas en poesia alemana e inglesa. La semilla de entrenamiento documentada es la 13. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador). La innovacion principal no esta en la arquitectura, sino en la infraestructura de etiquetado: el modelo usa el conjunto completo de etiquetas del corpus, incluyendo las etiquetas compartidas de emotionanalysis.de y las propias del corpus sin equivalente en el conjunto comun.

## Capacidades

- Clasificacion de emociones multi-etiqueta: devuelve una probabilidad independiente por cada una de las siete etiquetas (anger, fear, joy, sadness, none, nostalgia, suspense).
- Prediccion con umbrales ajustados por etiqueta, mas un mecanismo de respaldo que devuelve la etiqueta mas probable si ninguna supera su umbral.
- Procesamiento bilingue aleman-ingles, heredado del preentrenamiento multilingue de XLM-RoBERTa.
- Analisis de texto literario y poetico, dominio especifico del corpus de entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.
- Longitud de entrada limitada al contexto de XLM-RoBERTa (512 tokens).

## Casos de uso

- Analisis de afecto en corpus poeticos: el modelo permite etiquetar automaticamente poemas en aleman e ingles con emociones esteticas (nostalgia, suspense, etc.), lo que facilita estudios a gran escala de historia literaria y estilistica computacional.
- Humanidades digitales y estudios literarios: investigadores pueden procesar colecciones completas de poesia y obtener distribuciones de emociones por autor, epoca o movimiento, usando los umbrales ajustados para controlar la sensibilidad por etiqueta.
- Construccion de datasets aumentados: dado que el corpus PO-EMO es pequeno, el modelo puede usarse para preetiquetar nuevos poemas y acelerar la anotacion manual en proyectos de etiquetado.
- Analisis de resenas creativas o textos con carga estetica: resenas de libros, poesia o teatro donde las emociones "none" o "nostalgia" son relevantes y los clasificadores de sentimiento binario no capturan matices.
- Filtrado tematico en plataformas de contenido literario: detectar textos con alta probabilidad de suspense o nostalgia para sistemas de recomendacion de lectura.
- Investigacion en clasificacion multi-etiqueta: el modelo y sus umbrales publicados en card.json sirven como linea base reproducible para comparar tecnicas de umbralizacion y desbalanceo de clases en tareas de emociones.
- Analisis contrastivo aleman-ingles: al compartir encoder multilingue, permite comparar la expresion de emociones entre ambos idiomas en corpus paralelos o comparables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validacion | 0,392 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento documentado es el macro-F1 de validacion de 0,392, que debe interpretarse con cautela: es un valor bajo en terminos absolutos, coherente con la dificultad de la tarea (siete etiquetas, corpus pequeno y dominio literario) y con el desbalance de clases.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos de 278 millones de parametros); en float32 alrededor de 1,1 GB. La memoria total dependera del tamano de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para volumenes moderados.
- Cabe holgadamente en GPU consumer, incluso en GPUs de gama baja con 4 GB de VRAM o menos.
- Opciones de despliegue: transformers (referencia oficial), text-embeddings-inference (el modelo incluye la etiqueta endpoints_compatible), vLLM no aplica para clasificadores, y es posible exportarlo a ONNX o cuantizarlo con herramientas estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un encoder base de 278 millones de parametros se espera un throughput alto en GPU, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-po-emo-reader | 278 M | 512 tokens | Clasificacion multi-etiqueta de emociones (7 etiquetas, de/en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (no clasificador) | MIT | Hugging Face |
| Modelos de la familia emotionanalysis.de (otros fine-tunes BamNLP) | no disponible | no disponible | Clasificacion de emociones | no disponible | Hugging Face (organizacion bamnlp) |

No se dispone de datos de rendimiento comparativo con alternativas especificas en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura y tamano con xlm-roberta-base, del que solo se diferencia por el fine-tuning y la cabeza de clasificacion.

## Limitaciones y advertencias

- Rendimiento limitado: macro-F1 de validacion de 0,392, lo que indica una capacidad predictiva modesta y riesgo alto de errores en la practica.
- Dominio restringido: entrenado exclusivamente sobre poesia en aleman e ingles; su comportamiento en texto general, redes sociales o resenas comerciales no esta validado y probablemente degrade.
- Sesgos de anotacion: las emociones esteticas son subjetivas y el corpus refleja los criterios de anotacion de un grupo concreto de anotadores; el modelo hereda esos sesgos culturales y literarios.
- Riesgo de falsos positivos y negativos por el uso de umbrales fijos ajustados sobre un unico conjunto de validacion; los umbrales pueden no generalizar a otros dominios.
- Cobertura linguistica limitada a aleman e ingles; aunque XLM-RoBERTa es multilingue, el fine-tuning solo cubre esos dos idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero la model card exige citar los papers de los corpus de entrenamiento (PO-EMO, LREC 2020), lo que anade una obligacion de atribucion adicional.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni invocar herramientas.
- Longitud de contexto de 512 tokens; textos mas largos requieren truncamiento o segmentacion, lo que puede perder informacion emocional relevante.
- Modelo de investigacion con muy pocas descargas y sin senales de mantenimiento activo; conviene evaluarlo en el dominio objetivo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-po-emo-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset PO-EMO (formato unificado): https://www.emotionanalysis.de/datasets/#po-emo@reader
- Paper PO-EMO (LREC 2020): https://aclanthology.org/2020.lrec-1.205/
- Organizacion BamNLP en Hugging Face: https://huggingface.co/bamnlp
