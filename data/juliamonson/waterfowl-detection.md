# juliamonson/waterfowl-detection

## Resumen

Waterfowl Detection es un repositorio de código abierto que agrupa ocho modelos de detección de aves acuáticas en imágenes aéreas de drones (UAV), desarrollado por juliamonson. El proyecto compara de forma sistemática cinco familias de detectores —Faster R-CNN (Detectron2), YOLO-NAS (super-gradients), YOLOv5, YOLO11/YOLO26 (Ultralytics) y MegaDetector-Overhead/OWL (Microsoft AI for Good)— sobre un mismo protocolo de evaluación (mAP30 con IoU = 0,30) y un conjunto común de recortes COCO de 512×512 píxeles.

El repositorio incluye un pipeline completo de preparación de datos, entrenamiento, evaluación y conteo de aves, con una interfaz de terminal (`waterfowl_detection.sh`) que orquesta todo el flujo de trabajo. Los datos brutos (diez subconjuntos de imágenes aéreas, `Bird_A` a `Bird_J`) se alojan en un dataset separado en Hugging Face, y los checkpoints entrenados en otro repositorio. El tamaño del repositorio es de 47,3 GB.

La relevancia actual radica en su enfoque reproducible y comparativo: todos los modelos comparten la misma preparación de datos, se evalúan también como checkpoints preentrenados antes del fine-tuning (baselines zero-shot) y se documenta la cobertura real de metadatos del corpus (altitud de vuelo al 100 %, especie y sexo solo en el 7,4 % de las aves, hábitat en el 27 % de las imágenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: Faster R-CNN (Detectron2), YOLO-NAS, YOLOv5, YOLO11, YOLO26, MegaDetector-Overhead/OWL (DLA-34, DLA-34 + Swin, DINOv3 ViT-H+) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelos de visión, sin componente de lenguaje) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible (checkpoints en `*.pth`/`*.pt` según el framework) |

## Arquitectura y entrenamiento

El repositorio no contiene un único modelo, sino ocho detectores de objetos agrupados en cinco familias. Los cuatro primeros (Faster R-CNN, YOLO-NAS, YOLOv5 y YOLO11/YOLO26) son detectores de cajas comparados bajo un protocolo común de mAP30 con IoU = 0,30. YOLO26 es end-to-end (libre de NMS). MegaDetector-Overhead es un detector de puntos (localiza cada ave como un punto, no como una caja) con tres variantes: OWL-C (DLA-34), OWL-T (DLA-34 + Swin) y OWL-D (DINOv3 ViT-H+). Por su naturaleza de detector de puntos, no puede usar directamente el protocolo de mAP30 basado en IoU de cajas; se evalúa de dos formas: precisión/recall/F1 nativos de puntos y un mAP30 de "pseudo-cajas" puente.

Todos los modelos se entrenan sobre recortes COCO de 512×512 píxeles preparados una sola vez y replicados en los layouts específicos de cada framework (COCO, YOLO y CSV de puntos para OWL). Cada modelo se puntúa además como checkpoint preentrenado antes del fine-tuning, de modo que cada resultado tiene un "antes" documentado. MegaDetector-Overhead requiere un entorno Python 3.11 propio (DINOv3 vendorizado, incompatible con el stack de detectron2/super-gradients/ultralytics) y se ejecuta en un intérprete separado. No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento ni uso de RLHF/DPO (no aplica a modelos de visión).

## Capacidades

- Detección de aves acuáticas en imágenes aéreas de drones (UAV) mediante cajas delimitadoras (Faster R-CNN, YOLO-NAS, YOLOv5, YOLO11, YOLO26).
- Detección de puntos para localización de aves (MegaDetector-Overhead/OWL en sus tres variantes).
- Conteo de aves en nuevas fotografías de censo, con revisión y corrección manual ave por ave.
- Exportación de informes de conteo, etiquetas corregidas y comparaciones entre modelos.
- Evaluación comparativa head-to-head de los ocho modelos bajo un protocolo único (mAP30, IoU = 0,30).
- Evaluación de baselines zero-shot de checkpoints preentrenados antes del fine-tuning.
- Interfaz de terminal con menú para importar imágenes, entrenar, evaluar y contar aves, con trabajos en segundo plano que sobreviven al cierre del terminal.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingües (es un conjunto de modelos de visión).

## Casos de uso

- Censos de aves acuáticas con drones: el pipeline permite importar imágenes aéreas de los diez subconjuntos (`Bird_A`–`Bird_J`), preparar recortes de 512×512 y ejecutar cualquiera de los ocho detectores para contar aves en nuevas fotografías de censo, con revisión y corrección manual ave por ave.
- Comparación de arquitecturas de detección: el protocolo común (mAP30, IoU = 0,30) y la misma preparación de datos permiten comparar de forma justa Faster R-CNN, YOLO-NAS, YOLOv5, YOLO11, YOLO26 y MegaDetector-Overhead sobre el mismo corpus, útil para seleccionar la arquitectura adecuada antes de desplegar.
- Investigación en detección de objetos pequeños en imágenes aéreas: los recortes de 512×512 y las anotaciones de cajas y puntos sirven como banco de pruebas reproducible para estudiar detectores de cajas frente a detectores de puntos.
- Análisis por altitud de vuelo: el corpus tiene cobertura del 100 % en altitud de vuelo (14–150 m), lo que permite analizar cómo varía la precisión de detección según la altura del dron, el único covariante lo suficientemente limpio para un análisis de corpus completo.
- Evaluación de baselines zero-shot: cada modelo se puntúa como checkpoint preentrenado antes del fine-tuning, útil para medir la ganancia real del ajuste fino sobre datos específicos de aves acuáticas.
- Despliegue en entornos de investigación con GPU: los modelos Ultralytics (YOLOv5, YOLO11, YOLO26) y YOLO-NAS son adecuados para inferencia rápida en producción o en campo, mientras que MegaDetector-Overhead/OWL-D (DINOv3 ViT-H+) requiere más recursos y un entorno Python 3.11 separado.
- Auditoría de cobertura de metadatos: el comando `python -m pipeline.cli coverage --source mdc` mide la cobertura real de metadatos del corpus (especie, sexo, hábitat, altitud, fecha, sitio, cámara, clima), útil para planificar qué subgrupos de análisis son viables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los números head-to-head de los ocho modelos están en la sección "Results" del repositorio, pero esos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican tamaños de modelo ni requisitos de memoria).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto se ejecuta mediante el pipeline Python propio (`python -m pipeline.cli`) y la interfaz de terminal `./waterfowl_detection.sh`; MegaDetector-Overhead requiere un entorno Python 3.11 separado con DINOv3 vendorizado, incompatible con el stack de detectron2/super-gradients/ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 47,3 GB, lo que refleja el tamaño de los datos y artefactos, no necesariamente los requisitos de inferencia.

## Comparativa con modelos similares

| Modelo | Familia | Tipo de detección | Protocolo de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faster R-CNN (Detectron2) | Faster R-CNN | Cajas | mAP30 (IoU = 0,30) | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |
| YOLO-NAS (super-gradients) | YOLO-NAS | Cajas | mAP30 (IoU = 0,30) | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |
| YOLOv5 (Ultralytics) | YOLOv5 | Cajas | mAP30 (IoU = 0,30) | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |
| YOLO11 / YOLO26 (Ultralytics) | YOLO11/YOLO26 | Cajas (YOLO26 libre de NMS) | mAP30 (IoU = 0,30) | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |
| MegaDetector-Overhead/OWL-C (DLA-34) | OWL | Puntos | Precisión/recall/F1 de puntos + mAP30 puente | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |
| MegaDetector-Overhead/OWL-T (DLA-34 + Swin) | OWL | Puntos | Precisión/recall/F1 de puntos + mAP30 puente | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |
| MegaDetector-Overhead/OWL-D (DINOv3 ViT-H+) | OWL | Puntos | Precisión/recall/F1 de puntos + mAP30 puente | cc-by-nc-sa-4.0 (repo) | Incluido en el repo |

No se dispone de datos de parámetros, contexto ni rendimiento numérico de estos modelos en la información proporcionada, por lo que la comparativa se limita a familia, tipo de detección, protocolo y licencia.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia (share-alike), lo que restringe su empleo en productos o servicios comerciales.
- Sesgos del corpus: la cobertura de metadatos es desigual; especie y sexo solo están disponibles en Bird_H y Bird_I (7,4 % de las aves), hábitat en G, H y J (27 % de las imágenes), clima en G y J, fecha y sitio en el 67 % de las imágenes, y cámara y GPS en el 9 %. Esto limita los análisis por subgrupos y puede introducir sesgos confundidos con la identidad del subconjunto.
- Metadatos ausentes por completo: no hay información sobre señuelo frente a ave real, condiciones ambientales más allá de sol/nube, identidad del observador ni comportamiento de las aves.
- Riesgo de alucinación/falsos positivos: no se han publicado métricas de precisión/recall en la información disponible, por lo que no se puede evaluar el riesgo de detecciones falsas en producción.
- Limitación de contexto/idioma: no aplica (modelos de visión sin componente de lenguaje); los idiomas soportados figuran como no disponibles.
- Caveat de producción: MegaDetector-Overhead requiere un entorno Python 3.11 separado con DINOv3 vendorizado, incompatible con el stack de detectron2/super-gradients/ultralytics, lo que complica el despliegue unificado.
- Los pesos de los modelos (`*.pth`/`*.pt`) no se incluyen en el repositorio principal; los checkpoints entrenados están en un repositorio separado (`juliamonson/waterfowl-uav-checkpoints`).
- Se documentan dos bugs de cargador corregidos durante la compilación del inventario (etiquetas de Bird_B y Bird_C con extensión distinta a `.txt`), lo que indica que versiones anteriores del pipeline podrían haber omitido 140 imágenes y 3.138 aves.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/juliamonson/waterfowl-detection
- Dataset de imágenes aéreas: https://huggingface.co/datasets/juliamonson/waterfowl-uav
- Checkpoints entrenados: https://huggingface.co/juliamonson/waterfowl-uav-checkpoints
