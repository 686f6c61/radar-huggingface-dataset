# mobilint/repghostnet_111_in1k

## Resumen

repghostnet_111_in1k es un modelo de clasificacion de imagenes de proposito general, derivado del checkpoint RepGhostNet-111 de la libreria `timm` (pytorch-image-models) y empaquetado por Mobilint para su despliegue en su stack de inferencia `aries-rb`. El modelo original se entrena sobre ImageNet-1k y esta pensado como una red convolucional ligera y eficiente en parametros y operaciones, adecuada para tareas de vision por computador en entornos con recursos limitados.

La version publicada por Mobilint no distribuye pesos en formato PyTorch, sino en su formato propietario MXQ (MXQv7), con un unico fichero de 6.394.964 bytes (aproximadamente 6,4 MB), lo que indica un modelo muy compacto orientado a inferencia de bajo coste. En la evaluacion de release check 1.5.1 sobre las 50.000 imagenes de validacion de ImageNet, el modelo alcanza un top-1 accuracy de 0,74416, con una retencion del 99,14 % respecto al checkpoint de referencia.

Su relevancia practica radica en que ofrece un clasificador de imagenes pequeno, con licencia MIT declarada en la model card, empaquetado para modos de ejecucion especificos (`single`, `multi`, `global4`, `global8`) del runtime de Mobilint. No es un modelo de lenguaje ni un modelo generativo: es exclusivamente un clasificador de imagenes de 1.000 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepGhostNet-111 (red convolucional con bloques RepGhost; familia GhostNet con reparametrizacion) |
| Parametros totales | no disponible (el tamano del fichero MXQ es de 6.394.964 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 (cuantizacion propia del toolchain de Mobilint) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT declarada en la model card; el codigo de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se publican pesos en safetensors ni GGUF |
| Numero de clases | 1.000 (ImageNet-1k) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | 9ec2bb14f4656465bcdd8dbf6f72128037999525c6b2f4ce320c7f348882fa1e |

## Arquitectura y entrenamiento

RepGhostNet es una variante de la familia GhostNet que sustituye el modulo Ghost clasico por bloques RepGhost, con reparametrizacion estructural para reducir el coste computacional en inferencia manteniendo la precision. La variante `111` hace referencia a la configuracion de anchos y profundidades de la red dentro de la familia RepGhostNet. La arquitectura es puramente convolucional, sin atencion ni mecanismos de tipo transformer, y esta disenada para clasificacion de imagenes a resolucion estandar de ImageNet.

El entrenamiento del checkpoint original se realizo sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento). La model card no documenta el numero exacto de tokens o epocas, la composicion detallada del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el proceso de reentrenamiento o calibracion que Mobilint aplica al convertir el checkpoint a MXQ; solo se indica que la evaluacion se realizo con el toolchain `2ce0bc8a4676` y el release check 1.5.1.

La innovacion tecnica destacable en este artefacto es el empaquetado en MXQv7 con soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), que permiten al runtime de Mobilint adaptar el grado de paralelismo o de agregacion de la inferencia segun el hardware disponible. El campo `compile.inference_scheme` figura como `all`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes individuales o lotes, segun el modo de ejecucion seleccionado (`single`, `multi`, `global4`, `global8`).
- Ejecucion en el runtime `aries-rb` de Mobilint a traves de la libreria `mobilint`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo thinking, audio ni video.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo ocupa aproximadamente 6,4 MB en formato MXQ, por lo que puede desplegarse en hardware con memoria muy limitada para etiquetar imagenes en tiempo real en camaras o sensores.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o enrutar imagenes antes de modelos mas costosos (deteccion, segmentacion o modelos multimodales), reduciendo el coste computacional global.
- Moderacion de contenido basica: clasificar imagenes entrantes en categorias de ImageNet para detectar contenido potencialmente inapropiado antes de un analisis mas fino.
- Organizacion automatica de bibliotecas de imagenes: etiquetar lotes de fotografias en aplicaciones de gestion documental o archivos fotograficos, aprovechando los modos `multi` y `global4`/`global8` para procesar lotes.
- Prototipado rapido de sistemas de vision: servir como linea base reproducible con top-1 de 0,74416 en ImageNet-1k para comparar frente a modelos propios o ajustados.
- Control de calidad en linea de produccion: clasificar imagenes de producto o de inspeccion en categorias predefinidas dentro de un runtime embebido, con latencia baja gracias al tamano reducido del modelo.
- Investigacion en eficiencia de redes convolucionales: utilizar el artefacto MXQ como referencia para estudiar el impacto de la cuantizacion y de los modos de ejecucion de Mobilint sobre la precision (retencion del 99,14 %).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,74416 | 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-5c5c6fc9` |
| ImageNet-1k | Retencion de top-1 | 99,139 % | 50.000 muestras | Respecto al checkpoint de referencia |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQ ocupa 6.394.964 bytes (aproximadamente 6,4 MB), por lo que el modelo cabe holgadamente en cualquier GPU consumer y en aceleradores de borde.
- GPU recomendadas: no se especifican. Por el tamano del modelo, es adecuado para GPUs consumer (RTX 3060, RTX 4090), GPUs de datacenter (A100, H100) y aceleradores de borde compatibles con el runtime `aries-rb` de Mobilint.
- Cabe en GPU consumer: si, con margen amplio; el cuello de botella sera el runtime y no la memoria.
- Opciones de despliegue: runtime `aries-rb` de Mobilint mediante la libreria `mobilint`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes en formato MXQ.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Top-1 ImageNet-1k | Licencia | Formato |
|---|---|---|---|---|---|
| repghostnet_111_in1k (Mobilint) | no disponible (artefacto de 6,4 MB) | Clasificacion de imagenes, 1.000 clases | 0,74416 | MIT (model card) | MXQv7 |
| RepGhostNet-111 (timm, original) | no disponible en la informacion | Clasificacion de imagenes, 1.000 clases | no disponible | MIT (checkpoint) / Apache-2.0 (codigo) | PyTorch |
| GhostNet (referencia de familia) | no disponible en la informacion | Clasificacion de imagenes, 1.000 clases | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original de `timm` y a la familia GhostNet; no se dispone de datos de otros clasificadores ligeros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion de imagenes en las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento.
- No se documentan sesgos conocidos, pero al estar entrenado sobre ImageNet-1k hereda los sesgos de etiquetado y de representacion de ese dataset.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- La licencia declarada es MIT en la model card, mientras que el codigo de `timm` es Apache-2.0; la model card indica que la publicacion no otorga derechos adicionales. Conviene revisar ambas licencias antes de uso comercial.
- El artefacto se distribuye en formato propietario MXQv7 y depende del runtime `aries-rb` de Mobilint; no es portable a otros frameworks sin conversion.
- No se documentan los terminos del dataset de entrenamiento (ImageNet-1k); la model card indica que no se registro un hallazgo de terminos del dataset en el onboarding.
- No se dispone de informacion sobre latencia, throughput ni requisitos de hardware especificos, lo que dificulta estimar costes de despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/repghostnet_111_in1k
- Checkpoint original en timm: https://huggingface.co/timm/repghostnet_111.in1k/blob/03ffb284f8ea7ae1c41a1c2617d4dab98d7cd9f4/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_111_in1k
