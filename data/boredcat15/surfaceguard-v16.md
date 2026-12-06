# boredcat15/surfaceguard-v16

## Resumen

SurfaceGuard AI v16 es un sistema de segmentación semántica de defectos superficiales en acero, publicado por el usuario boredcat15 en Hugging Face. No se trata de un modelo único, sino de un ensamblado de siete redes convolucionales (DeepLabV3+ y U-Net con encoders EfficientNet-B3 y SE-ResNeXt50) más un clasificador EfficientNet-B3 de presencia a nivel de imagen. El sistema segmenta cuatro tipos de defecto (etiquetados a, b, c, d) sobre imágenes en escala de grises de 128 × 800 píxeles y aplica una compuerta del clasificador para descartar máscaras cuando el tipo de defecto no está presente.

El modelo resuelve un problema clásico de inspección visual automatizada en entornos siderúrgicos: detectar y localizar defectos superficiales con precisión a nivel de píxel. Su relevancia es acotada, ya que se trata de un trabajo ligado a una competición de curso (Kaggle), con licencia no especificada y sin métricas publicadas frente a modelos de referencia del sector. Aun así, su pipeline de inferencia (ensamblado con test-time augmentation y post-proceso ajustado) es un ejemplo reproducible de cómo combinar varios segmentadores para mejorar la robustez en dominios industriales.

La arquitectura es puramente convolucional (no transformer), con un total de ocho redes almacenadas en safetensors (0,7 GB en total). No hay información sobre el número exacto de parámetros ni sobre el contexto, ya que no es un modelo de lenguaje. La fecha de creación indicada (2026-12-06) es posterior a la fecha actual, lo que sugiere un posible error de metadatos o una fecha programada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 7 segmentadores (DeepLabV3+ con EfficientNet-B3 y U-Net con SE-ResNeXt50) + 1 clasificador EfficientNet-B3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 128 × 800) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (8 archivos: member_0 a member_6 y classifier) |
| Tamaño del repositorio | 0,7 GB |
| Canales de entrada | 1 (escala de grises) |
| Salidas | 4 mapas sigmoideos (tipos a, b, c, d) + 4 probabilidades de presencia |
| Resolución de entrada | 128 × 800 (miembros 0 y 2 procesan a 192 × 1216 y reescalan) |
| Normalización | media 0,3470, desviación estándar 0,1884 |

## Arquitectura y entrenamiento

El sistema combina dos familias de segmentadores semánticos. Por un lado, tres miembros usan DeepLabV3+ con encoder EfficientNet-B3; por otro, tres miembros usan U-Net con encoder SE-ResNeXt50. Cada miembro se entrena con una semilla distinta (42 o 7) y algunos con resolución ampliada 1,5× (192 × 1216) para aportar diversidad. Todos los segmentadores tienen una entrada de un canal y cuatro salidas sigmoideas en el orden a, b, c, d. El clasificador EfficientNet-B3 produce una probabilidad de presencia por tipo a nivel de imagen.

El entrenamiento se realizó sobre las 11.393 imágenes en escala de grises de 128 × 800 de la competición de Kaggle del curso, con máscaras en formato run-length encoding. No se especifica el número de épocas, la función de pérdida exacta ni si hubo aumento de datos más allá del reescalado y los volteos en inferencia. Los umbrales por tipo, las áreas mínimas de máscara y las compuertas del clasificador se ajustaron sobre el fold 0 de validación. La innovación principal es el pipeline de inferencia: test-time augmentation con cuatro vistas (original, volteo vertical, volteo horizontal y ambos), promedio de probabilidades entre los siete segmentadores y filtrado final por umbral, área mínima y compuerta de presencia.

## Capacidades

- Segmentación semántica de cuatro tipos de defecto superficial (a, b, c, d) en imágenes de acero en escala de grises.
- Clasificación de presencia a nivel de imagen por tipo de defecto, usada como compuerta para descartar máscaras falsas.
- Test-time augmentation con cuatro vistas (original, volteo vertical, volteo horizontal y doble volteo) promediadas.
- Ensamblado de siete redes con dos arquitecturas y dos semillas para reducir varianza.
- Post-proceso configurable mediante `config.json` (umbrales, áreas mínimas y compuertas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Inspección visual en línea de producción siderúrgica: el ensamblado segmenta defectos en tiras de acero capturadas por una cámara concreta; es adecuado si el entorno de captura coincide con el del dataset de entrenamiento (misma cámara, iluminación y escala).
- Control de calidad automatizado con compuerta de presencia: el clasificador permite descartar imágenes sin defecto antes de ejecutar la segmentación completa, reduciendo falsos positivos en líneas con baja tasa de defectos.
- Prototipado de pipelines de segmentación industrial: sirve como ejemplo reproducible de ensamblado con TTA y post-proceso ajustado para equipos que quieran replicar la metodología en su propio dominio.
- Investigación académica sobre defectos superficiales: útil como línea base para comparar arquitecturas (DeepLabV3+ frente a U-Net) y estrategias de ensamblado en un dataset público de Kaggle.
- Análisis offline de lotes de imágenes históricas: se puede ejecutar sobre imágenes ya capturadas para etiquetar retrospectivamente defectos y auditar la calidad de un proceso.
- Docencia y formación: el repositorio incluye `config.json` con todos los hiperparámetros de post-proceso, lo que facilita explicar el impacto de umbrales y compuertas en la métrica final.
- No es adecuado para imágenes de otras cámaras, otros tamaños sin reescalado controlado ni otras condiciones de iluminación, según advierte el propio autor.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| Puntuación de validación, fold 0, ajuste completo | 0,7605 |
| Puntuación con ajuste en una mitad y evaluación en la otra | 0,7547 |
| Macro F1 de validación (defecto presente o no, por imagen y tipo) | 0,730 |
| Puntuación en el leaderboard público | 0,70908 |

La métrica de la competición es 0,70 × Dice de primer plano + 0,20 × puntuación de falsos positivos + 0,10 × exactitud en imágenes vacías. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,7 GB en safetensors, por lo que la inferencia en FP32 requiere aproximadamente 1,5-2 GB de VRAM sumando los ocho modelos y los buffers intermedios.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es suficiente. Para procesar lotes grandes, una A10G o L4 mejora el throughput.
- Cabe en GPU de consumo: sí, en RTX 3050/3060/4060 y superiores con 4 GB o más.
- Opciones de despliegue: PyTorch nativo (el repositorio usa `library_name: pytorch`); no se han publicado versiones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Para servir como API se puede envolver en TorchServe, FastAPI o Triton Inference Server.
- Latencia y throughput estimados: no disponibles. La inferencia implica siete segmentadores × cuatro vistas = 28 pasadas por imagen, más el clasificador × cuatro vistas, lo que multiplica el coste frente a un único modelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el sistema se sitúa en la categoría de segmentación semántica industrial con encoders EfficientNet y SE-ResNeXt, pero no se han publicado comparaciones directas con alternativas como Segment Anything (SAM) o arquitecturas específicas de defectos superficiales. Los datos de benchmarks del autor solo permiten comparar consigo mismo (validación frente a leaderboard público).

## Limitaciones y advertencias

- Dominio muy restringido: las redes solo han visto imágenes de la cámara y el acero de la competición de Kaggle; en otras imágenes, tamaños o iluminaciones las predicciones no son fiables.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor; el repositorio no incluye un archivo de licencia visible.
- Sin información sobre sesgos: al ser un modelo visual de una tarea concreta, no aplican sesgos lingüísticos, pero sí posibles sesgos de dominio (tipo de acero, cámara, iluminación).
- Riesgo de alucinación en sentido figurado: puede generar máscaras espurias en imágenes fuera de distribución; la compuerta del clasificador mitiga pero no elimina este riesgo.
- Sin cuantizaciones publicadas: no hay versiones GGUF, ONNX ni int8, lo que limita el despliegue en hardware sin PyTorch.
- Coste de inferencia elevado: 28 pasadas de segmentación por imagen más 4 del clasificador; en producción de alta cadencia puede requerir optimización (batching, TensorRT, poda del ensamblado).
- Metadatos incompletos: fecha de creación posterior a la actual, cero descargas y cero likes, lo que sugiere un repositorio recién publicado o de baja visibilidad; no hay garantía de mantenimiento.
- Sin documentación sobre el número de parámetros ni sobre el dataset de validación más allá del fold 0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boredcat15/surfaceguard-v16
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
