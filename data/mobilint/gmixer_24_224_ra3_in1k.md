# mobilint/gmixer_24_224_ra3_in1k

## Resumen

`gmixer_24_224_ra3_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura MLP-Mixer (gMLP/Mixer con bloques de mezcla de tokens y canales) publicado por mobilint a partir del checkpoint original de `timm` (`gmixer_24_224.ra3_in1k`). El modelo trabaja sobre entradas de 224x224 píxeles y esta entrenado sobre ImageNet-1k, por lo que su tarea es la clasificacion en las 1000 clases estandar de dicho dataset.

La publicacion de mobilint no es un reentrenamiento, sino una conversion y empaquetado del checkpoint de timm a su formato propietario MXQv7, orientado a su toolchain de compilacion e inferencia. El artefacto principal ocupa 34.010.609 bytes (aproximadamente 32,4 MiB) e incluye metadatos de verificacion (SHA-256, hashes de datos de evaluacion y resultado de release check).

Su relevancia es limitada pero concreta: sirve como referencia reproducible de un modelo de vision no basado en transformers (sin mecanismos de atencion) desplegable en el runtime de mobilint, con una precision top-1 de 0,77712 sobre las 50.000 imagenes de validacion de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP-Mixer (categoria `mlp_mixer` segun metadatos); sin atencion |
| Parametros totales | no disponible (no se declara el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 (codigo de timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); el checkpoint upstream de timm es PyTorch/safetensors, no incluido aqui |

Otros datos tecnicos verificables:

| Parametro | Valor |
|---|---|
| Resolucion de entrada | 224x224 |
| Dataset de entrenamiento | ImageNet-1k |
| Tamano del artefacto | 34.010.609 bytes (~32,4 MiB) |
| SHA-256 | `7c59193dc93c336b3ba19b219f6faa55c1be552fda83d557d826ac970fe057d9` |
| Release check | 1.5.1, run `20261205T111608Z-bc4c6fea`, toolchain `2ce0bc8a4676` |
| Esquema de inferencia | `all` (compile.inference_scheme) |
| Libreria | `mobilint` |
| Pipeline | `image-classification` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MLP-Mixer, una arquitectura que sustituye la autoatencion por capas totalmente conectadas que mezclan informacion a lo largo de los parches (token mixing) y a lo largo de los canales (channel mixing). Esto elimina el coste cuadratico de la atencion respecto al numero de parches y produce un grafo de computo uniforme, adecuado para compiladores y aceleradores dedicados. El sufijo `ra3_in1k` del checkpoint original de timm indica el regimen de aumento de datos y regularizacion empleado en el entrenamiento sobre ImageNet-1k (RandAugment con magnitud 3), junto con el dataset de 1000 clases.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion detallada del dataset, ni sobre si se aplico RLHF, DPO o tecnicas equivalentes (no aplicables en un clasificador de vision). Tampoco se documenta la profundidad, el numero de canales ocultos ni el tamano de parche del modelo concreto. La innovacion destacable de esta publicacion es de despliegue: la conversion a MXQv7 con soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y la verificacion de retencion de precision tras la compilacion, que se situa en un 99,572 % de la precision top-1 respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k a partir de entradas de 224x224.
- Extraccion de caracteristicas visuales intermedias (utilizable como backbone congelado si el runtime expone las activaciones).
- Inferencia en cuatro modos de ejecucion declarados (`single`, `multi`, `global4`, `global8`), pensados para distintos esquemas de paralelismo o lotes en el runtime de mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa ni audio.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion con ImageNet-1k: el modelo devuelve directamente una de las 1000 clases con una precision top-1 de 0,77712 sobre validacion, suficiente para tareas de etiquetado rapido donde las clases coinciden con las de ImageNet.
- Filtrado y moderacion de contenido en pipelines de ingestion: usar la prediccion como senal auxiliar para descartar o priorizar imagenes antes de un modelo mas costoso.
- Etiquetado automatico de datasets internos: preetiquetar imagenes con las clases de ImageNet para reducir el trabajo manual de anotacion, revisando despues solo las predicciones de baja confianza.
- Backbone congelado para transferencia: emplear las representaciones del modelo como entrada de un clasificador lineal o de una cabeza ligera entrenada sobre un dataset propio de pocas clases.
- Validacion de toolchains de compilacion: el modelo actua como referencia reproducible (SHA-256 y release check documentados) para verificar que una version del compilador de mobilint mantiene la precision top-1 tras la conversion a MXQv7.
- Despliegue en dispositivos con recursos limitados: con un artefacto de ~32,4 MiB y una arquitectura sin atencion, es apto para entornos embebidos o aceleradores dedicados donde un ViT o un CNN grande no cabe.
- Benchmark interno de latencia: al ser un grafo MLP uniforme y con cuatro modos de ejecucion, sirve para medir el rendimiento del runtime en distintos esquemas de paralelismo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,77712 | ImageNet val | 50.000 |
| Retencion de top-1 tras compilacion | 99,572 % | ImageNet val | 50.000 |

Protocolo declarado: `imagenet/imagenet-top1@1`, sobre `imagenet/val/all-50000`. No se han publicado en la informacion disponible resultados de top-5, ni comparativas con otros modelos, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 34.010.609 bytes (~32,4 MiB); el peso en memoria durante la inferencia sera del mismo orden mas las activaciones, que no se documentan.
- GPU recomendadas: no disponible. El modelo esta empaquetado para el runtime de mobilint y no se indica compatibilidad con GPU de proposito general.
- Cabe en GPU de consumo: no disponible; no se especifica si el runtime de mobilint puede ejecutarse sobre GPUs consumer.
- Opciones de despliegue: runtime y toolchain de mobilint (formato MXQv7, directorio `aries-rb/`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos. Como referencia de categoria, el modelo comparte familia con los MLP-Mixer y gMLP de timm (por ejemplo, `gmixer_24_224.ra3_in1k`, del que deriva), pero no se aportan datos de parametros, contexto ni rendimiento de esas alternativas en la informacion proporcionada, por lo que no es posible construir una tabla comparativa con cifras verificables.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1000 clases de ImageNet-1k; cualquier uso fuera de ese espacio de etiquetas requiere transferencia o reentrenamiento.
- Precision top-1 de 0,77712: aproximadamente un 22 % de las imagenes de validacion se clasifican de forma incorrecta, con mayor probabilidad en clases visualmente proximas.
- No se documentan sesgos conocidos, pero el entrenamiento sobre ImageNet-1k hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geograficos y culturales en las imagenes).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de predicciones erroneas con alta confianza; no se proporcionan curvas de calibracion.
- La licencia Apache-2.0 del codigo de timm y la declaracion apache-2.0 de la model card del checkpoint son aplicables; la publicacion de mobilint no concede derechos adicionales. No se registraron terminos de dataset en el onboarding, lo que conviene verificar antes de un uso comercial de ImageNet-1k.
- El formato MXQv7 es propietario de mobilint: el modelo no es directamente ejecutable con PyTorch, ONNX Runtime o TensorRT sin el toolchain correspondiente, pese a que la etiqueta `onnx` aparezca en los tags.
- No se documentan requisitos de hardware, latencia ni compatibilidad con GPUs consumer, lo que impide estimar costes de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta validacion externa independiente del release check.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gmixer_24_224_ra3_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/gmixer_24_224.ra3_in1k/tree/6952bb2208f4c161aa20fff647672784d5c01ecd
- Model card upstream: https://huggingface.co/timm/gmixer_24_224.ra3_in1k/blob/6952bb2208f4c161aa20fff647672784d5c01ecd/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gmixer_24_224_ra3_in1k
