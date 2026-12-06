# FishingROV/scallop_yolov5s_640_model

## Resumen

FishingROV/scallop_yolov5s_640_model es un detector de objetos basado en YOLOv5s a resolución de 640 píxeles, entrenado para localizar vieiras (Pecten maximus) en imágenes de vídeo submarino. Lo desarrolla FishingROV, un proyecto independiente de robótica submarina, y se publica como salida de investigación provisional con el objetivo de reproducir pruebas tempranas de despliegue en hardware de borde. No es un modelo de lenguaje ni un sistema generativo: es un detector convolucional de una sola etapa, con un tamaño de repo de 0,2 GB y pesos derivados de la implementación Ultralytics YOLOv5.

El modelo resuelve un problema acotado de visión por computador marino: la detección automática de vieiras en grabaciones de arrastre y vídeo de descenso, un paso previo a la estimación de densidad poblacional en estudios de stock. Su relevancia actual es limitada: el propio autor lo marca como obsoleto y sustituido por versiones posteriores del pipeline de FishingROV, y no reporta métricas para estos ficheros exactos. Su interés práctico reside en los formatos de exportación incluidos (ONNX y RKNN para NPU Rockchip RV1126B), que documentan un flujo de cuantización y despliegue en placa de borde.

La información disponible no incluye parámetros totales, longitud de contexto (no aplica, al no ser un modelo de lenguaje), idiomas soportados ni resultados de benchmarks. La model card ha sido actualizada el 6 de diciembre de 2026 para retirar las puntuaciones antes publicadas, al no poder verificarse para estos pesos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5s (detector convolucional de una etapa, backbone CSPDarknet con PANet) |
| Parametros totales | no disponible (YOLOv5s ronda los 7,2 M en su configuración estándar, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | FP32 (ONNX/TorchScript), cuantización RKNN para NPU, variante MMSE para RV1126B |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 para pesos y código; CC BY 4.0 para los datos de entrenamiento |
| Formato de pesos | PyTorch `.pt`, TorchScript, ONNX (`best.onnx`, `best_split.onnx`), RKNN (varias variantes para RV1126B) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv5s, un detector de objetos de una etapa con backbone CSPDarknet, cuello PANet y cabecera de predicción densa sobre tres escalas. La entrada se estandariza a 640 px. El modelo se entrenó con Ultralytics YOLOv5, lo que condiciona la licencia de los pesos resultantes (AGPL-3.0 por defecto según Ultralytics). No se documentan hiperparámetros, número de épocas, aumentos de datos ni estrategia de validación.

Los datos proceden del conjunto abierto del estudio de vieiras de UHI Shetland y la Universidad de St Andrews (Harlow, Ovchinnikova y James, 2023 y 2025), publicado en Zenodo bajo CC BY 4.0 y derivado de vídeos de descenso de NatureScot y Marine Scotland. FishingROV redimensionó o teseló los fotogramas a 640 px, convirtió las etiquetas a formato YOLO y exportó los pesos a ONNX y RKNN. Para la cuantización RKNN se usaron 100 imágenes de calibración listadas en `calib.txt`. No se reporta ningún proceso de ajuste fino con RLHF/DPO (no aplica) ni innovaciones técnicas destacables más allá de las exportaciones a NPU de borde.

## Capacidades

- Detección de objetos de una sola clase: localiza vieiras (Pecten maximus) en imágenes submarinas y devuelve cajas delimitadoras con puntuación de confianza.
- Inferencia en CPU/GPU mediante ONNX Runtime o PyTorch, y en NPU Rockchip RV1126B mediante los ficheros RKNN.
- Ejecución en hardware de borde de bajo consumo (placa Luckfox Aura con RV1126B), orientada a vehículos submarinos operados por control remoto (ROV).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode).
- No procesa audio ni vídeo de forma nativa más allá de fotogramas individuales.

## Casos de uso

- Conteo automatizado de vieiras en transectos de vídeo de descenso: el detector procesa fotogramas a 640 px y permite estimar densidades relativas por unidad de área muestreada, sustituyendo el conteo manual en revisiones preliminares.
- Prototipado de inspección en ROV: integrado en la placa Luckfox Aura (RV1126B), el modelo RKNN puede ejecutarse a bordo para marcar detecciones en tiempo real durante una inmersión y priorizar la revisión humana posterior.
- Reproducción de experimentos de borde: los ficheros ONNX y RKNN permiten replicar las pruebas tempranas de cuantización y despliegue documentadas por FishingROV, útil para equipos que evalúen NPU Rockchip en visión submarina.
- Filtrado previo de grandes archivos de vídeo: al ser un detector ligero, puede usarse como primera etapa para descartar fotogramas sin vieiras antes de un análisis más costoso con modelos de segmentación o clasificación.
- Docencia y experimentación en visión marina: sirve como ejemplo reproducible de conversión de un dataset ecológico abierto (Zenodo, CC BY 4.0) a formato YOLO y de exportación a ONNX/RKNN.
- Benchmark de cuantización en NPU: las variantes `best_rv1126b.rknn` y `best_rv1126b_mmse.rknn` permiten comparar el efecto de la cuantización MMSE frente a la estándar en precisión de detección sobre el mismo conjunto de calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas no se registraron para estos ficheros exactos y que las puntuaciones antes publicadas se han retirado por no poder verificarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repo (0,2 GB) y la arquitectura YOLOv5s, la inferencia en FP32 cabe holgadamente en GPUs de consumo, pero no se aportan cifras oficiales.
- GPU recomendadas: no especificadas por el autor; el modelo está orientado principalmente a NPU Rockchip RV1126B (placa Luckfox Aura) y a ejecución en CPU mediante ONNX.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (ficheros `.onnx`), PyTorch/TorchScript (`.pt`, `.torchscript`) y runtime RKNN para NPU Rockchip RV1126B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishingROV/scallop_yolov5s_640_model | YOLOv5s | no disponible | imagen 640 px | AGPL-3.0 (pesos) + CC BY 4.0 (datos) | Hugging Face |
| YOLOv5s estándar (Ultralytics) | YOLOv5s | ~7,2 M (referencia general) | imagen 640 px | AGPL-3.0 | GitHub / Ultralytics |
| Modelo del estudio original (Harlow et al., 2025) | red neuronal para identificación de vieiras (NetHarn) | no disponible | no disponible | datos CC BY 4.0; código según publicación | Zenodo / PLOS ONE |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto y sustituido: el autor lo describe como salida provisional de investigación, no como pipeline actual ni herramienta validada de evaluación de stock.
- Sin métricas verificadas: no hay precisión, recall, mAP ni curvas PR para estos ficheros, lo que impide evaluar su fiabilidad.
- Riesgo de falsos positivos y negativos en condiciones de iluminación, turbidez o ángulo distintas a las del conjunto de entrenamiento; no se documenta análisis de sesgo.
- Sesgo de dominio: entrenado con vídeos de descenso de NatureScot y Marine Scotland en hábitats concretos; su generalización a otras regiones o especies no está validada.
- Licencia AGPL-3.0 en los pesos: el uso en productos de código cerrado o propietarios requiere licencia comercial de Ultralytics.
- Los ficheros `.pt` y TorchScript usan pickle de Python y pueden ejecutar código al cargarse; deben cargarse solo desde el repositorio oficial. Las versiones posteriores de FishingROV son solo safetensors y ONNX.
- Los datos de entrenamiento exigen atribución CC BY 4.0 y no implican respaldo de los autores del dataset, NatureScot ni Marine Scotland.
- No apto para decisiones de gestión pesquera sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop_yolov5s_640_model
- Dataset original (Zenodo): https://doi.org/10.5281/zenodo.10156830
- Artículo del estudio (PLOS ONE): https://doi.org/10.1371/journal.pone.0327824
- Publicación del proyecto de survey (Scottish Marine and Freshwater Science): https://doi.org/10.7489/12365-1
- Licencia Ultralytics: https://www.ultralytics.com/license
