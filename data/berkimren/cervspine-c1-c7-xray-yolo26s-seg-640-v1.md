# berkimren/cervspine-c1-c7-xray-yolo26s-seg-640-v1

## Resumen

cervspine-c1-c7-xray-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la segmentacion de los procesos espinosos cervicales (niveles C1 a C7) en radiografias laterales de columna cervical. Resuelve el problema de la identificacion y delimitacion automatica de cada nivel vertebral en imagenes de rayos X, una tarea relevante para la asistencia al diagnostico radiologico y para la investigacion en imagen medica.

El modelo se entrena a partir de pesos preentrenados en COCO, a una resolucion de 640 px y durante hasta 100 epocas sobre una unica GPU. Emplea la arquitectura YOLO26 en variante S (small) para segmentacion, con 7 clases correspondientes a los niveles C1-C7. Su relevancia radica en que ofrece un baseline reproducible y ligero para una tarea medica especifica, con metricas de validacion publicadas y un conjunto de datos abierto asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentacion de instancias de una sola etapa que predice simultaneamente cajas delimitadoras y mascaras por objeto. Se parte de pesos preentrenados en COCO y se ajusta a 640 px de resolucion durante un maximo de 100 epocas en una sola GPU. La variante S (small) reduce el coste computacional respecto a variantes mayores, manteniendo un rendimiento alto en la tarea especifica.

El entrenamiento se realizo sobre el conjunto de datos berkimren/cervspine-c1-c7-xray-yoloseg, derivado de CervSpineNet-CSXA-500. Este conjunto contiene 500 radiografias laterales de columna cervical con 3.500 poligonos, exactamente un objeto por nivel (C1-C7) en cada imagen. Las mascaras enteras de nivel se convirtieron a poligonos. Se mantuvo la particion original de CervSpineNet: 400 imagenes de entrenamiento y 100 de validacion (el conjunto de test original). No se indica el numero total de tokens ni datos de RLHF/DPO, al tratarse de un modelo de vision supervisado.

## Capacidades

- Segmentacion de instancias de los procesos espinosos cervicales C1 a C7 en radiografias laterales de columna cervical.
- Prediccion simultanea de cajas delimitadoras y mascaras por cada nivel vertebral.
- Clasificacion por nivel: 7 clases (C1, C2, C3, C4, C5, C6, C7).
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.

## Casos de uso

- Asistencia en la lectura de radiografias cervicales: el modelo localiza y segmenta cada nivel C1-C7 en radiografias laterales, sirviendo como herramienta de apoyo para el radiologo al identificar y numerar las vertebras.
- Investigacion en imagen medica: como baseline reproducible para comparar tecnicas de segmentacion de procesos espinosos cervicales, gracias a sus metricas de validacion publicadas y al conjunto de datos abierto asociado.
- Etiquetado asistido de nuevos conjuntos de datos: el modelo puede preanotar mascaras de C1-C7 en radiografias no etiquetadas, reduciendo el tiempo de anotacion manual antes de la revision humana.
- Analisis de alineacion y morfologia vertebral: las mascaras generadas permiten medir posiciones y contornos de los procesos espinosos para estudios de curvatura o deformidad cervical.
- Integracion en pipelines de vision medica: mediante la API de Ultralytics se puede incorporar en flujos de procesamiento por lotes de estudios radiologicos para extraer regiones de interes.
- Prototipado rapido en entornos con recursos limitados: al ser una variante small de 640 px, es adecuado para pruebas en GPU de gama media o consumer durante fases de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98625 |
| box mAP@50-95 | 0,81575 |

Resultados de validacion detallados en la model card:

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 98,6 % | 98,6 % |
| mAP@50-95 | 81,6 % | 75,7 % |
| Precision | 97,6 % | 97,6 % |
| Recall | 98,5 % | 98,5 % |

Rendimiento por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| C4 | 99,1 % | 97,7 % | 98,0 % |
| C1 | 99,0 % | 98,3 % | 99,0 % |
| C3 | 98,9 % | 98,7 % | 99,0 % |
| C6 | 98,6 % | 97,0 % | 97,7 % |
| C5 | 98,5 % | 96,7 % | 98,0 % |
| C2 | 98,4 % | 98,5 % | 99,0 % |
| C7 | 97,9 % | 96,1 % | 99,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante small de YOLO a 640 px, el consumo es reducido y cabe en GPU consumer, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU sin especificar modelo.
- Cabe en GPU consumer: si, por el tamano reducido de la variante small y la resolucion de 640 px.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `ultralytics.YOLO` y `huggingface_hub` para descargar `best.pt`; exportacion a otros formatos no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cervspine-c1-c7-xray-yolo26s-seg-640-v1 | no disponible | no aplica | box mAP@50 0,986; box mAP@50-95 0,816 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que no es apta para diagnostico clinico.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Ultralytics Enterprise.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto de datos al reutilizar el modelo.
- Riesgo de alucinacion o falsos positivos en radiografias fuera de la distribucion de entrenamiento (por ejemplo, otras proyecciones, patologias no representadas o calidad de imagen distinta).
- El conjunto de datos es pequeno (500 imagenes, 400 de entrenamiento); el rendimiento puede degradarse en dominios distintos al de CervSpineNet-CSXA-500.
- Las metricas declaradas en el model-index figuran como no verificadas.
- No se documentan sesgos especificos, pero al ser un modelo medico entrenado con datos limitados puede presentar sesgos demograficos o de equipamiento no evaluados.
- No soporta procesamiento de lenguaje ni tareas fuera de la segmentacion de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cervspine-c1-c7-xray-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/cervspine-c1-c7-xray-yoloseg
- DOI del conjunto de datos: https://doi.org/10.5281/zenodo.23538718
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/boyun-omurgasi-rontgeninde-c1c7-dikenli-cikin-yolo26s-seg
- Articulo de origen de las imagenes: https://doi.org/10.1038/s41597-024-03383-0
