# mobilint/cs3darknet_focus_m_c2ns_in1k

## Resumen

`cs3darknet_focus_m_c2ns_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint, derivado del checkpoint `timm/cs3darknet_focus_m.c2ns_in1k` de la libreria `pytorch-image-models` (timm). La arquitectura es una CSPNet (Cross Stage Partial Network) de la familia CS3Darknet con modulo Focus, entrenada sobre ImageNet-1k. Mobilint redistribuye el checkpoint en formato MXQv7 (formato propietario de compilacion para su runtime), empaquetado dentro del directorio `aries-rb/` junto con metadatos de verificacion de release.

El modelo resuelve la tarea de clasificacion de imagenes a 1000 clases de ImageNet y esta pensado para ejecutarse en el runtime de Mobilint (etiqueta `aries-rb`). Su relevancia practica es acotada: se trata de un artefacto de compilacion y verificacion de release, no de un modelo fundacional ni de un modelo generativo. La model card documenta una precision top-1 de 0,76944 sobre las 50.000 muestras de validacion de ImageNet, con una retencion del 99,55 % respecto al checkpoint original, lo que permite validar que la conversion a MXQ no degrada de forma apreciable la precision.

El repositorio tiene un tamano de 0,0 GB (el artefacto MXQ ocupa 10.483.965 bytes, aproximadamente 10 MB) y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPNet (familia CS3Darknet con modulo Focus), clasificador de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (tamano 10.483.965 bytes; SHA-256 `96012b575c6cac6e3ab07589cec74aadaf3ca4ff2479914bc515ed5fddfd364f`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a una CSPNet de la familia CS3Darknet con modulo Focus, segun la categoria declarada en los metadatos (`cspnet`) y el nombre del checkpoint original de timm (`cs3darknet_focus_m.c2ns_in1k`). Las CSPNet dividen el flujo de caracteristicas en etapas parciales para reducir computo redundante y mejorar el gradiente, mientras que el modulo Focus realiza un remuestreo espacial que concentra informacion de canales antes de las etapas convolucionales. El sufijo `c2ns` indica la configuracion de canales y normalizacion del checkpoint de timm, y `in1k` indica el conjunto de entrenamiento.

El entrenamiento se realizo sobre ImageNet-1k, segun la model card. No se documentan en la informacion disponible el numero de tokens (no aplica), el numero de imagenes de entrenamiento, el numero de epocas, el optimizador, las tecnicas de aumento de datos ni si hubo fases de ajuste adicionales. Tampoco se documenta ningun proceso de RLHF o DPO, que no aplica a un clasificador de imagenes.

La innovacion tecnica destacable de esta publicacion no esta en la arquitectura, sino en el pipeline de compilacion: el modelo se distribuye como artefacto MXQv7 generado por el toolchain de Mobilint (release 1.5.1, run `20261205T111608Z-3c7b6cf3`, hash de toolchain `2ce0bc8a4676`), con esquema de inferencia `all` y cuatro modos de nucleo soportados: `single`, `multi`, `global4` y `global8`. La verificacion de release reporta una retencion de precision top-1 del 99,55 % frente al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia compilada para el runtime de Mobilint (etiqueta `aries-rb`), con seleccion de modo de nucleo (`single`, `multi`, `global4`, `global8`).
- Ejecucion en formato MXQv7 con pesos y metadatos de verificacion integrados (SHA-256 y JSON de release check).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo de vision.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues.
- No dispone de modo de razonamiento extendido, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en el borde con el runtime de Mobilint: el artefacto MXQv7 de aproximadamente 10 MB puede desplegarse en dispositivos compatibles con `aries-rb` para etiquetar imagenes en 1000 clases de ImageNet con una precision top-1 de 0,76944, adecuada para tareas de filtrado y organizacion automatica de fotos.
- Verificacion de releases de compilacion: el JSON de release check incluido permite auditar que una nueva compilacion del toolchain mantiene la precision top-1 (retencion del 99,55 %) antes de promover el artefacto a produccion.
- Baseline de comparacion para modelos de clasificacion: al ser un checkpoint de timm con precision conocida sobre ImageNet-1k, sirve como referencia para medir el impacto de cuantizaciones o compilaciones alternativas sobre el mismo modelo.
- Clasificacion previa en pipelines de vision: usar el modelo como primera etapa para descartar o etiquetar imagenes antes de pasar a un detector o a un modelo de segmentacion, reduciendo el coste computacional de las etapas posteriores.
- Moderacion y triaje de contenido visual: clasificacion rapida de imagenes entrantes en categorias conocidas para enrutar casos a revision humana o a modelos mas costosos.
- Seleccion de modo de nucleo segun presupuesto de latencia: los modos `single`, `multi`, `global4` y `global8` permiten escoger entre menor latencia y mayor paralelismo en funcion del hardware disponible, sin recompilar el modelo.
- Evaluacion comparativa de toolchains: el par checkpoint timm original frente al artefacto MXQ permite cuantificar la perdida de precision introducida por la compilacion en un caso concreto y reproducible.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles provienen del release check 1.5.1 de Mobilint sobre el conjunto de validacion de ImageNet (50.000 muestras, protocolo `imagenet/imagen-top1@1`).

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,76944 |
| Retencion top-1 frente al modelo de referencia | 99,5523 % |
| Conjunto de evaluacion | imagenet/val/all-50000 |
| Run de evaluacion | 20261205T111608Z-3c7b6cf3 |
| Toolchain | 2ce0bc8a4676 (release 1.5.1) |

No se han publicado en la informacion disponible resultados de top-5 accuracy, throughput, latencia ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 10.483.965 bytes (aproximadamente 10 MB), por lo que el peso en memoria es muy reducido y el consumo dominante sera el de las activaciones intermedias, no documentadas.
- GPU recomendadas: no disponible. El modelo esta etiquetado para el runtime `aries-rb` de Mobilint, no para GPU de proposito general documentadas en la ficha.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con GPU consumer ni con CUDA.
- Opciones de despliegue: runtime de Mobilint con soporte de MXQv7 y modos de nucleo `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/cs3darknet_focus_m_c2ns_in1k` | no disponible | no aplica | Top-1 0,76944 en ImageNet | apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/cs3darknet_focus_m.c2ns_in1k` (origen) | no disponible | no aplica | no disponible en la informacion proporcionada | apache-2.0 (checkpoint) | Hugging Face, pesos timm |
| Otras variantes CS3Darknet de timm (p. ej. `cs3darknet_focus_l`, `cs3darknet_m`) | no disponible | no aplica | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face, pesos timm |

La comparativa se limita a la relacion de linaje con el checkpoint original de timm, ya que la informacion proporcionada no incluye datos de rendimiento de los modelos alternativos.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1000 clases de ImageNet-1k; cualquier imagen fuera de ese vocabulario se asignara a la clase mas proxima, con riesgo de etiquetas incorrectas.
- La precision top-1 de 0,76944 implica que aproximadamente una de cada cuatro imagenes de validacion se clasifica de forma incorrecta; no es adecuado para tareas que exijan alta fiabilidad sin una etapa de verificacion.
- No se documentan sesgos conocidos del checkpoint ni la composicion demografica de ImageNet-1k en la informacion disponible, pero los clasificadores entrenados en ImageNet heredan los sesgos de ese conjunto.
- La licencia del checkpoint es apache-2.0 segun la model card; el codigo de timm es Apache-2.0. La publicacion de Mobilint no concede derechos adicionales sobre el modelo original.
- No se registraron terminos de uso del dataset de entrenamiento (ImageNet-1k) durante el onboarding, lo que supone un caveat para usos comerciales que requieran revisar las condiciones de dicho dataset.
- El artefacto esta en formato MXQv7, propietario de Mobilint, y depende del runtime `aries-rb`; no es portable a otros runtimes sin reconversion.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que no se puede garantizar un rendimiento en produccion sin medirlo en el dispositivo objetivo.
- El modelo no tiene capacidades linguisticas ni generativas, por lo que no debe emplearse en tareas de texto, dialogo o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/cs3darknet_focus_m_c2ns_in1k
- Checkpoint original en timm: https://huggingface.co/timm/cs3darknet_focus_m.c2ns_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3darknet_focus_m_c2ns_in1k
