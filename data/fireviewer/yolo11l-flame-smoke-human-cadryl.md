# fireviewer/yolo11l-flame-smoke-human-cadryl

## Resumen

Fire Viewer · YOLO11L Human Annotate es un detector de objetos basado en la arquitectura YOLO11 en su variante grande (L), desarrollado por el usuario fireviewer dentro del proyecto Fire Viewer. El modelo está especializado en la detección de llama y humo en imágenes RGB, con dos clases de salida (`0 = flame`, `1 = smoke`), y se entrenó sobre un conjunto reducido de anotaciones revisadas manualmente. Su propósito es servir como herramienta de investigación offline para localización de incendios y humo en fotografías.

El modelo se distribuye en formato Ultralytics (`best.pt`), con un tamaño de repositorio de 39,9 GB que incluye artefactos de entrenamiento y evaluación. La inferencia se realiza a resolución `imgsz=928` con letterbox de Ultralytics. Su relevancia actual radica en que ofrece una línea base reproducible y evaluada públicamente sobre el subconjunto FASDD_CV, aunque sus métricas son modestas y el autor advierte explícitamente de que no debe usarse para decisiones de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante L, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de Ultralytics; FP32 en evaluación) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase son `flame` y `smoke`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics PyTorch checkpoint) |
| Resolucion de inferencia | `imgsz=928` con letterbox de Ultralytics |
| Clases | 2 (`0 = flame`, `1 = smoke`) |
| Libreria | ultralytics (probado con `8.4.210`) |
| Tarea | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en variante L de Ultralytics, un detector de objetos de una etapa basado en red convolucional con cuello de agregación de características y cabecera de detección. No se dispone de información sobre el número exacto de parámetros, la composición del dataset de entrenamiento ni el número de tokens o imágenes utilizadas, más allá de la indicación del autor de que se entrenó sobre "un pequeño conjunto de anotaciones revisadas manualmente".

La evaluación publicada se realizó con Ultralytics `8.4.210` sobre una NVIDIA L4 en FP32, con NMS consciente de clase (IoU 0,70), sin aumento de datos, suelo de confianza de 0,001 y hasta 300 detecciones por imagen para el cálculo de AP nativo. El checkpoint evaluado está fijado a la revisión `fba01dbc61b00519ccb9bc6ea949f180ddaae770` del repositorio `fireviewer/yolo11l-flame-smoke-human-annotate-928px`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes RGB con dos clases: llama (`flame`) y humo (`smoke`).
- Localización mediante cajas delimitadoras con puntuación de confianza por detección.
- Inferencia configurable con umbral de confianza (`conf`), umbral de IoU (`iou`), número máximo de detecciones (`max_det`) y tamaño de entrada (`imgsz`).
- Soporte de procesamiento por lotes y guardado de predicciones visuales (`result.save()`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión multimodal descriptiva, tool calling, agentes ni multilingüismo.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación académica en detección de incendios: el modelo sirve como línea base reproducible sobre el subconjunto FASDD_CV, con métricas públicas y checkpoint fijado por revisión, lo que permite comparar experimentos de forma controlada.
- Análisis offline de archivos fotográficos de incendios forestales: se puede ejecutar sobre colecciones de imágenes RGB para localizar llama y humo y generar cajas con puntuaciones, siempre que el uso sea de investigación y no de respuesta a emergencias.
- Etiquetado asistido para construir nuevos datasets: las detecciones a confianza moderada (por ejemplo 0,25) pueden usarse como propuestas iniciales que un anotador humano revise, aprovechando la salida de cajas y clases del modelo.
- Evaluación comparativa de detectores: al estar evaluado con un protocolo explícito (Ultralytics 8.4.210, L4, FP32, NMS IoU 0,70, sin aumento), permite comparar variantes YOLO u otros detectores bajo las mismas condiciones.
- Prototipado de pipelines de visión en investigación: la API de Ultralytics facilita integrar el detector en scripts de análisis por lotes con `imgsz=928`, `conf` e `iou` ajustables.
- Estudio de falsos positivos en imágenes negativas: la métrica publicada de imágenes negativas con detección (1.902 de 4.863, 39,11 %) permite analizar el comportamiento del modelo en escenas sin incendio dentro de un marco de investigación.

## Benchmarks y rendimiento

Evaluación sobre el subconjunto FASDD_CV V9, filtrado de solapamientos conocidos (13.789 imágenes tras excluir 2.095 IDs solapados), publicada el 9 de diciembre de 2026:

| Metrica | Valor |
|---|---|
| mAP50–95 | 15,28 % |
| Box recall (conf. 0,25 / IoU 0,50) | 40,81 % |
| Imagenes negativas con deteccion (conf. 0,25) | 1.902 / 4.863 (39,11 %) |

Ajustes de evaluación: Ultralytics `8.4.210`, NVIDIA L4, FP32, NMS consciente de clase (IoU 0,70), sin aumento, suelo de confianza 0,001 y hasta 300 detecciones por imagen para AP nativo. El recall de cajas agrupa cajas emparejadas; la métrica de imágenes negativas cuenta imágenes con una o más detecciones. El autor advierte de que los disparos en imágenes negativas no equivalen a tasas de falsa alarma en emergencias. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la evaluación se realizó en una NVIDIA L4 en FP32, lo que indica que el modelo cabe con holgura en GPUs de gama profesional con al menos 24 GB.
- GPU recomendadas: NVIDIA L4 (configuración de evaluación documentada); GPUs de gama profesional como A100 o H100 son compatibles pero no están documentadas.
- Cabe en GPU de consumo: no disponible; no se documenta el comportamiento en RTX 4090 u otras GPUs de consumo, aunque el tamaño de la variante L de YOLO11 sugiere viabilidad en GPUs con suficiente VRAM, dato no confirmado en la información proporcionada.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.210`) con `huggingface_hub` para descarga del checkpoint; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El autor enlaza una página de comparación de modelos del proyecto Fire Viewer, pero no se incluyen en la información disponible los valores de esos modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fire Viewer · YOLO11L Human Annotate | no disponible | no aplica | mAP50–95 15,28 %; recall 40,81 % en FASDD_CV V9 filtrado | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente: "For offline research, not for emergency decisions". El modelo no debe usarse para tomar decisiones de emergencia.
- Métricas modestas: mAP50–95 de 15,28 % y recall de cajas del 40,81 % a confianza 0,25.
- Alta tasa de disparo en imágenes negativas: 1.902 de 4.863 imágenes negativas (39,11 %) producen al menos una detección a confianza 0,25, lo que implica un riesgo elevado de falsos positivos en escenas sin incendio.
- El conjunto de evaluación puede contener solapamientos residuales tras excluir 2.095 IDs conocidos; el propio autor lo advierte.
- Entrenado sobre un conjunto pequeño de anotaciones revisadas manualmente, lo que limita la generalización.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede restringir su integración en productos propietarios; las imágenes de entrenamiento y evaluación conservan sus propios términos de origen.
- El umbral de confianza 0,25 usado en los ejemplos es ilustrativo y no una recomendación de despliegue.
- No se documentan sesgos específicos, cobertura idiomática ni comportamiento fuera del dominio de incendios y humo.
- El repositorio ocupa 39,9 GB, lo que puede complicar la descarga y el almacenamiento en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-cadryl
- Checkpoint evaluado: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-annotate-928px/blob/fba01dbc61b00519ccb9bc6ea949f180ddaae770/best.pt
- Catálogo Fire Viewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparación de modelos: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
