# AbrahamPJ/nightmare-nsfw-filter

## Resumen

Nightmare NSFW Filter es un clasificador de imágenes binario (SFW/NSFW) publicado por AbrahamPJ como componente del filtro de contenido de la aplicación Nightmare Mobile. No es un modelo entrenado desde cero: es una reimplementación en PyTorch de OpenNSFW2 (el port en Keras de Bosco Yung del open_nsfw original de Yahoo, de 2016), exportada a ONNX con pesos en float16 y una operación Cast a float32 previa a cada capa. El objetivo es puntuar una imagen por probabilidad de desnudez antes de que la aplicación la muestre o la guarde en disco.

La relevancia práctica del modelo es acotada y muy específica: sirve como filtro de seguridad en cliente, con una entrada fija de 224x224 píxeles y una salida softmax de dos clases. Su arquitectura subyacente es una CNN de la familia ResNet (la red original de Yahoo), no un transformer, por lo que no procesa texto ni mantiene contexto conversacional. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face y no registra descargas ni likes en el momento de la consulta.

Conviene subrayar que el autor declara una tolerancia de 0.0011 en la probabilidad NSFW respecto al modelo Keras original, lo que lo convierte en una alternativa de despliegue para entornos que ya usan ONNX Runtime y quieren evitar la dependencia de TensorFlow/Keras. La licencia es MIT, heredada de OpenNSFW2, con la condición BSD-2-Clause del modelo original de Yahoo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN tipo ResNet (red open_nsfw de Yahoo, reconstruida en PyTorch y exportada a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada fija 1x3x224x224) |
| Tipos de cuantización | pesos almacenados en float16 con Cast a float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (OpenNSFW2, Copyright 2021 Bosco Yung); componente original BSD-2-Clause (Yahoo, 2016) |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia ResNet correspondiente al open_nsfw de Yahoo (2016), portada a Keras por bhky en OpenNSFW2 y posteriormente reconstruida en PyTorch por AbrahamPJ reproduciendo el padding "same" de TensorFlow. La exportación a ONNX usa opset 17 y almacena los pesos en float16 con una operación Cast a float32 delante de cada tensor, de modo que la inferencia se ejecuta efectivamente en float32. El autor reporta una desviación máxima de 0.0011 en la probabilidad NSFW frente al modelo Keras de referencia.

No se dispone de información sobre el dataset de entrenamiento original (composición, número de imágenes, técnicas de aumento de datos) más allá de lo que documenta el proyecto open_nsfw de Yahoo, que no se detalla en la información proporcionada. Tampoco se documentan fases de ajuste fino, RLHF ni destilación. La innovación técnica relevante aquí es puramente de ingeniería de despliegue: la reimplementación fiel del preprocesado "YAHOO" (redimensionado a 256x256, ida y vuelta JPEG, recorte central a 224x224, entrada en orden BGR y resta de la media (104, 117, 123)) y la conversión a un grafo ONNX portable.

## Capacidades

- Clasificación binaria de imágenes en dos clases (SFW en el índice 0, NSFW en el índice 1) mediante softmax sobre una salida de forma [1, 2].
- Detección de desnudez en imágenes fijas, pensada como filtro previo a la visualización o al guardado en la aplicación.
- Inferencia en ONNX Runtime, sin dependencia de TensorFlow ni de Keras.
- Entrada estrictamente fija de 1x3x224x224 en float32, con preprocesado BGR y resta de media.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni vídeo; solo clasificación de imagen estática.

## Casos de uso

- Filtro de contenido en aplicación móvil: antes de mostrar o guardar una imagen capturada o recibida, la app ejecuta el grafo ONNX y bloquea la operación si la probabilidad del índice 1 supera un umbral configurable. Adecuado por su tamaño reducido y su entrada fija.
- Moderación en subidas de usuario: integración en el pipeline de recepción de imágenes de un backend para marcar o rechazar contenido explícito antes de almacenarlo en el CDN.
- Prefiltrado en sistemas de generación de imágenes: descartar salidas de un modelo generativo que superen el umbral NSFW antes de entregarlas al usuario final.
- Moderación de avatares y fotos de perfil: validación automática en el registro o edición de perfil para evitar imágenes explícitas en directorios públicos.
- Cumplimiento en plataformas con requisitos de edad: capa de detección previa a la revisión humana, reduciendo el volumen de imágenes que llegan a los moderadores.
- Despliegue en dispositivos con recursos limitados: al ser un grafo ONNX de una CNN ResNet con entrada 224x224, puede ejecutarse en CPU o en GPUs de gama baja dentro de la propia aplicación, sin llamadas a servicios externos.
- Filtro en herramientas de scraping o curación de datasets: descartar imágenes NSFW durante la recolección de datos de entrenamiento para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación numérica es la tolerancia declarada por el autor: la diferencia máxima frente al modelo Keras original es de 0.0011 en la probabilidad NSFW.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión al no publicarse el número de parámetros; por la arquitectura ResNet de open_nsfw y la entrada 224x224, el consumo esperado es bajo (del orden de cientos de MB en float32), aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- GPU de consumo: no hay datos publicados que confirmen compatibilidad con RTX 4090, RTX 3060 u otras; el diseño apunta a ejecución en CPU o aceleradores móviles.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de exportación a otros runtimes compatibles con ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nightmare NSFW Filter (este) | CNN ResNet (open_nsfw) | 1x3x224x224 | MIT + BSD-2-Clause | ONNX opset 17 | Reimplementación PyTorch de OpenNSFW2 con tolerancia 0.0011 |
| OpenNSFW2 (bhky) | CNN ResNet (open_nsfw) | 1x3x224x224 | MIT | Keras / TensorFlow | Modelo de referencia del que deriva este |
| open_nsfw (Yahoo) | CNN ResNet | 1x3x224x224 | BSD-2-Clause | Caffe | Modelo original de 2016 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, más allá de la equivalencia numérica declarada por el autor frente a OpenNSFW2.

## Limitaciones y advertencias

- Modelo de visión puro: no procesa texto, no mantiene contexto y no sirve para tareas de lenguaje, razonamiento o agentes.
- Entrada rígida: solo acepta tensores 1x3x224x224 en float32 con el preprocesado "YAHOO" exacto (BGR, media (104, 117, 123), redimensionado a 256x256, ida y vuelta JPEG, recorte central 224); cualquier desviación degrada la calibración.
- Umbral sensible: la salida es una probabilidad softmax de dos clases; el umbral debe calibrarse por aplicación y pueden aparecer falsos positivos y falsos negativos.
- Sesgos del dataset original: al derivar de open_nsfw (2016), hereda los sesgos de su conjunto de entrenamiento, no documentados en la información disponible.
- Riesgo de clasificación errónea en imágenes ambiguas, ilustraciones, arte o contenido parcialmente desnudo.
- Licencia: MIT para OpenNSFW2 y BSD-2-Clause para el componente de Yahoo; ambas permiten uso comercial, pero conviene conservar los avisos de copyright de ambos proyectos.
- El repositorio figura marcado como "not-for-all-audiences" y no registra descargas ni likes, lo que sugiere un uso muy incipiente y poca validación externa.
- No se documentan métricas de precisión, recall ni AUC en la información disponible; no debe asumirse un rendimiento concreto sin evaluarlo en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-nsfw-filter
- Repositorio de Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- OpenNSFW2 (bhky): https://github.com/bhky/opennsfw2
- Licencia de OpenNSFW2: https://github.com/bhky/opennsfw2/blob/main/LICENSE
- open_nsfw original de Yahoo: https://github.com/yahoo/open_nsfw
- Licencia de open_nsfw: https://github.com/yahoo/open_nsfw/blob/master/LICENSE.md
