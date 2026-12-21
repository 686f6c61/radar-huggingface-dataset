# devmobx/food_classifier

## Resumen

El modelo `devmobx/food_classifier` es un clasificador de imágenes de comida basado en EfficientNet-B3, ajustado con la librería fastai sobre el conjunto de datos Food-101. Lo publica el usuario devmobx en Hugging Face y su propósito es clasificar fotografías de alimentos en una de las 101 categorías definidas por el dataset. El repositorio ocupa unos 0,2 GB e incluye pesos exportados a ONNX y el archivo de la librería fastai.

El modelo parte de pesos preentrenados en ImageNet (`timm/efficientnet_b3.ra2_in1k`) y se ha afinado durante 20 épocas con una sesión de Google Colab sobre una GPU T4. La entrada es una imagen RGB de 192 × 192 píxeles redimensionada con método *squish* y normalizada con las estadísticas de ImageNet. La salida es una distribución softmax sobre 101 clases.

Es relevante como ejemplo reproducible de fine-tuning de un clasificador de imágenes con fastai y como punto de partida ligero para tareas de reconocimiento de platos o etiquetado automático de recetas, aunque su precisión (77,78 % top-1 en validación) queda lejos del estado del arte del dataset (en torno al 93 %). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (`timm/efficientnet_b3.ra2_in1k`), red convolucional con escalado compuesto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 192 × 192 píxeles) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y formato fastai `.pkl`) |
| Idiomas soportados | no disponible (las etiquetas de clase están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`food_classifier.onnx`) y fastai `food-classifier-efficientnet-b3.pkl` |

## Arquitectura y entrenamiento

EfficientNet-B3 es una red neuronal convolucional que escala de forma compuesta la profundidad, la anchura y la resolución de la red respecto a la versión base. En este caso se ha partido de los pesos de ImageNet publicados en `timm` y se ha sustituido la cabeza de clasificación por una capa lineal de 101 salidas correspondientes a las categorías de Food-101. El entrenamiento se realizó con `vision_learner` de fastai 2.7.17 sobre PyTorch 2.4.1, con tasas de aprendizaje discriminativas por defecto. Primero se congeló el cuerpo y se entrenó la cabeza durante una época (error rate del 52,90 %); después se descongeló toda la red y se afinó durante 20 épocas con `SaveModelCallback` monitorizando el error rate.

El conjunto de datos Food-101 contiene 101.000 imágenes repartidas en 101 categorías (1.000 por clase). Se usó el split oficial de entrenamiento (75.750 imágenes) dividido internamente al 80/20 (60.600 de entrenamiento y 15.150 de validación, semilla 42), y el split oficial de test (25.250 imágenes) quedó reservado. El preprocesado aplica `Resize(192, method=ResizeMethod.Squish)` y normalización con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`. El entrenamiento se hizo en una GPU T4 de Google Colab, con aproximadamente 11 minutos por época y unas 4 horas en total. No se documenta uso de RLHF, DPO ni técnicas de regularización adicionales más allá de las transformaciones por defecto de fastai.

## Capacidades

- Clasificación de imágenes de alimentos en 101 categorías concretas (por ejemplo, `apple_pie`, `hamburger`, `sushi`, `tiramisu`, `poutine`).
- Devuelve probabilidades por clase (softmax sobre 101 salidas), lo que permite consultar el top-5 de predicciones.
- Inferencia mediante fastai (`load_learner` + `learn.predict`) y mediante ONNX Runtime con preprocesado manual.
- Entrada de imagen RGB de 192 × 192 píxeles; no admite otras resoluciones sin reescalado previo.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general ni audio.
- Capacidad multilingüe: no aplica; las etiquetas de salida están en inglés.

## Casos de uso

- Etiquetado automático de recetas o menús: dado un conjunto de fotografías de platos, el modelo asigna una de las 101 categorías y puede usarse para poblar bases de datos culinarias o catálogos de restaurante con etiquetas consistentes.
- Moderación o filtrado de contenido en aplicaciones de comida: permite detectar si una imagen subida por un usuario corresponde a comida y clasificarla, con umbral de confianza configurable a partir de las probabilidades softmax.
- Asistente de dietética o registro alimentario: integrado en una app móvil, clasifica fotos de platos para estimar el tipo de alimento antes de aplicar una tabla nutricional asociada a cada categoría.
- Búsqueda visual en catálogos gastronómicos: combinado con un índice de imágenes, permite recuperar platos similares a partir de una foto consulta y la etiqueta predicha.
- Automatización de inventario en cocinas industriales o cadenas de restauración: clasificación rápida de bandejas o platos fotografiados en línea de producción, usando ONNX Runtime para despliegue en CPU.
- Prototipado educativo y benchmarking: sirve como referencia reproducible de fine-tuning con fastai sobre Food-101 y como línea base para comparar pipelines de aumento de datos o modelos mayores.
- Etiquetado asistido en pipelines de anotación: el modelo propone una clase top-1 y top-5 para que un anotador humano confirme, reduciendo el tiempo de etiquetado en proyectos de visión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (validación) | 77,78 % |
| Top-1 error rate (validación) | 22,22 % |
| Mejor valid loss | 0,8613 (época 18) |
| Mejor error rate | 22,22 % (época 19) |
| Estado del arte en Food-101 | ~93 % |
| Diferencia con el estado del arte | ~15 puntos porcentuales |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en el split oficial de test) en la información disponible. El autor atribuye la brecha respecto al estado del arte a que el modelo se entrenó en una única sesión de Colab como ejercicio de aprendizaje, con modelos más pequeños, sin aumento de datos pesado y con un calendario de entrenamiento corto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repositorio (0,2 GB) y la arquitectura EfficientNet-B3, el modelo cabe holgadamente en cualquier GPU consumer, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el autor solo documenta que el entrenamiento se realizó en una GPU T4 de Google Colab.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se especifica el mínimo.
- Opciones de despliegue: fastai (`load_learner`), ONNX Runtime (según el ejemplo de la model card) y, en general, cualquier runtime que cargue el `.onnx` exportado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento en Food-101 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `devmobx/food_classifier` | EfficientNet-B3 | no disponible | 192 × 192 px | 77,78 % top-1 (validación) | Apache 2.0 | Hugging Face |
| EfficientNet-B3 (ImageNet, timm) | EfficientNet-B3 | no disponible | 300 × 300 px típico | no aplica (no afinado en Food-101) | Apache 2.0 | timm / Hugging Face |
| Modelos SotA en Food-101 | no disponible | no disponible | no disponible | ~93 % top-1 | no disponible | no disponible |

No se dispone de datos detallados de alternativas comparables en la información proporcionada; la única referencia explícita es el estado del arte del dataset (en torno al 93 %), sin nombre de modelo ni detalles de arquitectura.

## Limitaciones y advertencias

- Rendimiento limitado: 77,78 % de top-1 en validación, unos 15 puntos por debajo del estado del arte en Food-101.
- Dependencia de la distribución de Food-101: el rendimiento se degrada fuera de esa distribución (la model card se corta en la sección de limitaciones, pero indica explícitamente que el modelo está entrenado sobre la distribución de Food-101).
- Etiquetas ruidosas: Food-101 incluye intencionadamente imágenes mal etiquetadas en entrenamiento, lo que introduce ruido en el aprendizaje.
- Entrada fija de 192 × 192 con redimensionado *squish*, que puede distorsionar imágenes con relaciones de aspecto muy distintas.
- Clases cerradas: solo reconoce las 101 categorías de Food-101; cualquier plato fuera de esa lista se forzará a una de las clases existentes.
- Etiquetas en inglés: los nombres de clase están en inglés, lo que requiere mapeo si se integra en aplicaciones en castellano.
- Sin datos sobre sesgos, calibración de probabilidades ni evaluación en el split oficial de test.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/devmobx/food_classifier
- Dataset Food-101: https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/
- Repositorio `timm` (pesos EfficientNet-B3): no disponible en la información proporcionada
- Paper de EfficientNet: no disponible en la información proporcionada
- Demos o blogs adicionales: no disponible en la información proporcionada
