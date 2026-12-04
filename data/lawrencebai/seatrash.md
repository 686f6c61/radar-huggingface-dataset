# LawrenceBai/seatrash

## Resumen

SeaTrash es un conjunto de tres checkpoints de detección de objetos entrenados para la tarea de detección de basura marina sobre el conjunto de datos MDImageNet, con 34 clases. Lo publica el usuario LawrenceBai (repositorio de código en NextBai/seatrash) como artefacto de su participación en la competición internacional de reconocimiento de imágenes de residuos marinos de 2026. No es un modelo único, sino una configuración de ensemble: tres detectores independientes cuyas predicciones se combinan mediante Weighted Box Fusion (WBF) en proporción 2:2:1.

Los tres componentes son D-FINE-X (epoch 35 best), ECDet-X (EdgeCrafter) y RF-DETR-L (epoch 21 best EMA). El paquete no incluye el conjunto de datos, las imágenes ni los registros de entrenamiento; solo los pesos finales que usó la submission, con sumas SHA256 verificadas. El repositorio ocupa 1,9 GB y la licencia es mixta: los pesos derivan de MDImageNet (CC BY 4.0, publicado por el Instituto Nacional de Investigación Oceánica de Taiwán, NAMR) y las arquitecturas subyacentes son Apache-2.0.

Su relevancia es acotada: se trata de un artefacto de competición reproducible, no de un modelo de propósito general. Resulta útil para quien quiera replicar la configuración de fusión, comparar detectores en un dominio específico (residuos marinos) o partir de unos pesos ya entrenados para fine-tuning en tareas similares. La métrica declarada es macro mAP@0.5 sobre 34 clases, evaluada con pycocotools.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres detectores: D-FINE-X, ECDet-X (EdgeCrafter) y RF-DETR-L, combinados con Weighted Box Fusion |
| Parametros totales | no disponible (tres checkpoints; tamanos en disco: 1.004.469.853 B, 799.959.213 B y 137.791.121 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección de objetos, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en formato .pth de PyTorch, sin variantes cuantizadas publicadas) |
| Idiomas soportados | zh, en (etiquetas y documentación; la tarea es de visión, no lingüística) |
| Licencia | Mixta: Apache-2.0 (arquitecturas) + CC BY 4.0 (derivados de MDImageNet); requiere atribución a NAMR y a los upstreams |
| Formato de pesos | PyTorch `.pth` (tres ficheros), con `SHA256SUMS.txt` para verificación |

## Arquitectura y entrenamiento

El sistema es un ensemble de tres detectores densos de una etapa. D-FINE-X y ECDet-X son variantes de la familia D-FINE/EdgeCrafter con backbone de alta capacidad; RF-DETR-L es un detector basado en transformer (RF-DETR) en su variante large. Cada modelo se entrena por separado sobre MDImageNet y se infiere de forma independiente; la fusión se realiza a nivel de cajas con WBF, no a nivel de características ni de logits.

El entrenamiento se realizó sobre MDImageNet (34 clases de basura marina), con técnicas de aumento de datos que incluyen Dense Copy-Paste usando objetos de TACO y SeaClear como fuentes; esta última se desactiva por defecto en la versión publicada por problemas de trazabilidad de licencia. SAM 2.1 se usó únicamente en una fase offline para generar 150 máscaras de clases con pocos ejemplos, sin que sus parámetros se destilen en ninguno de los tres checkpoints. No se documentan el número de tokens ni la composición exacta del dataset más allá de la referencia a MDImageNet y a las fuentes de aumento.

La innovación principal es la propia configuración de fusión: WBF con pesos 2:2:1, entrada a 960 px con letterbox (sin forzar imagen cuadrada), NMS por modelo con IoU 0,85, `iou_thr=0.85`, `skip_box_thr=0.001`, `conf_type="avg"`, suelo de confianza 0,001, máximo de 100 cajas por imagen y semilla 42. La elección de tres fuentes frente a dos se justifica con un bootstrap de 1.000 réplicas a nivel de imagen (Δ = +0,0068; IC 95 % [+0,0019, +0,0122]; P(Δ>0) = 0,9950).

## Capacidades

- Detección de objetos en imágenes con 34 clases de basura marina (MDImageNet).
- Localización con cajas delimitadoras y puntuación de confianza por clase.
- Fusión multi-modelo mediante Weighted Box Fusion para mejorar la robustez frente a un solo detector.
- Inferencia a resolución 960 px con letterbox, adecuada para objetos pequeños y medianos en escenas marinas.
- Evaluación reproducible con pycocotools (macro mAP@0.5, `maxDets=[1,10,100]`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidades multilingües limitadas a etiquetas y documentación en chino e inglés; la tarea es puramente visual.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección.

## Casos de uso

- Monitorización de residuos en costas y puertos: el ensemble detecta y localiza basura marina en imágenes de cámaras fijas o drones; la fusión 2:2:1 reduce falsos positivos frente a un único detector en escenas con clutter.
- Limpieza automatizada con vehículos acuáticos: las cajas y clases detectadas pueden alimentar un módulo de planificación que priorice la recogida por tipo de residuo y confianza.
- Análisis de impacto ambiental: procesar lotes de imágenes históricas para cuantificar la distribución de las 34 clases a lo largo del tiempo, usando la salida top-100 por imagen.
- Investigación en detección de objetos: servir como baseline reproducible para comparar D-FINE, ECDet y RF-DETR en un dominio específico, con métricas y configuración de fusión documentadas.
- Fine-tuning en dominios afines: los tres checkpoints pueden inicializar modelos para detección de residuos en ríos, playas o entornos urbanos con datasets propios.
- Despliegue en pipelines de inspección: integrar `optimized_inference.py` en un servicio por lotes que reciba imágenes y devuelva detecciones en formato COCO, con la configuración de fusión bloqueada.
- Docencia y reproducción: el repositorio de GitHub incluye `docs/reproduction.md` y `data/MANIFEST.json` para replicar la submission y verificar las sumas SHA256.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación LIVE (1.512 imágenes), métrica macro mAP@0.5 con pycocotools:

| Configuración | macro mAP@0.5 |
|---|---:|
| D-FINE-X (single) | 0,7219 |
| ECDet-X (single) | 0,7091 |
| RF-DETR-L (single) | 0,6829 |
| Ensemble WBF 2:2:1 (configuración final) | 0,7659 |
| Re-ejecución con puerta F3 | 0,7624 (dentro de ±0,005) |
| Test privado de la competición (2.092 imágenes, sin GT público) | 0,7416315 |

No se han publicado resultados de benchmarks estándar (COCO, MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son específicas de MDImageNet y del split de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los checkpoints (1,94 GB en total en fp32) y la resolución de 960 px, se estima un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; por la naturaleza de los tres detectores, se espera que funcionen en GPUs de gama media-alta, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de los pesos sugiere que sí en tarjetas con suficiente VRAM, pero no se aporta medición.
- Opciones de despliegue: el autor proporciona `ensemble/scripts/optimized_inference.py` e `infer_submit.py` en el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a detección).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en MDImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SeaTrash (este) | Ensemble WBF de 3 detectores | no disponible | no aplica | 0,7659 macro mAP@0.5 (val) | Mixta Apache-2.0 + CC BY 4.0 | Hugging Face + GitHub |
| D-FINE-X (single) | Detector denso | no disponible | no aplica | 0,7219 macro mAP@0.5 (val) | Apache-2.0 (upstream) | Upstream público |
| ECDet-X (single) | Detector denso | no disponible | no aplica | 0,7091 macro mAP@0.5 (val) | Apache-2.0 (upstream) | Upstream público |
| RF-DETR-L (single) | Detector transformer | no disponible | no aplica | 0,6829 macro mAP@0.5 (val) | Apache-2.0 (upstream) | Upstream público |

No se dispone de comparación con otros ensembles de detección de basura marina en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el dataset MDImageNet; para reproducir hay que registrarse en el sitio oficial de NAMR y aceptar la licencia CC BY 4.0.
- La licencia es mixta y exige conservar la atribución a MDImageNet/NAMR y a los upstreams Apache-2.0 (D-FINE, EdgeCrafter/ECDet, RF-DETR); el uso comercial requiere revisar ambas licencias por separado.
- No hay evidencia de posición en la competición ni de información sobre la final; el autor no la reclama y el repositorio solo cubre hasta el 31 de agosto de 2026.
- El rendimiento en el test privado (0,7416) es inferior al de validación (0,7659), lo que sugiere cierta brecha de generalización.
- La configuración de fusión está fuertemente acoplada: cambiar resolución, umbrales de NMS, pesos o `conf_type` invalida las métricas declaradas.
- No se documentan sesgos conocidos, pero al ser un modelo de visión entrenado en un dominio concreto, su comportamiento fuera de escenas marinas es incierto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en clases con pocos ejemplos (el autor menciona clases de cola tratadas con máscaras offline).
- No hay soporte de texto, tool calling ni agentes; no debe presentarse como modelo de lenguaje.
- SAM 2.1 no forma parte de los pesos; no debe asumirse ninguna capacidad derivada de él en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/seatrash
- Repositorio GitHub: https://github.com/NextBai/seatrash
- Documentación de reproducción: https://github.com/NextBai/seatrash/blob/main/docs/reproduction.md
- Resultados y metodología: https://github.com/NextBai/seatrash/blob/main/docs/results.md
- Manifiesto de datos: https://github.com/NextBai/seatrash/blob/main/data/MANIFEST.json
- MDImageNet (NAMR, CC BY 4.0): no disponible en la información proporcionada (requiere registro en el sitio oficial)
