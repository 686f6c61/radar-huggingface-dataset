# fireviewer/convnext-tiny-alert-categories-v2

## Resumen

FireViewer ConvNeXt-Tiny · Six visual contexts es un clasificador de imágenes a nivel de fotograma completo desarrollado por fireviewer, orientado a la categorización contextual de escenas con presencia de fuego o humo. Se trata de un ConvNeXt-Tiny de torchvision, inicializado con pesos preentrenados en ImageNet y ajustado para predecir una de seis categorías visuales que describen la escena: fuego de uso humano controlado, origen doméstico, origen indeterminado o sospechoso, fuego en entorno viario o urbano, incendio forestal o de área natural, y negativo (sin fuego ni humo visible).

El modelo no es un detector: no devuelve cajas delimitadoras ni localiza objetos, sino una única etiqueta por imagen. Su utilidad principal es el filtrado y agrupación rápida de grandes volúmenes de imágenes en pipelines de vigilancia o triaje previo a un detector más fino. El checkpoint seleccionado corresponde a la época 5 de entrenamiento y se evaluó sobre 11.237 imágenes de validación con etiqueta de contexto, alcanzando un F1 macro del 76,92 % y una exactitud del 87,72 % según los datos declarados por el autor.

La relevancia actual del modelo radica en su tamaño reducido (ConvNeXt-Tiny, unos 28 millones de parámetros) y su licencia permisiva BSD-3-Clause, que lo hacen desplegable en hardware modesto para tareas de pre-filtrado en sistemas de alerta temprana de incendios, siempre que se entienda que las etiquetas provienen de anotaciones automáticas (Luna) y no de una validación independiente de peligrosidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (torchvision), clasificador lineal de 6 salidas |
| Parametros totales | no disponible (ConvNeXt-Tiny estándar, ~28 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada 920 × 920 RGB) |
| Tipos de cuantizacion | no disponible (checkpoint en `best.pth`, PyTorch float) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.pth` (checkpoint PyTorch con claves `model`, `classes`, `image_size`) |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt-Tiny, una red convolucional moderna que adopta elementos de diseño de los transformers (profundidad, kernels grandes de 7×7, normalización LayerNorm y activación GELU). El clasificador final se sustituye por una capa lineal de 6 salidas que mapea a las categorías de contexto definidas en `class_mapping.json`. La inicialización parte de pesos preentrenados de torchvision y se ajusta sobre el corpus FireViewer.

El entrenamiento se realizó sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, con etiquetas de contexto derivadas de las anotaciones Luna del corpus FireViewer. No se especifican en la información disponible el número de tokens (no aplica), la composición exacta del dataset de entrenamiento, ni si hubo técnicas de aumento de datos o regularización más allá del ajuste fino estándar. El checkpoint seleccionado es `best.pth`, correspondiente a la época 5 según la validación. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, al tratarse de una CNN de clasificación.

## Capacidades

- Clasificación de imágenes a nivel de escena en seis categorías contextuales de fuego y humo.
- Predicción de una única etiqueta por imagen (no localización ni segmentación).
- Distinción entre fuego controlado de uso humano, origen doméstico, origen indeterminado, entorno viario/urbano, incendio forestal/natural y negativo.
- Preprocesado específico: redimensionado bilineal directo a 920 × 920 RGB y normalización ImageNet.
- Integración sencilla en PyTorch mediante `torchvision.models.convnext_tiny` y carga del checkpoint.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión adicional ni audio.

## Casos de uso

- Triaje previo en sistemas de vigilancia de incendios: el modelo clasifica cada fotograma como negativo, fuego urbano, forestal u origen doméstico, permitiendo descartar rápidamente imágenes sin fuego (clase `negative` con F1 del 94,58 %) antes de aplicar un detector más costoso.
- Filtrado de grandes archivos de imágenes de cámaras: agrupar automáticamente capturas por contexto visual para revisión humana, reduciendo el volumen de imágenes a inspeccionar.
- Priorización de alertas en centros de emergencias: al identificar escenas de aparente incendio forestal (`forest_natural_area_wildfire`, F1 83,68 %), el sistema puede elevar la prioridad de revisión de esas imágenes.
- Análisis retrospectivo de incidentes: clasificar lotes históricos de imágenes para estudiar la distribución de contextos (urbano, forestal, doméstico) en una región o período.
- Pre-etiquetado para anotación: usar las predicciones como sugerencias iniciales en flujos de etiquetado humano, acelerando la curación de datasets de fuego y humo.
- Despliegue en dispositivos de borde: por su tamaño reducido (ConvNeXt-Tiny) y su naturaleza CNN, puede ejecutarse en GPUs de consumo o incluso CPU para clasificación por lotes en campo.
- Control de calidad en pipelines de datos: detectar imágenes mal etiquetadas o fuera de distribución comparando la predicción del modelo con las etiquetas existentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| F1 macro (%) | 76,92 |
| Exactitud (%) | 87,72 |

Resultados por clase sobre el subconjunto de validación etiquetado (11.237 imágenes):

| Categoría | Precisión | Recall | F1 | Imágenes |
|---|---:|---:|---:|---:|
| `human_useful_fire` | 62,39 % | 78,46 % | 69,51 % | 260 |
| `domestic_origin` | 47,46 % | 58,33 % | 52,34 % | 48 |
| `suspect_origin` | 74,71 % | 75,26 % | 74,98 % | 2.292 |
| `fire_road_urban` | 88,35 % | 84,57 % | 86,42 % | 1.121 |
| `forest_natural_area_wildfire` | 80,20 % | 87,47 % | 83,68 % | 1.181 |
| `negative` | 95,76 % | 93,43 % | 94,58 % | 6.335 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el modelo (ConvNeXt-Tiny ~28 M de parámetros), más memoria para el lote de imágenes de 920 × 920.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para inferencia por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (GTX 1650 en adelante) e incluso en CPU para clasificación por lotes con latencia aceptable.
- Opciones de despliegue: PyTorch nativo (script de inferencia incluido en la model card), exportación a TorchScript u ONNX para producción; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, dentro de la familia ConvNeXt de torchvision, existen variantes Tiny, Small, Base y Large con mayor capacidad pero mayor coste computacional; sin embargo, no se han publicado comparativas directas con este checkpoint específico en la información disponible.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fireviewer/convnext-tiny-alert-categories-v2 | ~28 M (Tiny) | 920 × 920 RGB | BSD-3-Clause | Hugging Face |
| Otras variantes ConvNeXt (torchvision) | no disponible | no disponible | BSD-3-Clause (torchvision) | PyTorch Hub |
| Modelos comparables de clasificación de fuego | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo devuelve una única etiqueta por imagen, aunque una escena puede contener múltiples contextos simultáneos; esto puede provocar ambigüedad en escenas mixtas.
- Las etiquetas de contexto provienen de anotaciones automáticas (Luna) del corpus FireViewer; los resultados miden acuerdo con esas etiquetas, no peligrosidad real ni rendimiento en un conjunto de test independiente.
- La clase `domestic_origin` cuenta con solo 48 imágenes de validación, por lo que su F1 (52,34 %) es altamente volátil y poco fiable.
- La clase `suspect_origin` no implica intencionalidad criminal; cubre información de origen insuficiente o detalle potencialmente peligroso. No debe interpretarse como una evaluación de causalidad.
- El modelo no localiza objetos, no estima distancia cámara-fuego ni determina la causa histórica de un incidente.
- Escenas ambiguas y cambios de cámara, iluminación o entorno pueden degradar el rendimiento.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de falsos positivos o negativos en contextos visuales atípicos.
- Licencia BSD-3-Clause permite uso comercial, pero los derechos de las imágenes se describen por separado en la tarjeta del dataset; es necesario revisar esas condiciones antes de un uso comercial de los datos.
- No se documentan sesgos demográficos o geográficos conocidos, pero el modelo se entrenó con un corpus específico (FireViewer) y puede no generalizar a otras regiones o tipos de cámara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/convnext-tiny-alert-categories-v2
- Dataset asociado: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Ejemplo de imagen anotada del dataset V3: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native/resolve/416a15c2d36b363a4c1e8411653f91f3ba4b5c08/assets/annotation-examples.png
- Guía de salida del modelo (imagen): https://huggingface.co/spaces/fireviewer/README/resolve/main/docs/media/model-output-guide.png
- Checkpoint `best.pth`: https://huggingface.co/fireviewer/convnext-tiny-alert-categories-v2/resolve/main/best.pth
- Archivo `architecture.json`: https://huggingface.co/fireviewer/convnext-tiny-alert-categories-v2/resolve/main/architecture.json
- Archivo `class_mapping.json`: https://huggingface.co/fireviewer/convnext-tiny-alert-categories-v2/resolve/main/class_mapping.json
