# carteeeltheboss/vericlaim-damage-segmentation

## Resumen

VeriClaim Damage Segmentation es un checkpoint de segmentación de instancias basado en YOLO11n-seg (Ultralytics) especializado en la detección y delineado de daños en carrocerías de vehículos. Lo desarrollan Hanfaoui Karim y Kafif Imane en el marco del hackathon HackShield Graduate Hackathon 2026 (Data & AI Challenge), bajo el equipo VeriClaim, y está pensado como componente de visión de un sistema de tramitación de siniestros: cada predicción se asocia a una región concreta de la foto para que un revisor humano pueda validarla.

El modelo resuelve un problema acotado pero muy específico: clasificar y segmentar siete tipos de daño (lámpara rota, pieza faltante, abolladura, desgarro, perforación, arañazo de pintura y cristal roto) sobre imágenes de vehículos, con un checkpoint compacto (variante "n" de YOLO11-seg) que cabe en GPUs de consumo. El entrenamiento se hizo sobre el dataset VehiDE y se evaluó también contra CarDD como conjunto externo de transferencia.

Es relevante ahora porque demuestra un flujo completo de puesta en producción de un modelo pequeño de segmentación para un dominio vertical (seguros de automóvil), con artefactos de auditoría (selección de checkpoint, evaluación de transferencia, suma de verificación SHA256) y exportación TorchScript verificada a 416×416. No es un modelo de propósito general ni un LLM: es un detector-segmentador de imágenes con licencia AGPL-3.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible (variante "n" de YOLO11-seg; el repo no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 416×416 en inferencia, 608 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint `.pt` y export TorchScript; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase están en vietnamita y su traducción al inglés en la model card) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) y TorchScript `.torchscript` |

## Arquitectura y entrenamiento

El modelo es una red YOLO11n-seg de Ultralytics, es decir, un detector de objetos de una etapa con rama de segmentación de instancias (predicción de máscaras por instancia además de cajas). No hay información pública sobre el número exacto de parámetros ni sobre la composición detallada del dataset de preentrenamiento; la model card solo indica que el entrenamiento se reanudó a partir de una ejecución previa de transferencia con YOLO11n-seg.

El ajuste fino se realizó sobre el dataset VehiDE (siete clases de daño), con una pasada final de seis épocas cronometradas sobre 1.250 imágenes a 608 píxeles de resolución, AMP, batch 8, optimizador AdamW con learning rate 0,00045, paciencia 2 y mask ratio 2. La mitad del subconjunto de entrenamiento se reservó para imágenes con abolladuras o arañazos pequeños, lo que indica un esfuerzo deliberado por equilibrar la dificultad de las clases minoritarias. El entrenamiento se ejecutó en una GeForce RTX 4070 Laptop GPU con 8.188 MiB de VRAM. No se documenta uso de RLHF/DPO (no aplica a un modelo de visión) ni innovaciones como decodificación especulativa.

## Capacidades

- Segmentación de instancias de daños en vehículos en siete clases: lámpara rota (`be_den`), pieza faltante (`mat_bo_phan`), abolladura (`mop_lom`), desgarro (`rach`), perforación (`thung`), arañazo de pintura (`tray_son`) y cristal roto (`vo_kinh`).
- Detección de cajas delimitadoras y máscaras por instancia sobre imágenes de vehículos.
- Inferencia con Ultralytics (`YOLO(...).predict`) y export TorchScript verificado a 416×416.
- Integración con la aplicación VeriClaim: descarga del checkpoint en `artifacts/vision/` y uso conjunto con Tesseract (OCR) y búsqueda contractual local.
- Umbral de visualización recomendado de 0,45 y requisito de coincidencia visual con el tipo de daño declarado a 0,70 o superior para que la evidencia del modelo apoye una aprobación automática.
- No soporta tool calling, agentes, razonamiento multi-step, texto ni audio: es exclusivamente un modelo de visión por imagen.
- Capacidades multilingües: no aplica (no procesa lenguaje).

## Casos de uso

- Tramitación de siniestros de automóvil: el modelo segmenta el daño en la foto subida por el asegurado y asocia la máscara a una región concreta, de modo que un revisor humano puede inspeccionar visualmente la evidencia antes de aprobar el parte.
- Verificación de coherencia entre daño declarado y daño visible: con el umbral de 0,70 sobre la clase declarada, el sistema puede marcar automáticamente partes en los que la evidencia visual no respalda el tipo de daño indicado.
- Pre-triaje de partes con revisión humana como respaldo: las predicciones con confianza baja o clases ambiguas se enrutan a revisión manual, reduciendo carga operativa en los casos claros.
- Peritaje asistido en flotas: procesar lotes de fotos de vehículos de una flota para detectar daños recurrentes y priorizar inspecciones presenciales.
- Integración en aplicaciones de hackathon o prototipos de insurtech: el checkpoint es compacto y se ejecuta en una RTX 4070 Laptop con 8 GB de VRAM, lo que permite desplegarlo en entornos de desarrollo modestos.
- Auditoría y reproducibilidad: los artefactos `model-selection.json`, `vision-evaluation.json` y `SHA256SUMS.txt` permiten reconstruir la selección de checkpoint y verificar la integridad de las descargas en pipelines de CI.
- Investigación en transferencia de dominio: el modelo sirve como referencia para estudiar la transferencia entre taxonomías de daño (VehiDE frente a CarDD) y el impacto de las clases finas (arañazos y abolladuras pequeñas).

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Conjunto de evaluación | Box AP50 | Mask AP50 | Mask AP50–95 |
|---|---:|---:|---:|
| VehiDE validación (2.322 imágenes limpias, 7 clases) | 0,242 | 0,206 | 0,100 |
| CarDD test reservado (373 imágenes, 4 clases mapeadas) | 0,429 | 0,410 | 0,244 |

Notas: la superposición con CarDD cubre arañazo, abolladura, cristal roto y lámpara rota; todas las imágenes de ajuste fino provinieron de VehiDE. La evaluación de VehiDE incluye la porción usada para selección de checkpoint y se excluyó una imagen de smoke-test de CarDD previamente inspeccionada. Las dos filas miden tareas distintas porque usan taxonomías diferentes, por lo que no son directamente comparables entre sí.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se realizó con 8.188 MiB en una RTX 4070 Laptop; la inferencia de un YOLO11n-seg a 416×416 es muy inferior y cabe holgadamente en GPUs de consumo con 4-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA consumer reciente (RTX 3060, 4060, 4070) es suficiente; para lotes grandes o despliegue en servidor, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: Ultralytics (Python), export TorchScript (verificado a 416×416); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriClaim Damage Segmentation | YOLO11n-seg | Segmentación de daños en vehículos (7 clases) | Imagen 416×416 (inferencia) | AGPL-3.0 | Hugging Face, repo pequeño |
| YOLO11n-seg (Ultralytics, base) | YOLO11n-seg | Segmentación de instancias genérica (COCO) | Imagen configurable | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8n-seg (Ultralytics) | YOLOv8n-seg | Segmentación de instancias genérica (COCO) | Imagen configurable | AGPL-3.0 | Ultralytics / Hugging Face |
| Modelos de segmentación de daños tipo CarDD | no disponible | Segmentación de daños en vehículos | no disponible | varía | literatura académica |

No se dispone de benchmarks comparativos publicados frente a estos modelos en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Los arañazos finos y las abolladuras sutiles se pierden con frecuencia, según reconoce el propio autor.
- Los reflejos, el recorte, la iluminación y los nuevos puntos de vista de cámara pueden alterar las predicciones.
- El modelo se entrenó exclusivamente con imágenes de VehiDE; la transferencia a CarDD es limitada y mide una tarea distinta (cuatro clases mapeadas frente a siete).
- Licencia AGPL-3.0: el uso comercial en productos de red puede obligar a liberar el código fuente; conviene revisar la licencia de Ultralytics y la AGPL antes de integrarlo en producción.
- Riesgo de alucinación de máscaras: como todo detector, puede generar segmentaciones espurias con confianza moderada; el autor exige coincidencia visual a 0,70 o más antes de respaldar una aprobación automática.
- El umbral de visualización recomendado es 0,45, pero no se documenta calibración de probabilidades ni curvas de precisión-recall por clase.
- El recuento de parámetros, la composición exacta del dataset de entrenamiento y las cuantizaciones disponibles no están publicados.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y sus etiquetas de clase están en vietnamita (traducidas al inglés en la model card).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de hackathon sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation
- Checkpoint `deployed.pt`: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation/resolve/main/deployed.pt
- Export TorchScript `deployed.torchscript`: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation/resolve/main/deployed.torchscript
- Selección de checkpoint `model-selection.json`: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation/resolve/main/model-selection.json
- Evaluación de visión `vision-evaluation.json`: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation/resolve/main/vision-evaluation.json
- Sumas de verificación `SHA256SUMS.txt`: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation/resolve/main/SHA256SUMS.txt
- Repositorio fuente y evaluación: https://github.com/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/tree/team-vericlaim
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Dataset VehiDE en Kaggle: https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection
- Dataset CarDD: https://cardd-ustc.github.io/
