# mobilint/tf_efficientnet_es_in1k

## Resumen

`tf_efficientnet_es_in1k` es un modelo de clasificacion de imagenes basado en EfficientNet, concretamente la variante "ES" (EfficientNet-EdgeTPU-Small) implementada en la libreria `timm` (pytorch-image-models) de Hugging Face y entrenada sobre ImageNet-1k. La ficha corresponde a la publicacion de `mobilint`, que redistribuye el checkpoint original de `timm/tf_efficientnet_es.in1k` en formato MXQv7 (propietario de Mobilint) para su despliegue en aceleradores ARIES-RB.

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases de ImageNet con un diseno optimizado para eficiencia computacional, pensado originalmente para aceleradores Edge TPU. Su relevancia en este repositorio es que proporciona un artefacto cuantizado y verificado (release check 1.5.1) con una precision top-1 medida de 0,76482 sobre las 50.000 imagenes de validacion de ImageNet, lo que permite evaluar la retencion de precision tras la compilacion para el hardware de destino (99,87 %).

No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagenes convolucional, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet (variante EdgeTPU-Small, "ES"), red convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | Formato MXQv7 (cuantizacion propietaria de Mobilint); no se detallan esquemas numericos concretos |
| Idiomas soportados | no disponible (no aplica; etiquetas de clase en ingles) |
| Licencia | Apache-2.0 (checkpoint y codigo timm) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el upstream de timm usa pesos PyTorch/safetensors |
| Entrada | Imagen (resolucion no especificada en la informacion disponible) |
| Numero de clases | 1.000 (ImageNet-1k) |
| Tamano del artefacto | 7.250.121 bytes (SHA-256 `d36ce2b3fa5f4bfc73861ccaa5b45f7e9beb73a0f6ca2dd2654bb8230b788f0f`) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

El modelo es una EfficientNet en su variante EdgeTPU-Small, una red convolucional disenada mediante busqueda de arquitectura escalada de forma compuesta (profundidad, anchura y resolucion) y optimizada para inferencia en aceleradores Edge TPU. La implementacion procede de `pytorch-image-models` (timm), donde se identifica como `tf_efficientnet_es.in1k`; el sufijo `in1k` indica que fue entrenada sobre ImageNet-1k.

El checkpoint original se publica en `timm/tf_efficientnet_es.in1k` y esta ficha de `mobilint` redistribuye una version compilada en formato MXQv7, generada con el toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-a2628898`). El modo de compilacion es `inference_scheme: all`, con soporte para los modos `single`, `multi`, `global4` y `global8`, que corresponden a configuraciones de ejecucion en el acelerador ARIES-RB. No se dispone de detalles sobre el numero de tokens, composicion del dataset ni procesos de RLHF/DPO (no aplican a un clasificador de vision). La innovacion tecnica destacable es la propia cuantizacion MXQv7 y la verificacion de retencion de precision (99,87 % de la precision top-1 original) tras la compilacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en un acelerador ARIES-RB de Mobilint en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- Modelo puramente discriminativo: no genera texto, codigo, ni realiza razonamiento simbolico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es multilingue ni procesa lenguaje natural; las etiquetas de salida son las 1.000 clases de ImageNet.
- No dispone de modo "thinking", vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el modelo esta optimizado para Edge TPU y se despliega en el acelerador ARIES-RB, adecuado para dispositivos con recursos limitados que necesitan etiquetar imagenes localmente sin enviar datos a la nube.
- Filtrado y moderacion de contenido visual: como clasificador ImageNet-1k puede actuar como primera etapa para descartar o etiquetar categorias de objetos en pipelines de moderacion, con la precision top-1 de 0,76482 como referencia.
- Etiquetado automatico de catalogos de producto: las 1.000 clases de ImageNet cubren categorias de objetos cotidianos utiles para preclasificar inventario antes de una revision humana.
- Componente de extraccion de caracteristicas en pipelines de vision: al ser una EfficientNet convolucional, puede servir como backbone congelado para tareas descendentes (deteccion, segmentacion, clasificacion fine-tuned) cuando se dispone de los pesos upstream de timm.
- Validacion de pipelines de cuantizacion: el artefacto incluye metricas de release check (top-1 0,76482, retencion 99,87 %) que permiten verificar que una nueva version del toolchain no degrada la precision.
- Benchmark de hardware de inferencia: los cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) permiten medir latencia y throughput del acelerador ARIES-RB con una carga de referencia reproducible sobre las 50.000 imagenes de validacion de ImageNet.
- Prototipado rapido de clasificadores: al estar bajo licencia Apache-2.0 y disponible en timm, se puede usar como linea base antes de entrenar un modelo especifico del dominio.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles provienen del release check 1.5.1 de Mobilint sobre el conjunto de validacion de ImageNet (50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0,76482 (76,482 %) |
| Conjunto de evaluacion | ImageNet val, 50.000 muestras (`imagenet/val/all-50000`) |
| Protocolo | `imagenet/imagenet-top1@1` |
| Retencion top-1 tras compilacion | 99,86942101277064 % |
| Release | 1.5.1 |
| Run ID | `20261205T111608Z-a2628898` |
| Toolchain hash | `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, latencia, throughput) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 7.250.121 bytes (aproximadamente 7 MB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU consumer: no disponible (no hay datos de ejecucion sobre GPU consumer; el formato MXQv7 es especifico del toolchain de Mobilint).
- Opciones de despliegue: el formato MXQv7 requiere el runtime de Mobilint para ARIES-RB. Para ejecucion fuera de ese hardware, la alternativa es usar el checkpoint upstream `timm/tf_efficientnet_es.in1k` con PyTorch/timm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia EfficientNet de timm (variantes B0-B8 y EdgeTPU-S/M/L), pero no se han incluido metricas de esas variantes en la informacion disponible para realizar una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientnet_es_in1k (esta ficha) | no disponible | no aplica | 0,76482 (medido en release check) | Apache-2.0 | MXQv7 en mobilint; upstream en timm |
| Otras variantes EfficientNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | timm |
| Alternativas de clasificacion de imagen | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de vision, no un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, generacion, tool calling).
- La precision top-1 de 0,76482 corresponde a la version compilada en MXQv7; el checkpoint upstream en timm puede tener una precision ligeramente distinta.
- El formato MXQv7 es propietario de Mobilint y solo es ejecutable con su toolchain y en el acelerador ARIES-RB; no es portable a otros runtimes sin reconversion.
- No se detallan los esquemas de cuantizacion numerica (int8, int4, etc.) ni la resolucion de entrada, lo que limita la reproducibilidad fuera del entorno de Mobilint.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo con ImageNet-1k, hereda los sesgos de ese dataset (clases desbalanceadas, sesgo geografico y cultural en las anotaciones).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una de las 1.000 clases con alta confianza a imagenes fuera de dominio (falsos positivos por cierre de conjunto de clases).
- Limitaciones de idioma: no aplica; las etiquetas de clase estan en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; la model card advierte que la publicacion en mobilint no otorga derechos adicionales sobre el codigo de timm ni sobre los datos de entrenamiento (ImageNet-1k), cuyos terminos de uso no quedaron registrados en el onboarding.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el repositorio ocupa 0,0 GB segun la metadata de Hugging Face, lo que sugiere que el artefacto puede no estar efectivamente alojado o que la metadata no esta actualizada; conviene verificar la integridad del archivo contra el SHA-256 indicado antes de desplegar.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mobilint/tf_efficientnet_es_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/tf_efficientnet_es.in1k
- README upstream (commit): https://huggingface.co/timm/tf_efficientnet_es.in1k/blob/1b19c620fb09b07c68c8c25b06fd92011cbf7c66/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_es_in1k
