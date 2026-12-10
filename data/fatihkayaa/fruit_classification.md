# fatihkayaa/fruit_classification

## Resumen

`fatihkayaa/fruit_classification` es un modelo de clasificación de imágenes desarrollado por el usuario fatihkayaa y publicado en Hugging Face. Se trata de una red MobileNetV2 implementada con Keras/TensorFlow que identifica 36 clases de frutas y verduras a partir de una fotografía. El modelo resuelve una tarea acotada de visión por computador: clasificación multiclase de una única imagen RGB de 128×128 píxeles, devolviendo una distribución de probabilidad sobre las 36 categorías.

El modelo es relevante por su simplicidad y ligereza: al estar basado en MobileNetV2, está pensado para entornos con recursos limitados, como aplicaciones móviles o sistemas embebidos de clasificación de productos. No obstante, se trata de un modelo de autor individual, sin licencia declarada, con cero descargas y cero likes en el momento de la consulta, y con una validación empírica muy limitada (una prueba informal sobre 45 fotos que cubre solo 9 de las 36 clases, con un 64% de acierto).

No se dispone de información sobre el tamaño del modelo en parámetros, el volumen del dataset de entrenamiento ni el proceso de ajuste fino. La model card es breve y se centra en instrucciones de uso y en las limitaciones conocidas. El repositorio aparece con un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repositorio está vacío o incompleto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional, Keras/TensorFlow) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 128×128 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | no disponible |
| Formato de pesos | H5 (`fruit_classification_model.h5`, Keras) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional con bloques residuales invertidos y conexiones lineales de cuello de botella, diseñada originalmente para clasificación de imágenes eficiente en dispositivos móviles. El modelo se construyó con Keras y se distribuye como archivo H5. La entrada es una imagen RGB de 128×128 píxeles con valores normalizados dividiendo entre 255, y la salida es un vector de 36 probabilidades, una por clase.

No se especifica en la información disponible el número de parámetros, el dataset de entrenamiento, el número de imágenes utilizadas, si se partió de pesos preentrenados en ImageNet ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el proceso de ajuste fino ni ninguna innovación técnica adicional más allá del uso de la propia arquitectura MobileNetV2.

## Capacidades

- Clasificación de imágenes de frutas y verduras en 36 clases: Apple, Banana, Beetroot, Bell pepper, Cabbage, Capsicum, Carrot, Cauliflower, Chilli pepper, Corn, Cucumber, Eggplant, Garlic, Ginger, Grapes, Jalapeno, Kiwi, Lemon, Lettuce, Mango, Onion, Orange, Paprika, Pear, Peas, Pineapple, Pomegranate, Potato, Radish, Soy beans, Spinach, Sweetcorn, Sweet potato, Tomato, Turnip y Watermelon.
- Entrada de imagen RGB de 128×128 píxeles con normalización simple (división entre 255).
- Salida de probabilidad por clase, con selección de la clase de mayor probabilidad mediante argmax.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica; las etiquetas de clase están en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación automática en cajas de autoservicio: el modelo puede etiquetar una fruta o verdura a partir de una foto tomada por la cámara del terminal, aunque su precisión limitada (64% en la prueba informal) exige validación humana o un paso de confirmación.
- Aplicaciones móviles educativas: integrado en una app que reconozca alimentos para niños o para aprendizaje nutricional, aprovechando la ligereza de MobileNetV2 para ejecutarse en el dispositivo.
- Inventario de cocina doméstica: un usuario fotografía sus productos y el modelo sugiere la categoría para llevar un registro, siempre como asistencia y no como decisión definitiva.
- Prototipado rápido de pipelines de visión: sirve como línea base para experimentar con preprocesado de imagen (redimensionado a 128×128, normalización) y evaluación de clasificadores en Keras.
- Filtrado previo en datasets de imágenes de alimentos: el modelo puede usarse para preetiquetar imágenes y priorizar la revisión manual, dado que solo cubre 36 clases y confunde categorías similares.
- Demostraciones docentes de transfer learning con MobileNetV2: útil en cursos de visión por computador para ilustrar el flujo de carga de un modelo H5, preprocesado con OpenCV y predicción con Keras.
- Clasificación en dispositivos embebidos con recursos limitados: al ser una red MobileNetV2 con entrada de 128×128, el coste computacional es bajo, aunque no se dispone de cifras de latencia ni de tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es una prueba informal del autor: 64% de acierto sobre 45 fotografías cotidianas, cubriendo solo 9 de las 36 clases. No se aportan resultados de MMLU, HumanEval, GSM8K ni de conjuntos de validación estándar de clasificación de imágenes como ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una MobileNetV2 con entrada de 128×128, se espera un consumo muy bajo, pero no se documenta.
- GPU recomendadas: no disponible; por la arquitectura, debería ejecutarse en CPU sin problema, aunque no se confirma.
- ¿Cabe en GPU de consumo? No disponible con datos del autor; por el tipo de red, es probable que sí en cualquier GPU de consumo e incluso en CPU, pero no se aporta confirmación.
- Opciones de despliegue: TensorFlow/Keras (carga del archivo H5 con `load_model`), con dependencias `tensorflow>=2.18`, `huggingface_hub`, `pillow` y `opencv-python`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificación de frutas y verduras con MobileNetV2) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Confusión entre clases visualmente similares, como limón y mango, según indica el propio autor.
- Solapamiento semántico entre clases: corn y sweetcorn, o bell pepper, capsicum y paprika, lo que puede generar predicciones ambiguas.
- El modelo siempre asigna una de las 36 clases, incluso si la imagen no contiene ninguna fruta o verdura; no hay clase de rechazo ni umbral de confianza documentado.
- Precisión limitada: 64% en una prueba informal de 45 fotos que solo cubre 9 clases, por lo que la generalización al conjunto completo de 36 clases no está validada.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas: las etiquetas están solo en inglés; no hay soporte multilingüe.
- Advertencia explícita del autor: no debe usarse para decidir si un alimento es seguro para el consumo.
- Repositorio con 0 descargas, 0 likes y tamaño reportado de 0.0 GB, lo que genera dudas sobre la disponibilidad efectiva de los pesos.
- No se documenta el dataset de entrenamiento ni el proceso de ajuste, lo que impide evaluar sesgos de dominio (iluminación, fondo, variedades locales de fruta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fatihkayaa/fruit_classification
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
