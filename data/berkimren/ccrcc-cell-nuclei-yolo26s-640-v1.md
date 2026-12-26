# berkimren/ccrcc-cell-nuclei-yolo26s-640-v1

## Resumen

ccrcc-cell-nuclei-yolo26s-640-v1 es un modelo de deteccion de objetos desarrollado por el usuario berkimren sobre la libreria Ultralytics, basado en la arquitectura YOLO26 en su variante "s" (small). Su tarea es localizar nucleos celulares en imagenes de histopatologia de carcinoma renal de celulas claras (ccRCC), entrenado sobre recortes de tejido tenido con hematoxilina y eosina (H&E) procedentes de TCGA.

El modelo se entrena desde pesos preentrenados en COCO a una resolucion de 640 px durante hasta 100 epocas en una unica GPU, y detecta una unica clase ("cell nucleus") tras fusionar las etiquetas originales de linfocitos y otras celulas, que no pudieron verificarse. Su relevancia practica radica en servir como linea base reproducible para tareas de conteo y segmentacion aproximada de nucleos en investigacion oncológica, con un rendimiento declarado de 0,932 mAP@50 y 0,690 mAP@50-95.

Al tratarse de un repositorio recien creado (0 descargas, 0 likes) y con pesos bajo AGPL-3.0, su interes principal es metodologico y de investigacion; el uso comercial exige licencia empresarial de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small, "yolo26s"), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; cuantizacion no declarada) |
| Idiomas soportados | no disponible (tarea de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de una etapa orientado a deteccion de objetos en imagenes, entrenado desde pesos preentrenados en COCO. Se entrena a resolucion de 640 px durante hasta 100 epocas en una sola GPU, partiendo del dataset `berkimren/ccrcc-cell-nuclei-yolo`. No se declara el numero exacto de tokens ni metodos de alineacion como RLHF o DPO, por no aplicar a modelos de vision.

El conjunto de datos consta de 423 recortes H&E con 26.462 cajas etiquetadas, procedentes del dataset original de Brummer y Brück (Zenodo, DOI 10.5281/zenodo.6104336, CC BY 4.0). La fuente textual indica 426 imagenes, aunque su archivo contiene 423; el split se realizo agrupando por identificador de paciente o lamina (312 / 75 / 36), ya que el dataset original no incluye particion. Las etiquetas originales distinguian linfocitos de otras celulas, pero la numeracion no coincidia con las imagenes y no pudo verificarse, por lo que ambas clases se fusionaron en una sola ("cell nucleus"). El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de nucleos celulares (una sola clase, "cell nucleus") en imagenes de microscopia H&E a 640 px.
- Localizacion mediante cajas delimitadoras con metricas declaradas: precision 89,8 % y recall 87,1 %.
- Inferencia directa mediante `YOLO.predict` de Ultralytics con `imgsz=640`.
- Integracion con el ecosistema Ultralytics (visualizacion con `results[0].show()`, exportacion no declarada).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues al no ser un modelo de lenguaje.
- No se declaran capacidades de vision adicionales (segmentacion, clasificacion, estimacion de profundidad).

## Casos de uso

- Linea base de investigacion en patologia computacional: permite reproducir y comparar resultados de deteccion de nucleos en ccRCC frente a otros detectores (Faster R-CNN, DETR, variantes YOLO) usando las mismas metricas y split.
- Conteo automatizado de nucleos por campo: sirve para estimar densidad celular en recortes H&E con cajas delimitadoras y un recall declarado del 87,1 %, como indicador preliminar en estudios epidemiologicos o de caracterizacion tumoral.
- Preetiquetado asistido: se usa como generador de cajas iniciales que revisa un patologo, acelerando la anotacion de nuevos conjuntos en proyectos de investigacion.
- Analisis morfometrico agregado: combinando las cajas con tecnicas de postproceso (calculos de area, distancias entre centroides), puede alimentar estudios de distribucion espacial nuclear en cohortes TCGA.
- Filtrado y control de calidad de imagenes: detecta campos con cobertura nuclear anomala (tejido necrotico, artefactos) para descartar laminas antes de analisis posteriores.
- Docencia y demostracion tecnica: ejemplo reproducible de entrenamiento YOLO26S con Ultralytics en 1 GPU y dataset medico abierto, util para formar equipos en pipelines de vision aplicada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del dataset `berkimren/ccrcc-cell-nuclei-yolo` (no verificados de forma independiente):

| Metrica | Caja (Box) |
|---|---|
| mAP@50 | 0,93224 (93,2 %) |
| mAP@50-95 | 0,68954 (69,0 %) |
| Precision | 89,8 % |
| Recall | 87,1 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| cell nucleus | 93,3 % | 89,8 % | 87,2 % |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible numericamente en la model card; por tamaño de variante "s" y entrada 640 px, la inferencia es viable en GPUs de consumo (clase RTX 3060 / RTX 4090), si bien no se aporta medicion concreta.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en 1 GPU, sin especificar modelo; para inferencia se espera compatibilidad con cualquier GPU NVIDIA con CUDA y con CPU como alternativa.
- Cabe en GPU de consumo: si (variante small a 640 px); no se dan cifras verificadas.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt`), exportacion a formatos compatibles con Ultralytics (ONNX, TensorRT, OpenVINO) no declarada explicitamente en la model card; no se menciona vLLM, llama.cpp ni TGI por tratarse de un modelo de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| ccrcc-cell-nuclei-yolo26s-640-v1 | YOLO26S (deteccion) | no disponible | 640 px | AGPL-3.0 | mAP@50 93,2 %; mAP@50-95 69,0 % | Hugging Face (berkimren) |
| Dataset original de Brummer y Brück (cell recognition in ccRCC) | No es un modelo, es el dataset de entrenamiento | n/a | n/a | CC BY 4.0 | n/a | Zenodo, DOI 10.5281/zenodo.6104336 |
| Otros detectores YOLO26S preentrenados en COCO | Deteccion generica | no disponible | 640 px | AGPL-3.0 | mAP COCO no aplicable a histopatologia | Ultralytics |

No se dispone de otros detectores especificos de ccRCC en la informacion proporcionada para comparar en igualdad de condiciones; los datos de la fila de COCO no son equivalentes porque la tarea y el dominio difieren.

## Limitaciones y advertencias

- Modelo declarado como "research use only, not for diagnosis": su uso en cualquier contexto clinico o de apoyo diagnostico no esta validado.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia empresarial de Ultralytics; no es apto para integracion en productos propietarios sin acuerdo.
- Una sola clase tras fusionar etiquetas: no distingue linfocitos de otras celulas porque las etiquetas originales no pudieron verificarse; cualquier analisis que necesite esa distincion queda fuera del alcance.
- Discrepancia en el dataset: la fuente textual indica 426 imagenes y el archivo contiene 423, lo que introduce incertidumbre sobre el conjunto real empleado.
- Split agrupado por paciente/lamina (312 / 75 / 36): el conjunto de test es pequeno (36 muestras), por lo que las metricas pueden tener varianza apreciable.
- Sin verificacion independiente: las metricas son las declaradas por el autor y el campo `verified` figura como falso.
- Sesgos y generalizacion: entrenado solo con recortes H&E de ccRCC de TCGA; es previsible una caida de rendimiento en otras tinciones, magnificaciones, escaneres o tejidos no renales, aunque no se han cuantificado.
- Riesgo de falsos positivos y negativos: precision 89,8 % y recall 87,1 %, insuficientes para tareas de cuantificacion critica sin revision humana.
- Alucinacion: no aplica en sentido estricto por ser un detector, pero si pueden producirse detecciones espurias en artefactos o tejido necrotico.
- Repositorio sin traccion (0 descargas, 0 likes): no hay senales de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/ccrcc-cell-nuclei-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/ccrcc-cell-nuclei-yolo
- Dataset original (Zenodo): https://doi.org/10.5281/zenodo.6104336
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bobrek-kanseri-dokusunda-hucre-cekirdegi-tesp-yolo26s
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
