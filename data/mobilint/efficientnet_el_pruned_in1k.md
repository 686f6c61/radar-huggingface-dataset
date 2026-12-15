# mobilint/efficientnet_el_pruned_in1k

## Resumen

`efficientnet_el_pruned_in1k` es una variante podada del EfficientNet-EL (EfficientNet-Lite / EfficientNet-EdgeTPU, familia "EL") entrenada sobre ImageNet-1k y publicada por Mobilint como artefacto compilado para su runtime `mobilint` y su acelerador `aries-rb`. No es un modelo de lenguaje: es un clasificador de imagenes de proposito general con 1.000 clases, derivado del checkpoint original de `timm` (`timm/efficientnet_el_pruned.in1k`) y reempaquetado en formato MXQv7 con metadatos de verificacion de release.

Su relevancia practica es acotada pero concreta: ofrece un clasificador ImageNet compacto (13.018.223 bytes, ~12,4 MiB) con una precision top-1 verificada de 0,80246 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone una retencion del 99,94 % respecto al checkpoint de referencia. Esta pensado para despliegue en el hardware de Mobilint y para servir como baseline reproducible en pipelines de clasificacion de imagenes en produccion.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-EL (familia EfficientNet-Lite/EdgeTPU), red convolucional con compound scaling |
| Parametros totales | no disponible (checkpoint podado; el repositorio no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas de clase en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); checkpoint upstream en formato timm |

## Arquitectura y entrenamiento

La arquitectura corresponde a EfficientNet-EL, una variante de la familia EfficientNet disenada para eficiencia en inferencia (escala compuesta de profundidad, anchura y resolucion, con bloques MBConv y SE). El sufijo "pruned" indica que el checkpoint ha sido podado respecto a la variante completa, reduciendo el coste computacional a cambio de una perdida minima de precision: la retencion medida es del 99,9377 % en top-1.

El entrenamiento se realizo sobre ImageNet-1k segun la model card. No se documentan en la informacion disponible el numero de tokens/imagenes de entrenamiento, la composicion exacta del dataset, ni si hubo tecnicas de regularizacion especificas (AutoAugment, RandAugment, mixup, etc.) mas alla de lo que corresponde al recetario estandar de `timm`. Tampoco se documenta el procedimiento de poda (criterio, ratio, fine-tuning posterior).

La innovacion relevante de esta publicacion no esta en el modelo sino en el empaquetado: el checkpoint se compila al formato MXQv7 para el runtime `mobilint` sobre el acelerador `aries-rb`, con soporte de los modos de ejecucion `single`, `multi`, `global4` y `global8`. El artefacto incluye un manifiesto JSON con hashes SHA-256 del checkpoint y del conjunto de evaluacion, y un identificador de toolchain (`2ce0bc8a4676`) que permite reproducir la verificacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (pipeline `image-classification`).
- Inferencia optimizada para el acelerador `aries-rb` mediante el runtime `mobilint`, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- Ejecucion determinista y verificable: el manifiesto incluye SHA-256 del artefacto (13.018.223 bytes) y del conjunto de evaluacion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es un clasificador discriminativo.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Moderacion de contenido visual en pipelines de subida: el modelo clasifica imagenes en 1.000 categorias con 0,802 de top-1, suficiente para filtrar categorias sensibles antes de un segundo modelo mas costoso.
- Etiquetado automatico de catalogos de producto: asignacion de categoria ImageNet a imagenes de inventario en lote, con coste de inferencia bajo gracias al podado y al formato compilado.
- Baseline de referencia en evaluacion de modelos de vision: el manifiesto con SHA-256 del conjunto de validacion y la precision exacta (0,80246 sobre 50.000 muestras) permiten usarlo como punto de comparacion reproducible en experimentos internos.
- Clasificacion en el borde sobre hardware `aries-rb`: el artefacto MXQv7 esta compilado para ese acelerador, por lo que se despliega sin conversion adicional en dispositivos compatibles.
- Preprocesado para sistemas de recuperacion de imagenes: generacion de etiquetas top-k que alimentan indices de busqueda o filtros previos a un modelo de embeddings.
- Validacion de cadena de custodia en releases de modelos: el bloque JSON de la model card (run_id, toolchain_hash, hashes de anotaciones y de lista de muestras) sirve como plantilla de auditoria para verificar que un artefacto desplegado coincide con el evaluado.
- Deteccion de deriva en produccion: comparar la distribucion de clases predichas frente a la de ImageNet-1k para detectar cambios en la entrada del sistema.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,80246 | ImageNet (validacion) | 50.000 |
| Retencion top-1 respecto al checkpoint de referencia | 99,9377 % | ImageNet (validacion) | 50.000 |

Datos de la release check 1.5.1, run `20261205T111608Z-39407961`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 13.018.223 bytes (~12,4 MiB), por lo que el peso en memoria es minimo; el consumo real depende del runtime y del acelerador.
- GPU recomendadas: no disponible. El artefacto esta compilado para el acelerador `aries-rb` de Mobilint, no para GPU de proposito general.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin el runtime `mobilint`.
- Opciones de despliegue: runtime `mobilint` sobre `aries-rb` (modos `single`, `multi`, `global4`, `global8`). Para el checkpoint upstream de `timm` puede usarse PyTorch/timm, pero esa ruta no esta documentada en esta model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_el_pruned_in1k (este) | no disponible (podado) | no aplica | 0,80246 (verificado, 50k muestras) | apache-2.0 | Hugging Face, formato MXQv7 |
| efficientnet_el_pruned.in1k (timm, upstream) | no disponible | no aplica | no disponible en esta ficha | apache-2.0 | Hugging Face (timm) |
| EfficientNet-B0 | ~5,3 M | no aplica | ~0,772 (referencia habitual) | Apache-2.0 (timm) | Hugging Face / timm |
| MobileNetV3-Large | ~5,5 M | no aplica | ~0,754 (referencia habitual) | Apache-2.0 (timm) | Hugging Face / timm |

Nota: las cifras de EfficientNet-B0 y MobileNetV3-Large son valores de referencia publicos y no provienen de la informacion proporcionada en esta ficha; se incluyen solo como orientacion de categoria. El dato verificado y trazable es unicamente el 0,80246 de este modelo.

## Limitaciones y advertencias

- Modelo exclusivamente discriminativo: no genera texto ni responde instrucciones; cualquier uso conversacional es invalido.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k en la taxonomia de clases y en la representacion de personas, objetos y escenas; no se documenta analisis de sesgo en la model card.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea confiada en clases fuera de distribucion (el modelo siempre asigna una de las 1.000 clases).
- Limitaciones de contexto o idioma: sin contexto textual; las etiquetas de clase estan en ingles y no se documenta soporte multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; la model card advierte de que la publicacion no concede derechos adicionales sobre el codigo upstream de timm.
- Caveat de produccion: el artefacto esta en formato MXQv7 y depende del runtime `mobilint` y del acelerador `aries-rb`; no es portable a CUDA, ONNX Runtime o llama.cpp sin conversion. El repositorio declara tamano 0.0 GB en Hugging Face pese a que el manifiesto indica 13.018.223 bytes, lo que sugiere que los pesos pueden no estar materializados en el repo o que el campo esta redondeado.
- La fecha de creacion del repositorio (2026-12-15) y el run_id de la release check son posteriores a la fecha habitual de consulta; conviene verificar la integridad del artefacto con el SHA-256 declarado antes de desplegarlo.
- No se documentan terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding; el uso comercial de modelos entrenados con ImageNet puede estar sujeto a las condiciones de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/efficientnet_el_pruned_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/efficientnet_el_pruned.in1k/blob/4409e66681bd6c0db344aa5aacae72e6415697cf/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_el_pruned_in1k
