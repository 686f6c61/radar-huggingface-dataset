# mobilint/repghostnet_080_in1k

## Resumen

`repghostnet_080_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint en Hugging Face, derivado del checkpoint `timm/repghostnet_080.in1k` de la libreria PyTorch Image Models (timm). La arquitectura corresponde a la familia RepGhostNet, una red convolucional ligera disenada para eficiencia computacional mediante reutilizacion de caracteristicas (rep-ghost modules). El checkpoint original se entreno sobre ImageNet-1k y esta redistribuido aqui en formato MXQv7, un formato propietario de Mobilint pensado para su despliegue en hardware de aceleracion (referido como Aries-RB).

El modelo esta pensado para tareas de clasificacion de imagenes con restricciones de recursos, no para generacion de texto. Su interes practico reside en que Mobilint proporciona una verificacion de release reproducible con metricas de exactitud top-1 sobre las 50.000 imagenes de validacion de ImageNet, asi como modos de ejecucion definidos (`single`, `multi`, `global4`, `global8`) y un hash SHA-256 verificable del artefacto. No obstante, el repositorio tiene 0 descargas y 0 likes, y el formato MXQv7 no es estandar en el ecosistema abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepGhostNet (red convolucional ligera con rep-ghost modules) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (tamano 5.043.975 bytes) |

Datos adicionales verificables: variante `baseline-setcal`, release check 1.5.1, run `20261205T111608Z-5e72976e`, toolchain `2ce0bc8a4676`, SHA-256 `6c91ff7a25f3d4232d3ad9d0631326640a1e2170914f495d02791287a1261071`.

## Arquitectura y entrenamiento

RepGhostNet es una arquitectura de red neuronal convolucional para clasificacion de imagenes que pertenece a la linea de modelos "ghost", en la que se generan mapas de caracteristicas adicionales mediante operaciones baratas a partir de un subconjunto de caracteristicas, reduciendo el coste de computo y el numero de parametros frente a convoluciones densas. La variante `080` hace referencia a un factor de escala de ancho del modelo dentro de la familia RepGhostNet.

El entrenamiento del checkpoint original se realizo sobre el conjunto de datos ImageNet-1k, segun la model card de timm. No se dispone en la informacion proporcionada del numero de tokens (no aplica), del numero de epocas, del esquema de aumento de datos ni de si se aplicaron tecnicas de destilacion o regularizacion especificas. El artefacto redistribuido por Mobilint ha sido compilado al formato MXQv7 con `inference_scheme: all` y soporta los modos `single`, `multi`, `global4` y `global8`, que probablemente corresponden a configuraciones de ejecucion en el acelerador Aries-RB, aunque no se detalla su significado tecnico.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en formato MXQv7 orientada a aceleradores Mobilint (Aries-RB).
- Ejecucion en cuatro modos declarados: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision).
- No dispone de modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el modelo es una CNN ligera de la familia RepGhostNet, adecuada para dispositivos con recursos limitados donde se necesita etiquetar imagenes en 1.000 clases de ImageNet sin depender de la nube.
- Filtrado y moderacion de contenido visual: permite clasificar imagenes entrantes en un pipeline de subida de contenido para descartar o etiquetar categorias concretas antes de un analisis mas costoso.
- Verificacion de pipelines de compilacion en hardware Mobilint: el repositorio incluye un release check reproducible con exactitud top-1 de 0,7143 sobre 50.000 muestras de validacion, util como caso de prueba de regresion al actualizar toolchains o drivers del acelerador Aries-RB.
- Prototipado de clasificadores de bajo coste: al estar derivado de timm, sirve como punto de partida para fine-tuning sobre dominios especificos (por ejemplo, inspeccion industrial o clasificacion de productos) cuando se necesita una base convolucional pequena.
- Benchmarking de cuantizacion y modos de ejecucion: los cuatro modos declarados (`single`, `multi`, `global4`, `global8`) permiten comparar exactitud y latencia entre configuraciones de despliegue en el mismo acelerador.
- Integracion en aplicaciones de vision embebida: el tamano del artefacto (aproximadamente 5 MB) facilita su inclusion en imagenes de firmware o contenedores ligeros para tareas de clasificacion en tiempo real.
- Evaluacion comparativa frente a checkpoints timm: al mantener la trazabilidad al checkpoint original `timm/repghostnet_080.in1k`, se puede comparar la exactitud del artefacto MXQv7 (0,7143 top-1) con la del modelo de referencia en PyTorch.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles en la informacion proporcionada son los del release check de Mobilint sobre ImageNet (50.000 muestras de validacion):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0,7143 |
| Numero de muestras | 50.000 |
| Protocolo | imagenet/imagenet-top1@1 |
| Retention percent (top-1) | 98,86778872771565 % |
| Release check | 1.5.1, run 20261205T111608Z-5e72976e |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ocupa 5.043.975 bytes en disco, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta orientado a aceleradores Mobilint (Aries-RB) segun las etiquetas del repositorio.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 no es un formato estandar de PyTorch/ONNX y no se indica soporte en GPUs convencionales.
- Opciones de despliegue: el repositorio declara la libreria `mobilint` y el formato MXQv7 con modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables (por ejemplo, otras variantes de RepGhostNet o GhostNet en timm) mas alla de la referencia al checkpoint original `timm/repghostnet_080.in1k`. La comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repghostnet_080_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,7143 | MIT (checkpoint) | Hugging Face, formato MXQv7 |
| timm/repghostnet_080.in1k (referencia) | no disponible | no aplica | no disponible en la informacion | MIT (checkpoint) | Hugging Face, formato PyTorch |

## Limitaciones y advertencias

- El formato MXQv7 es propietario de Mobilint y no es directamente cargable en frameworks estandar como PyTorch o ONNX Runtime; su uso requiere la libreria `mobilint` y, presumiblemente, hardware compatible.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-15), por lo que no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- La licencia del checkpoint es MIT, pero el codigo de timm del que deriva esta bajo Apache-2.0; la model card advierte de que la publicacion no concede derechos adicionales y que la licencia upstream sigue siendo aplicable.
- No se registraron terminos de uso del conjunto de datos de entrenamiento (ImageNet-1k) en el onboarding, lo que puede afectar al uso comercial segun la jurisdiccion y el proposito.
- La exactitud top-1 de 0,7143 sobre ImageNet es moderada y corresponde a un modelo ligero; no es adecuada para tareas que requieran precision muy alta sin fine-tuning.
- No hay informacion sobre sesgos, robustez ante imagenes fuera de distribucion ni comportamiento en dominios distintos de ImageNet-1k.
- No se especifican requisitos de memoria, latencia ni compatibilidad con hardware distinto de Aries-RB, lo que dificulta planificar un despliegue en produccion.
- Al ser un modelo de vision, no tiene capacidades de lenguaje, agentes ni tool calling; no debe evaluarse con criterios de modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/repghostnet_080_in1k
- Checkpoint original en timm: https://huggingface.co/timm/repghostnet_080.in1k
- README del checkpoint original: https://huggingface.co/timm/repghostnet_080.in1k/blob/62ba1093d22d21dd147ee648272949a393bbc427/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_080_in1k
