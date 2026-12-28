# harshithreddy008/road-damage-yolo26n

## Resumen

`road-damage-yolo26n` es un modelo de detección de objetos basado en la arquitectura YOLO26n (variante nano) desarrollado por el usuario de Hugging Face `harshithreddy008` como proyecto de investigación y portfolio. Detecta cuatro tipos de daños en la carretera: grietas longitudinales (D00), grietas transversales (D10), grietas de cocodrilo (D20) y baches (D40). Se distribuye en formato ONNX con pesos FP32 y un checkpoint `best.pt` compatible con Ultralytics.

El modelo se entrenó sobre el conjunto de datos RDD2022 (India, Japón y República Checa, con semilla 43), con selección de hiperparámetros sobre la validación de India y evaluación final sobre un holdout congelado de India. Su relevancia actual es limitada: es un artefacto experimental orientado a demostrar un flujo MLOps completo (entrenamiento, registro en MLflow, exportación a ONNX y scripts de inferencia) más que a un uso en producción.

La arquitectura concreta, el número exacto de parámetros y la longitud de contexto no están disponibles en la información proporcionada; al ser un detector YOLO nano, la entrada es una imagen RGB de tamaño fijo `[1,3,640,640]` en float32 y no existe ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, variante nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija `[1,3,640,640]`) |
| Tipos de cuantizacion | FP32 (ONNX exportado en float32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de detección de imagen, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (FP32); checkpoint Ultralytics `best.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26n, un detector de objetos de una sola etapa con entrada fija de `[1,3,640,640]` en float32 RGB. El grafo ONNX emite predicciones crudas one-to-many; el repositorio de origen (`src/inference/onnx_detector.py`) implementa el preprocesado letterbox, la decodificación, la supresión de no máximos (NMS) consciente de clase y el reescalado de coordenadas. No se documentan detalles sobre el bloque de atención, la cabeza de detección ni innovaciones técnicas internas del backbone o del cuello FPN/PAN.

Se entrenó sobre RDD2022 con datos de India, Japón y República Checa, usando semilla 43. La selección del checkpoint se realizó con la validación de India y la evaluación final sobre un holdout congelado de India. No se documenta el número de tokens ni la composición exacta por país del dataset; tampoco se menciona RLHF, DPO ni técnicas de destilación. Los hashes de los artefactos y la identidad del dataset/MLflow figuran en `model.yaml` dentro del repositorio del modelo.

## Capacidades

- Detección de cuatro clases de daño en carretera: D00 (grieta longitudinal), D10 (grieta transversal), D20 (grieta de cocodrilo) y D40 (bache).
- Detección de objetos en imágenes RGB de tamaño 640×640 con salida de cajas y puntuaciones por clase.
- Inferencia en formato ONNX, con flujo de preprocesado y postprocesado documentado en el repositorio de origen.
- Sin soporte de tool calling ni de function calling (no es un modelo de lenguaje).
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades multilingües ni de generación de texto.
- El modelo puede cuantificar severidad de forma heurística, según indica el autor.

## Casos de uso

- Auditoría de firmes en flotas municipales: procesar lotes de fotos frontales tomadas por vehículos de servicio público y señalar tramos con D00/D20 para priorizar inspecciones presenciales, siempre con revisión humana posterior.
- Etiquetado asistido para nuevos datasets: usar el ONNX como preanotador de imágenes de carretera en un pipeline de anotación activa, aceptando el alto riesgo de falsos positivos y revisando manualmente cada caja.
- Prototipos académicos de mantenimiento vial: servir como baseline reproducible (semilla y métricas fijas) en trabajos que comparen detectores ligeros en entornos con recursos limitados.
- Integración en un sistema MLOps de ejemplo: demostrar el ciclo entrenamiento → registro en MLflow → exportación ONNX → servicio HTTP de inferencia usando el repositorio `road-damage-mlops`.
- Procesamiento en dispositivo: al ser un modelo nano en formato ONNX, es viable ejecutarlo con ONNX Runtime en hardware de bajo consumo para pruebas de concepto.
- Filtrado preliminar en archivos históricos de fotos de carreteras: recuperar imágenes candidatas a contener daños en bases documentales y remitirlas a un inspector humano.

## Benchmarks y rendimiento

| Split | mAP50 (4 clases) | mAP50-95 (4 clases) | mAP50 (3 clases) | mAP50-95 (3 clases) |
|---|---:|---:|---:|---:|
| Validación de India | 0,2703 | 0,1098 | 0,3535 | 0,1454 |
| Test holdout de India | 0,3262 | 0,1461 | 0,4205 | 0,1909 |

Notas del autor: la métrica de 3 clases excluye D10 por falta de instancias (8 en validación y 9 en test) e incluye D00, D20 y D40. El autor advierte explícitamente de que no se debe comparar modelos sobre D10 dado el escaso número de muestras.

## Requisitos de hardware

- El tamaño del repositorio es 0,0 GB y no se publican memorias ni parámetros; los requisitos de VRAM no están disponibles.
- Al ser una variante nano de YOLO, el modelo es compatible con GPU de consumo (RTX 30/40 series y similares) en inferencia con ONNX Runtime o Ultralytics sobre `best.pt`; no se publica VRAM concreta.
- Opciones de despliegue: ONNX Runtime (consistente con el artefacto distribuido), Ultralytics con `best.pt`, o exportación adicional a otros formatos desde el checkpoint original; no se documentan vLLM, llama.cpp, TGI ni Ollama (no son aplicables a un detector de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Categoría | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| road-damage-yolo26n | YOLO26n nano | Detección de daños viales | Imagen fija 640×640 | AGPL-3.0 | Hugging Face (repo del autor) |
| YOLOv8n (Ultralytics) | YOLOv8 nano | Detector ligero | Imagen configurable | AGPL-3.0 | Ultralytics/Hugging Face |
| YOLO11n (Ultralytics) | YOLO11 nano | Detector ligero | Imagen configurable | AGPL-3.0 | Ultralytics/Hugging Face |
| Otros detectores específicos de RDD2022 | no disponible | Detección de daños viales | no disponible | no disponible | no disponible |

No se dispone de comparativas de mAP frente a los modelos anteriores en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede omitir zonas dañadas y producir falsas alarmas.
- Los datos de India provienen solo de Delhi, Gurugram y Haryana; no se evaluaron fotografías reales de teléfono móvil, por lo que la generalización fuera de ese dominio es incierta.
- D10 cuenta con 8 instancias en validación y 9 en test: insuficientes para evaluar con fiabilidad esa clase.
- La severidad se calcula con una heurística y el modelo no es apto para inspección crítica de seguridad.
- Licencia AGPL-3.0: cualquier uso o distribución debe respetar las obligaciones copyleft del repositorio y del propio modelo.
- El repositorio del modelo no contiene imágenes del dataset; la distribución del dataset RDD2022 tiene consideraciones de licencia independientes.
- Al ser un artefacto de investigación y portfolio (0 descargas, 0 likes), no hay evidencia de uso en producción ni de soporte continuado.
- No se documenta sesgo geográfico más allá de la procedencia de los países del dataset; no se reportan análisis demográficos ni de sensibilidad por condiciones climáticas.

## Enlaces

- Hugging Face: https://huggingface.co/harshithreddy008/road-damage-yolo26n
- Repositorio de código (AGPL-3.0-only): https://github.com/harshith-leo/road-damage-mlops
- Métricas FP32: https://github.com/harshith-leo/road-damage-mlops/blob/main/reports/phase4/metrics.json
- Dataset RDD2022 (Arya et al., 2024): https://doi.org/10.1002/gdj3.260
