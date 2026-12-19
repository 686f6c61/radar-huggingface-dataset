# marimap/barracuda

## Resumen

Barracuda 1.0 es un modelo de segmentación de instancias de peces en fotografías submarinas desarrollado por MariMap (Runhaar Ventures B.V.). Se basa en RF-DETR-Seg Large, el detector-segmentador basado en DETR de la librería `rfdetr` (versión 1.13.0), y está especializado en una única clase: pez. Resuelve el problema del análisis automático de censos marinos y conteo de peces en imágenes subacuáticas, una tarea relevante para monitorización de ecosistemas, acuicultura e investigación marina.

El modelo se ha afinado sobre las instancias de pez de tres conjuntos de datos públicos: UIIS, UIIS10K y USIS10K, todos ellos con licencia Apache-2.0 según la matriz de licencias de `marimap/marine-data` v1.6.0. La relevancia actual radica en que ofrece un checkpoint listo para usar (143 MB en formato `.pth`) con métricas de validación publicadas y una evaluación rigurosa que elimina duplicados casi idénticos entre train y test, algo poco habitual en modelos de visión especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Seg Large (detector-segmentador basado en DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pth`, 143 MB) |
| Resolucion de entrada | 504 px |
| Clases | 1 (pez) |
| Libreria | `rfdetr` 1.13.0 |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

Barracuda 1.0 emplea RF-DETR-Seg Large, una arquitectura de detección y segmentación de instancias basada en transformers (DETR) que produce máscaras por instancia directamente desde la imagen. El modelo se ha afinado con `num_classes=1` y resolución de 504 píxeles sobre las instancias de pez extraídas de UIIS, UIIS10K y USIS10K; el resto de categorías de esos datasets se descartó, no se fusionó.

El entrenamiento se configuró para 100 épocas, pero la validación (mask AP) alcanzó su máximo en la época 5 (0,603) y cayó hasta 0,573 en la época 99, señal clara de sobreajuste. Por ello, los pesos publicados corresponden a los pesos EMA de la época 5 (`checkpoint_best_ema.pth`, sha256 `aa160ac61157d4861c8308c0359cde4f8df1c40f41e9c082c8bb9c75c3973650`). El coste de entrenamiento fue de aproximadamente 6 horas en una H100 (unas 1.150 SBU), y la evaluación de test unas 160 SBU. No se indica en la información disponible si hubo aumento de datos, RLHF/DPO (no aplica en visión) u otras técnicas de regularización.

## Capacidades

- Segmentación de instancias de peces en imágenes submarinas, devolviendo máscaras por instancia (objeto `supervision.Detections` con atributo `.mask`).
- Detección con umbral configurable (`threshold`, por defecto 0,5 en el ejemplo de uso).
- Inferencia sobre CPU y MPS (probado con `rfdetr` 1.13.0 en dos imágenes); no se indica soporte explícito de CUDA en la model card, aunque al ser PyTorch es esperable.
- Generación de una superposición de máscaras por imagen mediante el script `inference.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión de una sola clase).
- No dispone de modo thinking, visión general ni audio: su dominio es exclusivamente la segmentación de peces.

## Casos de uso

- Censos marinos automatizados: el modelo segmenta cada pez individual en fotografías submarinas, permitiendo contar y medir ejemplares en grandes volúmenes de imágenes de campañas de monitorización de arrecifes o ecosistemas costeros.
- Acuicultura y control de biomasa: en piscifactorías con cámaras subacuáticas, Barracuda 1.0 puede estimar el número de peces presentes y su distribución espacial a partir de las máscaras generadas, con un AP50 de hasta 93,1 en USIS10K.
- Investigación en biodiversidad: integrado en pipelines de análisis de datasets de cámaras trampa subacuáticas, permite filtrar imágenes con peces (3.975 de 6.273 imágenes de test no contienen peces y se tratan como negativos) antes de análisis más costosos.
- Anotación asistida: las máscaras predichas pueden usarse como preanotaciones para acelerar el etiquetado manual de nuevos datasets de peces, reduciendo el coste de anotación.
- Monitorización de hábitats con visión por computador: combinado con modelos de clasificación de especies, la segmentación de instancias permite recortar cada pez y pasarlo a un clasificador posterior, mejorando la precisión al eliminar el fondo.
- Análisis de comportamiento en vídeo: aplicando el modelo fotograma a fotograma sobre secuencias subacuáticas se pueden extraer trayectorias de peces y estudiar patrones de movimiento, siempre que la cámara y las condiciones de iluminación se mantengan dentro del dominio de los datasets de entrenamiento.
- Control de calidad en pipelines de datos: el script `inference.py` permite generar superposiciones visuales para revisión humana rápida de detecciones y máscaras antes de incorporar resultados a producción.

## Benchmarks y rendimiento

Resultados de mask AP en el split de test con 92 imágenes casi duplicadas eliminadas (500 remuestreos bootstrap por grupos de imágenes, intervalos de confianza al 95 %):

| Fuente | Imagenes | AP | AP50 | AP75 |
|---|---|---|---|---|
| UIIS | 1.529 | 52,6 [50,0; 55,1] | 78,6 [75,3; 81,5] | 57,3 [53,7; 61,0] |
| UIIS10K | 1.998 | 63,6 [60,9; 66,1] | 80,8 [78,0; 83,3] | 73,4 [70,4; 76,4] |
| USIS10K | 2.654 | 74,4 [73,2; 75,7] | 93,1 [92,3; 94,1] | 86,0 [84,3; 87,6] |

Notas del autor: estas cifras no son comparables con resultados publicados de 7 clases sobre los mismos datasets, porque el resto de categorías se descartaron en lugar de fusionarse. De las 6.273 imágenes de test, 3.975 no contienen peces y cuentan como negativos. Eliminar las 92 imágenes casi duplicadas (coincidencia de hash a distancia 4 o menos con una imagen de train o validación) cambió el AP en 0,1 o menos. El AP de validación máximo fue 0,603 en la época 5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa 143 MB y la resolución de entrada es 504 px, lo que sugiere requisitos moderados, pero no se publica una cifra concreta.
- GPU recomendadas: no se especifican; el autor indica que el modelo se probó en CPU y MPS con `rfdetr` 1.13.0 sobre dos imágenes.
- Cabe en GPU de consumo: no confirmado explícitamente, pero por tamaño del checkpoint y resolución es esperable que quepa en GPUs de consumo; no disponible como dato oficial.
- Opciones de despliegue: librería `rfdetr` 1.13.0 (Python), con carga mediante `RFDETRSegLarge(pretrain_weights=..., num_classes=1, resolution=504)` y descarga con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponible.
- Coste de entrenamiento de referencia: unas 6 horas en una H100 (aproximadamente 1.150 SBU); evaluación de test unas 160 SBU.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos de segmentación de peces en la información disponible. Como referencia de la misma familia, el propio RF-DETR-Seg Large sin afinar es la base sobre la que se construye Barracuda 1.0, pero no se aportan métricas del modelo base en este dominio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barracuda 1.0 | no disponible | no aplica (visión) | AP 52,6-74,4 según fuente | Apache-2.0 | Hugging Face (`marimap/barracuda`) |
| RF-DETR-Seg Large (base) | no disponible | no aplica (visión) | no disponible en la información | Apache-2.0 | PyPI `rfdetr` 1.13.0 |
| Alternativas de segmentación de peces | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo detecta y segmenta peces; no reconoce otras clases ni especies.
- Sobreajuste: aunque se configuraron 100 épocas, el AP de validación cayó tras la época 5, por lo que los pesos liberados son los de la época 5.
- Dominio limitado a los tres datasets de entrenamiento (UIIS, UIIS10K, USIS10K); no se ha probado con otras cámaras subacuáticas ni en condiciones nocturnas.
- Los duplicados casi idénticos a distancia de hash entre 5 y 8 (328 imágenes) no se volvieron a puntuar, por lo que las métricas podrían estar ligeramente sobreestimadas.
- Las cifras de AP no son comparables con resultados publicados de 7 clases sobre los mismos datasets.
- Riesgo de alucinación en el sentido de falsos positivos en imágenes sin peces: 3.975 de 6.273 imágenes de test no contienen peces y se evalúan como negativos, lo que conviene tener en cuenta en producción.
- Licencia Apache-2.0 para el código y los pesos de RF-DETR; la model card advierte que los derechos de imagen de los tres datasets más allá de la matriz de licencias de `marine-data` v1.6.0 no se verificaron. No es asesoramiento legal.
- El modelo se probó en CPU/MPS con solo dos imágenes; no hay validación publicada de rendimiento en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/marimap/barracuda
- Dataset de entrenamiento: https://huggingface.co/datasets/marimap/marine-data
- Librería `rfdetr` en PyPI: https://pypi.org/project/rfdetr/1.13.0/
- Repositorio de RF-DETR (referencia citada): Robinson et al., 2025 (paper citado en la model card; sin URL explícita en la información disponible)
- Papers de UIIS, UIIS10K y USIS10K: citados en la model card sin URL explícita en la información disponible
