# Deeksha-salian-123/E-waste-Classification

## Resumen

E-waste-Classification es un clasificador de imágenes basado en EfficientNetV2S, desarrollado por el usuario Deeksha-salian-123, que forma parte de una aplicación llamada CircuitCycle. Su propósito es identificar componentes de portátiles (hasta 11 categorías distintas) a partir de una fotografía y determinar si el componente es peligroso o no, además de ofrecer recomendaciones de reciclaje por estado en la India. El modelo está integrado en una aplicación Flask con frontend HTML y una interfaz alternativa en Streamlit.

El modelo resuelve un problema concreto de gestión de residuos electrónicos: facilitar al usuario la clasificación de componentes de e-waste y su correcta eliminación. No se trata de un modelo de lenguaje, sino de un clasificador de imágenes de visión por computadora, por lo que las especificaciones habituales de contexto, parámetros o cuantización no aplican directamente.

La relevancia del proyecto radica en su enfoque práctico y localizado (India), aunque su alcance es limitado: no hay información publicada sobre benchmarks, licencia, idiomas ni métricas de rendimiento. El repositorio incluye el modelo entrenado, el mapeo de clases y un umbral de rechazo para imágenes inciertas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNetV2S (TensorFlow/Keras) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (incluido en el repositorio, presumiblemente formato Keras/TensorFlow) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura EfficientNetV2S, una red neuronal convolucional de la familia EfficientNetV2, preentrenada en ImageNet y ajustada para clasificar 11 categorías de componentes de portátil: Battery, Keyboard, Motherboard, RAM, WifiCard, Speaker, HardDiskDrive, LCDScreen, SSD, CPUFan y Processor. El entrenamiento se realiza con TensorFlow/Keras y utiliza únicamente las carpetas de datos crudos, excluyendo la carpeta pre-aumentada para evitar fuga de datos. La división es determinista: 80% entrenamiento, 10% validación y 10% test reservado, con gestión de duplicados exactos para evitar conflictos de etiquetas.

El pipeline incluye un script de auditoría del dataset (`backend.inspect_dataset`) que reporta recuentos por clase, dimensiones, imágenes corruptas y duplicados byte a byte. El entrenamiento se lanza con `backend.train_model` y permite especificar arquitectura, fracción de validación, fracción de test y semilla. También se incluye un modo benchmark que estima tiempos de época e inferencia con lotes sintéticos. No se especifica el número de tokens ni composición del dataset más allá de las 11 categorías, ni si hubo técnicas de aumento de datos más allá de la carpeta pre-aumentada mencionada.

## Capacidades

- Clasificación de imágenes de componentes de portátil en 11 categorías.
- Detección de componentes peligrosos (hazardous) frente a no peligrosos.
- Recomendación de puntos de reciclaje por estado en la India.
- Rechazo de imágenes inciertas mediante un umbral de confianza configurable (devuelve "unknown").
- Interfaz web con Flask (subida de imagen o captura desde cámara).
- Interfaz alternativa en Streamlit.
- Registro e inicio de sesión de usuarios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Clasificación de residuos electrónicos en puntos limpios: el usuario fotografía un componente de portátil y el modelo indica la categoría y si es peligroso, facilitando la separación en origen.
- Aplicación móvil o web para ciudadanos: mediante la interfaz Flask o Streamlit, un usuario puede subir una foto desde el móvil y obtener una recomendación de reciclaje adaptada a su estado en la India.
- Educación ambiental: el modelo puede integrarse en talleres o campañas de concienciación para mostrar cómo identificar componentes de e-waste y su tratamiento.
- Automatización de inventario en talleres de reparación: clasificación rápida de componentes desmontados para su registro o reciclaje.
- Investigación sobre visión artificial aplicada a residuos: el repositorio sirve como base reproducible para entrenar y evaluar clasificadores de e-waste con EfficientNetV2S.
- Prototipado de sistemas de recomendación geolocalizada: el modelo se combina con una base de datos de puntos de reciclaje por estado, demostrando un flujo completo de clasificación y acción.
- Docencia en machine learning: el proyecto incluye scripts de auditoría, entrenamiento, benchmark y evaluación independiente, útil para enseñar buenas prácticas de división de datos y detección de duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (EfficientNetV2S es un modelo de visión relativamente ligero, pero no se especifica el uso de memoria).
- GPU recomendadas: el autor menciona una NVIDIA RTX 4050 en el entorno de desarrollo, aunque TensorFlow en Windows nativo solo expone CPU; se recomienda WSL2/Linux con CUDA para aceleración.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de EfficientNetV2S, pero no se confirma en la documentación.
- Opciones de despliegue: Flask (servidor web), Streamlit (interfaz alternativa), TensorFlow/Keras para inferencia.
- Latencia y throughput: no disponibles; el script de benchmark puede estimarlos con lotes sintéticos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros clasificadores de e-waste comparables en la información suministrada.

## Limitaciones y advertencias

- No se especifica licencia, lo que impide conocer las restricciones de uso comercial.
- No hay información sobre sesgos del dataset ni sobre la diversidad de las imágenes de entrenamiento (posibles sesgos hacia fondos, iluminación o cámaras concretas).
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí riesgo de clasificación errónea en imágenes fuera de distribución; el umbral de rechazo mitiga parcialmente este problema.
- El alcance geográfico de las recomendaciones de reciclaje se limita a la India.
- El modelo solo reconoce 11 categorías de componentes de portátil; no cubre otros tipos de e-waste.
- El entorno de entrenamiento en Windows nativo solo usa CPU, lo que puede ralentizar el reentrenamiento.
- No hay métricas de precisión, recall o F1 publicadas, por lo que no se puede evaluar su fiabilidad en producción.
- La fecha de creación del repositorio (2026) es futura respecto a la fecha actual, lo que sugiere un posible error en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Deeksha-salian-123/E-waste-Classification
- Repositorio GitHub: https://github.com/Ewaste-Classification/E-waste-classification-and-recycling-recommendations.git
