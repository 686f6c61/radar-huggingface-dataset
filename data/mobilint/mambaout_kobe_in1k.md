# mobilint/mambaout_kobe_in1k

## Resumen

`mambaout_kobe_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint que empaqueta en formato MXQv7 el checkpoint `mambaout_kobe.in1k` de la libreria `timm` (PyTorch Image Models), entrenado sobre ImageNet-1k. No es un modelo de lenguaje: es un clasificador de vision por computador de proposito general, derivado de la familia MambaOut, una arquitectura que combina bloques tipo Mamba con un diseno de backbone de tipo gated CNN para clasificacion de imagenes.

El modelo se distribuye como artefacto compilado para el runtime de Mobilint (etiqueta `aries-rb`), con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`, y un unico fichero de 15.113.459 bytes (aproximadamente 15 MB). La evaluacion de release check 1.5.1 sobre las 50.000 imagenes de validacion de ImageNet reporta una top-1 accuracy de 0,8086, con una retencion del 99,76 % respecto al checkpoint original.

Su relevancia practica es acotada pero concreta: sirve como referencia reproducible de un clasificador ImageNet-1k de ~15 MB con licencia Apache-2.0, util para despliegue en hardware de borde o para validar pipelines de compilacion y cuantizacion de Mobilint frente al modelo original de `timm`. La ficha de Hugging Face no incluye informacion sobre parametros, contexto ni idiomas, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (backbone de vision de la familia MambaOut, variante `kobe`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 compilado con esquema de inferencia `all` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint), tamano 15.113.459 bytes |
| Tarea | Clasificacion de imagenes (ImageNet-1k) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `2b8b8cb7450b5261a2393eb8754b3ced5995f96ab88beafc8ec82e0c705aef47` |

## Arquitectura y entrenamiento

El modelo deriva de MambaOut, una familia de backbones de vision que sustituye los bloques de atencion por bloques tipo Mamba (state space models) combinados con convoluciones con compuertas, con el objetivo de reducir el coste cuadratico de la atencion manteniendo la precision en tareas de clasificacion. La variante `kobe` corresponde a uno de los tamanos de la familia MambaOut publicados en `timm`; la informacion proporcionada no detalla el numero exacto de capas, dimensiones ni parametros.

El entrenamiento se realizo sobre ImageNet-1k, segun la model card del checkpoint original. No se dispone de datos sobre el numero de tokens o imagenes vistas, la composicion del dataset, ni sobre si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino adicional. Tampoco se documenta en la informacion disponible ningun proceso de RLHF o DPO, algo esperable en un clasificador de vision.

La innovacion destacable del artefacto publicado por Mobilint no esta en el modelo en si, sino en el pipeline de compilacion: el checkpoint de `timm` se convierte a MXQv7 con el toolchain `2ce0bc8a4676` y se valida con un release check (version 1.5.1, run `20261205T111608Z-da704f6c`), registrando la accuracy resultante y la retencion respecto al original. El campo `compile.inference_scheme` es `all` y se habilitan cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que corresponden a configuraciones de paralelismo o agrupacion de inferencia en el runtime de Mobilint.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k, con top-1 accuracy de 0,8086 sobre el conjunto de validacion completo (50.000 muestras).
- Inferencia compilada para el runtime de Mobilint (`aries-rb`), con cuatro modos de ejecucion seleccionables.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo exclusivamente de vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo de vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de tamano estrictos: el artefacto ocupa unos 15 MB, lo que permite integrarlo en dispositivos de borde o en contenedores ligeros donde un backbone de vision grande no cabe. Se usaria como clasificador de 1.000 clases tras un preprocesado de imagen estandar de ImageNet.
- Validacion de pipelines de compilacion y cuantizacion: el release check documenta accuracy y retencion (99,76 %) frente al checkpoint de `timm`, por lo que el modelo sirve como caso de prueba reproducible para verificar que una nueva version del toolchain de Mobilint no degrada la precision.
- Filtrado y enrutado previo en sistemas de vision: como primera etapa para descartar o etiquetar imagenes por categoria antes de pasar a un modelo mas costoso (deteccion, segmentacion o un VLM), reduciendo el coste computacional del pipeline.
- Moderacion y clasificacion de contenido en lotes: al soportar los modos `multi`, `global4` y `global8`, puede procesar lotes de imagenes con distinto grado de paralelismo segun el hardware disponible, lo que encaja en tareas de etiquetado masivo offline.
- Benchmarking de hardware de inferencia: al ser un modelo pequeno con accuracy conocida y hash verificable, es adecuado para medir latencia y throughput de aceleradores o NPUs en una carga de trabajo de vision estandarizada.
- Investigacion en arquitecturas SSM para vision: permite reproducir y comparar la variante `kobe` de MambaOut frente a otros backbones de `timm` sin necesidad de reentrenar, usando el checkpoint compilado como referencia.
- Docencia y prototipado: por su tamano reducido y licencia permisiva, es util en entornos academicos para ilustrar el flujo completo desde un checkpoint de `timm` hasta un artefacto compilado y evaluado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,8086 | ImageNet (validacion) | 50.000 |
| Retencion de top-1 accuracy | 99,7557 % | ImageNet (validacion) | 50.000 |

Datos del release check 1.5.1, run `20261205T111608Z-da704f6c`, toolchain `2ce0bc8a4676`, protocolo `imagenet/imagenet-top1@1`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto pesa 15.113.459 bytes (~15 MB), por lo que el peso en memoria es muy reducido; el consumo real depende de los buffers de activacion y del runtime de Mobilint.
- GPU recomendadas: no disponible. El modelo esta compilado para el runtime `aries-rb` de Mobilint, orientado a sus aceleradores; no se documenta compatibilidad con GPUs NVIDIA concretas.
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero la informacion proporcionada no confirma que el formato MXQv7 sea ejecutable en GPUs de consumo estandar.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento o licencia) para construir una comparativa fiable. La unica referencia cuantitativa es la top-1 accuracy de 0,8086 sobre ImageNet-1k y la retencion del 99,76 % respecto al checkpoint original de `timm`, sin valores del original publicados en esta ficha.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en las 1.000 clases de ImageNet-1k; no generaliza a otras tareas sin reentrenamiento o ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de la distribucion de sus clases; no se documenta ningun analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia del codigo `timm` (Apache-2.0) sigue siendo aplicable y la publicacion no concede derechos adicionales; no se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- El artefacto esta en formato MXQv7 y depende del runtime de Mobilint; no es un checkpoint estandar de PyTorch ni safetensors, por lo que la portabilidad a otros frameworks no esta garantizada.
- No hay informacion sobre parametros, latencia, throughput ni requisitos de hardware, lo que limita la planificacion de capacidad en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_kobe_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/mambaout_kobe.in1k/blob/c028fe272e7b65209987ba686a370dc87f45ef3c/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_kobe_in1k
