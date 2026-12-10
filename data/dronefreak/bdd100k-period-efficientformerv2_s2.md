# dronefreak/bdd100k-period-efficientformerv2_s2

## Resumen

El modelo `dronefreak/bdd100k-period-efficientformerv2_s2` es un clasificador de imágenes fruto del ajuste fino (*fine-tuning*) del backbone EfficientFormerV2-S2 de Timm sobre el conjunto de datos BDD100K, en su variante de clasificación del periodo del día (*time-of-day*). Lo desarrolla el usuario dronefreak en el contexto del proyecto BDD100K-Toolkit, un *toolkit* sin dependencias pesadas para preparar, entrenar y evaluar modelos sobre BDD100K con métricas y particiones homogéneas.

La tarea resuelve un problema concreto en el ámbito de la conducción autónoma: determinar si una imagen de escena vial corresponde a día, noche, amanecer/atardecer o es desconocida. Se trata de una tarea no oficial derivada del campo `attributes.timeofday` de BDD100K y sigue el conjunto de Kaggle del mismo nombre. El modelo tiene 12.256.216 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la gama de visión por computador ultraligera.

Su relevancia actual radica en que ofrece un clasificador de contexto temporal muy compacto (12,1 M de parámetros) con una precisión Top-1 del 93,01 % en el split de test, apto para integrarse en *pipelines* de percepción embarcada donde el presupuesto de cómputo es limitado. La licencia Apache-2.0 facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2-S2 (backbone de visión híbrido transformer/CNN con atención eficiente) |
| Parametros totales | 12.256.216 (12,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada cuadrada según `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos principales) y `best.pt` (checkpoint original con EMA y metadatos de entrenamiento) |

## Arquitectura y entrenamiento

EfficientFormerV2-S2 es una red de visión que combina bloques convolucionales con mecanismos de atención de complejidad lineal, diseñada para ofrecer un buen compromiso entre precisión y eficiencia en dispositivos de borde. El modelo base es `timm/efficientformerv2_s2.snap_dist_in1k`, preentrenado en ImageNet-1k. Sobre esa base, el autor realizó un ajuste fino supervisado para la clasificación de cuatro clases (día, noche, amanecer/atardecer y desconocido) sobre el conjunto BDD100K-Period-Classification.

El entrenamiento se realizó con el BDD100K-Toolkit, que garantiza particiones y métricas consistentes. El checkpoint original `best.pt` conserva los pesos EMA (media móvil exponencial) y metadatos de entrenamiento. No se documentan en la información disponible el número de tokens (no aplica), la composición exacta del dataset de entrenamiento ni si se empleó RLHF/DPO (no procede en clasificación de imágenes). Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de EfficientFormerV2.

## Capacidades

- Clasificación de imágenes de escenas viales en cuatro categorías de periodo del día: `daytime`, `night`, `dawn or dusk` y `unknown`.
- Inferencia sobre imágenes RGB individuales mediante `timm.create_model` con pesos del Hub de Hugging Face.
- Integración sencilla en *pipelines* de PyTorch/Torchvision gracias a la configuración `pretrained_cfg` (tamaño de entrada, media/desviación y nombres de etiquetas).
- Modelo ultraligero (12,1 M de parámetros) adecuado para despliegue en dispositivos con recursos limitados.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión, no un modelo generativo).
- No dispone de modo *thinking*, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- **Preprocesado en pipelines de conducción autónoma**: el modelo clasifica el periodo del día de cada fotograma para que módulos posteriores (detección de objetos, segmentación) ajusten sus umbrales o parámetros según las condiciones de iluminación, aprovechando su bajo coste computacional.
- **Filtrado y curado de datasets**: al procesar grandes volúmenes de imágenes de BDD100K o de cámaras de flota, el clasificador permite etiquetar automáticamente el periodo del día y balancear los conjuntos de entrenamiento por condición lumínica.
- **Sistemas de alerta en vehículos**: integrado en un sistema embebido, puede detectar el paso de día a noche y activar funciones de asistencia (luces, ajuste de sensores) con latencia mínima gracias a sus 12,1 M de parámetros.
- **Análisis de vídeo de tráfico**: en aplicaciones de videovigilancia o análisis de tráfico urbano, clasifica cada clip por franja horaria para segmentar estadísticas o priorizar revisiones en condiciones nocturnas.
- **Validación de modelos de percepción**: sirve como componente auxiliar para estratificar los resultados de otros modelos por condición de iluminación y detectar degradaciones específicas en amanecer/atardecer o noche.
- **Prototipado rápido en investigación**: al estar disponible vía `timm` con una única línea de código, permite a investigadores incorporar la clasificación temporal en experimentos sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de 10.000 imágenes del dataset BDD100K-Period-Classification:

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,01 % |
| Macro F1 | 80,38 % |
| Balanced accuracy | 76,79 % |
| Macro precision | 85,35 % |
| Macro recall | 76,79 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 62,52 % | 50,39 % | 55,80 % | 778 |
| daytime | 92,99 % | 95,44 % | 94,20 % | 5.258 |
| night | 97,90 % | 98,47 % | 98,19 % | 3.929 |
| unknown | 88,00 % | 62,86 % | 73,33 % | 35 (pocas) |

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB en FP32 para una imagen de entrada; en la práctica, unos pocos cientos de MB incluyendo el modelo y los tensores intermedios.
- **GPU recomendadas**: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4, e incluso en GPUs integradas y CPU.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos de borde (Raspberry Pi, Jetson Nano) con la cuantización adecuada.
- **Opciones de despliegue**: `timm` + PyTorch (vía `hf-hub`), exportación a ONNX/TensorRT para producción, y `best.pt` para cargar el checkpoint original con EMA.
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y latencia de milisegundos, pero no se han publicado cifras.

## Comparativa con modelos similares

El autor publica un *model zoo* con otros clasificadores evaluados en el mismo split de test. Comparativa con las alternativas más cercanas:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| **EfficientFormerV2-S2 (este modelo)** | **93,01 %** | **80,38 %** | **76,79 %** | **85,35 %** |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |

El modelo se sitúa ligeramente por debajo de TinyViT-21M y EfficientViT-L1 en Top-1 y Macro F1, pero mantiene un tamaño muy reducido (12,1 M de parámetros) y licencia Apache-2.0. La comparación de parámetros y contexto no aplica para el resto de clasificadores en el mismo sentido; todos comparten la misma tarea y partición de evaluación.

## Limitaciones y advertencias

- **Rendimiento desigual por clase**: la clase `dawn or dusk` obtiene un F1 de solo 55,80 % y un recall del 50,39 %, lo que indica dificultades para distinguir amanecer/atardecer de otras condiciones. La clase `unknown` tiene muy pocas muestras (35 imágenes) y su métrica es poco fiable.
- **Riesgo de sesgo**: el modelo se entrena sobre BDD100K, con posible sobrerrepresentación de escenas diurnas y nocturnas y una distribución geográfica concreta; puede generalizar peor en otras regiones o condiciones meteorológicas.
- **Alucinación**: al ser un clasificador, no genera texto, pero puede asignar una clase errónea con alta confianza en escenas ambiguas (por ejemplo, túneles o interiores).
- **Limitaciones de contexto e idioma**: no aplica; es un modelo de visión sin procesamiento de lenguaje ni ventana de contexto textual.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y los resultados de benchmarks no están verificados (`verified: false`). Para producción, conviene validar el modelo en el dominio objetivo.
- **Caveat de producción**: el checkpoint `best.pt` incluye EMA y metadatos; los pesos safetensors del Hub son los principales. Verificar la configuración `pretrained_cfg` para el tamaño de entrada y la normalización antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-efficientformerv2_s2
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K-Period-Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base en Timm: https://huggingface.co/timm/efficientformerv2_s2.snap_dist_in1k
- Paper EfficientFormerV2: https://arxiv.org/abs/2212.08059
- Paper BDD100K: https://arxiv.org/abs/1805.04687
