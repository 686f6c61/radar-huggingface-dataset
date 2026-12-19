# adi-srao/laboro-tomato

## Resumen

`adi-srao/laboro-tomato` es un repositorio de Hugging Face que no contiene un modelo generativo de lenguaje, sino un paquete de experimentos de visión por computador centrados en el dataset Laboro Tomato (Laboro.AI). El autor, Aditya S Rao, compara varios modelos de detección y segmentación (YOLOv8, YOLOv8-seg, Grounding DINO-tiny y SAM 2.1 Hiera-S) en dos tareas: reconocimiento de madurez en seis clases y detección de una clase única de tomate. Además, ajusta modelos de regresión (regresión lineal y random forest) para estimar el peso medio por planta a partir del número medio de frutos en un registro de rendimiento con cuatro tratamientos.

El interés del repositorio es metodológico y aplicado a agricultura de precisión: documenta resultados de mAP y AP COCO, analiza qué componente del pipeline (detección frente a segmentación) es el cuello de botella y publica un informe IEEE en PDF con el código y los CSV de evaluación. El tamaño del repositorio es de 1,6 GB, con pesos en formato safetensors y notebooks de entrenamiento y evaluación.

No se dispone de información sobre arquitectura de modelo base, número de parámetros, longitud de contexto, idiomas o licencia, ya que la model card no describe un modelo único sino un conjunto de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: YOLOv8, YOLOv8-seg, Grounding DINO-tiny y SAM 2.1 Hiera-S, más regresión lineal y random forest |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags del repositorio); los pesos YOLOv8 no están incluidos |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias de modelos de visión. YOLOv8 y YOLOv8-seg se entrenan desde cero sobre el dataset Laboro Tomato, que contiene seis clases: dos variedades (tomate grande `b_` y tomate cherry `l_`) en tres estados de madurez (`green`, `half_ripened`, `fully_ripened`). Grounding DINO-tiny se ajusta de forma fina para detección de una clase y para las seis clases de madurez. SAM 2.1 Hiera-S se ajusta en el codificador de prompts y el decodificador de máscaras, y se evalúa con cajas de verdad fundamental como prompts, por lo que su métrica mide calidad de máscara y no capacidad de detección.

Los modelos estadísticos de rendimiento se entrenan sobre cuatro ficheros CSV (T1 a T4, 45 filas cada uno) con un split hold-out del 20 % (semilla 42) y una validación cruzada de 5 pliegues complementaria. El dataset se lee desde Kaggle y se tratan `train/` y `val/` como train/test (161 imágenes de test) porque `annotations/test.json` apunta a imágenes de `val/`. Grounding DINO y SAM reservan además un 10 % aleatorio de las imágenes de entrenamiento.

## Capacidades

- Detección de objetos en seis clases de madurez de tomate con YOLOv8 y YOLOv8-seg.
- Detección de una clase única de tomate con YOLOv8, YOLOv8-seg y Grounding DINO-tiny.
- Segmentación de instancias con YOLOv8-seg y SAM 2.1 Hiera-S (esta última con prompts de caja).
- Detección guiada por texto con Grounding DINO-tiny (fine-tuning).
- Regresión de peso por planta a partir del número de frutos con regresión lineal y random forest.
- Evaluación COCO (AP, AP50, AP75, mAP50, mAP50-95) mediante pycocotools.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Clasificación de madurez en línea de envasado: YOLOv8-seg obtiene un mAP50 medio de 0,832 en seis clases, suficiente para separar tomate verde, medio maduro y maduro en cinta transportadora.
- Conteo de frutos por planta: YOLOv8 en detección de una clase alcanza mAP50 de 0,982 (Ultralytics) y AP de 0,677 (pycocotools), lo que permite estimar carga frutal en campo.
- Estimación de rendimiento: la regresión lineal sobre número medio de frutos predice peso por planta con R² de 0,771 y MAE de 209,8 en hold-out, útil para planificar cosecha por tratamiento.
- Inspección con detección abierta: Grounding DINO-tiny permite localizar tomates con prompts textuales, aunque su AP de 0,397 lo limita a prototipos.
- Segmentación fina para medición de calibre: SAM 2.1 con cajas de verdad fundamental alcanza AP de 0,786 y AP50 de 0,969, adecuado para pipelines detector-más-SAM en laboratorio.
- Análisis de tratamientos agronómicos: los scripts `train.py`, `evaluate.py` e `inference.py` permiten comparar T1 a T4 y generar predicciones por lote en CSV.
- Investigación reproducible: el informe IEEE, los CSV por categoría y `make_figures.py` permiten regenerar figuras y comparar variantes de detector.

## Benchmarks y rendimiento

| Modelo | Tarea | Resultado |
|---|---|---|
| YOLOv8 (desde cero) | Madurez 6 clases | mAP50 0,83; mAP50-95 medio 0,68 |
| YOLOv8 (desde cero) | Detección 1 clase | mAP50 0,982 / mAP50-95 0,824 (Ultralytics); AP50 0,870 / AP 0,677 (pycocotools) |
| YOLOv8-seg | Madurez 6 clases | box mAP50 medio 0,832; box AP medio 0,692; mask AP medio 0,651 |
| YOLOv8-seg | Detección 1 clase | box mAP50 0,915 / AP 0,753; mask mAP50 0,902 / AP 0,701 |
| Grounding DINO-tiny (fine-tuned) | Detección 1 clase | AP 0,397; AP50 0,473 |
| Grounding DINO-tiny (fine-tuned) | Madurez 6 clases | AP medio 0,361 (rango 0,140–0,594) |
| SAM 2.1 Hiera-S (fine-tuned) | Máscaras 1 clase, cajas GT | AP 0,786; AP50 0,969; AP75 0,904 |
| SAM 2.1 Hiera-S (fine-tuned) | Máscaras 6 clases, cajas GT | AP medio 0,805 |
| Regresión lineal | Peso por planta desde frutos | R² 0,771; MAE 209,8 (hold-out agrupado) |
| Random forest | Peso por planta | R² 0,751; MAE 215,0 (hold-out agrupado) |

Notas del autor: las filas de SAM 2.1 usan cajas de verdad fundamental y copian la clase GT a cada máscara, por lo que miden solo calidad de máscara y son una cota superior para un pipeline detector-más-SAM. Grounding DINO-tiny falla más por omisión que por localización (AP75 es el 91 % de AP50, recall a 100 detecciones 0,416). Todos los modelos puntúan 0 en objetos pequeños. La validación cruzada de 5 pliegues sitúa el R² agrupado cerca de 0,87.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,6 GB y los modelos YOLOv8 y SAM 2.1 Hiera-S son de tamaño pequeño (Hiera-S), por lo que caben en GPU de consumo.
- GPU recomendadas: no disponibles en la model card; los notebooks de Grounding DINO y SAM se ejecutaron en Kaggle, lo que sugiere GPU de 16 GB o superior.
- Cabe en GPU de consumo: probable para YOLOv8 y SAM 2.1 Hiera-S; no confirmado por el autor.
- Opciones de despliegue: Ultralytics para YOLOv8; notebooks de Kaggle para DINO y SAM; scripts Python para los modelos estadísticos. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv8-seg (este repo) | Madurez 6 clases | box mAP50 0,832; mask AP 0,651 | no disponible | pesos no incluidos |
| Grounding DINO-tiny (este repo) | Detección 1 clase | AP 0,397; AP50 0,473 | no disponible | pesos no incluidos |
| SAM 2.1 Hiera-S (este repo) | Máscaras con cajas GT | AP 0,786; AP50 0,969 | no disponible | pesos no incluidos |
| Regresión lineal (este repo) | Peso por planta | R² 0,771; MAE 209,8 | no disponible | scripts incluidos |

No se han publicado comparativas con modelos externos en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generación de texto, tool calling ni contexto largo.
- Los pesos de YOLOv8, YOLOv8-seg, Grounding DINO-tiny y SAM 2.1 no están incluidos; solo se publican resultados y notebooks, por lo que los números YOLO no se pueden regenerar desde el repositorio.
- El notebook de SAM no tiene salidas de celda: no se registran la línea base zero-shot ni la curva de fine-tuning.
- Los notebooks de Grounding DINO se ejecutaron por última vez en modo `detect`; el CSV de seis clases proviene de una ejecución distinta sin log.
- Las métricas de SAM usan cajas de verdad fundamental y clase GT, por lo que no representan un pipeline end-to-end.
- Todos los modelos puntúan 0 en objetos pequeños; las clases medio maduras y el tomate cherry son los puntos débiles.
- Los conjuntos de test de rendimiento tienen nueve filas, demasiado pequeños para clasificar modelos con fiabilidad.
- La licencia no está declarada, lo que impide confirmar uso comercial.
- El split train/val como train/test se debe a que `annotations/test.json` apunta a imágenes de `val/`; conviene tenerlo en cuenta al comparar con otros trabajos sobre Laboro Tomato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adi-srao/laboro-tomato
- Informe IEEE (PDF): https://huggingface.co/adi-srao/laboro-tomato/blob/main/report/report.pdf
- Fuente LaTeX del informe: https://huggingface.co/adi-srao/laboro-tomato/blob/main/report/report.tex
- Dataset Laboro Tomato en Kaggle: https://www.kaggle.com/datasets/nexuswho/laboro-tomato
- Notebook de entrenamiento de Grounding DINO: https://huggingface.co/adi-srao/laboro-tomato/blob/main/DINO/dino-train.ipynb
- Notebook de evaluación de Grounding DINO: https://huggingface.co/adi-srao/laboro-tomato/blob/main/DINO/dino-eval.ipynb
- Notebook de entrenamiento de SAM 2.1: https://huggingface.co/adi-srao/laboro-tomato/blob/main/SAM/SAM_Train.ipynb
- Notebook de evaluación de SAM 2.1: https://huggingface.co/adi-srao/laboro-tomato/blob/main/SAM/SAM_Eval.ipynb
- Scripts de modelos estadísticos: https://huggingface.co/adi-srao/laboro-tomato/tree/main/Statistical%20Models
