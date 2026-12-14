# crumeike/astra-resnet18-places365

## Resumen

ASTRA ResNet-18 (Places365) es un modelo de clasificación de imágenes desarrollado por crumeike (Robinson Umeike y colaboradores) que identifica el grado de daño estructural en edificios a partir de imágenes de calle tras el paso de un tornado. Se trata de un ResNet-18 preentrenado en Places365 y ajustado finamente sobre el conjunto de datos Quad-State Tornado Damage (QSTD), publicado junto al artículo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition" en Expert Systems with Applications (2026).

El modelo resuelve un problema concreto de respuesta ante desastres: la evaluación rápida y estandarizada del daño en edificaciones. Predice una de seis clases de daño según la taxonomía IN-CORE (DS0 sin daño, DS1 leve, DS2 moderado, DS3 extenso, DS4 completo y DS5 escombros), lo que permite automatizar la inspección preliminar de zonas afectadas a partir de fotografías de street-view.

Es relevante por su tamaño reducido (11,2 millones de parámetros, 0,1 GB de repositorio), su licencia MIT permisiva y su enfoque específico en un dominio de alto impacto social. Con 77,50% de exactitud en el conjunto de test QSTD y 91,82% de exactitud top-1 ordinal, ofrece un punto de partida práctico para pipelines de evaluación de daños, aunque su rendimiento en zero-shot sobre otros dominios (TMTD) cae al 44,59%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parámetros totales | 11.189.190 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo emplea una ResNet-18, una CNN residual de 18 capas con conexiones skip, inicializada con pesos preentrenados en Places365 (base de datos de escenas) y ajustada finamente sobre el conjunto QSTD. La entrada se redimensiona a 224x224 píxeles y se normaliza con la media y desviación estándar de ImageNet. La salida es una capa de clasificación de seis clases correspondientes a los estados de daño IN-CORE.

El entrenamiento se realizó durante 100 épocas con paciencia de 10, optimizador Adam, tasa de aprendizaje 0,0001, weight decay 0, batch size 64, función de pérdida cross-entropy, sin scheduler, sin dropout y con aumento de datos básico. La semilla fijada es 42 y el run identificado es `resnet18_places365_20251017_020902`. No se documenta el número de tokens ni la composición exacta del dataset, ya que los conjuntos QSTD y TMTD están pendientes de publicación. No se menciona uso de RLHF ni DPO, al tratarse de un modelo de clasificación supervisada.

## Capacidades

- Clasificación de imágenes de street-view en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación ordinal del daño: además de la clase predicha, el modelo permite medir exactitud top-1 ordinal (91,82% en QSTD), útil cuando un error entre clases adyacentes es menos grave que uno entre extremos.
- Inferencia sobre imágenes redimensionadas a 224x224 con normalización ImageNet.
- Integración con el código ASTRA mediante `hub.load_model` o la CLI `python main.py --hf_model ...`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües, al ser un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Evaluación rápida de daños tras un tornado: el modelo clasifica imágenes de calle en los seis estados IN-CORE, permitiendo a los equipos de emergencia priorizar inspecciones en zonas con mayor proporción de clases DS3-DS5 sin recorrer cada edificio manualmente.
- Triaje de imágenes aéreas o de street-view a gran escala: dado su tamaño reducido (0,1 GB) y arquitectura ligera, puede ejecutarse sobre lotes masivos de fotografías en un servidor modesto o incluso en el borde, filtrando las imágenes que requieren revisión humana.
- Priorización de recursos de respuesta: al agregar las predicciones por manzana o sector, los gestores pueden estimar la severidad media del daño y asignar cuadrillas de evaluación estructural o maquinaria de desescombro de forma proporcional.
- Seguimiento post-evento y comparación temporal: aplicando el modelo a imágenes capturadas en distintos momentos (antes y después del tornado, o en distintas fases de la recuperación), se puede cuantificar la evolución del daño y la velocidad de reconstrucción.
- Investigación en ingeniería de vientos y resiliencia: el modelo sirve como componente de referencia en estudios que correlacionan características arquitectónicas con el grado de daño observado, alineado con el enfoque del artículo ASTRA.
- Validación cruzada de evaluaciones humanas: las predicciones del modelo pueden contrastarse con las inspecciones de campo para detectar discrepancias sistemáticas o sesgos en la evaluación manual, mejorando la consistencia de los informes oficiales.
- Docencia y prototipado: por su licencia MIT y su simplicidad, es adecuado para construir demos y ejercicios prácticos sobre clasificación de imágenes en dominios de emergencia, sin las restricciones de licencia de modelos mayores.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Exactitud top-1 ordinal |
|---|---|---|---|---|
| QSTD test | 77,50 | 64,43 | 75,28 | 91,82 |
| TMTD (zero-shot) | 44,59 | 30,64 | 42,50 | 68,45 |

Los resultados sobre TMTD son zero-shot: el modelo no fue entrenado con imágenes de ese conjunto. No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de visión estándar, al tratarse de una tarea de clasificación específica de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precisión completa (11,2 millones de parámetros en FP32 ocupan aproximadamente 45 MB, más activaciones y buffers de entrada de 224x224).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como NVIDIA GTX 1650, RTX 3050, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU con latencias aceptables para lotes moderados.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime, o integración con el repositorio ASTRA (https://github.com/crumeike/ASTRA). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA ResNet-18 (Places365) | 11,2 M | 224x224 px | 77,50% accuracy en QSTD; 44,59% zero-shot en TMTD | MIT | Hugging Face |
| ResNet-18 (ImageNet) | 11,7 M | 224x224 px | No evaluado en QSTD en la información disponible | BSD-3 / MIT según implementación | Amplia (torchvision) |
| ResNet-50 (ImageNet) | 25,6 M | 224x224 px | No evaluado en QSTD en la información disponible | BSD-3 / MIT según implementación | Amplia (torchvision) |
| Otros clasificadores de daño post-desastre | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros modelos sobre el mismo conjunto QSTD, por lo que la comparación cuantitativa directa no es posible. La comparación con ResNet-18 y ResNet-50 estándar es estructural (misma familia arquitectónica), no de rendimiento en la tarea.

## Limitaciones y advertencias

- El rendimiento cae notablemente en zero-shot sobre TMTD (44,59% de accuracy, 30,64 de Macro-F1), lo que indica una baja generalización a dominios no vistos; no debe usarse en regiones o tipos de imagen distintos sin reentrenamiento o validación previa.
- El Macro-F1 en QSTD (64,43) es inferior al accuracy (77,50), lo que sugiere un rendimiento desigual entre clases, probablemente peor en las clases minoritarias (DS1, DS2 o DS5); conviene revisar la matriz de confusión antes de producción.
- Riesgo de alucinación en sentido clasificatorio: el modelo siempre asigna una de las seis clases, incluso ante imágenes ambiguas, de baja calidad o no relacionadas con edificios, sin mecanismo de abstención documentado.
- Sesgos potenciales derivados del dataset QSTD (región geográfica concreta, tipo de vivienda, condiciones de iluminación y captura); no se documenta análisis de sesgo en la información disponible.
- Limitaciones de contexto e idioma no aplican (modelo de visión), pero sí la limitación de resolución fija a 224x224, que puede perder detalle en daños finos.
- Licencia MIT: permite uso comercial y modificación con atribución y sin garantía; aun así, para aplicaciones críticas de respuesta ante desastres se recomienda validación humana y no delegar decisiones de seguridad exclusivamente en el modelo.
- Los conjuntos QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducibilidad completa y la auditoría del entrenamiento.
- No se documentan tasas de error por subgrupo (tipo de edificio, ángulo de cámara, oclusión), un caveat importante para despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-resnet18-places365
- Repositorio de código ASTRA: https://github.com/crumeike/ASTRA
- Artículo (DOI): https://doi.org/10.1016/j.eswa.2026.133915
- Places365 (dataset de preentrenamiento): https://places2.csail.mit.edu/
- Taxonomía IN-CORE: no disponible en la información proporcionada
