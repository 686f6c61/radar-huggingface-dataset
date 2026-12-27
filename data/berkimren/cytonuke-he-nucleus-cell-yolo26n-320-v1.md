# berkimren/cytonuke-he-nucleus-cell-yolo26n-320-v1

## Resumen

CytoNuke YOLO26N 320 v1 es un punto de control de deteccion de objetos basado en la arquitectura YOLO26N de Ultralytics, desarrollado por el usuario berkimren y entrenado sobre el conjunto de datos CytoNuke para la deteccion de nucleos y celulas completas en secciones histologicas de cancer de cabeza y cuello tenidas con hematoxilina-eosina (H&E). El modelo se plantea como una linea base (baseline) de dos clases, nucleo y celula, partiendo de pesos preentrenados en COCO y con una resolucion de entrada de 320 pixeles.

La relevancia de esta publicacion es, sobre todo, metodologica y de transparencia: el propio autor advierte que el entrenamiento, limitado a un maximo de 1 epoca sobre 1 GPU, no produjo un detector utilizable. Las metricas de validacion son 0,0 % en todas las medidas (mAP@50, mAP@50-95, precision y recall), por lo que el modelo se distribuye unicamente como referencia del proceso de entrenamiento y no debe emplearse para inferencia real.

El conjunto de datos subyacente, CytoNuke, contiene 83 parches de 256x256 pixeles con 6.598 poligonos anotados (3.991 de nucleo y 2.607 de celula), divididos por paciente sobre 13 casos. Esta ficha documenta el modelo tal como se publica, sin ocultar que su rendimiento medido es nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics, familia YOLO26), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt) |
| Idiomas soportados | no disponible (tarea de vision por computador) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26N de Ultralytics, un detector denso de una etapa optimizado para mobilidad y baja latencia (el sufijo "N" corresponde a la variante nano de la familia). Se inicializo desde pesos preentrenados en COCO y se ajusto para deteccion de dos clases en imagenes histologicas a 320 pixeles de resolucion. La libreria de referencia es `ultralytics` y la inferencia se realiza mediante la API `YOLO` de dicha libreria.

El entrenamiento se realizo en la plataforma EVREN con un maximo de 1 epoca y una sola GPU. El conjunto de datos es CytoNuke (DOI 10.5281/zenodo.15310323), compuesto por 83 parches de 256x256 px con 6.598 poligonos: 3.991 de nucleo y 2.607 de celula. Al no existir division oficial, el autor separo por paciente sobre 13 casos con semilla 42, obteniendo una division 56 / 14 / 13 (entrenamiento / validacion / prueba). En 19 mascaras multiparte se conservo la parte mayor. Las anotaciones COCO en poligonos se convirtieron a formato YOLO. No se menciona en la documentacion el uso de tecnicas de aumento mas alla de las estandar de Ultralytics, ni fases de RLHF o DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes historicas H&E, con dos clases: `nucleus` y `cell`.
- Salida en formato de cajas delimitadoras (la model card declara tarea `object-detection`; aunque las etiquetas incluyen `instance-segmentation`, las metricas reportadas son de boxes).
- Inferencia a resolucion fija de 320 px con `imgsz=320`.
- Integracion nativa con `ultralytics` y `huggingface_hub` para carga de `best.pt`.
- Capacidad multilingue: no aplica (modelo de vision).
- Tool calling / function calling: no aplica.
- Modo thinking: no aplica.
- Capacidad de segmentacion de instancias: declarada en las etiquetas del repo, no verificable con las metricas publicadas.

## Casos de uso

- **Linea base de referencia (baseline) en investigacion de deteccion celular**: sirve como punto de partida documentado para nuevos entrenamientos de mayor duracion sobre CytoNuke, permitiendo comparar configuraciones y visibilizar la necesidad de mas epocas y ajuste de hiperparametros.
- **Reproducibilidad de pipelines Ultralytics**: el script de carga con `hf_hub_download` y `YOLO(...).predict(..., imgsz=320)` permite validar la tuberia completa de extremo a extremo (descarga, carga y prediccion) en entornos de CI.
- **Estudio de la brecha de dominio en imagenes H&E**: al estar inicializado en COCO y ajustado apenas 1 epoca a 320 px sobre parches 256x256, sirve para analizar empiricamente el impacto del dominio medico en detectores genericos.
- **Pruebas de despliegue y latencia de YOLO26N**: la variante nano es util para medir el coste computacional de un detector de una etapa en hardware modesto, aunque no ofrezca precision util.
- **Formacion y docencia**: ejemplo de como dividir un dataset sin particion oficial por paciente (seed 42) y como convertir anotaciones COCO a YOLO.
- **Conjunto de datos como activo reusable**: el dataset CytoNuke (CC BY 4.0) y su version YOLO (`berkimren/cytonuke-he-nucleus-cell-yoloseg`) son directamente aprovechables por otros equipos, aunque el modelo entrenado sobre ellos no lo sea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados) sobre el dataset `berkimren/cytonuke-he-nucleus-cell-yoloseg` (2 clases, nucleo y celula):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,0 |
| box mAP@50-95 | 0,0 |
| Precision (clase celula) | 0,0 % |
| Recall (clase celula) | 0,0 % |
| Precision (clase nucleo) | 0,0 % |
| Recall (clase nucleo) | 0,0 % |
| AP@50 (clase celula) | no disponible (-) |
| AP@50 (clase nucleo) | no disponible (-) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la documentacion. Por la naturaleza de YOLO26N (variante nano) y una entrada de 320x320, el consumo es previsiblemente bajo, pero el dato no esta publicado.
- **GPU recomendadas**: el autor indica que el entrenamiento se realizo en 1 GPU, sin especificar modelo. Para inferencia de una variante nano no se anticipan requisitos elevados, pero no hay cifras confirmadas.
- **Consumer GPU**: no hay confirmacion oficial; por la categoria del modelo es esperable que quepa en GPUs de consumo, pero no disponible como dato verificado.
- **Opciones de despliegue**: `ultralytics` (a traves de `YOLO`), `huggingface_hub` para descarga. No hay evidencia en la ficha de exportaciones a ONNX, TensorRT, OpenVINO ni GGUF.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores de celulas en histologia (por ejemplo, variantes YOLO8/YOLO11, modelos tipo HoVer-Net o Cellpose) ni con lineas base de Ultralytics sobre CytoNuke.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cytonuke-he-nucleus-cell-yolo26n-320-v1 | no disponible | no disponible | 0,0 % mAP@50 (box) | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Modelo inutilizable**: el autor avisa explicitamente que la ejecucion no aprendio un detector utilizable y que no debe emplearse para predicciones. Las metricas de validacion son 0,0 % en todas las medidas.
- **Entrenamiento minimo**: solo 1 epoca maxima, insuficiente para converger, con pesos iniciales de COCO (dominio natural) sobre datos histologicos.
- **Resolucion y tamano de parche**: el modelo opera a 320 px mientras que la fuente son parches de 256x256, lo que introduce reescalado y posible perdida de detalle celular.
- **Dataset reducido**: 83 parches y 13 casos, con division por paciente; generalizacion limitada por el escaso volumen.
- **Clase mayoritaria en mascaras multiparte**: en 19 mascaras multiparte se conservo la parte mayor, lo que puede infrarepresentar estructuras fragmentadas.
- **Sesgos de datos**: las imagenes provienen de CPTAC-HNSCC (TCIA) y pueden no representar distribuciones de otros centros o tinciones.
- **Riesgo de alucinacion / falsos positivos**: sin validacion efectiva no es evaluable; por el rendimiento nulo, las predicciones no son fiables.
- **Licencia para uso comercial**: los pesos estan bajo AGPL-3.0 por haber sido producidos con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos son CC BY 4.0 y exigen citar a los autores.
- **Tarea**: la ficha declara `object-detection` (cajas) y no se confirman metricas de mascaras de instancia, pese a la etiqueta `instance-segmentation`.
- **Repositorio vacio de descargas y likes**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cytonuke-he-nucleus-cell-yolo26n-320-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/cytonuke-he-nucleus-cell-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.15310323
- DOI de las imagenes (TCIA CPTAC-HNSCC): https://doi.org/10.7937/K9/TCIA.2018.UW45NH81
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/he-kesitlerinde-cekirdek-ve-tum-hucre-bolutleme-cytonuke-bas-boyun-kanseri-2-sinif-cc-by-40-yolo26n
