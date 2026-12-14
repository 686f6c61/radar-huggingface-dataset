# carteeeltheboss/vericlaim-damage-segmentation

## Resumen

VeriClaim Damage Segmentation es un checkpoint de segmentación de instancias basado en YOLO11n-seg, desarrollado por HANFAOUI Karim y KAFIF Imane (equipo `teamctb`) para el hackathon HackShield Graduate Hackathon 2026, en la categoría Data & AI Challenge. El modelo detecta y segmenta siete tipos de daños en vehículos (faros rotos, piezas faltantes, abolladuras, desgarros, pinchazos, arañazos de pintura y cristales rotos), con el objetivo de servir como componente de visión en un flujo de tramitación de siniestros de automóvil donde cada predicción pueda trazarse a una región concreta de la imagen y ser revisada por un perito humano.

Se trata de un modelo compacto derivado de la familia Ultralytics YOLO11 en su variante nano de segmentación, afinado sobre el conjunto de datos VehiDE y evaluado también sobre el conjunto CarDD. El repositorio incluye el checkpoint `deployed.pt` para inferencia y reentrenamiento, una exportación TorchScript verificada a 416×416 y varios ficheros JSON con la selección de checkpoint y los resultados de evaluación, además de un listado de sumas SHA256 para verificar la integridad de las descargas.

Su relevancia es acotada y de nicho: no es un modelo de propósito general, sino un artefacto de hackathon con métricas modestas (Mask AP50 de 0,206 sobre VehiDE y 0,410 sobre CarDD) y un uso previsto muy concreto dentro de una aplicación de gestión de reclamaciones. Resulta útil como referencia para quien quiera partir de un checkpoint ya afinado en daños de vehículos o reproducir el pipeline de evaluación, pero no como solución lista para producción sin un reentrenamiento y validación adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), segmentación de instancias, CNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 416×416 en exportación TorchScript, 608 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 `deployed.pt` y TorchScript; no se documentan variantes INT8/FP16) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`deployed.pt`) y TorchScript (`deployed.torchscript` a 416×416) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO11n-seg, la variante nano de la familia de segmentación de instancias de Ultralytics, que combina un backbone convolucional con una cabeza de detección y predicción de máscaras por instancia. El entrenamiento partió de una ejecución previa de transferencia YOLO11n-seg y se reanudó en una GeForce RTX 4070 Laptop GPU con 8.188 MiB de VRAM. La pasada final empleó seis épocas cronometradas, 1.250 imágenes, resolución de entrenamiento de 608 píxeles, precisión mixta automática (AMP), batch de 8, optimizador AdamW con tasa de aprendizaje 0,00045, paciencia de 2 y `mask_ratio` de 2. La mitad del subconjunto de entrenamiento se reservó para imágenes que contenían abolladuras o arañazos pequeños, con el fin de compensar el desequilibrio hacia daños de pequeño tamaño.

Todos los datos de ajuste fino provinieron de VehiDE, con siete clases (`be_den`, `mat_bo_phan`, `mop_lom`, `rach`, `thung`, `tray_son`, `vo_kinh`). La evaluación sobre CarDD emplea solo cuatro clases mapeadas (arañazos, abolladuras, cristal roto y faro roto), por lo que las dos filas de resultados miden tareas distintas y no son directamente comparables. No se documenta el volumen total de tokens ni composición de dataset más allá de las 1.250 imágenes de la pasada final, ni se menciona uso de RLHF/DPO (no aplica a un modelo de visión). Como innovaciones técnicas destacables solo constan el entrenamiento con AMP, la reserva estratificada de imágenes con daños pequeños y la exportación TorchScript verificada.

## Capacidades

- Segmentación de instancias de daños en vehículos en siete clases: faro roto, pieza faltante, abolladura, desgarro, pinchazo, arañazo de pintura y cristal roto.
- Detección con cajas delimitadoras además de máscaras por instancia (salida `boxes` y máscaras asociadas de Ultralytics).
- Inferencia sobre imágenes individuales a 416×416 con umbral de confianza configurable (la aplicación usa 0,45).
- Exportación a TorchScript para despliegue sin dependencia del paquete Ultralytics en tiempo de ejecución.
- Reentrenamiento y ajuste fino adicional a partir del checkpoint `deployed.pt`.
- Integración en un flujo de tramitación de siniestros: la predicción se asocia a una región concreta de la foto para revisión humana.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio; es exclusivamente un modelo de visión.

## Casos de uso

- Triaje de partes de siniestro: el modelo segmenta las zonas dañadas de la foto subida por el asegurado y genera máscaras que el perito puede inspeccionar, reduciendo el tiempo de revisión manual inicial.
- Verificación de coherencia entre daño declarado y daño visible: en VeriClaim se exige que la predicción coincida visualmente con el tipo de daño declarado con confianza de 0,70 o superior antes de que la evidencia del modelo pueda respaldar una aprobación automática.
- Prellenado de informes periciales: las cajas y máscaras permiten anotar automáticamente la ubicación y el tipo de daño en el expediente, que el perito confirma o corrige.
- Detección de fraude documental asistida: combinado con las comprobaciones de contrato y consistencia del pipeline VeriClaim, las regiones segmentadas sirven como evidencia visual trazable frente a reclamaciones sospechosas.
- Prototipado rápido en talleres o aseguradoras: al ser un checkpoint nano que cabe en una GPU de portátil de 8 GB, permite desplegar una demo funcional en hardware modesto.
- Investigación y reproducción: sirve como punto de partida para reentrenar sobre otros taxonomías de daños (por ejemplo, ampliar a más clases de VehiDE o a otros datasets) y para reproducir el pipeline de evaluación con los JSON incluidos.
- Componente de visión en aplicaciones móviles o web: la exportación TorchScript a 416×416 facilita la integración en servicios de inferencia ligeros.

## Benchmarks y rendimiento

| Conjunto de evaluación | Box AP50 | Mask AP50 | Mask AP50–95 |
|---|---:|---:|---:|
| VehiDE validación, 2.322 imágenes limpias, siete clases | 0,242 | 0,206 | 0,100 |
| CarDD test reservado, 373 imágenes, cuatro clases mapeadas | 0,429 | 0,410 | 0,244 |

Notas del autor: la superposición con CarDD cubre arañazos, abolladuras, cristal roto y faro roto; VehiDE aportó todas las imágenes de ajuste fino; la evaluación de VehiDE incluye la porción de selección de checkpoint; se excluyó una imagen de prueba de humo de CarDD previamente inspeccionada; las dos filas miden tareas distintas por usar taxonomías diferentes. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se realizó con 8.188 MiB en una RTX 4070 Laptop; la inferencia de un modelo nano a 416×416 requiere bastante menos, aunque no se documenta la cifra exacta.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para inferencia; una RTX 4070 Laptop ya se validó para entrenamiento.
- Cabe en GPU consumer: sí, en tarjetas de gama media como RTX 3060, RTX 4060 o RTX 4070.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.233`), TorchScript, y por extensión ONNX u otros formatos exportables desde Ultralytics (no verificados en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriClaim Damage Segmentation | YOLO11n-seg | no disponible | imagen 416×416 | AGPL-3.0 | Hugging Face |
| YOLO11n-seg (Ultralytics base) | YOLO11n-seg | no disponible | imagen configurable | AGPL-3.0 | Ultralytics |
| YOLOv8n-seg (Ultralytics) | YOLOv8n-seg | no disponible | imagen configurable | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks comparativos con estos u otros modelos en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad. Cualquier otro modelo específico de segmentación de daños de vehículos queda como "no disponible".

## Limitaciones y advertencias

- Los arañazos finos y las abolladuras sutiles se pasan por alto con frecuencia, según el propio autor.
- Los reflejos, el recorte, la iluminación y nuevos puntos de vista de cámara pueden alterar las predicciones.
- Las métricas son modestas (Mask AP50 de 0,206 en VehiDE), lo que limita su uso como evidencia automática sin revisión humana.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red requiere liberar el código fuente derivado o adquirir una licencia comercial de Ultralytics.
- El modelo se entrenó solo con imágenes de VehiDE; la generalización a otras flotas, países o condiciones de captura no está validada.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de visión entrenado sobre un dataset concreto puede heredar los sesgos de composición de VehiDE.
- Riesgo de alucinación en el sentido de falsos positivos o máscaras mal localizadas; el pipeline VeriClaim exige revisión humana como respaldo.
- Es un artefacto de hackathon: no hay garantía de mantenimiento, versionado semántico ni soporte.
- Los experimentos de VLM, benchmarks externos y pruebas de fraude tabular mencionados en la model card son artefactos de investigación separados y no forman parte del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/carteeeltheboss/vericlaim-damage-segmentation
- Repositorio del proyecto (rama `teamctb`): https://github.com/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/tree/teamctb
- Checkpoint `deployed.pt`: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/deployed.pt
- Exportación TorchScript: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/deployed.torchscript
- Selección de checkpoint: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/model-selection.json
- Evaluación de visión: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/vision-evaluation.json
- Sumas SHA256: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/SHA256SUMS.txt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Dataset VehiDE: https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection
- Dataset CarDD: https://cardd-ustc.github.io/
