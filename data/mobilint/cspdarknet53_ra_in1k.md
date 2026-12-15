# mobilint/cspdarknet53_ra_in1k

## Resumen

`cspdarknet53_ra_in1k` es una red neuronal convolucional para clasificacion de imagenes publicada por Mobilint, derivada del checkpoint `timm/cspdarknet53.ra_in1k` de la libreria `pytorch-image-models` (timm). La arquitectura es CSPDarkNet-53, una variante de DarkNet con conexiones parciales cruzadas (Cross Stage Partial), entrenada sobre ImageNet-1k con receta de aumento de datos RandAugment (`ra_in1k`).

El modelo se distribuye en formato MXQv7, el formato propietario de Mobilint para su toolchain de compilacion y despliegue (modos `single`, `multi`, `global4` y `global8`), y no como pesos PyTorch o safetensors. Su relevancia practica es la de un backbone de clasificacion ligero (28,7 MB) con una precision top-1 verificada de 0,79694 sobre las 50.000 imagenes de validacion de ImageNet, lo que lo hace util como componente base en pipelines de vision o como referencia de compilacion para el stack de Mobilint.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Cualquier evaluacion debe hacerse en el marco de clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPDarkNet-53 (CNN, Cross Stage Partial DarkNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (28.766.138 bytes); SHA-256 `efa496be65c3f1620ed9a4fc53283160fe16034885e00aa5855a720ac8b4ae80` |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Libreria | mobilint |
| Version de release check | 1.5.1 (run `20261205T111608Z-605af41a`, toolchain `2ce0bc8a4676`) |

## Arquitectura y entrenamiento

CSPDarkNet-53 es una CNN de tipo DarkNet en la que cada bloque residual se divide en dos ramas y solo una de ellas pasa por las capas convolucionales, concatenandose despues con la otra. Esto reduce el coste computacional y el numero de parametros repetidos respecto a un DarkNet clasico, manteniendo la profundidad de 53 capas. El sufijo `ra_in1k` indica que el checkpoint de timm se entreno sobre ImageNet-1k con RandAugment como politica de aumento de datos.

Los datos de entrenamiento declarados en la model card son ImageNet-1k. No se documenta en la informacion disponible el numero exacto de imagenes de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino adicionales. Tampoco se documenta el uso de tecnicas como destilacion, pruning o cuantizacion durante el entrenamiento. La innovacion relevante de esta publicacion no esta en la arquitectura, sino en el pipeline de compilacion: el checkpoint se convierte a MXQv7 y se valida con el release check de Mobilint, que reporta una retencion de precision del 99,57 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (backbone) para tareas descendentes: deteccion, segmentacion o clasificacion con fine-tuning, siempre que se disponga de los pesos en un formato entrenable (no incluido en este repo).
- Inferencia compilada en el runtime de Mobilint mediante el formato MXQv7, con cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales mas alla de la vision.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues: no procesa lenguaje.

## Casos de uso

- Clasificacion de imagenes en produccion embebida: el modelo ocupa 28,7 MB en MXQv7 y alcanza 0,79694 de top-1 en ImageNet, por lo que es adecuado para tareas de etiquetado automatico en dispositivos con recursos limitados que ejecuten el runtime de Mobilint.
- Filtrado y moderacion de contenido visual: como clasificador de 1000 clases puede actuar como primera etapa para descartar o priorizar imagenes antes de un modelo mas costoso, reduciendo el coste computacional del pipeline.
- Backbone para fine-tuning en dominios especificos: si se recupera el checkpoint original de timm (`cspdarknet53.ra_in1k`), la arquitectura CSPDarkNet-53 sirve como extractor de caracteristicas para datasets propietarios de inspeccion industrial, agricultura o retail.
- Validacion de pipelines de compilacion: el repo incluye el JSON de release check con hashes, modo de inferencia y metricas, lo que permite usarlo como caso de prueba reproducible para verificar que una version del toolchain de Mobilint mantiene la precision esperada.
- Deteccion de objetos como etapa previa: CSPDarkNet-53 es un backbone habitual en familias de detectores (YOLO y derivados); este checkpoint puede emplearse como inicializacion si se dispone de los pesos en formato entrenable.
- Benchmarking de cuantizacion y modos de ejecucion: los cuatro modos (`single`, `multi`, `global4`, `global8`) permiten comparar latencia y precision en el mismo modelo, util para decidir el modo de despliegue en funcion del hardware objetivo.
- Clasificacion en edge con aceleradores Movidius/Aries: el tag `aries-rb` indica compatibilidad con la placa Aries-RB de Mobilint, escenario tipico de vision en el borde con presupuesto de potencia reducido.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy (ImageNet val) | 0,79694 | `imagenet/imagenet-top1@1`, 50.000 muestras |
| Retencion de top-1 tras compilacion | 99,5727 % | respecto al checkpoint de referencia |
| Tamano del artefacto | 28.766.138 bytes | MXQv7 |
| Release check | 1.5.1 | run `20261205T111608Z-605af41a`, toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de top-5, throughput, latencia ni comparativas con otros modelos en el mismo run.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQv7 ocupa 28,7 MB, por lo que la huella de memoria es del orden de decenas de MB, pero la informacion proporcionada no detalla el consumo real del runtime.
- GPU recomendadas: no disponible. El tag `aries-rb` sugiere despliegue en la placa Aries-RB de Mobilint, no en GPUs de proposito general.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato MXQv7 es especifico del toolchain de Mobilint y no es directamente cargable por llama.cpp, Ollama, vLLM o TGI.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. Para despliegue en PyTorch seria necesario obtener el checkpoint original `timm/cspdarknet53.ra_in1k` del repositorio de timm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cspdarknet53_ra_in1k (Mobilint, MXQv7) | no disponible | imagen 224x224 (estandar timm) | 0,79694 (verificado en release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/cspdarknet53.ra_in1k | no disponible | imagen 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otras CNN de timm (ResNet-50, EfficientNet-B0) | no disponible | imagen 224x224 | no disponible en esta ficha | Apache-2.0 (segun modelo) | Hugging Face, pesos PyTorch |

La comparativa con modelos concretos no puede completarse con datos verificados en la informacion proporcionada; los valores de los modelos alternativos no se han extraido de ninguna fuente en esta busqueda y no se inventan.

## Limitaciones y advertencias

- El artefacto publicado esta en formato MXQv7, propietario de Mobilint; no es cargable directamente en PyTorch, ONNX Runtime, TensorFlow ni en runners estandar como llama.cpp u Ollama.
- La licencia Apache-2.0 cubre el codigo de timm y, segun la model card, el checkpoint; no se registraron terminos especificos del dataset ImageNet-1k en el onboarding, lo que conviene revisar antes de un uso comercial a gran escala.
- La precision reportada (0,79694 top-1) corresponde a un unico run de release check; no hay intervalos de confianza ni evaluaciones en dominios fuera de ImageNet.
- No se documentan sesgos conocidos, pero al estar entrenado solo con ImageNet-1k hereda los sesgos de clases y distribucion de ese dataset.
- No apto para tareas generativas, de razonamiento ni multimodales mas alla de clasificacion de imagenes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- El campo de idiomas figura como no disponible; no debe interpretarse como soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cspdarknet53_ra_in1k
- Checkpoint original en timm: https://huggingface.co/timm/cspdarknet53.ra_in1k/blob/505e5f9c7a6abe99fd8e4ed97f8cf48586945805/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cspdarknet53_ra_in1k
