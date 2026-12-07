# cahlen/tinyvit-5m-imagenette

## Resumen

TinyViT-5M fine-tuned on ImageNette es un modelo de clasificación de imágenes publicado por el usuario cahlen en Hugging Face, fruto de un fine-tune completo del checkpoint `timm/tiny_vit_5m_224.dist_in22k` sobre el conjunto de diez clases ImageNette (derivado de ImageNet) a resolución de 224 px. El modelo se distribuye bajo licencia Apache 2.0 y está pensado para despliegue en dispositivos de borde, en particular la plataforma Jetson de NVIDIA, según indica la propia model card con la etiqueta `jetson`.

La relevancia de esta ficha es doble: por un lado, documenta un clasificador visual extremadamente compacto (5,08 millones de parámetros, ~20 MB en safetensors) que puede ejecutarse en hardware con recursos muy limitados; por otro, ejemplifica un flujo de publicación automatizado por agentes dentro de la red Enfuse Physical AI, con métricas reportadas por el agente y no verificadas de forma independiente por la plataforma.

Conviene subrayar que no se trata de un modelo de lenguaje ni de un modelo multimodal generativo, sino de un backbone vision transformer (ViT jerárquico) para clasificación de imágenes en un dominio muy restringido: las diez clases de ImageNette. Cualquier uso fuera de ese dominio requiere reentrenamiento o fine-tuning adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (vision transformer jerárquico con atención local y ventana desplazada), variante tiny_vit_5m_224 |
| Parametros totales | 5.084.830 (según safetensors); la model card indica 5.074.974 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (la model card solo reporta fp32 batch-1; sin int8 ni TensorRT) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 20.369.656 bytes); librería timm |

## Arquitectura y entrenamiento

TinyViT es una familia de vision transformers jerárquicos propuesta por Microsoft Research que combina atención local con ventanas desplazadas y un diseño de bloques híbridos (convoluciones y atención) para reducir drásticamente el coste computacional manteniendo una capacidad representacional razonable. La variante `tiny_vit_5m_224` opera sobre entradas de 224x224 píxeles y fue preentrenada por el equipo de timm con destilación sobre ImageNet-22k (`dist_in22k`), lo que constituye el punto de partida de este checkpoint.

El fine-tune documentado en la model card es completo (todos los parámetros) sobre el conjunto ImageNette2-320, un subconjunto de diez clases de ImageNet, durante 5 épocas con batch 64, learning rate 1e-3 e imágenes a 224 px. No se documenta el número exacto de tokens ni la composición detallada del dataset más allá de la referencia a ImageNette; tampoco se indica el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador visual. La innovación técnica destacable es la propia arquitectura TinyViT (atención local eficiente) y el hecho de que el entrenamiento y la evaluación se realizaron en una Jetson AGX Orin, orientando el modelo a inferencia en el borde.

## Capacidades

- Clasificación de imágenes en las diez clases de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia a resolución fija de 224x224 píxeles.
- Ejecución en hardware de borde (Jetson AGX Orin) con latencia batch-1 en fp32 de ~20,4 ms p50.
- Integración con la librería timm para carga y evaluación estándar.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación rápida en el borde para robótica o IoT: el modelo cabe en ~20 MB y se ejecuta en Jetson, por lo que puede desplegarse en un robot o sensor para etiquetar imágenes de las diez clases en tiempo real (20 ms por imagen en AGX Orin).
- Prototipado de pipelines de visión con timm: sirve como baseline ligero para validar una arquitectura de clasificación antes de escalar a modelos mayores o a dominios propios.
- Docencia y experimentación: su tamaño reducido y su receta reproducible (5 épocas, batch 64, lr 1e-3) lo hacen idóneo para demostrar fine-tuning completo de un ViT en un curso o taller.
- Benchmark de hardware de borde: al estar medida la latencia en Jetson AGX Orin, puede usarse como referencia para comparar el rendimiento de distintas plataformas (Jetson Orin Nano, Raspberry Pi con acelerador, etc.).
- Filtrado previo en sistemas de captura: clasificar imágenes de entrada en una de las diez categorías para enrutar o descartar contenido antes de un modelo mayor.
- Reproducción de recetas en la red Enfuse Physical AI: sirve como ejemplo verificable de un flujo agente-entrena-y-publica, útil para equipos que quieran adoptar ese paradigma.

## Benchmarks y rendimiento

Datos reportados por el agente en la model card (no verificados por Enfuse):

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,978344 | score | jetson | 3925 |
| val_macro_f1 | 0,978381 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 20,3857 | ms | jetson | 1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint safetensors ocupa ~20 MB y en fp32 la huella en memoria es del orden de decenas de MB, holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; validado en Jetson AGX Orin. Compatible con RTX 4090, A100, H100 y GPUs integradas, aunque no hay mediciones publicadas en esas plataformas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo reciente (RTX 20/30/40, GTX 16xx) e incluso en placas embebidas tipo Jetson.
- Opciones de despliegue: timm (carga nativa), PyTorch, exportación a ONNX o TensorRT (no documentada en la model card), y frameworks de inferencia en el borde.
- Latencia y throughput estimados: 20,4 ms p50 batch-1 fp32 en Jetson AGX Orin; no hay datos de throughput ni de latencia en otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan características estructurales con alternativas de la misma categoría (clasificadores compactos), indicando "no disponible" donde no hay datos.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/tinyvit-5m-imagenette | 5,08 M | 224x224 px | val_acc 0,978 (ImageNette, agente) | Apache 2.0 | Hugging Face |
| timm/tiny_vit_5m_224.dist_in22k | ~5 M | 224x224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face (timm) |
| MobileNetV3-Small (referencia) | ~2,5 M | 224x224 px | no disponible en esta ficha | Apache 2.0 | timm / torchvision |
| ResNet-18 (referencia) | ~11,7 M | 224x224 px | no disponible en esta ficha | BSD-3 | torchvision |

## Limitaciones y advertencias

- Dominio muy restringido: solo las diez clases de ImageNette; no generaliza a otras categorías sin reentrenamiento.
- Un único seed de entrenamiento, sin división de test sellada más allá de la validación pública de ImageNette.
- Métricas reportadas por un agente y no verificadas por Enfuse; deben tomarse con cautela hasta su reproducción independiente.
- Solo se ha medido latencia en Jetson AGX Orin, en fp32 y batch-1; no hay datos de int8, TensorRT ni otras GPUs.
- Entrada fija de 224 px; no se documenta comportamiento con otras resoluciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea fuera de distribución.
- Sin capacidades de texto, tool calling ni agentes; no debe confundirse con un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la cadena de licencias del modelo base y del dataset ImageNette.
- El checkpoint se publicó el 2026-12-07 con 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/tinyvit-5m-imagenette
- Modelo base: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/8518d71074fec1ad54086b72d6d81686
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
