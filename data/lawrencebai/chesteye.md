# LawrenceBai/chesteye

## Resumen

ChestEye es un conjunto de cuatro checkpoints de detección de objetos basados en Ultralytics YOLO26l, publicados por LawrenceBai como artefacto de su participación en la competición de Kaggle *VinBigData Chest X-ray Abnormalities Detection*. El modelo detecta 14 clases de hallazgos radiológicos (índices 0 a 13) en radiografías de tórax, con una clase 14 reservada para "No finding" que actúa como marcador de posición y no se puntúa. Los cuatro pesos suman 212.278.852 bytes (aproximadamente 212 MB) y constituyen la única rama generadora de cajas de la cadena de inferencia final del autor.

La relevancia del repositorio no reside en un modelo único, sino en la estrategia de ensamblado: el autor combina los cuatro checkpoints de forma deliberadamente heterogénea a lo largo de tres ejes ortogonales (subconjunto de entrenamiento, linaje del checkpoint best/last y vista de inferencia end2end frente a NMS con TTA), y fusiona las cajas resultantes mediante Weighted Box Fusion con IoU 0,25. La cadena completa alcanzó 0,274 de mAP en la tabla privada y 0,253 en la pública, bajo la métrica PASCAL VOC 2010 all-points con umbral de IoU > 0,4 sobre 3.000 imágenes de test.

Es importante subrayar que los pesos publicados no reproducen por sí solos esa puntuación: la cadena final depende además de una puerta de pre-filtrado (`recall95`) cuyos ficheros de características no se distribuyen. El modelo se publica bajo licencia AGPL-3.0, heredada de YOLO26, y está explícitamente marcado como artefacto de investigación y no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26l (CNN, detección end-to-end) |
| Parámetros totales | no disponible (peso por checkpoint: ~53 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (solo se distribuyen pesos `.pt` en precisión de entrenamiento) |
| Idiomas soportados | zh, en (solo para documentación y etiquetas; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es Ultralytics YOLO26l, una red convolucional de detección de objetos con modo end-to-end, entrenada sobre las 15.000 imágenes PNG de entrenamiento de VinBigData. La entrada se fija a 1024 píxeles y el entrenamiento se ejecutó con Python 3.12, PyTorch 2.11 con CUDA 12.8, precisión bf16 y una única RTX 5090 (sm_120), con batch 8 fijo, que consumió aproximadamente 29 GB de VRAM. El autor advierte que reducir el batch altera las estadísticas de BatchNorm y hace que las puntuaciones dejen de ser comparables.

Los cuatro checkpoints no son semillas distintas, sino variantes con distinta procedencia de datos y de linaje: `best.pt` (modelo base sobre el conjunto completo, imgsz 1024), `last.pt` (misma configuración pero checkpoint de última época), `rare_finetune/weights/best.pt` (ajuste fino sobre un subconjunto de clases raras) y `aortic_specialist/weights/best.pt` (especialista entrenado solo con las clases 0 y 2). La diversidad se explota en inferencia mediante siete pasadas con `--conf 0.005` y `--imgsz 1024`, combinando vistas end-to-end y NMS con TTA, y se fusionan con Weighted Box Fusion a IoU 0,25. El autor documenta tres checkpoints adicionales (`raddino_fuse`, `imgsz1280_b1`, `seed123`) que fueron descartados por resultados negativos y deliberadamente no se incluyen.

## Capacidades

- Detección de cajas delimitadoras para 14 clases de hallazgos torácicos en radiografías de tórax (clases 0 a 13), con la clase 14 reservada como "No finding" no puntuable.
- Detección end-to-end sin etapa de NMS en una de las vistas de inferencia, y detección con NMS más TTA en la otra, lo que permite diversidad de ensamblado.
- Especialización en clases poco frecuentes mediante el checkpoint `rare_finetune`, y especialización en clases 0 y 2 mediante `aortic_specialist`.
- Fusión de cajas entre múltiples pasadas mediante Weighted Box Fusion (implementada en el repositorio de código, no en los pesos).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica; los idiomas zh/en se refieren únicamente a la documentación.
- Capacidades especiales: ninguna adicional (sin visión general, sin audio, sin modo thinking).

## Casos de uso

- Investigación en detección de hallazgos torácicos: sirve como línea base reproducible para experimentar con ensembles heterogéneos sobre VinBigData, ya que el autor documenta el orden de ejecución y la procedencia de cada métrica.
- Reproducción de resultados de competición: permite reconstruir la rama de detección de la cadena final (cuatro checkpoints, siete pasadas, WBF a IoU 0,25) para auditar o comparar con otras estrategias de fusión.
- Estudio de Weighted Box Fusion en dominios médicos: los cuatro checkpoints ofrecen diversidad controlada (subconjunto × linaje × vista) útil para medir el impacto de la fusión frente a un único modelo.
- Evaluación de especialización por clase: el checkpoint `aortic_specialist` (solo clases 0 y 2) y el `rare_finetune` permiten analizar si el ajuste fino por subconjuntos mejora clases con pocas muestras.
- Docencia y formación en visión artificial médica: el repositorio incluye verificación SHA256, manifiesto de ficheros y documentación de resultados negativos, lo que lo convierte en un ejemplo didáctico de trazabilidad experimental.
- Desarrollo de pipelines de preprocesado radiológico: las detecciones pueden alimentar etapas posteriores de clasificación o triaje en un entorno de investigación, siempre que se añada el filtro `recall95` que el autor no distribuye.
- Benchmarking de detectores YOLO en imágenes médicas: comparación controlada de YOLO26l frente a otras arquitecturas sobre el mismo conjunto y métrica (PASCAL VOC all-points, IoU > 0,4).

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| mAP privada (LB) | 0,274 | PASCAL VOC 2010 all-points, IoU > 0,4, 14 clases, 3.000 imágenes |
| mAP pública (LB) | 0,253 | Misma métrica y conjunto |
| Referencia de submission | 54278920 | Fichero `sub_wbf7_raretta_iou025.csv` |

No se han publicado resultados desglosados por clase ni comparaciones con otros modelos en la información disponible. El autor remite al fichero `docs/results.md` del repositorio de código para el orden de ejecución y la procedencia de cada cifra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento con imgsz 1024 y batch 8 consumió unos 29 GB en una RTX 5090. La inferencia con batch 1 requiere bastante menos, pero el autor no publica la cifra.
- GPU recomendadas: el entrenamiento se realizó en una RTX 5090 (sm_120); para inferencia se puede usar cualquier GPU compatible con PyTorch 2.11 y CUDA 12.8.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en tarjetas con suficiente VRAM para un YOLO26l a 1024 px; el autor no detalla el mínimo exacto.
- Opciones de despliegue: Ultralytics (carga directa de `.pt`), exportación a otros formatos no documentada en la información disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | mAP (VinBigData) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChestEye (YOLO26l ×4) | Detector CNN | no disponible (~53 MB/checkpoint) | no aplica | 0,274 privada / 0,253 pública | AGPL-3.0 | Hugging Face |
| YOLO26l base (Ultralytics) | Detector CNN | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Detectores genéricos tipo Faster R-CNN / DETR | Detector CNN/Transformer | variable | no aplica | no disponible | variable | variable |

No se dispone de resultados comparables de otros modelos sobre la misma métrica y conjunto en la información proporcionada; la comparativa se limita a señalar la relación de derivación con YOLO26l y la ausencia de datos públicos de alternativas.

## Limitaciones y advertencias

- Solo se distribuyen los pesos: no se incluyen imágenes, DICOM ni cachés derivadas, porque los datos de la competición no se pueden redistribuir.
- Cargar los cuatro `.pt` de forma aislada reproduce detecciones, no la puntuación de 0,274: la cadena final depende de la puerta `recall95` de la etapa 1, cuyos ficheros de características no están en el repositorio.
- No es un dispositivo médico: el autor prohíbe explícitamente su uso para diagnóstico clínico, triaje o cualquier decisión médica.
- No validado en equipos, posicionamientos ni poblaciones de centros concretos; el rendimiento puede degradarse fuera del dominio de VinBigData.
- Licencia AGPL-3.0: cualquier uso en red o distribución de derivados obliga a liberar el código bajo la misma licencia; revisar implicaciones antes de uso comercial.
- La licencia de las imágenes originales no se transfiere con los pesos: el usuario debe aceptar las reglas de Kaggle y obtener los DICOM por los canales oficiales.
- Riesgo de alucinación: en detección se traduce en falsos positivos, especialmente con umbrales de confianza muy bajos (0,005 en las pasadas del ensemble).
- Reducir el batch respecto al usado en entrenamiento altera las estadísticas de BatchNorm y hace que las puntuaciones dejen de ser comparables.
- Tres checkpoints descartados por resultados negativos no se incluyen deliberadamente; no deben sustituirse por versiones propias sin revisar `docs/negative-results.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/chesteye
- Repositorio de código: https://github.com/NextBai/chesteye
- Demo de resultados (Space): https://huggingface.co/spaces/LawrenceBai/chesteye-results
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Documentación de reproducción: `docs/reproduction.md` del repositorio de código
- Resultados detallados: `docs/results.md` del repositorio de código
- Resultados negativos: `docs/negative-results.md` del repositorio de código
- Manifiesto de ficheros: `data/MANIFEST.json` del repositorio de código
