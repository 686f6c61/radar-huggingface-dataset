# mobilint/resnetblur50_bt_in1k

## Resumen

`resnetblur50_bt_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-BLUR-50, una variante de ResNet-50 que incorpora capas de blur (difuminado) en lugar de las operaciones de downsampling agresivas, originalmente entrenado en ImageNet-1K dentro de la libreria `pytorch-image-models` (timm). Esta ficha corresponde a una republicacion del checkpoint realizada por mobilint, orientada a su despliegue en el runtime propietario Aries-RB mediante el formato MXQv7.

El modelo resuelve la tarea clasica de clasificacion de imagenes en 1.000 categorias (ImageNet-1K) y se distribuye como un artefacto ONNX/MXQ cuantizado, con un unico fichero de 27.085.294 bytes (aproximadamente 27 MB). El checkpoint original de timm se ha reempaquetado para su ejecucion en el acelerador Aries-RB, con soporte para los modos `single`, `multi`, `global4` y `global8`.

Su relevancia radica en que ofrece una alternativa ligera y con licencia Apache-2.0 para clasificacion de imagenes en produccion, con una precision top-1 declarada de 0,79972 sobre las 50.000 imagenes de validacion de ImageNet-1K y una retencion del 99,68 % respecto al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-BLUR-50 (CNN residual con capas de blur) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); modos single, multi, global4, global8 |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (27.085.294 bytes); el origen timm es PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional de la familia ResNet, concretamente la variante ResNet-BLUR-50 definida en `pytorch-image-models` (timm). ResNet-BLUR sustituye las convoluciones de stride 2 y las operaciones de pooling agresivas por capas de difuminado (blur) seguidas de submuestreo, lo que reduce el aliasing y mejora la invarianza a traslaciones y la robustez frente a perturbaciones de la imagen. El sufijo `bt_in1k` indica que el checkpoint fue entrenado sobre ImageNet-1K con el pipeline de entrenamiento estandar de timm (blurpool, augmentations de la receta de timm).

No se dispone de informacion detallada sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales. El checkpoint republicado por mobilint ha sido compilado y cuantizado al formato MXQv7 para el runtime Aries-RB, con una verificacion de release (release 1.5.1, run `20261205T111608Z-9383d605`, toolchain `2ce0bc8a4676`) que reporta una precision top-1 de 0,79972 sobre ImageNet (50.000 muestras) y una retencion del 99,683 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en 1.000 categorias de ImageNet-1K.
- Inferencia en formato MXQv7 sobre el runtime Aries-RB de mobilint.
- Soporte de los modos de ejecucion `single`, `multi`, `global4` y `global8` del toolchain de mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es un clasificador de imagenes puro.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1.000 categorias de ImageNet-1K con una precision top-1 de 0,79972, adecuado para pipelines de etiquetado automatico o moderacion de contenido generico.
- Filtrado previo en sistemas de vision: al ser un modelo ligero (27 MB en MXQv7), puede actuar como primera etapa de un pipeline mayor, descartando imagenes irrelevantes antes de pasar a modelos mas costosos.
- Clasificacion en dispositivos edge con acelerador Aries-RB: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` estan pensados para ejecucion eficiente en el hardware de mobilint, lo que permite desplegar clasificacion de imagenes en entornos con recursos limitados.
- Prototipado rapido de aplicaciones de vision: al estar disponible en timm y en formato ONNX/MXQ, permite integrar un clasificador preentrenado en ImageNet sin entrenamiento adicional para tareas de demostracion o validacion.
- Benchmarking de hardware: el modelo sirve como referencia para medir el rendimiento del runtime Aries-RB y comparar la retencion de precision tras la cuantizacion (99,683 % en top-1).
- Base para fine-tuning: al derivar de un checkpoint timm con licencia Apache-2.0, puede utilizarse como punto de partida para ajuste fino en dominios especificos (clasificacion medica, industrial, etc.) antes de recompilar a MXQv7.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1K (val, 50.000 muestras) | Top-1 accuracy | 0,79972 |
| ImageNet-1K (val, 50.000 muestras) | Retencion top-1 vs. referencia | 99,683 % |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 27.085.294 bytes (aproximadamente 27 MB), lo que sugiere un requisito de memoria muy reducido.
- GPU recomendadas: el modelo esta orientado al acelerador Aries-RB de mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: runtime Aries-RB de mobilint (formato MXQv7); el checkpoint original de timm puede ejecutarse con PyTorch/timm y exportarse a ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnetblur50_bt_in1k (mobilint) | no disponible | no aplica | Top-1 ImageNet 0,79972 | Apache-2.0 | Hugging Face (mobilint) |
| resnetblur50.bt_in1k (timm) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| ResNet-50 estandar (timm) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas; los modelos citados son las referencias mas directas por arquitectura y origen.

## Limitaciones y advertencias

- Es un clasificador de imagenes de 1.000 clases de ImageNet-1K; no generaliza a categorias fuera de ese conjunto sin fine-tuning.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en imagenes fuera de distribucion o con clases ambiguas.
- No soporta texto, audio, video ni tareas multimodales.
- La licencia Apache-2.0 permite uso comercial, pero la publicacion de mobilint no concede derechos adicionales sobre el checkpoint original de timm; el aviso de licencia del upstream sigue siendo aplicable.
- El formato MXQv7 es propietario de mobilint y requiere el runtime Aries-RB; no es directamente portable a otros frameworks sin conversion.
- No se registraron terminos de dataset en el onboarding; el entrenamiento se realizo sobre ImageNet-1K segun la model card, cuyos terminos de uso deben verificarse para aplicaciones comerciales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetblur50_bt_in1k
- Checkpoint original timm: https://huggingface.co/timm/resnetblur50.bt_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetblur50_bt_in1k
