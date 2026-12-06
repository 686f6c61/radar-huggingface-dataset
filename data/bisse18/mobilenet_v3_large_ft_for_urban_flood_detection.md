# Bisse18/Mobilenet_V3_Large_FT_for_urban_flood_detection

## Resumen

MobileNetV3Large FT for urban flood detection es un clasificador de imágenes desarrollado por Bisse18 (Guilherme Bisse Alves Rodrigues y colaboradores) en el marco de un proyecto de investigación de grado. El modelo estima el nivel de agua de un río a partir de imágenes de cámara fija capturadas en São Carlos (SP, Brasil), clasificando cada imagen en uno de cuatro estados: `low`, `medium`, `high` y `flood`. Se apoya en una columna vertebral MobileNetV3Large preentrenada en ImageNet, a la que se añade una cabeza densa con dropout, y opera sobre entradas RGB de 224×224 píxeles.

Su relevancia radica en dos decisiones de diseño concretas: la orientación a despliegue en el borde (edge deployment) gracias a la ligereza de MobileNetV3Large, y el tratamiento de la incertidumbre mediante predicción conformal condicionada por clase, que devuelve conjuntos de predicción en lugar de una única etiqueta. El modelo aborda además el problema del fuerte desbalanceo de clases, ya que los eventos de inundación son poco frecuentes en el conjunto de datos.

El modelo se distribuye en formato Keras (`.keras`) junto con los umbrales conformales calibrados y el cuaderno de entrenamiento. Está publicado bajo licencia Apache 2.0, aunque los datos de entrenamiento originales tienen licencia CC BY-NC-SA 4.0, lo que introduce una caveat importante para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3Large (ImageNet) + GAP → Dense(512, ReLU, L2 1e-4) → Dropout(0.4) → Dense(4, softmax) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224×3) |
| Tipos de cuantización | no disponible (pesos en formato Keras nativo; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (etiquetas de clase y documentación); el modelo no procesa texto |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento CC BY-NC-SA 4.0 |
| Formato de pesos | `.keras` (TensorFlow/Keras); umbrales en `.npy` |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en una CNN MobileNetV3Large preentrenada en ImageNet, seguida de un global average pooling, una capa densa de 512 unidades con activación ReLU y regularización L2 de 1e-4, dropout de 0.4 y una capa de salida densa de 4 unidades con softmax. El preprocesamiento de píxeles (escala [0, 255]) está integrado dentro del modelo. La función de pérdida es sparse categorical focal loss con γ = 2.0 y α ponderado por clase, lo que mitiga el desbalanceo severo entre clases.

El entrenamiento se realizó en dos fases: una primera con la columna vertebral congelada, optimizador Adam con tasa 1e-5; y una segunda en la que se descongelan las 50 capas superiores de la columna, con Adam a 5e-6 y ReduceLROnPlateau. En ambas fases se aplicó early stopping sobre la pérdida de validación. La partición de datos es out-of-time: todas las imágenes de 2020 se reservan como test, y el resto de años se dividen en entrenamiento (60%), validación (15%) y calibración conformal (25%), estratificando por clase. Se empleó remuestreo balanceado por clase (2.000 imágenes `low` submuestreadas y 200 de cada otra clase sobremuestreadas con reemplazo por época), aumento de datos condicionado por clase con Albumentations (transformaciones suaves para `low`/`medium` y efectos meteorológicos agresivos como lluvia, niebla y sombras para `high`/`flood`) y enmascaramiento semántico: con probabilidad del 50% se oscurece el fondo usando una máscara de segmentación de agua para forzar al modelo a centrarse en la región del río.

La innovación técnica principal es la capa de predicción conformal condicionada por clase (α = 0.05) con fallback a argmax cuando el conjunto de predicción queda vacío. Los umbrales mínimos de confianza por clase son: `low` 71,85%, `medium` 38,49%, `high` 10,07% y `flood` 52,79%.

## Capacidades

- Clasificación de imágenes RGB de 224×224 en cuatro estados de nivel de agua: `low`, `medium`, `high` y `flood`.
- Predicción puntual mediante argmax sobre las probabilidades softmax.
- Predicción con incertidumbre cuantificada: devuelve un conjunto conformal de clases plausibles dado un nivel de confianza objetivo (α = 0.05).
- Fallback determinista a argmax cuando el conjunto conformal es vacío.
- Diseñado para despliegue en el borde gracias a la eficiencia computacional de MobileNetV3Large.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es exclusivamente un clasificador de imágenes.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Monitorización de niveles de río con cámara fija: el modelo se integra en un pipeline que captura imágenes periódicas de una cámara situada en el río y clasifica el estado del agua, permitiendo alertas tempranas cuando la predicción es `high` o `flood`. Es adecuado por su bajo coste computacional y su capacidad de ejecutarse en dispositivos de borde junto a la cámara.
- Despliegue en dispositivos de borde con recursos limitados: al emplear MobileNetV3Large, el modelo puede ejecutarse en hardware embebido o en GPUs de consumo, lo que facilita instalaciones remotas sin infraestructura de servidor dedicada.
- Sistemas de alerta con cuantificación de incertidumbre: el conjunto conformal permite que el sistema de alerta solo actúe cuando la clase `flood` está incluida en el conjunto de predicción, reduciendo falsos positivos en escenarios donde la confianza es baja.
- Investigación en visión por computador aplicada a desastres naturales: sirve como referencia reproducible (cuaderno de entrenamiento incluido) para estudiar técnicas de focal loss, aumento condicionado por clase y predicción conformal en problemas con desbalanceo extremo.
- Prototipado de sistemas de vigilancia ambiental: permite validar rápidamente la viabilidad de un pipeline de clasificación de imágenes en un nuevo emplazamiento antes de invertir en anotación y reentrenamiento específicos.
- Docencia y experimentación con predicción conformal: el par de ficheros `conformal_thresholds.npy` y `conformal_qhats.npy` junto con el cuaderno facilitan la reproducción y el estudio de la calibración conformal condicionada por clase en un caso real.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test out-of-time (año 2020), según la model card:

| Métrica | Valor |
|---|---|
| Exactitud global (argmax) | 96,48% |
| F1-score de la clase `flood` (tras fallback conformal) | 78,65% |
| Cobertura conformal (objetivo 95%, α = 0,05) | 90,84% |
| Tamaño medio del conjunto de predicción | 0,98 |
| Exactitud balanceada | 72,69% |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de MobileNetV3Large (del orden de millones de parámetros), la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos unos pocos GB de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer actual (por ejemplo, series RTX 30/40) e incluso en hardware embebido.
- Opciones de despliegue: TensorFlow/Keras (carga directa del `.keras`), TensorFlow Serving, TensorFlow Lite para borde; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos de detección de inundaciones en la información proporcionada. Como referencia cualitativa, se podría comparar con otras CNN ligeras para clasificación de imágenes (MobileNetV3Small, EfficientNet-B0, ResNet-50), pero no se han publicado métricas de este modelo frente a ellas en la información disponible.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileNetV3Large FT flood (este) | no disponible | 224×224×3 | Apache 2.0 (pesos) | Hugging Face |
| MobileNetV3Small | no disponible | 224×224×3 | Apache 2.0 (upstream) | TensorFlow/Keras |
| EfficientNet-B0 | no disponible | 224×224×3 | Apache 2.0 (upstream) | TensorFlow/Keras |
| ResNet-50 | no disponible | 224×224×3 | Apache 2.0 (upstream) | TensorFlow/Keras |

## Limitaciones y advertencias

- Entrenado con imágenes de una única cámara y ubicación; el rendimiento en otros ríos, puntos de vista o cámaras es desconocido.
- La clase `flood` es rara: su F1-score (78,65%) es inferior a la exactitud global, dominada por la clase `low`. La exactitud balanceada (72,69%) refleja mejor el rendimiento real.
- La cobertura conformal empírica en el test de 2020 (90,84%) queda por debajo del objetivo del 95%, consistente con un cambio de distribución entre los años de calibración y el año de test, que rompe el supuesto de intercambiabilidad de la predicción conformal.
- El modelo es un artefacto de investigación y no debe usarse como única base para alertas de inundación o decisiones de seguridad.
- Los datos de entrenamiento tienen licencia CC BY-NC-SA 4.0 (no comercial), lo que puede restringir el uso comercial del modelo aunque los pesos se publiquen bajo Apache 2.0; conviene revisar la compatibilidad antes de un despliegue comercial.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en escenarios visualmente distintos a los de entrenamiento; la predicción conformal mitiga parcialmente este riesgo pero no lo elimina.
- No se documentan sesgos específicos más allá del desbalanceo de clases y la dependencia de un único emplazamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bisse18/Mobilenet_V3_Large_FT_for_urban_flood_detection
- Paper (incluido en el repositorio): paper.pdf
- Cuaderno de entrenamiento y evaluación: flood-detection-model-training.ipynb (Kaggle)
- Dataset de imágenes: River Images at São Carlos (Kaggle, `caetanoranieri/river-images-at-sao-carlos`)
- Máscaras de segmentación de agua: `guilhermebisse/sao-carlos-river-masks-full-batch` (Kaggle)
- Cita: Rodrigues, G. B. A., Rocha, A. L. M., Ueyama, J., Ranieri, C. M. "An Image-Based Urban Flood Detection System using Deep Learning and Conformal Prediction for Edge Deployment", ENIAC 2026.
