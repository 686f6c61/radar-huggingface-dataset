# berkimren/dead-laying-hen-cage-yolo26n-320-v1

## Resumen

El modelo `dead-laying-hen-cage-yolo26n-320-v1`, publicado por el usuario berkimren, es una variante de detección de objetos basada en Ultralytics YOLO26N, entrenada para detectar gallinas ponedoras muertas en jaulas comerciales (una sola clase, `dead_hen`). Se trata de un baseline ultraligero (variante "n" de la familia YOLO26) entrenado desde pesos preentrenados en COCO, con resolución de entrada de 320 píxeles y un máximo de 1 época de entrenamiento sobre una única GPU.

El problema que aborda es la monitorización automatizada del bienestar animal en explotaciones avícolas, donde la detección temprana de animales muertos en jaulas comerciales es relevante para la sanidad del lote. Sin embargo, el propio autor advierte explícitamente que esta ejecución no aprendió un detector utilizable: los resultados de validación son prácticamente nulos (mAP@50 del 0,7%). El modelo se publica únicamente por transparencia y no debe emplearse para inferencia en producción.

Su relevancia es, por tanto, metodológica: documenta un punto de partida de bajo coste (1 época, 320 px) sobre un conjunto de datos pequeño (126 imágenes, 125 polígonos etiquetados como `dead_hen`) y sirve como referencia para reproducir o ampliar el entrenamiento en la plataforma EVREN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante nano (N) de deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (pesos, por usar Ultralytics YOLO); dataset CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch); no se listan otros formatos |

## Arquitectura y entrenamiento

Arquitectura de detección de objetos YOLO26 en su variante nano (N), inicializada desde pesos preentrenados en COCO y entrenada con el framework Ultralytics. La resolución de entrenamiento es de 320 px y el entrenamiento se limitó a un máximo de 1 época sobre 1 GPU. La tarea declarada es `object-detection`, aunque las etiquetas incluyen `instance-segmentation` y el conjunto de datos fuente contiene polígonos.

Conjunto de entrenamiento: `berkimren/dead-laying-hen-cage-yoloseg`, con 126 imágenes y 125 polígonos que corresponden a 61 gallinas muertas distintas en 5 sesiones de captura (una misma gallina puede aparecer en varios fotogramas). Se mantuvo la partición original por sesión de recolección (73 / 25 / 28). No se incluyeron los fotogramas negativos verificados ni los fotogramas sin etiquetar del conjunto original. Clase única: `dead_hen`. El entrenamiento se realizó en la plataforma EVREN.

No se documentan técnicas de regularización, aumento de datos, decodificación especulativa ni estrategias de ajuste fino más allá de los valores indicados. Con 1 época el modelo no llega a converger, lo que explica los resultados casi nulos.

## Capacidades

- Detección de objetos de una única clase (`dead_hen`) sobre imágenes de jaulas comerciales de gallinas ponedoras; en esta versión el rendimiento es prácticamente nulo (mAP@50 = 0,7%), por lo que no produce predicciones fiables.
- Inferencia con Ultralytics (`YOLO(...).predict(..., imgsz=320)`), compatible con el pipeline `object-detection`.
- Entrada de imágenes en resolución de 320 píxeles (según configuración de entrenamiento).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje o audio: es un modelo de visión por objeto.
- Capacidades multilingües: no aplica.

## Casos de uso

- Monitorización de bienestar animal en granjas avícolas (concepto objetivo): el modelo está pensado para detectar gallinas muertas en jaulas comerciales a partir de imágenes de cámara, pero la versión publicada no es apta para uso real.
- Línea base de referencia para reproducibilidad: permite comparar métricas antes y después de entrenar más épocas, resolver mayor (320 vs. 640 px) o ampliar el dataset.
- Punto de partida para fine-tuning: los pesos pueden servir como inicialización para un entrenamiento más largo sobre el mismo dataset o ampliado.
- Integración en pipelines de inspección con Ultralytics: el código de inferencia está documentado y es estándar, lo que facilita la validación técnica del flujo (aunque no la calidad de las detecciones).
- Investigación en visión aplicada a ganadería: útil como ejemplo de entrenamiento de un detector ligero sobre datos etiquetados con polígonos, en el contexto de un conjunto de datos con DOI público.
- Estudio de fallo y depuración: al tener métricas publicadas (mAP@50 0,7%, precisión 0,4%, recall 28,0%), sirve para analizar el comportamiento de un detector subentrenado por clase.

## Benchmarks y rendimiento

Datos declarados en la model card sobre el conjunto de validación del dataset `berkimren/dead-laying-hen-cage-yoloseg` (1 clase, `dead_hen`):

| Metrica | Valor (box) | Verificado |
|---|---|---|
| mAP@50 | 0,00738 (0,7%) | No |
| mAP@50-95 | 0,00138 (0,1%) | No |
| Precision | 0,4% | No |
| Recall | 28,0% | No |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| dead_hen | 0,7% | 0,4% | 28,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; al ser una variante nano de YOLO a 320 px, el consumo es bajo y cabe en GPU de consumo, aunque el autor no aporta cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en 1 GPU sin especificar el modelo.
- Modelo apto para GPU de consumo por tamaño nano, según la arquitectura de la familia, pero sin configuración documentada.
- Opciones de despliegue: Ultralytics con `best.pt`; no se documentan exports a ONNX, TensorRT, OpenVINO, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible.

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dead-laying-hen-cage-yolo26n-320-v1 | Deteccion de objetos (1 clase) | no disponible (variante N) | No aplica | mAP@50 0,74% | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no ha aprendido un detector utilizable: mAP@50 de 0,7%, mAP@50-95 de 0,1% y precisión de 0,4%. El propio autor indica que se publica solo por transparencia y que no debe usarse para predicciones.
- Con 1 época de entrenamiento y 126 imágenes, la convergencia es insuficiente.
- Riesgo de falsos negativos elevado en cualquier uso real (recall de 28,0% incluso con precisión baja).
- Licencia AGPL-3.0 en los pesos, impuesta por el uso de Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- El dataset fuente es CC BY 4.0 y obliga a citar a los autores (Costa, Siriani & Mollo Neto, 2026, DOI 10.5281/zenodo.25166725).
- El dataset excluye fotogramas negativos verificados y fotogramas sin etiquetar, lo que limita el aprendizaje de falsos positivos y la robustez.
- No hay datos sobre sesgos, idiomas (no aplica) ni rendimiento en dominios distintos de las jaulas comerciales de Dekalb observadas.
- No es apto para producción ni para integrarse en sistemas de decisión veterinaria sin reentrenamiento previo.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/dead-laying-hen-cage-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/dead-laying-hen-cage-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.25166725
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ticari-kafeslerde-olu-yumurta-tavugu-bolutleme-oturuma-gore-bolme-1-sinif-cc-by-40-yolo26n
