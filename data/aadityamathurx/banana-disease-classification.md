# AadityaMathurX/Banana-Disease-Classification

## Resumen

Banana-Disease-Classification es un modelo de clasificación de imágenes desarrollado por AadityaMathurX que identifica enfermedades en hojas de banano a partir de fotografías. Se trata de un clasificador de visión por computador construido sobre DenseNet121 y entrenado con Keras/TensorFlow, que distingue entre siete categorías de enfermedad y una clase de hoja sana, devolviendo además una puntuación de confianza para cada predicción.

El modelo resuelve un problema agronómico concreto: la detección temprana de patologías del banano como la Sigatoka negra, la Sigatoka amarilla, el virus del mosaico de la bráctea, la enfermedad de Moko o el mal de Panamá, que causan pérdidas significativas en cultivos. Al empaquetarse con una interfaz Gradio, el autor busca facilitar su uso por parte de personal no técnico mediante la subida de una imagen.

No es un modelo de lenguaje ni un transformer generativo: es un clasificador de imágenes de tamaño reducido (repo de 0,4 GB, pesos en formato Keras nativo). La información pública disponible es escasa y la model card contiene inconsistencias (menciona ocho clases pero enumera siete), por lo que varios datos técnicos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (red neuronal convolucional) con cabecera de clasificación |
| Parametros totales | no disponible (DenseNet121 tiene aproximadamente 8 millones en su variante ImageNet, pero no se confirma la configuración exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Keras nativo (`.keras`), fichero `banana_disease_densenet121.keras` |

## Arquitectura y entrenamiento

El modelo emplea DenseNet121, una CNN con conexiones densas entre capas que favorece la reutilización de características y reduce el número de parámetros frente a arquitecturas equivalentes. La cabecera de clasificación se ha adaptado a las clases del problema (enfermedades del banano), probablemente mediante transfer learning desde pesos preentrenados en ImageNet, aunque la model card no detalla si se congelaron capas, qué tasa de aprendizaje se usó ni cuántas épocas se entrenó.

El conjunto de datos (`banana_dataset/`) se organiza en carpetas por clase y contiene imágenes de hojas de banano. No se especifica el número de imágenes por clase, la resolución de entrada, las técnicas de aumento de datos aplicadas ni si hubo validación cruzada. Tampoco se documenta ningún proceso de ajuste fino con RLHF/DPO (no aplicable a este tipo de modelo) ni innovaciones técnicas destacables más allá del uso de transfer learning estándar.

## Capacidades

- Clasificación de imágenes de hojas de banano en categorías de enfermedad y estado sano.
- Predicción con puntuación de confianza por clase.
- Interfaz Gradio para subida de imágenes y visualización del diagnóstico.
- Script de entrenamiento (`banana_disease.py`) para reentrenar el modelo con datos propios.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.

## Casos de uso

- Diagnóstico asistido en campo: un técnico agrícola sube una foto de una hoja sospechosa a la app Gradio y obtiene la clase de enfermedad con su confianza, lo que permite priorizar inspecciones presenciales.
- Triaje en cooperativas bananeras: centralizar imágenes recibidas de agricultores y clasificarlas automáticamente para derivar los casos de Sigatoka o Moko a especialistas.
- Herramienta educativa para formación agrónoma: mostrar a estudiantes las diferencias visuales entre Sigatoka negra, Sigatoka amarilla, Moko y virus del mosaico de la bráctea mediante predicciones sobre imágenes de ejemplo.
- Filtro previo en sistemas de monitorización con drones: procesar capturas aéreas de hojas y descartar las sanas, reduciendo el volumen de imágenes que revisa un experto.
- Base para una app móvil de extensión agraria: integrar el fichero `.keras` en una aplicación ligera que funcione sin conexión en zonas rurales con conectividad limitada.
- Reentrenamiento y adaptación regional: usar `banana_disease.py` para ajustar el modelo a variedades locales o condiciones de iluminación específicas de una plantación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; DenseNet121 en precisión completa ocupa del orden de cientos de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU para inferencia puntual. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) acelera el procesamiento por lotes.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: TensorFlow/Keras nativo, aplicación Gradio (`app.py`), contenedores Docker con Python y TF, o exportación a TensorFlow Lite / ONNX para entornos móviles (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; para una sola imagen en CPU el orden de magnitud esperable es de decenas a cientos de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Banana-Disease-Classification (AadityaMathurX) | DenseNet121 | 7-8 clases de banano | Imagen (resolución no disponible) | no disponible | Hugging Face, 15 descargas |
| Modelos de clasificación de enfermedades vegetales en PlantVillage | Diversas CNN (ResNet, MobileNet, EfficientNet) | Decenas de cultivos y enfermedades | Imagen | Variable según autor | Repositorios académicos y Hugging Face |
| Clasificadores genéricos ImageNet (DenseNet121 original) | DenseNet121 | 1000 clases genéricas | Imagen 224x224 | BSD-3 en el código de referencia | TensorFlow/Keras, torchvision |

La comparación cuantitativa con alternativas no está disponible porque el autor no publica métricas de precisión, recall ni matriz de confusión.

## Limitaciones y advertencias

- La model card menciona ocho clases pero solo enumera siete; existe una inconsistencia que puede afectar a la interpretación de las salidas.
- No se documenta la licencia, lo que impide confirmar si el uso comercial está permitido; es un riesgo legal para producción.
- No hay métricas publicadas (accuracy, F1, matriz de confusión), por lo que no se puede evaluar su fiabilidad real.
- El dataset no está descrito en tamaño ni composición; es probable un desequilibrio entre clases y un riesgo de sobreajuste.
- Un clasificador entrenado con imágenes de un entorno concreto puede degradarse con cambios de iluminación, fondo, variedad de banano o calidad de cámara.
- Riesgo de falsos negativos en enfermedades tempranas: no debe sustituir el diagnóstico de un fitopatólogo.
- No hay información sobre sesgos geográficos ni sobre la procedencia de las imágenes de entrenamiento.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AadityaMathurX/Banana-Disease-Classification
- Pesos del modelo: https://huggingface.co/AadityaMathurX/Banana-Disease-Classification/blob/main/banana_disease_densenet121.keras
- Repositorio GitHub del proyecto: https://github.com/adityamathur456/banana-disease-classificator
- Documentación de DenseNet en Keras: https://keras.io/api/applications/densenet/
- Documentación de Gradio: https://www.gradio.app/docs
