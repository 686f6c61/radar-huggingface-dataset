# fastforks/dfine-l-coco-fp16

## Resumen

dfine-l-coco-fp16 es una version cuantizada en float16 de los pesos del modelo de deteccion de objetos D-FINE-Large entrenado sobre COCO, publicado originalmente por el equipo de Peng et al. (ICLR 2025) y portado a la libreria Transformers por ustc-community. El modelo implementa D-FINE (Fine-grained Distribution Refinement), una familia de detectores basados en la arquitectura DETR que reformula la tarea de regresion de cajas delimitadoras como un refinamiento iterativo de distribuciones de probabilidad, en lugar de una regresion directa de coordenadas.

Este repositorio concreto no introduce cambios arquitectonicos ni reentrenamiento: es una conversion determinista de los pesos originales en float32 (125,6 MB) a float16 (63,3 MB) realizada por el proyecto fastforks, con el objetivo de reducir el espacio en disco y el ancho de banda de carga manteniendo la fidelidad numerica. La conversion preserva nombres de claves, formas e indices, y deja en float32 los tensores sensibles (estadisticas de normalizacion, embeddings, biases y escalas).

Es relevante para desarrolladores que necesitan un detector de objetos ligero y con licencia Apache-2.0, ejecutable en GPUs de consumo, y que quieran aprovechar el ahorro de memoria de una representacion de 16 bits sin sacrificar precision en las coordenadas de las cajas. El modelo no es un modelo de lenguaje: es un detector de objetos de una sola etapa basado en transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DETR con refinamiento de distribucion fine-grained), backbone HGNetv2 |
| Parametros totales | no disponible (pesos float16 de 63,3 MB; original float32 de 125,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (fichero publicado); el original esta en float32 |
| Idiomas soportados | no aplica (deteccion de objetos sobre imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dfine-large-coco-fp16.safetensors`) |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos de la familia DETR que sustituye la regresion directa de las coordenadas de las cajas por un esquema de refinamiento de distribuciones: la red predice distribuciones de probabilidad sobre desplazamientos y las refina de forma iterativa en cada capa del decoder. Este diseno, presentado en el paper "D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement" (ICLR 2025), mejora la localizacion de objetos pequenos y medianos respecto a DETR clasico. El backbone es HGNetv2, preentrenado en ImageNet con PaddlePaddle (licencia Apache-2.0).

El checkpoint `-coco` se entrena exclusivamente sobre COCO 2017 train (sin Objects365, a diferencia de las variantes `obj2coco`). La version publicada en este repositorio no ha sido reentrenada: es una conversion float32 a float16 realizada por fastforks mediante un script determinista (`convert_fp16.py`). De los 1108 tensores con punto flotante, 276 se convierten a float16; los 832 restantes permanecen en float32 por ser estadisticas de normalizacion, embeddings, biases, afines de normalizacion o matrices cuya conversion introduciria un error relativo superior a 1e-3. Los tensores enteros no se modifican.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas delimitadoras y etiquetas de clase para las 80 categorias de COCO.
- Localizacion precisa gracias al refinamiento de distribuciones fine-grained, especialmente en objetos de tamano pequeno y mediano.
- Inferencia en dos modos soportados por fastforks: `portable` (compatible con cualquier backend) y `kernels` (optimizado con kernels especificos).
- Carga directa como safetensors plano con `load_state_dict`, con casteo automatico de los tensores float16 al dtype del modelo original.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de vigilancia o analitica de video: el modelo, con backbone HGNetv2 y pesos de 63 MB, cabe en GPUs de consumo y permite procesar fotogramas con latencia baja en modo `kernels`.
- Preprocesado de datasets de imagenes: usar el detector para generar cajas y etiquetas pseudo-anotadas sobre imagenes no etiquetadas antes de entrenar otros modelos, aprovechando la licencia Apache-2.0 para uso comercial.
- Sistemas de conteo y seguimiento en retail: detectar personas y productos en imagenes de camaras para analitica de afluencia, con la ventaja de que el fichero float16 reduce el coste de despliegue en dispositivos con memoria limitada.
- Automatizacion de inspeccion industrial: localizar defectos o componentes en imagenes de linea de produccion, donde la precision de localizacion del refinamiento de distribuciones es critica para objetos pequenos.
- Moderacion de contenido visual: detectar objetos prohibidos o personas en imagenes subidas por usuarios, integrado en pipelines de preprocesado con `fastforks.detection.load`.
- Prototipado rapido en entornos de investigacion: cargar el modelo con `hf_hub_download` y el loader de fastforks para experimentar con deteccion sobre COCO sin necesidad de descargar los 125 MB del original float32.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (mAP en COCO, latencia, throughput). Solo incluye una verificacion de fidelidad numerica de la conversion float16 frente al original float32, medida como error absoluto medio y maximo de las coordenadas de caja (en pixeles) contra la salida de referencia almacenada:

| Modo | Este fichero (media / max) | Original (media / max) | Cota | Este fichero vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0,0454 / 0,149 | 0,0429 / 0,16 | 0,2 / 1 | 0,0499 / 0,165 | PASS |
| kernels | 0,0358 / 0,115 | 0,0447 / 0,158 | 0,2 / 1 | 0,0575 / 0,153 | PASS |

La verificacion se ejecuto en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07. No se han publicado resultados de benchmarks (mAP, FPS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 63,3 MB en float16; la VRAM total depende del tamano de lote y de la resolucion de entrada, pero es inferior a 1 GB para lotes pequenos en GPUs modernas.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; la verificacion se realizo en una RTX 5060 Ti. Tambien cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU dedicada moderna.
- Opciones de despliegue: la via oficial documentada es `fastforks.detection.load` con el fichero descargado via `hf_hub_download`. Tambien puede cargarse como safetensors plano con `load_state_dict`, que castea los tensores float16 al dtype del modelo original. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-l-coco-fp16 (este) | 63,3 MB float16 | no aplica | verificacion de fidelidad PASS; mAP no disponible | Apache-2.0 | Hugging Face (fastforks) |
| ustc-community/dfine-large-coco (original) | 125,6 MB float32 | no aplica | mAP no disponible en la informacion | Apache-2.0 | Hugging Face (ustc-community) |
| D-FINE otras variantes (S, M, X) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face / GitHub Peterande/D-FINE |

No se dispone de datos de benchmarks comparativos con otros detectores (YOLO, RT-DETR, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no cubre categorias fuera de ese conjunto sin reentrenamiento.
- El modelo no es un modelo de lenguaje ni multimodal: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- Riesgo de falsos positivos y negativos inherente a cualquier detector entrenado en COCO; no se han publicado metricas de mAP para esta version float16.
- La conversion float16 introduce un error adicional pequeno pero medible en las coordenadas de caja (hasta 0,165 px de error maximo frente al original en modo portable), aceptable para la mayoria de aplicaciones pero relevante en tareas de localizacion subpixel.
- fastforks no usa este repositorio por defecto: el model card de `dfine-l-coco` sigue apuntando al fichero float32 original, por lo que hay que descargar y cargar el fichero explicitamente.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor de los pesos originales permanecen con Peng et al.; la conversion float16 es de los mantenedores de fastforks.
- No se documentan sesgos especificos del modelo, pero al entrenarse solo con COCO 2017 train hereda los sesgos de composicion y anotacion de ese dataset (posible infrarepresentacion de ciertas categorias y contextos geograficos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/dfine-l-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-large-coco/tree/aa8f8211545e4cff5adf52ea512f9ac74a9824ec
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificacion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Codigo y licencia de D-FINE: https://github.com/Peterande/D-FINE/blob/master/LICENSE
