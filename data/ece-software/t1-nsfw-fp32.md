# ECE-Software/t1-nsfw-fp32

## Resumen

t1-nsfw-fp32 es un clasificador de imagenes para moderacion de contenido, desarrollado por ECE-Software dentro de la coleccion "ECE Connect — T1 Models". El modelo resuelve la deteccion de contenido no seguro en tres clases: NSFL (not safe for life, contenido gore o extremadamente explicito), NSFW (not safe for work, contenido sexual explicito) y SFW (safe for work). Se distribuye como un unico fichero ONNX en precision FP32 de 13,14 MB, lo que lo hace extremadamente ligero y apto para inferencia en CPU.

El modelo forma parte de una arquitectura de moderacion por niveles (tiers) del sistema ECE Connect: segun la model card, se descarga en el arranque del servidor y se ejecuta sobre el 100 % de las subidas de imagenes. Su proposito declarado es complementar a un modelo de nivel T0 en INT8, capturando las 16 imagenes NSFW que aquel no detectaba. La licencia es Apache 2.0.

La relevancia de este modelo es acotada: no es un modelo generativo ni de proposito general, sino un componente de filtrado binario/multiclase dentro de un pipeline de moderacion concreto. No se publican datos sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes; estructura interna no publicada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx) |
| Tamano del fichero | 13,14 MB |
| Modalidad | imagen |
| Tarea | deteccion NSFW/gore (clases NSFL, NSFW, SFW) |
| Umbral de decision | 0,5 |
| Runtime | ONNX Runtime (CPUExecutionProvider en el ejemplo de la model card) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-10-03 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del clasificador (si es una CNN, un ViT pequeno o un hibrido), ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de aumento de datos, balanceo de clases o calibracion del umbral. Tampoco se indica el numero de imagenes de entrenamiento ni la procedencia de las etiquetas NSFL/NSFW/SFW.

El unico dato tecnico relevante es el formato de despliegue: un grafo ONNX en FP32 de 13,14 MB, lo que sugiere un modelo compacto orientado a baja latencia en CPU. La existencia de una variante T0 en INT8 (mencionada en las notas) indica una estrategia de cascada: un primer filtro ligero y otro mas preciso en FP32. No se aporta informacion sobre el proceso de entrenamiento ni sobre evaluacion cuantitativa.

## Capacidades

- Clasificacion de imagenes en tres clases: NSFL, NSFW y SFW.
- Deteccion de contenido sexual explicito (NSFW) y de contenido gore o extremadamente explicito (NSFL).
- Umbral de decision fijado en 0,5 sobre la probabilidad de la clase.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion como etapa de moderacion en un pipeline de subida de ficheros (ejecucion sobre el 100 % de las subidas segun la model card).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Moderacion de subidas de imagenes en plataformas de contenido generado por usuarios: el modelo se ejecuta como etapa sincrona o asincrona tras cada upload para etiquetar la imagen como NSFL, NSFW o SFW antes de publicarla, con un coste de 13,14 MB de pesos y ejecucion en CPU.
- Cascada de moderacion con un filtro previo ligero: combinado con el modelo T0 en INT8, el T1 FP32 actua como segunda pasada sobre los casos dudosos o sobre el 100 % del trafico para reducir falsos negativos, segun el propio autor captura las 16 imagenes NSFW que el T0 no detecto.
- Moderacion en despliegues sin GPU: al ser un ONNX pequeno con CPUExecutionProvider, encaja en servidores modestos, contenedores o entornos edge donde no hay acelerador disponible.
- Pre-filtrado en sistemas de almacenamiento o CDN: interceptar imagenes antes de persistirlas para evitar almacenar material ilegal o no deseado y simplificar el cumplimiento normativo.
- Clasificacion por lotes de catalogos historicos: procesar un archivo de imagenes ya subidas para reclasificar y purgar contenido NSFL/NSFW con un modelo mas preciso que la version INT8.
- Etiquetado previo para revision humana: usar la salida de tres clases y el umbral 0,5 para enrutar solo los casos NSFL/NSFW a moderadores humanos, reduciendo la carga de revision manual.
- Filtrado en aplicaciones moviles o de escritorio con backend propio: el cliente envia la imagen al servidor ECE Connect, que ejecuta el modelo al arrancar; util para apps que delegan la moderacion en un servicio central.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cualitativa aportada por el autor es que el modelo "captura las 16 imagenes NSFW que el T0 INT8 no detecto", sin especificar el conjunto de evaluacion, el tamano de la muestra ni las tasas de falsos positivos o negativos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU (CPUExecutionProvider en el ejemplo oficial).
- Memoria RAM estimada: del orden de decenas de MB para cargar el grafo ONNX de 13,14 MB y ejecutar la inferencia; no se publica cifra exacta.
- GPU recomendadas: no aplica; cualquier GPU es innecesaria para este tamano. En caso de usarse, seria compatible con CUDAExecutionProvider de ONNX Runtime, pero no aporta ventaja practica.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (Raspberry Pi, contenedores pequenos, funciones serverless).
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion directa en el servidor ECE Connect, o cualquier runtime compatible con ONNX (por ejemplo, OpenVINO o TensorRT para optimizacion adicional, aunque no documentado por el autor).
- Latencia y throughput: no disponibles. Por el tamano del modelo se espera latencia de milisegundos por imagen en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existirian clasificadores de moderacion de imagenes de codigo abierto, pero no se aportan datos de parametros, contexto ni rendimiento de alternativas, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| t1-nsfw-fp32 | no disponible | no aplica | Apache 2.0 | ONNX FP32 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documenta la arquitectura, el dataset de entrenamiento ni el proceso de evaluacion, lo que impide auditar sesgos o robustez.
- Riesgo de falsos positivos y falsos negativos desconocido: el umbral fijo de 0,5 no esta justificado con curvas ROC ni datos de calibracion.
- La clase NSFL agrupa gore y contenido extremo; la frontera con NSFW puede ser difusa y no se describe como se etiqueto.
- Posibles sesgos por composicion del dataset de entrenamiento no publicada (demografia, iluminacion, estilos artisticos, ilustracion frente a fotografia).
- Modelo marcado como "not-for-all-audiences": el propio contenido de moderacion puede resultar sensible; el uso debe restringirse a pipelines de filtrado.
- Sin soporte de texto ni multilingue: no es un modelo de proposito general.
- No hay garantia de actualizacion ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el repo se actualizo por ultima vez el 2026-10-08.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni asume responsabilidad sobre el rendimiento en produccion.
- El modelo esta disenado para un sistema concreto (ECE Connect) y su uso fuera de ese contexto no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ECE-Software/t1-nsfw-fp32
- Coleccion ECE Connect — T1 Models: https://huggingface.co/collections/ECE-Software/ece-connect-t1-models-6ac7442819e5aa2b520b0003
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
