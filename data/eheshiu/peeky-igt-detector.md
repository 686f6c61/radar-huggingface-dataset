# eheshiu/peeky-igt-detector

## Resumen

Peeky IGT detector es un modelo de deteccion de objetos especializado en localizar regiones de texto interlinear glosado (IGT, *Interlinear Glossed Text*) en imagenes de paginas de documentos linguisticos. Lo desarrolla el autor eheshiu y se publica en Hugging Face como `eheshiu/peeky-igt-detector` bajo licencia Apache-2.0. Resuelve un problema muy concreto del procesamiento de corpus linguisticos: identificar automaticamente donde empieza y termina cada bloque IGT en una pagina renderizada, etiquetandolo como `IGT_COMPLETE` o `IGT_INCOMPLETE`, para que una etapa posterior de OCR o extraccion de texto pueda procesarlo.

El modelo no es un LLM ni un transformer generativo, sino un detector de layout documental basado en PaddleDetection. Se ofrecen dos variantes fine-tuned a partir de PP-DocLayout: una grande (`L-2label`, arquitectura DETR, 122,9 MB) con AP50 de 0,7520 y AP50-95 de 0,6683 en test, y una media (`M-2label`, arquitectura GFL, 22,2 MB) con AP50 de 0,4343 y AP50-95 de 0,3458. El repositorio ocupa 0,2 GB y el pipeline declarado es `object-detection`.

Es relevante ahora porque automatiza una tarea que en linguistica descriptiva suele hacerse a mano sobre corpus de cientos o miles de paginas, y porque el autor libera codigo, pesos y un flujo de inferencia reproducible con umbral de confianza configurable y mapeo de coordenadas incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos PaddleDetection: variante L basada en DETR (PP-DocLayout-L) y variante M basada en GFL (PP-DocLayout-M) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); entrada fija de 640x640 pixeles |
| Tipos de cuantizacion | no disponible (pesos en formato Paddle inference, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (el modelo detecta regiones visuales, no procesa texto) |
| Licencia | Apache-2.0 (pesos y codigo); documentacion y model cards CC BY 4.0 |
| Formato de pesos | Paddle inference bundle: `inference.json`, `inference.pdiparams`, `inference.yml` |

## Arquitectura y entrenamiento

El modelo parte de dos checkpoints de PP-DocLayout de PaddlePaddle, la familia de detectores de layout documental de PaddleDetection, y los ajusta a un esquema de dos etiquetas: `0 -> IGT_COMPLETE` (COCO id 1) y `1 -> IGT_INCOMPLETE` (COCO id 2). La variante L emplea la arquitectura DETR (transformer de deteccion con consultas de objeto) y la variante M emplea GFL (Generalized Focal Loss, detector de una etapa basado en anclas libres). Ambas se distribuyen como grafos de inferencia Paddle junto con el fichero `inference.yml`, que define el preprocesado y la lista de etiquetas. El redimensionado de entrada es fijo a 640x640.

El conjunto de entrenamiento consta de 234 documentos linguisticos y 3.236 paginas anotadas, con una particion congelada a nivel de documento: 187 documentos, 2.672 paginas y 5.768 cajas en train; 23 documentos, 268 paginas y 620 cajas en validacion; y 24 documentos, 296 paginas y 684 cajas en test. El corpus anotado no se incluye en la version v1. En el split de test hay 88 paginas vacias y el umbral de puntuacion empleado es 0,025. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de regiones IGT en imagenes de paginas de documentos linguisticos, con dos clases: `IGT_COMPLETE` e `IGT_INCOMPLETE`.
- Localizacion con cajas axis-aligned y mapeo de coordenadas a la imagen original gestionado por el paquete Python.
- Dos variantes con compromiso precision/tamano: L (122,9 MB, AP50 0,7520) y M (22,2 MB, AP50 0,4343).
- Integracion como etapa front-end de un pipeline de extraccion: el detector localiza, no hace OCR ni extrae texto.
- Inferencia via PaddlePaddle con umbral de puntuacion configurable (`score_threshold`).
- Soporte de carga local de pesos mediante la variable de entorno `PEEKY_IGT_WEIGHTS_DIR`.
- No incluye tool calling, razonamiento multi-paso, capacidades multilingues ni vision generativa; es un detector puro.

## Casos de uso

- Localizacion automatica de bloques IGT en corpus linguisticos digitalizados: se pasa cada pagina renderizada al detector y las cajas `IGT_COMPLETE` delimitan las regiones que despues se envian a OCR o a un extractor de texto, ahorrando el recorte manual de cientos de paginas.
- Construccion de un pipeline de extraccion de ejemplos interlineales: el detector actua como front-end, y una etapa posterior lee cada caja con OCR y otra etapa estructura las lineas de lengua original, glosa y traduccion.
- Control de calidad de anotaciones: al comparar las cajas predichas con las anotaciones existentes se detectan paginas con IGT no anotado o anotaciones incompletas, usando el mapeo de coordenadas del paquete para superponer resultados.
- Indexacion de archivos sonoros o digitales de lenguas minoritarias: permite saber que paginas contienen material interlineal y cuales estan vacias (el split de test incluye 88 paginas vacias), reduciendo el coste de revision manual.
- Procesamiento por lotes en entornos sin GPU: la variante M (22,2 MB) se ejecuta en CPU en pipelines de extraccion nocturnos sobre miles de paginas donde la precision de la clase rara no es critica.
- Herramienta de anotacion asistida: el paquete y el demo en marimo permiten pre-anotar paginas nuevas con las cajas del detector y corregirlas manualmente, acelerando la creacion de nuevos corpus etiquetados.
- Filtrado de documentos en una biblioteca: aplicar el detector a una coleccion heterogenea para separar paginas con IGT de paginas sin material interlineal antes de decidir que documentos se procesan a fondo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test (296 imagenes, 684 cajas ground-truth, 88 paginas vacias, score floor 0,025):

| Variante | Modelo base | Test AP50 | Test AP50-95 | Tamano |
|---|---|---:|---:|---:|
| `L-2label` | PP-DocLayout-L (DETR) | 0,7520 | 0,6683 | 122,9 MB |
| `M-2label` | PP-DocLayout-M (GFL) | 0,4343 | 0,3458 | 22,2 MB |

Desglose por clase en test (AP50):

| Variante | `IGT_COMPLETE` (n=675) | `IGT_INCOMPLETE` (n=9) |
|---|---:|---:|
| L | 0,9394 | 0,5647 |
| M | 0,8608 | 0,0078 |

El mAP global promedia las clases por igual. Los resultados de la clase rara `IGT_INCOMPLETE` son solo diagnosticos, dado que solo hay 9 ejemplos en test. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia de tamano de pesos, la variante L ocupa 122,9 MB y la M 22,2 MB, por lo que ambas caben con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por tamano de modelo, cualquier GPU con al menos 1-2 GB de VRAM es suficiente para la variante L, y la M puede ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA o AMD consumer con soporte PaddlePaddle; la variante M es adecuada para CPU.
- Opciones de despliegue: PaddlePaddle como libreria de inferencia (unico formato publicado); no se ofrecen pesos GGUF, ONNX ni safetensors, por lo que no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. El paquete Python descarga pesos, verifica checksums y mapea coordenadas, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Peeky IGT detector L | PP-DocLayout-L (DETR) | 122,9 MB | 640x640 | AP50 0,7520 (test) | Apache-2.0 |
| Peeky IGT detector M | PP-DocLayout-M (GFL) | 22,2 MB | 640x640 | AP50 0,4343 (test) | Apache-2.0 |
| PP-DocLayout-L (base) | Detector de layout documental | no disponible | no disponible | no disponible | Apache-2.0 |
| PP-DocLayout-M (base) | Detector de layout documental | no disponible | no disponible | no disponible | Apache-2.0 |

Los dos modelos base de PP-DocLayout son los padres directos de este detector; detectan categorias generales de layout documental (texto, titulos, tablas, figuras) y no disponen de la clase IGT. No se han encontrado en la informacion proporcionada otros detectores publicos especializados en IGT para comparar. No disponible.

## Limitaciones y advertencias

- Muy pocos ejemplos de `IGT_INCOMPLETE`: solo 9 en test, por lo que las metricas de esa clase son diagnosticas y no fiables.
- La variante M no detecta ejemplos incompletos: su AP50 para `IGT_INCOMPLETE` es 0,0078.
- Los ejemplos IGT anidados se fusionan en las clases padre, por lo que no se representa la estructura interna.
- El umbral de puntuacion no esta calibrado; el valor 0,025 es un ajuste practico del autor.
- Redimensionado fijo a 640x640: paginas con resolucion muy alta o layouts muy densos pueden perder detalle en la deteccion.
- Cajas estrictamente axis-aligned: no modela rotaciones ni regiones inclinadas.
- No hay lineas base (baselines) detectadas; el modelo localiza bloques, no lineas individuales.
- El detector no hace OCR ni extraccion de texto: debe combinarse con una etapa posterior y verificar las salidas antes de extraer.
- El corpus anotado no se distribuye en v1, lo que dificulta reproducir el entrenamiento o ajustar con el mismo esquema.
- Licencia Apache-2.0 para pesos y codigo, permisible para uso comercial; la documentacion tiene CC BY 4.0. Verificar el fichero `THIRD-PARTY-NOTICES` del repositorio por las dependencias de PaddlePaddle.
- Riesgo de alucinacion de cajas sobre paginas sin IGT: no se documentan metricas de falsos positivos sobre las 88 paginas vacias del test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eheshiu/peeky-igt-detector
- Repositorio GitHub del paquete y demo: https://github.com/Ehesh/peeky-igt-detector
- Instalacion del paquete: `pip install git+https://github.com/Ehesh/peeky-igt-detector`
- Paper: pendiente de publicacion segun la model card
