# dronefreak/bdd100k-period-efficientformerv2_l

## Resumen

EfficientFormerV2-L ajustado para clasificación del periodo del día (time-of-day) sobre el conjunto de datos BDD100K. Lo desarrolla el usuario dronefreak como parte de BDD100K-Toolkit, un conjunto de herramientas limpio de dependencias para preparar BDD100K, entrenar modelos sobre él y evaluarlos con las mismas métricas y particiones. El modelo parte del checkpoint preentrenado en ImageNet-1k `timm/efficientformerv2_l.snap_dist_in1k` y se reentrena para una tarea de clasificación de cuatro clases: día, noche, amanecer o atardecer y desconocido, derivada del campo `attributes.timeofday` de BDD100K.

La tarea es no oficial y sigue el conjunto de datos de Kaggle del mismo nombre. El modelo resuelve un problema concreto en el ámbito de la conducción autónoma: etiquetar automáticamente el momento del día de una escena de tráfico a partir de una única imagen RGB, lo que permite segmentar y filtrar grandes volúmenes de vídeo o imágenes de flotas de vehículos sin anotación manual.

Se trata de un modelo de visión por computador de 25,75 millones de parámetros (unos 25,6 M según la model card), con arquitectura EfficientFormerV2-L y licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia actual radica en que ofrece un clasificador ligero y bien documentado, con métricas desglosadas por clase y comparativas con otros modelos del mismo zoo, útil como componente de preprocesado en pipelines de percepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2-L (transformer híbrido con atención y convoluciones, familia EfficientFormerV2) |
| Parametros totales | 25.751.792 (25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; tamaño de entrada definido en `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB); también `best.pt` con pesos EMA y metadatos de entrenamiento |

## Arquitectura y entrenamiento

El modelo se basa en EfficientFormerV2-L, una arquitectura de visión que combina bloques convolucionales con mecanismos de atención para lograr un buen equilibrio entre precisión y eficiencia computacional. El checkpoint base fue preentrenado en ImageNet-1k con destilación (variante `snap_dist`), y sobre él se realizó un ajuste fino supervisado para la tarea de clasificación de periodo del día en BDD100K.

El conjunto de datos de ajuste es `dronefreak/BDD100K-Period-Classification`, derivado de BDD100K y con cuatro clases (amanecer o atardecer, día, noche y desconocido). La partición de test contiene 10.000 imágenes. No se documentan en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un clasificador de visión). El autor conserva el checkpoint original `best.pt` con pesos EMA y metadatos de entrenamiento, lo que facilita la reproducibilidad.

## Capacidades

- Clasificación de imágenes en cuatro clases de periodo del día: día, noche, amanecer o atardecer y desconocido.
- Extracción de características visuales de escenas de tráfico (carreteras, vehículos, iluminación variable).
- Inferencia sobre imágenes RGB individuales mediante `timm` y PyTorch.
- Integración con el ecosistema `timm` mediante `timm.create_model("hf-hub:...")`, con configuración de preprocesado (tamaño de entrada, media y desviación típica) y nombres de etiquetas leídos de `config.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un clasificador de visión puro.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Etiquetado automático de flotas de vehículos: clasificar el periodo del día de miles de imágenes capturadas por cámaras de vehículos para segmentar escenas diurnas y nocturnas antes de entrenar modelos de detección o segmentación.
- Filtrado de datasets de conducción autónoma: usar el clasificador para separar imágenes de día, noche y amanecer/atardecer en BDD100K u otros conjuntos similares, facilitando el análisis por condiciones de iluminación.
- Preprocesado en pipelines de percepción: ejecutar el modelo como primer paso para seleccionar qué modelos posteriores (por ejemplo, detectores nocturnos especializados) aplicar a cada imagen según su periodo del día.
- Análisis de condiciones operativas: monitorizar la proporción de conducción nocturna en flotas de transporte para informes de seguridad y planificación de turnos.
- Control de calidad de anotaciones: comparar la etiqueta de periodo del día predicha con la anotada manualmente para detectar errores en conjuntos de datos existentes.
- Investigación en visión por computador: servir como línea base reproducible para comparar arquitecturas ligeras en la tarea de clasificación de periodo del día, gracias a las métricas desglosadas por clase y a la comparativa con otros modelos del zoo.
- Selección de contenido en plataformas de vídeo de tráfico: clasificar clips según la iluminación para organizar o recomendar contenido por condiciones de conducción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición `test` (10.000 imágenes) del conjunto `dronefreak/BDD100K-Period-Classification`. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,31 % |
| Macro F1 | 81,65 % |
| Balanced accuracy | 78,36 % |
| Macro precision | 86,02 % |
| Macro recall | 78,36 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 64,21 % | 53,73 % | 58,50 % | 778 |
| daytime | 93,39 % | 95,36 % | 94,36 % | 5258 |
| night | 98,03 % | 98,65 % | 98,34 % | 3929 |
| unknown | 88,46 % | 65,71 % | 75,41 % | 35 (pocas) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 25,6 M de parámetros en FP32 los pesos ocupan aproximadamente 103 MB, y en FP16 unos 51 MB. La memoria adicional depende del tamaño de lote y del tamaño de entrada definido en `pretrained_cfg`.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo está pensado para despliegue ligero. Una NVIDIA A100, H100 o RTX 4090 lo ejecuta con holgura y permite lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `timm` con PyTorch (vía `timm.create_model("hf-hub:...")`), exportación a TorchScript u ONNX no documentada por el autor, y despliegue en servidores de inferencia estándar de PyTorch. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de visión de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa con otros modelos del zoo del autor, evaluados sobre la misma partición `test`:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| EfficientFormerV2-L (este modelo) | 93,31 % | 81,65 % | 78,36 % | 86,02 % |

En términos de Top-1, el modelo queda ligeramente por debajo de TinyViT-21M y EfficientViT-L1, pero mantiene un Macro F1 competitivo. La comparativa de parámetros, contexto y licencia con alternativas concretas no está disponible en la información proporcionada; todos los modelos del zoo comparten la misma tarea y partición de evaluación.

## Limitaciones y advertencias

- La clase `dawn or dusk` es la más débil: F1 de 58,50 % y recall de 53,73 %, lo que indica confusión frecuente con otras clases en condiciones de iluminación ambiguas.
- La clase `unknown` tiene solo 35 imágenes de test, por lo que sus métricas son poco fiables estadísticamente.
- El modelo es un clasificador de visión puro: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en escenas con iluminación mixta, túneles, sombras intensas o imágenes nocturnas con faros.
- La tarea es no oficial y sigue el conjunto de datos de Kaggle del mismo nombre; no se garantiza correspondencia con anotaciones oficiales de BDD100K.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset base BDD100K, que puede tener sus propias restricciones.
- El modelo se ha evaluado solo en BDD100K; su generalización a otras cámaras, países o condiciones meteorológicas no está documentada.
- El repositorio es pequeño (0,2 GB) y tiene pocas descargas (32), por lo que no cuenta con validación independiente de la comunidad.
- No se documentan sesgos demográficos ni geográficos específicos, pero al entrenarse sobre BDD100K puede heredar los sesgos de ese conjunto (predominio de escenas diurnas y de determinadas regiones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-efficientformerv2_l
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base: https://huggingface.co/timm/efficientformerv2_l.snap_dist_in1k
- Paper de EfficientFormerV2: https://arxiv.org/abs/2212.08059
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Dataset original de Kaggle (BDD100K Period Classification): no disponible como enlace directo en la información proporcionada.
