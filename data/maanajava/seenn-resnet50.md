# maanajava/seenn-resnet50

## Resumen

SeeNN ResNet-50 es un modelo de clasificación de imágenes médicas publicado en Hugging Face por el usuario maanajava. Se trata de un ResNet-50 preentrenado y afinado para clasificar exploraciones de retina (scans) en cuatro categorías oftalmológicas: CNV (neovascularización coroidea), DME (edema macular diabético), DRUSEN y NORMAL. El modelo se entrenó en cuadernos Jupyter sobre una GPU NVIDIA L4 y se seleccionó mediante búsqueda de semillas, alcanzando un macro F1 de validación de 0,9465 en la semilla 7616, época 4.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una red convolucional clásica de visión por computador, con aproximadamente 25,6 millones de parámetros en su configuración estándar de ResNet-50, aunque el autor no declara explícitamente el recuento en la model card. Su relevancia radica en ser un ejemplo de modelo de diagnóstico asistido por imagen con licencia y procedencia poco documentadas, lo que exige cautela antes de cualquier uso.

La model card es extremadamente escueta: no especifica licencia, idiomas, pipeline ni composición del dataset de entrenamiento. El autor advierte explícitamente que el modelo no ha sido examinado por profesionales médicos y que su uso es exclusivamente de investigación. El repositorio ocupa 0,1 GB e incluye pesos en formato PyTorch (.pt) y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parámetros totales | no disponible (ResNet-50 estándar: ~25,6 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 248×248 píxeles, 1 canal) |
| Tipos de cuantización | no disponible (se distribuye en float32 PyTorch y ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50, una red neuronal convolucional con bloques residuales que mitiga el problema del desvanecimiento del gradiente mediante conexiones de identidad. La entrada es una imagen de un solo canal (escala de grises) de 248×248 píxeles, normalizada o estandarizada previamente según el script `standardize.py` del repositorio. La salida es un vector de 4 probabilidades correspondiente a las clases CNV, DME, DRUSEN y NORMAL, en ese orden.

El entrenamiento se realizó en los cuadernos `notebooks/03_resnet50.ipynb` sobre una GPU NVIDIA L4, con PyTorch 2.14.1+cu130 y torchvision 0.29.1+cu130. El autor probó tres semillas (7615, 7616, 7617) y seleccionó la mejor por macro F1 de validación: la semilla 7616 en la época 4, con un valor de 0,9465. No se especifica el número de tokens (no aplica), el tamaño del dataset, la composición de las imágenes, ni si hubo aumento de datos, regularización o ajuste fino de capas. Tampoco se documenta el origen de las exploraciones retinales ni el marco ético o regulatorio del dataset.

## Capacidades

- Clasificación de imágenes de retina en cuatro categorías: CNV, DME, DRUSEN y NORMAL.
- Inferencia por línea de comandos mediante `predict.py`, que acepta rutas a imágenes y genera un CSV de predicciones.
- Inferencia en Python cargando el modelo con `resnet50.load_model` y llamando a `predict.predict`.
- Inferencia sin PyTorch mediante el modelo ONNX `resnet50_best.onnx` con onnxruntime, entrada float32 de forma (N, 1, 248, 248) en rango 0-255 ya estandarizada, salida (N, 4).
- Estandarización previa de las imágenes incluida en el pipeline (`standardize.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- **Investigación en oftalmología computacional**: el modelo puede utilizarse como línea base para comparar arquitecturas convolucionales en la clasificación de exploraciones retinales, dado que ofrece un punto de partida reproducible con métricas de validación documentadas (macro F1 0,9465).
- **Prototipado de sistemas de triaje asistido**: en un entorno de laboratorio, el modelo podría integrarse en un pipeline que reciba imágenes de fondo de ojo y genere una etiqueta preliminar entre las cuatro clases, siempre con revisión humana obligatoria y sin uso clínico.
- **Docencia y demostración de pipelines de visión médica**: el repositorio incluye scripts de predicción y un modelo ONNX, lo que facilita su uso en cursos o talleres sobre clasificación de imágenes médicas con PyTorch y onnxruntime.
- **Validación de técnicas de estandarización de imágenes**: el script `standardize.py` y la entrada de 248×248 permiten estudiar cómo afecta el preprocesado a la clasificación de scans retinales en un entorno controlado.
- **Evaluación comparativa de formatos de despliegue**: al ofrecer pesos en PyTorch y ONNX, el modelo sirve para medir diferencias de latencia y precisión entre ambos backends en hardware modesto.
- **Generación de datasets etiquetados de forma automática (con supervisión)**: en investigación, el modelo podría preetiquetar grandes lotes de imágenes para su posterior revisión manual, acelerando la anotación de conjuntos retinales.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la model card es el macro F1 de validación del modelo seleccionado:

| Métrica | Valor |
|---|---|
| Macro F1 (validación, semilla 7616, época 4) | 0,9465 |
| Semillas probadas | 7615, 7616, 7617 |

No se han publicado resultados de benchmarks adicionales (exactitud, precisión, recall por clase, AUC, matrices de confusión) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el modelo ResNet-50 (~100 MB de pesos), más el espacio para lotes de imágenes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA L4, pero la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, así como en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo (script `predict.py`), onnxruntime con el archivo ONNX, o integración en pipelines personalizados de Python.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del tamaño del lote, aunque para una ResNet-50 en GPU moderna se espera un throughput alto (cientos de imágenes por segundo), sin datos confirmados por el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeeNN ResNet-50 (este) | ResNet-50 | ~25,6 M (no declarado) | Imagen 248×248, 1 canal | no disponible | Hugging Face, pesos .pt y .onnx |
| ResNet-50 estándar (torchvision) | ResNet-50 | ~25,6 M | Imagen 224×224, 3 canales | BSD-3-Clause | torchvision |
| EfficientNet-B0 | CNN con compound scaling | ~5,3 M | Imagen 224×224, 3 canales | Apache 2.0 (según implementación) | timm, torchvision |
| ViT-B/16 | Transformer de visión | ~86 M | Imagen 224×224, parches 16×16 | Apache 2.0 (según implementación) | timm, Hugging Face |

La comparación se limita a arquitecturas genéricas de visión, ya que no se dispone de otros modelos especializados en clasificación de scans retinales con los que contrastar directamente en la información proporcionada. Los datos de licencia y parámetros de los modelos alternativos corresponden a sus implementaciones de referencia y no a este repositorio.

## Limitaciones y advertencias

- **Uso exclusivamente de investigación**: el autor advierte explícitamente que el modelo no ha sido examinado por profesionales médicos y que no debe usarse en diagnóstico clínico.
- **Licencia no especificada**: al no declararse licencia, no se puede garantizar el uso comercial ni la redistribución; es necesario contactar con el autor antes de cualquier uso más allá de la investigación.
- **Dataset de entrenamiento no documentado**: se desconoce el origen, tamaño, composición y posibles sesgos de las imágenes retinales utilizadas, lo que impide evaluar su representatividad demográfica y clínica.
- **Riesgo de alucinación y falsos positivos/negativos**: como todo clasificador, puede asignar etiquetas erróneas con alta confianza; no se han publicado métricas por clase ni matrices de confusión.
- **Idioma y contexto**: no aplica soporte multilingüe ni contexto textual; el modelo solo procesa imágenes de un canal en un formato y tamaño concretos.
- **Formato de entrada rígido**: requiere imágenes estandarizadas según `standardize.py` y un tamaño de 248×248; desviaciones en el preprocesado pueden degradar el rendimiento.
- **Sin garantías de mantenimiento**: el repositorio tiene 0 descargas y 0 likes, y no se documenta soporte ni actualizaciones posteriores a diciembre de 2026.
- **Caveat para producción**: cualquier despliegue en un entorno real requeriría validación externa, auditoría de sesgos y cumplimiento normativo sanitario, ninguno de los cuales está cubierto por la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maanajava/seenn-resnet50
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
