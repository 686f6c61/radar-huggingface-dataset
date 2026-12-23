# MaksymDurlesku/flower-classifier

## Resumen

`MaksymDurlesku/flower-classifier` es un clasificador de imágenes de flores desarrollado por MaksymDurlesku como proyecto de un curso de MLOps. El modelo distingue entre cinco clases (daisy, dandelion, roses, sunflowers y tulips) a partir de fotografías RGB de 180 x 180 píxeles, y está construido sobre MobileNetV2 preentrenado en ImageNet con capas nuevas añadidas y ajuste fino posterior.

El modelo se entrenó con el conjunto `flower_photos` de TensorFlow y reporta una precisión del 91,1 % (intervalo de confianza del 95 %: 88,4 %-93,2 %) y un F1 medio de 0,91 sobre 548 imágenes de test no utilizadas ni en entrenamiento ni en selección de hiperparámetros. Se distribuye en formato Keras nativo (`model.keras`) bajo licencia Apache 2.0, con un repositorio de tamaño prácticamente nulo (0,0 GB).

Su relevancia es limitada fuera del ámbito educativo: se trata de un ejemplo reproducible de transfer learning y de trazabilidad MLOps (con run de MLflow y dataset versionado en DVC), no de un modelo de propósito general. No tiene descargas ni likes registrados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN, preentrenada en ImageNet) con capas de clasificación añadidas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 180 x 180 x 3) |
| Tipos de cuantizacion | no disponible (solo se distribuye el modelo Keras original) |
| Idiomas soportados | en (etiqueta declarada; las clases son nombres en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras nativo (`model.keras`) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2 como extractor de características, inicializado con pesos preentrenados en ImageNet, al que se añaden capas nuevas para la clasificación en cinco clases. El entrenamiento se realizó en dos fases: primero se entrenaron las capas nuevas con la base congelada y después se ajustaron las últimas capas de MobileNetV2 (fine-tuning). La entrada esperada es una imagen RGB de 180 x 180 píxeles con valores de píxel entre 0 y 255; el escalado de píxeles forma parte del propio modelo.

Los datos de entrenamiento provienen de `flower_photos` de TensorFlow, un conjunto de fotografías de Flickr bajo licencia CC BY 2.0. El autor no documenta el número de épocas, la tasa de aprendizaje, el tamaño de lote ni el número total de imágenes de entrenamiento. Tampoco se menciona el uso de técnicas de aumento de datos, regularización o ajuste de umbrales. El proyecto incluye trazabilidad MLOps: versión `v1.0`, run de MLflow `461994b120bb4adb9f40085540dbdc00` y dataset versionado en DVC (`991d982e3a7996cba5cd65589ab560be.dir`).

## Capacidades

- Clasificación de imágenes en cinco clases: daisy, dandelion, roses, sunflowers y tulips.
- Salida de probabilidades por clase (vector de 5 valores) y clase predicha mediante `argmax`.
- Inferencia sobre imágenes RGB de 180 x 180 píxeles con escalado de píxeles integrado en el modelo.
- Carga directa con Keras (`keras.models.load_model`) y descarga desde Hugging Face mediante `snapshot_download`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento (thinking).
- No procesa audio, vídeo ni texto.

## Casos de uso

- Clasificación automática de fotos en aplicaciones de jardinería o botánica amateur: el modelo asigna una de las cinco clases a una foto de 180 x 180 píxeles en una sola pasada de inferencia, suficiente para etiquetar catálogos personales o álbumes de Flickr.
- Proyecto educativo de transfer learning: sirve como ejemplo completo de fine-tuning de MobileNetV2 con dos fases de entrenamiento, útil en cursos de visión por computador y MLOps.
- Pipeline de demostración MLOps: el repositorio incluye run de MLflow y dataset versionado en DVC, por lo que puede usarse como caso práctico de trazabilidad de experimentos y reproducibilidad.
- Filtrado preliminar en un sistema de etiquetado de imágenes: como primera etapa para separar fotos de flores de otras imágenes antes de un clasificador más fino, siempre que se acepte el riesgo de falsos positivos (el modelo asigna una de las cinco clases a cualquier imagen).
- Prototipo de API de inferencia: con Keras y `huggingface_hub` se puede montar un endpoint mínimo (por ejemplo, con FastAPI) que reciba una imagen y devuelva la clase y la probabilidad.
- Evaluación comparativa de modelos ligeros: al estar basado en MobileNetV2, permite medir el coste/beneficio de un backbone ligero frente a alternativas más pesadas en tareas de clasificación de flores.
- Material de docencia sobre límites de la confianza en modelos: la propia model card advierte de que la probabilidad puede acercarse al 100 % en respuestas incorrectas, lo que lo convierte en un buen ejemplo de calibración deficiente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card, medidos sobre 548 imágenes de test del conjunto `flower_photos` no usadas en entrenamiento ni en selección de ajustes:

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 0,9106 (91,1 %; IC 95 %: 88,4 %-93,2 %) | No |
| F1 (media por clase) | 0,9102 (0,91) | No |

Desglose por clase reportado en la model card:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| daisy | 0,94 | 0,93 | 0,93 |
| dandelion | 0,93 | 0,93 | 0,93 |
| roses | 0,88 | 0,92 | 0,90 |
| sunflowers | 0,90 | 0,90 | 0,90 |
| tulips | 0,91 | 0,87 | 0,89 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de MobileNetV2 con entrada de 180 x 180, la huella es muy reducida y cabe holgadamente en cualquier GPU consumer (el tamaño del repositorio es de 0,0 GB, aunque el fichero `model.keras` no se detalla).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las gamas actuales; incluso en Raspberry Pi o dispositivos móviles si se convierte a TFLite (no documentado por el autor).
- Opciones de despliegue: Keras/TensorFlow nativo (carga con `keras.models.load_model`), exportación a TensorFlow SavedModel o TFLite (no documentada), y servicio vía FastAPI o similar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado comparativas con otros modelos en la información disponible. Como referencia cualitativa, el propio autor indica que la base es MobileNetV2 preentrenado en ImageNet, pero no se ofrecen métricas de alternativas como EfficientNet, ResNet o ViT sobre el mismo conjunto.

| Modelo | Parametros | Contexto | Rendimiento en flower_photos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flower-classifier (este) | no disponible | no aplica | accuracy 0,9106; F1 0,9102 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo conoce cinco clases: cualquier imagen que no sea una flor de esas cinco categorías recibe igualmente una de esas etiquetas, sin opción de "desconocido".
- Las probabilidades están mal calibradas: pueden acercarse al 100 % en respuestas incorrectas, por lo que no deben interpretarse como medida de certeza.
- Algunas imágenes del conjunto `flower_photos` tienen etiquetas incorrectas o poco claras, lo que introduce ruido en el entrenamiento y en la evaluación.
- El conjunto de datos original es de Flickr bajo CC BY 2.0; las fotos no se incluyen en el repositorio, pero su uso derivado debe respetar la atribución a los fotógrafos listados en el `LICENSE.txt` del dataset.
- La licencia Apache 2.0 permite uso comercial del modelo, pero no se documentan cláusulas adicionales sobre los datos de entrenamiento.
- No hay información sobre sesgos demográficos ni geográficos; el modelo está entrenado con fotos de Flickr y puede degradarse con imágenes de otras distribuciones (iluminación, fondo, ángulo, dispositivo).
- No se documentan métricas de robustez ante oclusiones, cambios de resolución o imágenes fuera de dominio.
- El proyecto se declara explícitamente como trabajo de un curso de MLOps; no hay evidencia de validación en producción ni de mantenimiento continuado.
- No se especifica el número de parámetros ni el tamaño exacto del fichero de pesos, lo que dificulta estimar requisitos de memoria con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaksymDurlesku/flower-classifier
- Dataset `flower_photos` de TensorFlow: https://storage.googleapis.com/download.tensorflow.org/example_images/flower_photos.tgz
- Licencia CC BY 2.0 del dataset: https://creativecommons.org/licenses/by/2.0/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
