# carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge

## Resumen

VeriClaim es un checkpoint de segmentación de instancias basado en YOLO11n-seg (Ultralytics) especializado en la detección y segmentación de daños en carrocerías de vehículos. Lo desarrollan HANFAOUI Karim y KAFIF Imane en el marco del HackShield Graduate Hackathon 2026 (Data & AI Challenge), con el objetivo de servir como motor de visión dentro de una aplicación de tramitación de siniestros (VeriClaim) que combina verificación documental, búsqueda contractual y triaje de fraude.

El modelo predice siete clases de daño con taxonomía heredada del dataset VehiDE (lámpara rota, pieza faltante, abolladura, desgarro, perforación, arañazo de pintura y cristal roto). Se trata de un checkpoint compacto derivado de YOLO11n-seg, reentrenado sobre 1.250 imágenes a 608 píxeles y exportado también a TorchScript a 416 × 416 para inferencia verificada.

Su relevancia es acotada pero concreta: demuestra un flujo completo de fine-tuning de un modelo de segmentación pequeño en hardware de consumo (una RTX 4070 Laptop con 8.188 MiB de VRAM) y publica resultados de transferencia cruzada a CarDD, además de artefactos de auditoría (selección de checkpoint, evaluación por clase, sumas SHA256). No es un modelo de propósito general ni un VLM, sino un componente de visión para un pipeline de peritaje asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible (variante nano de YOLO11-seg) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye `deployed.pt` y `deployed.torchscript`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y TorchScript (`.torchscript`) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n-seg, la variante nano de la familia de segmentación de instancias de Ultralytics: un backbone convolucional con cuello de agregación multiescala y cabezas paralelas de detección (cajas) y predicción de máscaras por instancia. El checkpoint parte de un run previo de transferencia YOLO11n-seg y se reentrena sobre imágenes de VehiDE.

El ajuste final empleó seis épocas cronometradas, 1.250 imágenes, resolución de entrenamiento de 608 píxeles, precisión mixta automática (AMP), batch 8, optimizador AdamW con tasa de aprendizaje 0,00045, paciencia 2 y mask ratio 2. Se reservó la mitad del subconjunto de entrenamiento para imágenes con abolladuras o arañazos pequeños, una decisión de muestreo orientada a las clases más difíciles. El entrenamiento se ejecutó en una GeForce RTX 4070 Laptop GPU con 8.188 MiB de VRAM. No se documenta el número de tokens ni un pipeline de RLHF/DPO, por tratarse de un modelo de visión supervisado.

## Capacidades

- Segmentación de instancias de daños en vehículos en siete clases: lámpara rota, pieza faltante, abolladura, desgarro, perforación, arañazo de pintura y cristal roto.
- Detección de cajas delimitadoras junto a las máscaras por instancia.
- Exportación a TorchScript a 416 × 416 para inferencia verificada fuera de Ultralytics.
- Integración directa con la API de Ultralytics (`YOLO(...).predict(...)`) con umbral de confianza configurable (la aplicación usa 0,45).
- Trazabilidad de predicciones: cada resultado se puede mapear a una región de la imagen subida para inspección humana.
- Capacidad de transferencia a taxonomías parcialmente solapadas (cuatro clases mapeadas de CarDD).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; esas funciones del sistema VeriClaim se cubren con otros componentes (Tesseract, búsqueda contractual local).

## Casos de uso

- Peritaje asistido de siniestros: el modelo segmenta daños visibles en la foto del vehículo y devuelve máscaras y cajas que un revisor humano valida antes de aprobar la reclamación; encaja con el umbral de 0,45 y la exigencia de coincidencia con el tipo de daño declarado al 0,70.
- Triaje automático de expedientes: las predicciones alimentan la lógica de consistencia de VeriClaim para decidir si un caso puede pasar por vía automática o requiere revisión, reduciendo el volumen de inspección manual.
- Detección de inconsistencias entre declaración y evidencia visual: si el cliente declara una abolladura pero el modelo solo detecta arañazos, el sistema marca el caso para revisión.
- Preprocesado para estimación de costes: las máscaras por instancia permiten acotar regiones dañadas y alimentar módulos de valoración de reparación con áreas delimitadas.
- Control de calidad en flotas y renting: procesar lotes de fotografías de vehículos devueltos para clasificar daños por clase y priorizar inspecciones presenciales.
- Prototipado rápido en hackathons y pruebas de concepto: al ser un checkpoint nano con inferencia en GPU de consumo, permite iterar sobre pipelines de visión sin infraestructura dedicada.
- Investigación sobre transferencia entre datasets de daños: los artefactos de evaluación (VehiDE y CarDD) sirven como referencia reproducible para comparar taxonomías y medir degradación por cambio de dominio.

## Benchmarks y rendimiento

| Conjunto de evaluación | Box AP50 | Mask AP50 | Mask AP50–95 |
|---|---:|---:|---:|
| VehiDE validación (2.322 imágenes limpias, 7 clases) | 0,242 | 0,206 | 0,100 |
| CarDD test reservado (373 imágenes, 4 clases mapeadas) | 0,429 | 0,410 | 0,244 |

Notas del autor: el solapamiento con CarDD cubre arañazo, abolladura, cristal roto y lámpara rota; todas las imágenes de fine-tuning provienen de VehiDE; la evaluación de VehiDE incluye el slice de selección de checkpoint; se excluyó una imagen de smoke-test de CarDD previamente inspeccionada. Al usar dos taxonomías distintas, las filas miden tareas diferentes y no son directamente comparables entre sí.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por tratarse de una variante nano; el entrenamiento completo cupo en 8.188 MiB, por lo que la inferencia a 416 × 416 debería caber holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4070) es suficiente; para servidores, T4, L4, A10 o superiores.
- Cabe en GPU de consumo: sí, incluidas portátiles con 8 GB.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.233`), TorchScript para entornos sin la librería, y exportaciones adicionales propias de Ultralytics (ONNX, TensorRT) no documentadas en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| VeriClaim (este) | YOLO11n-seg fine-tuned | 7 daños VehiDE | AGPL-3.0 | Hugging Face | Mask AP50 0,206 (VehiDE) / 0,410 (CarDD) |
| YOLO11n-seg base (Ultralytics) | YOLO11n-seg COCO | 80 clases COCO | AGPL-3.0 | Ultralytics | no disponible en esta ficha; no detecta clases de daño |
| YOLOv8n-seg base (Ultralytics) | YOLOv8n-seg COCO | 80 clases COCO | AGPL-3.0 | Ultralytics | no disponible en esta ficha |
| Otros detectores de daños VehiDE/CarDD | no disponible | variable | variable | no disponible | no disponible |

La comparación relevante es con el modelo base sin fine-tuning: el valor de este checkpoint está en la taxonomía específica de daños y en el ajuste a VehiDE, no en superar al YOLO11n-seg genérico en tareas COCO.

## Limitaciones y advertencias

- Los arañazos finos y las abolladuras sutiles se detectan con frecuencia de forma incompleta, según reconoce el propio autor.
- Los reflejos, el recorte, la iluminación y los nuevos puntos de vista de cámara degradan las predicciones.
- El rendimiento absoluto es modesto (Mask AP50 de 0,206 en VehiDE), adecuado para asistencia con revisión humana pero no para aprobación automática sin salvaguardas.
- El sistema exige coincidencia visual con el tipo de daño declarado al 0,70 o superior antes de que la evidencia del modelo apoye una aprobación automática; la revisión humana es el mecanismo de respaldo.
- Riesgo de alucinación: como todo detector, puede producir falsos positivos con alta confianza en imágenes ambiguas; no se documenta calibración específica.
- Sesgos conocidos: no documentados; el entrenamiento se limita a VehiDE, con posible sesgo de dominio (vehículos, condiciones e iluminación del dataset).
- Licencia AGPL-3.0: el uso en servicios en red obliga a liberar el código fuente del servicio; para uso comercial cerrado habría que valorar la licencia comercial de Ultralytics.
- El repositorio no incluye los artefactos de investigación del VLM, benchmarks externos ni experimentos tabulares de fraude; solo los pesos de inferencia de daños.
- No procesa texto ni documentos; el resto del pipeline VeriClaim depende de Tesseract y módulos locales.

## Enlaces

- Hugging Face: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge
- Checkpoint: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/deployed.pt
- TorchScript: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/deployed.torchscript
- Selección de checkpoint: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/model-selection.json
- Evaluación de visión: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/vision-evaluation.json
- Sumas SHA256: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/SHA256SUMS.txt
- Repositorio del proyecto (rama team-vericlaim): https://github.com/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/tree/team-vericlaim
- Licencia Ultralytics: https://www.ultralytics.com/license
- Dataset VehiDE: https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection
- Dataset CarDD: https://cardd-ustc.github.io/
