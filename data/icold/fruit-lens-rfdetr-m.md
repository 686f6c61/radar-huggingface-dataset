# Icold/fruit-lens-rfdetr-m

## Resumen

Fruit Lens RF-DETR-M es un detector de objetos de cuatro clases (manzana, plátano, naranja y pera) obtenido mediante fine-tuning del modelo RF-DETR-M de Roboflow, distribuido bajo licencia Apache 2.0. Lo publica el usuario Icold en Hugging Face como checkpoint de producción de la aplicación de escritorio Fruit Lens, orientada al recuento local de fruta en fotografías.

El modelo parte de los pesos `rfdetr-m-coco` y se afina sobre un conjunto interno de unas 4.200 imágenes a resolución de 512 px durante 4 épocas. El checkpoint principal (`checkpoint_best_total.pth`, unos 127 MB) alcanza un mAP50 de 0,675 y un mAP50:95 de 0,503 sobre un holdout interno congelado de 2.288 imágenes y 4.819 cajas, con un umbral de confianza ajustado a 0,41. El repositorio incluye además una segunda variante (`bal2/`) entrenada con un subconjunto equilibrado por clase que mejora el rendimiento en escenas difíciles a costa de más falsos positivos en imágenes vacías.

Es relevante porque muestra un caso de uso muy concreto (detección de fruta en dispositivos locales) con métricas publicadas, checkpoints alternativos y una comparación explícita entre variantes, algo poco habitual en fine-tunes pequeños de detección de objetos. La librería de inferencia declarada es `peaceofcake`, con formato de pesos `.pth` compatible con RF-DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-M (detector de objetos DETR, fine-tune de `rfdetr-m-coco`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), más un clasificador auxiliar en `.joblib` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de RF-DETR-M, un detector de objetos basado en la familia DETR (transformer con consultas de objeto y asignación bipartita), en su variante de tamaño medio. Se parte de los pesos preentrenados en COCO (`rfdetr-m-coco`) y se afina para cuatro clases con identificadores fijos: `apple` (0), `banana` (1), `orange` (2) y `pear` (3).

El entrenamiento principal usa un conjunto interno ampliado de aproximadamente 4.200 imágenes, a 512 px de resolución, con batch 2 y acumulación de gradiente 2, durante 4 épocas y semilla 0. El holdout congelado de evaluación (2.288 imágenes y 4.819 cajas) es disjunto del conjunto de fine-tuning y no contiene duplicados exactos ni cercanos según dHash. El repositorio incluye los checkpoints `best_total`, `best_ema` y `last_ema` de esta ejecución.

Existe una segunda ejecución denominada `bal2/`, entrenada durante 2 épocas sobre un subconjunto equilibrado por clase (4.123 imágenes, 33.600 cajas, 25 % por clase y 1.200 escenas vacías). Sus métricas de validación interna son mAP50:95 de 0,4269, mAP50 de 0,6657, mAP75 de 0,4469, F1 de 0,6681, precisión de 0,6999 y recall de 0,6399. Además, el repositorio incluye `pearfix_emb.joblib` (15 KB), un clasificador de recortes manzana frente a pera usado en la ruta zero-shot.

## Capacidades

- Detección de objetos en imágenes para cuatro clases de fruta: manzana, plátano, naranja y pera.
- Localización con cajas delimitadoras y puntuación de confianza por detección.
- Recuento de instancias de fruta en fotografías, con umbral de confianza configurable (0,41 en el checkpoint de producción).
- Clasificación auxiliar manzana frente a pera mediante un clasificador de recortes incluido (`pearfix_emb.joblib`).
- Inferencia local en el dispositivo mediante la librería `peaceofcake` (API `RFDETR(...).predict(...)`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un modelo de visión para detección.

## Casos de uso

- Recuento de fruta en fotografías de escritorio: la aplicación Fruit Lens carga `checkpoint_best_total.pth` y ejecuta `predict` con umbral 0,41 para contar manzanas, plátanos, naranjas y peras en una imagen local, sin enviar datos a la nube.
- Inventario doméstico o de pequeño comercio: fotografiar un cajón o estantería y obtener el número de piezas por clase, aprovechando el bajo MAE del checkpoint de producción (0,286 en el holdout) para reducir errores de recuento.
- Control de calidad en escenas poco densas: el modelo sirve para verificar presencia y cantidad de fruta en bandejas o lotes cuando las piezas no se solapan demasiado, dado su mAP50 de 0,675 en cuatro clases.
- Escenas difíciles o abarrotadas: usando la variante `bal2/`, que alcanza mAP50 de 0,727 y F1 de 0,690 en el segmento difícil, resulta más adecuada cuando las piezas se solapan o hay oclusión.
- Detección específica de peras: con un AP50 de 0,941 en el holdout, el modelo es fiable para localizar peras incluso en escenas con otras frutas, apoyándose en el clasificador `pearfix_emb.joblib` para desambiguar manzana frente a pera.
- Integración en pipelines de visión propios: al seguir el formato RF-DETR/peaceofcake, el checkpoint puede cargarse desde `leaderboard/models.py` del repositorio Fruit Lens apuntando `rfdetr-m-ft` al directorio descargado, lo que permite evaluar o sustituir el modelo en flujos de investigación.
- Filtrado de imágenes vacías: el checkpoint `v2` mantiene 0,274 falsos positivos por imagen en escenas vacías, útil para descartar fotografías sin fruta antes de un recuento o de un paso posterior.

## Benchmarks y rendimiento

Holdout interno congelado: 2.288 imágenes, 4.819 cajas, umbral de confianza 0,41 ajustado en `val_tune`.

| Metrica | Valor |
|---|---|
| mAP50_3 (sin pera) | 0,586 |
| mAP50_4 | 0,675 |
| mAP50:95_4 | 0,503 |
| Macro F1_4 | 0,645 |
| MAE | 0,343 |
| Pear AP50 | 0,941 |
| Empty FP/img | 0,274 |

Comparación entre variantes en el holdout congelado (umbral ajustado por modelo):

| Modelo | conf | mAP50_4 | mAP50:95_4 | Macro F1_4 | MAE | Hard mAP50_4 | Hard F1_4 | Empty FP/img | Pear AP50 |
|---|---|---|---|---|---|---|---|---|---|
| `v2` (producción) | 0,41 | 0,675 | 0,503 | 0,645 | 0,286 | 0,657 | 0,570 | 0,274 | 0,941 |
| `bal2` | 0,45 | 0,673 | 0,509 | 0,649 | 0,356 | 0,727 | 0,690 | 0,671 | 0,943 |

Validación interna de `bal2`:

| mAP50:95 | mAP50 | mAP75 | F1 | Precision | Recall |
|---|---|---|---|---|---|
| 0,4269 | 0,6657 | 0,4469 | 0,6681 | 0,6999 | 0,6399 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas internas del autor.

## Requisitos de hardware

- Tamaño del checkpoint: aproximadamente 127 MB por archivo `.pth`; el repositorio completo ocupa 0,8 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint y la entrada de 512 px, es un modelo de detección de tamaño medio apto para GPU de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: librería `peaceofcake` (API `RFDETR`), con carga del checkpoint `.pth`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles; `training_result.json` contiene tiempos de ejecución del entrenamiento, pero no se han publicado cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fruit Lens RF-DETR-M (este) | no disponible | 512 px | mAP50_4 0,675; mAP50:95_4 0,503 | Apache 2.0 | Hugging Face (`Icold/fruit-lens-rfdetr-m`) |
| RF-DETR-M base (`rfdetr-m-coco`) | no disponible | 512 px | preentrenado en COCO; métricas específicas de fruta no disponibles | Apache 2.0 | Roboflow / Hugging Face |
| RF-DETR variantes S y L | no disponible | 512 px | no disponible | Apache 2.0 | Roboflow / Hugging Face |

No se dispone de datos de otros detectores de fruta comparables en la información proporcionada.

## Limitaciones y advertencias

- Oclusión y solapamiento: la fruta ocluida o muy solapada sigue siendo difícil; el macro F1_4 en el segmento ocluido es de aproximadamente 0,449 y el F1_4 en el segmento difícil de 0,570 en el checkpoint de producción.
- Falsos positivos en escenas vacías: `bal2` más que duplica los falsos positivos por imagen vacía (0,671 frente a 0,274) y empeora el MAE de recuento (0,356 frente a 0,286); el autor recomienda usar `v2` para la ruta de producto.
- Ámbito reducido: solo cuatro clases de fruta; no está validado para uso crítico de seguridad.
- Sesgos conocidos: no disponibles; el entrenamiento usa conjuntos públicos de investigación cuya composición y licencias no se detallan en la model card.
- Licencia: los pesos base y el fine-tune son Apache 2.0, pero las imágenes de entrenamiento provienen de datasets públicos con licencias propias; la procedencia debe consultarse en el repositorio Fruit Lens.
- Salidas de nutrición y recetas de la aplicación: son sugerencias generadas por un modelo separado y no forman parte de este detector.
- Idiomas: no aplica; el modelo no procesa texto.
- No se han publicado datos de cuantización ni de latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Icold/fruit-lens-rfdetr-m
- Repositorio Fruit Lens (referenciado en la model card; URL no disponible en la información proporcionada)
- Descarga directa de pesos: `huggingface-cli download Icold/fruit-lens-rfdetr-m --local-dir weights`
- RF-DETR (modelo base, Roboflow; URL no disponible en la información proporcionada)
