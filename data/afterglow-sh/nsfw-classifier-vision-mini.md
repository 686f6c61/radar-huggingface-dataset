# afterglow-sh/nsfw-classifier-vision-mini

## Resumen

Afterglow NSFW Classifier Vision Mini es un clasificador de imágenes binario (SFW/NSFW) desarrollado por GlossGrave para la comunidad Afterglow, una comunidad independiente de creadores. El modelo resuelve el problema de moderación visual automatizada en entornos donde el coste computacional y la latencia son críticos: con solo 4.988.697 parámetros, está pensado para filtrar imágenes en tiempo real sin necesidad de infraestructura GPU dedicada.

Técnicamente se construye sobre un encoder TinyViT-5M podado, con convoluciones fusionadas, derivado del checkpoint `timm/tiny_vit_5m_224.dist_in22k_ft_in1k`. Acepta entradas de 224 × 224 RGB con normalización ImageNet y produce una única salida de clasificación binaria calibrada mediante temperatura y sesgo de logit, con un umbral por defecto de aproximadamente 0,621 ajustado sobre datos de validación.

Su relevancia actual radica en la combinación de tamaño mínimo (9,53 MiB en FP16 SafeTensors, 10,15 MiB en ONNX), licencia Apache-2.0 y soporte de dos backends (PyTorch y ONNX Runtime), lo que permite desplegarlo en CPU, dispositivos periféricos o pipelines de moderación de alto volumen. No obstante, el propio autor advierte de un entrenamiento limitado a 20.000 imágenes y de un rendimiento variable según la distribución de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT-5M podado con convoluciones fusionadas (vision transformer jerarquico) |
| Parametros totales | 4.988.697 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 224 × 224) |
| Tipos de cuantizacion | FP16 (SafeTensors y almacenamiento de pesos ONNX); computo FP32 en ONNX |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (9,53 MiB FP16) y ONNX (10,15 MiB, batch dinamico) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en un encoder TinyViT-5M podado con convoluciones fusionadas, inicializado desde `timm/tiny_vit_5m_224.dist_in22k_ft_in1k`. La entrada se procesa a 224 × 224 RGB con redimensionado bicúbico y normalización ImageNet; el procesador respeta la orientación EXIF y compone las zonas transparentes sobre fondo blanco. La cabeza de clasificación produce dos logits (sfw, nsfw) que se transforman mediante una calibración post-hoc con temperatura de 1,1828654234228413 y un sesgo de logit NSFW de -2,072817431339, dando lugar a un umbral por defecto de aproximadamente 0,621.

El entrenamiento utilizó 20.000 imágenes etiquetadas: 15.405 SFW y 4.595 NSFW. El conjunto cubre fotografías, anime y manga, ilustraciones, dibujos y cómics, renders 3D y otras imágenes. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables directamente a un clasificador de visión). La innovación técnica principal es la calibración de probabilidades con umbral ajustado en validación y la exportación dual a SafeTensors y ONNX con batch dinámico.

## Capacidades

- Clasificación binaria de imágenes en SFW o NSFW con puntuaciones de probabilidad calibradas.
- Procesamiento de fotografías, ilustraciones, anime y manga, dibujos y cómics, renders 3D y otras imágenes estáticas.
- Inferencia por lotes mediante `batch_size` en el pipeline de Transformers o `predict_many` en el `Predictor` incluido.
- Umbral configurable en tiempo de inferencia (por ejemplo, `threshold=0.7`).
- Soporte de dos backends: PyTorch nativo y ONNX Runtime (CPU o CUDA).
- Procesamiento de orientación EXIF y manejo de transparencias sobre fondo blanco.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Moderación de subidas de usuario en plataformas de contenido: el modelo puede ejecutarse en CPU con ONNX Runtime y clasificar cada imagen en milisegundos antes de publicarla, gracias a sus menos de 5 millones de parámetros y 10,15 MiB de pesos.
- Filtrado previo en pipelines de generación de imágenes: se puede insertar como paso de verificación entre la generación y la entrega al usuario, con umbral ajustable para equilibrar falsos positivos y negativos.
- Moderación de comunidades de fan art y anime: el entrenamiento incluye anime, manga e ilustraciones, lo que lo hace adecuado para foros y galerías de este tipo de contenido.
- Procesamiento por lotes de catálogos históricos: la inferencia por lotes con batch dinámico en ONNX permite revisar archivos grandes de imágenes en servidores sin GPU.
- Despliegue en dispositivos periféricos o entornos con recursos limitados: el tamaño reducido y la compatibilidad con CPU permiten ejecutarlo en Raspberry Pi, contenedores ligeros o funciones serverless.
- Segunda opinión en sistemas de moderación existentes: al ser un clasificador independiente con calibración propia, puede combinarse con otros filtros para reducir falsos negativos en categorías concretas.
- Filtrado en herramientas de edición o galerías personales: integrable como dependencia Python en aplicaciones de escritorio que necesiten ocultar contenido sensible automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones cuantitativas con otros clasificadores; únicamente menciona que el umbral de 0,621 se ajustó sobre datos de validación sin especificar el tamaño ni la composición de dicho conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16; el modelo pesa 9,53 MiB en SafeTensors y 10,15 MiB en ONNX, por lo que la memoria dominante es la de activaciones y el runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime o PyTorch; no se requiere una GPU de gama alta. Funciona correctamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM; también en CPU sin GPU.
- Opciones de despliegue: pipeline de Transformers con `trust_remote_code=True`, `Predictor` incluido con backend `onnx` o `torch`, ONNX Runtime (CPU o CUDA), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica que está diseñado para aplicaciones donde importan la velocidad de inferencia y el bajo uso de recursos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia estructural, se puede comparar con el checkpoint base del que deriva:

| Modelo | Parametros | Entrada | Licencia | Proposito |
|---|---|---|---|---|
| Afterglow NSFW Classifier Vision Mini | 4.988.697 | 224 × 224 RGB | Apache-2.0 | Clasificacion SFW/NSFW |
| timm/tiny_vit_5m_224.dist_in22k_ft_in1k | ~5,4 M (aproximado, no confirmado en la informacion) | 224 × 224 RGB | Apache-2.0 (timm) | Clasificacion ImageNet-1k |
| Clasificadores NSFW de mayor tamano | no disponible | variable | variable | Moderacion de contenido |

No se han identificado en la información disponible alternativas comparables con especificaciones verificables; cualquier comparación de rendimiento requeriría datos que el autor no publica.

## Limitaciones y advertencias

- El autor reconoce pruebas limitadas y rendimiento variable según la mezcla de imágenes de entrada.
- Puede no detectar desnudos o contenido explícito en renders 3D.
- La fotografía NSFW del mundo real está infrarrepresentada tanto en entrenamiento como en evaluación.
- Imágenes sugestivas pueden marcarse como NSFW aunque estén por debajo del umbral previsto de desnudez.
- Puede pasar por alto detalles NSFW en miniaturas pequeñas, imágenes muy comprimidas o capturas donde el contenido relevante ocupa una fracción pequeña del encuadre.
- El pipeline requiere `trust_remote_code=True`, lo que ejecuta código Python del repositorio; el autor recomienda revisarlo y fijar una revisión del Hub en producción.
- No se documentan sesgos demográficos ni de otro tipo; al ser un clasificador visual, los sesgos dependerán de la distribución del conjunto de entrenamiento, que no se detalla.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye con la etiqueta `not-for-all-audiences` y está pensado para moderación, no para generación ni curación de contenido explícito.
- El umbral por defecto está calibrado sobre un conjunto de validación no descrito; en dominios distintos puede requerir reajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afterglow-sh/nsfw-classifier-vision-mini
- Paper de TinyViT: https://arxiv.org/abs/2207.10666
- Checkpoint base en timm: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k
- Instalacion de PyTorch: https://pytorch.org/get-started/locally/
- Configuracion de CUDA Execution Provider en ONNX Runtime: https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html
- Comunidad Afterglow: https://afterglow.sh
