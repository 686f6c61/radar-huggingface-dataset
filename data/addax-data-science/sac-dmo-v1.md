# Addax-Data-Science/SAC-DMO-v1

## Resumen

SAC-DMO-v1 es un repositorio de modelos de visión por computador redistribuido por Addax Data Science para facilitar su integración en AddaxAI, una plataforma de análisis de imágenes de fauna. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo: el contenido corresponde al clasificador de pequeños animales del proyecto `small-animal-classifier` de agentmorris, empaquetado para su uso directo en flujos de cámaras trampa y clasificación de imágenes de campo.

El repositorio actúa como espejo de distribución: agrupa los pesos y los ficheros de licencia y atribución del modelo original bajo una licencia Apache 2.0, manteniendo la trazabilidad hacia el proyecto de origen. El tamaño del repositorio es de 1,2 GB, coherente con un conjunto de pesos de un clasificador de imágenes basado en redes convolucionales o Vision Transformers de tamaño moderado, aunque la model card no detalla la arquitectura concreta.

Su relevancia es práctica: simplifica el despliegue de clasificación de fauna en pipelines de AddaxAI sin obligar al usuario a resolver manualmente dependencias, licencias y atribuciones. No obstante, al no publicarse especificaciones técnicas, benchmarks ni detalles de entrenamiento en la información disponible, cualquier evaluación rigurosa del rendimiento debe remitirse al repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 1,2 GB; probablemente pesos de framework de deep learning, sin confirmar) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura del modelo: no se indica si se trata de una CNN (por ejemplo, una familia ResNet o EfficientNet), de un Vision Transformer o de un ensemble. Tampoco se detallan el número de parámetros, la resolución de entrada, el número de clases de salida ni la función de pérdida empleada.

Respecto al entrenamiento, la model card únicamente referencia el dataset California Small Animals (CDFW, distribuido vía LILA BC bajo CC BY 4.0) y muestra cuatro imágenes de validación del repositorio original. No se documentan el volumen de imágenes de entrenamiento, la composición del dataset, técnicas de aumento de datos, ni si hubo ajuste fino supervisado, destilación o entrenamiento con datos adicionales. Cualquier detalle técnico debe consultarse en el repositorio `agentmorris/small-animal-classifier`.

## Capacidades

- Clasificación de imágenes de pequeños animales, orientada a datos de cámaras trampa y fotografía de campo.
- Integración directa con AddaxAI para el procesado por lotes de imágenes.
- Etiquetado de especies o categorías de fauna pequeña según las clases del modelo original (lista de clases no disponible en esta ficha).
- Uso como componente de un pipeline de análisis de biodiversidad, combinable con detección previa de objetos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad generativa.
- No se documentan capacidades multilingües (no aplica a la tarea).

## Casos de uso

- Monitorización de biodiversidad con cámaras trampa: el clasificador procesa las imágenes capturadas y asigna etiquetas de pequeños animales, reduciendo la revisión manual en estudios de campo con miles de imágenes.
- Investigación ecológica a gran escala: permite clasificar lotes de imágenes de proyectos de ciencia ciudadana o de agencias ambientales, como el dataset California Small Animals, para estimar presencia y frecuencia de especies.
- Automatización de inventarios faunísticos: integrado en AddaxAI, se puede ejecutar sobre carpetas completas de imágenes para generar inventarios preliminares que después revisa un experto.
- Filtrado previo en pipelines de anotación: se usa como primera etapa para descartar imágenes sin animales pequeños y priorizar las que requieren anotación humana detallada.
- Docencia y formación en visión por computador aplicada: sirve como ejemplo reproducible de clasificación de imágenes con licencia permisiva y atribución clara.
- Despliegue en estaciones de campo con recursos limitados: al tratarse de un clasificador de tamaño moderado (repositorio de 1,2 GB), es candidato a ejecutarse en hardware modesto, aunque el rendimiento real no está documentado.
- Reutilización en proyectos propios: la licencia Apache 2.0 permite incorporar los pesos en herramientas comerciales o internas, siempre respetando la atribución del proyecto original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un clasificador de imágenes de tamaño moderado suele requerir entre 1 y 4 GB de VRAM en precisión FP16, pero este dato no está confirmado para este modelo.
- GPU recomendadas: no disponible. Para inferencia de clasificación de imágenes, una GPU consumer de gama media (por ejemplo, RTX 3060 o superior) suele ser suficiente en modelos de este tamaño, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: probablemente sí, dado el tamaño del repositorio (1,2 GB), aunque no está verificado.
- Opciones de despliegue: no documentadas. Al integrarse en AddaxAI, se espera un runtime de deep learning estándar (PyTorch o similar), pero no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAC-DMO-v1 (este repositorio) | Clasificación de pequeños animales | no disponible | no aplica | Apache 2.0 | Hugging Face |
| agentmorris/small-animal-classifier (origen) | Clasificación de pequeños animales | no disponible | no aplica | Apache 2.0 | GitHub |
| Megadetector (referencia del ecosistema de cámaras trampa) | Detección de animales | no disponible en esta ficha | no aplica | no disponible en esta ficha | GitHub |
| Modelos de clasificación de fauna de LILA BC | Clasificación de especies | no disponible | no aplica | variable según modelo | LILA BC |

La comparación cuantitativa no es posible con la información disponible; se recomienda consultar los repositorios originales para obtener métricas de precisión por clase y curvas de confusión.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo; al entrenarse probablemente con datos regionales (California Small Animals), el rendimiento puede degradarse en fauna de otras geografías.
- Riesgo de falsos positivos y confusiones entre especies visualmente similares; no hay métricas publicadas para cuantificarlo.
- No se especifican limitaciones de resolución, condiciones de iluminación, oclusión o calidad de imagen.
- El repositorio es una redistribución: la responsabilidad sobre el comportamiento del modelo recae en el proyecto original, y las actualizaciones pueden no reflejarse aquí.
- Aunque la licencia del repositorio es Apache 2.0, el usuario debe revisar las licencias y atribuciones individuales de los componentes y del dataset de origen (CC BY 4.0 para California Small Animals).
- No apto para decisiones críticas de conservación sin validación humana: la clasificación automática debe tratarse como un paso de triaje.
- Ausencia total de benchmarks y de ficha técnica detallada: no se recomienda su uso en producción sin una evaluación previa sobre datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Addax-Data-Science/SAC-DMO-v1
- Proyecto original (GitHub): https://github.com/agentmorris/small-animal-classifier
- Licencia del proyecto original: https://github.com/agentmorris/small-animal-classifier/blob/main/LICENSE
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
- Dataset California Small Animals (CDFW, vía LILA BC): no disponible enlace directo en la información proporcionada
