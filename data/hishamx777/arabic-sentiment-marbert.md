# hishamx777/arabic-sentiment-marbert

## Resumen

arabic-sentiment-marbert es un modelo de clasificación de sentimiento binario (negativo/positivo) para tuit en árabe, obtenido mediante fine-tuning de UBC-NLP/MARBERTv2, un encoder BERT de 162,8 millones de parámetros preentrenado específicamente con texto árabe. Lo publica el usuario hishamx777 en Hugging Face y está pensado como una solución acotada y reproducible para análisis de opinión sobre redes sociales en árabe, no como un modelo generativo de propósito general.

El problema que aborda es concreto: clasificar automáticamente la polaridad de mensajes cortos en árabe, un idioma con una variación dialectal muy alta y con recursos anotados escasos. El autor reporta un macro F1 de 0,730 en un conjunto de test de 6.225 tuit, frente a 0,666 de una línea base TF-IDF con regresión logística, lo que sitúa la mejora en torno a seis puntos porcentuales.

Su relevancia es fundamentalmente práctica: es un ejemplo de fine-tuning ligero (1,3 GB de repositorio, arquitectura BERT estándar) que puede ejecutarse en hardware modesto y sirve como referencia para tareas de clasificación de texto árabe. No obstante, sus limitaciones son explícitas y significativas: las etiquetas del corpus se derivaron de emojis (supervisión distante), el modelo aprende tanto el estilo del tuit como el sentimiento, y el autor desaconseja su uso en moderación o decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MARBERTv2) |
| Parametros totales | 162.842.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de MARBERTv2; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar via herramientas externas) |
| Idiomas soportados | arabe (etiqueta `ar` en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de UBC-NLP/MARBERTv2, un encoder transformer de la familia BERT entrenado con grandes volúmenes de texto árabe y orientado a representaciones robustas del idioma. Sobre esa base se aplica un fine-tuning supervisado para clasificación binaria de sentimiento, con una cabeza de clasificación estándar de dos etiquetas (neg/pos). No se documenta en la informacion proporcionada el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un modelo discriminativo de este tipo.

Los datos de entrenamiento proceden del Arabic Sentiment Twitter Corpus (originalmente en Kaggle, autor mksaad), cargado desde el espejo de Hugging Face `asas-ai/Arabic_Sentiment_Twitter_Corpus`. El pipeline de preparación incluye normalización Unicode NFKC, eliminación de diacríticos, tatweel y emojis, eliminación de duplicados y de etiquetas contradictorias, y supresión del solapamiento entre train y test. El conjunto de test final, tras limpieza, contiene 6.225 tuit. La innovación técnica destacable es mínima por diseño: se trata de un fine-tuning convencional, y el valor está en la limpieza del corpus y en la reproducibilidad del preprocesado.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) de texto en árabe, especialmente tuit.
- Salida de etiqueta única con puntuación de confianza por clase.
- Funciona sobre textos cortos; no está diseñado para documentos largos.
- Soporte de tool calling / function calling: no.
- Soporte de agentes y razonamiento multi-paso: no.
- Capacidades multilingües: no; está orientado al árabe.
- Capacidades especiales (modo thinking, visión, audio): no.
- Inferencia reproducible siempre que se aplique la función `clean()` del repositorio de GitHub del autor.

## Casos de uso

- Monitorización de opinión en redes sociales: el modelo puede etiquetar grandes volúmenes de tuit en árabe como positivos o negativos para agregar tendencias por tema o marca, aprovechando su bajo coste de inferencia al ser un encoder de 162 millones de parámetros.
- Análisis de campañas de marketing en el Golfo Pérsico: dado que el corpus es mayoritariamente de dialecto del Golfo, es adecuado para medir la reacción a lanzamientos de producto en esa región, con la cautela de validar antes en muestras locales.
- Investigación académica en procesamiento de lengua árabe: sirve como línea base reproducible para experimentos de clasificación de sentimiento, con métricas y particiones documentadas.
- Enriquecimiento de datasets: puede usarse para preetiquetar corpus no anotados que después se revisen manualmente, reduciendo el coste de anotación.
- Análisis de opinión de clientes en árabe: clasificación de reseñas cortas o comentarios en plataformas de atención al cliente, siempre con revisión humana y sin uso en decisiones automatizadas sensibles.
- Detección de polaridad en foros y comunidades: filtrado previo de mensajes para priorizar la revisión humana de contenido negativo, como paso de triaje y no como decisor final.

## Benchmarks y rendimiento

| Modelo | Macro F1 |
|---|---|
| TF-IDF + regresion logistica | 0,666 |
| arabic-sentiment-marbert | 0,730 |

Resultados por clase reportados por el autor: recall de 0,87 para la clase negativa y de 0,59 para la positiva. La mayoría de los errores son tuit positivos clasificados como negativos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, algo lógico al tratarse de un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 (162,8 millones de parámetros), y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: transformers (biblioteca nativa), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM para clasificación por lotes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-sentiment-marbert | 162,8 M | no disponible | Clasificacion binaria de sentimiento en arabe | no disponible | Hugging Face |
| UBC-NLP/MARBERTv2 (base) | 162,8 M | no disponible | Encoder general para arabe | no disponible | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Clasificacion binaria | no disponible | Reproducible localmente |

No se dispone de datos comparativos adicionales con otros modelos de sentimiento en árabe en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas del corpus se derivaron de emojis (supervisión distante): el modelo aprende tanto el estilo del tuit como el sentimiento real.
- Los tuit neutros reciben una etiqueta forzada pos/neg, lo que introduce ruido sistemático.
- El corpus es mayoritariamente de dialecto del Golfo; el rendimiento en egipcio y otros dialectos es más débil y no se ha medido en un conjunto externo etiquetado.
- El sarcasmo, las bromas y las frases religiosas cortas se clasifican mal con frecuencia.
- El autor desaconseja explícitamente su uso en moderación de contenido o decisiones de seguridad.
- Es obligatorio aplicar la función `clean()` del repositorio de GitHub en inferencia; sin ese preprocesado los resultados se degradan.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; debe consultarse la licencia de MARBERTv2 y la del dataset.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos con impacto en análisis agregados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hishamx777/arabic-sentiment-marbert
- Modelo base: https://huggingface.co/UBC-NLP/MARBERTv2
- Dataset: https://huggingface.co/datasets/asas-ai/Arabic_Sentiment_Twitter_Corpus
- Repositorio de GitHub con la función `clean()`: no disponible en la informacion proporcionada (mencionado en la model card sin URL explícita)
