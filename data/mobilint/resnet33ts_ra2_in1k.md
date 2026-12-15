# mobilint/resnet33ts_ra2_in1k

## Resumen

`resnet33ts_ra2_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-33-TS (ResNet con "tricks" de entrenamiento del linaje ResNet-D/ResNeSt) y el esquema de aumento de datos RandAugment-2, entrenado sobre ImageNet-1k. El checkpoint original procede de la libreria `timm` de Hugging Face (identificador `timm/resnet33ts.ra2_in1k`) y esta publicacion de `mobilint` lo redistribuye en formato ONNX/MXQv7, empaquetado para su despliegue en el runtime propio de Mobilint (`aries-rb`, libreria `mobilint`).

El modelo resuelve la tarea de clasificacion de imagen en 1.000 clases de ImageNet y esta pensado para inferencia en hardware de borde o aceleradores dedicados, no para generacion de texto. Su relevancia practica reside en que ofrece un checkpoint compacto (aproximadamente 20,5 MB en el fichero MXQ publicado) con una precision top-1 verificada de 0,79422 sobre las 50.000 imagenes de validacion de ImageNet, lo que lo hace adecuado para pipelines de vision por computador con requisitos de latencia y memoria reducidos.

La publicacion es de caracter tecnico y de infraestructura: no aporta una model card descriptiva al uso, sino un manifiesto JSON con metadatos de compilacion, evaluacion y trazabilidad del release check 1.5.1. La licencia declarada es Apache-2.0, heredada del codigo de `timm` y del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-33-TS (CNN residual, variante del linaje ResNet-D/ResNeSt con "tricks" de timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); origen ONNX; tamano del fichero 20.557.650 bytes |
| Entrada | imagen RGB, clasificacion en 1.000 clases (ImageNet-1k) |
| SHA-256 del artefacto | `a08485c36af14f66a5e6abaab20ed84054c2751f152fd9b514cedd910ee14cea` |
| Release check | 1.5.1, run `20261205T111608Z-2c218d5e`, toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional residual de la familia ResNet, concretamente la variante "33-TS" de `timm`, que introduce mejoras de diseno del bloque residual (downsampling con pooling promedio y convolucion 1x1, al estilo ResNet-D) junto con un esquema de entrenamiento con RandAugment-2 (`ra2`) sobre ImageNet-1k (`in1k`). No se trata de un transformer ni de un modelo multimodal: no hay mecanismo de atencion, ni tokenizador, ni cabeza de lenguaje.

El entrenamiento se realizo sobre ImageNet-1k segun la model card original de `timm`. No se dispone de datos sobre el numero exacto de tokens o imagenes vistas, la composicion del dataset, ni si se aplico ajuste fino adicional, RLHF o DPO (no aplicables en un clasificador). La innovacion tecnica relevante de esta publicacion no esta en el entrenamiento sino en el empaquetado: el checkpoint se compila al formato MXQv7 de Mobilint con cuatro modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`) y se valida mediante un release check con retencion de precision del 99,62 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (top-1 de 0,79422 sobre 50.000 muestras de validacion).
- Inferencia de vision por computador en modo imagen unica (`single`) o por lotes (`multi`, `global4`, `global8`).
- Ejecucion en el runtime `aries-rb` de Mobilint mediante la libreria `mobilint`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni dialogo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no produce texto).
- No dispone de modo "thinking", vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion con hardware de borde: el modelo ocupa aproximadamente 20,5 MB en MXQv7, por lo que puede desplegarse en dispositivos con memoria muy limitada para etiquetar imagenes en tiempo real.
- Filtrado y moderacion de contenido visual: como clasificador ImageNet, sirve como primera etapa para descartar o etiquetar categorias de objetos antes de un modelo mas costoso.
- Indexado y busqueda de imagenes: generar etiquetas de clase para construir metadatos y facilitar la recuperacion por categoria en un catalogo.
- Automatizacion de control de calidad industrial: clasificar piezas o productos en categorias visuales conocidas, con inferencia por lotes (`multi`, `global4`, `global8`) para procesar lineas de produccion.
- Clasificacion de fauna y flora en aplicaciones de campo: modelo ligero para dispositivos moviles o embebidos que identifican especies o categorias visuales sin conexion.
- Preetiquetado en pipelines de anotacion: usar las predicciones top-1 como sugerencia inicial para acelerar el etiquetado humano en proyectos de vision.
- Benchmarking de hardware de inferencia: al ser un checkpoint pequeno y con precision medida, es util para validar el rendimiento de aceleradores y comparar modos de ejecucion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k (validacion) | Top-1 accuracy | 0,79422 | 50.000 muestras | Release check 1.5.1, protocolo `imagenet/imagenet-top1@1` |
| Retencion de precision | Top-1 accuracy retention | 99,6237 % | — | Respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQv7 pesa 20.557.650 bytes (aproximadamente 20,5 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el modelo esta empaquetado para el runtime `aries-rb` de Mobilint, orientado a aceleradores propios.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; al estar en formato MXQv7 propietario, no es directamente ejecutable en CUDA sin conversion.
- Opciones de despliegue: libreria `mobilint` con runtime `aries-rb` (modos `single`, `multi`, `global4`, `global8`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/resnet33ts_ra2_in1k` | no disponible | no aplica | 0,79422 (medido en release check) | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/resnet33ts.ra2_in1k` | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes ResNet de `timm` (p. ej. ResNet-34, ResNet-50) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo original de `timm` y a otras variantes de la familia ResNet; no se dispone de cifras de rendimiento de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre ImageNet-1k hereda los sesgos de clases y de representacion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar una clase incorrecta con alta confianza ante imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la model card advierte de que la publicacion no concede derechos adicionales sobre el codigo de `timm` ni sobre el checkpoint original.
- Caveat de produccion: el formato MXQv7 y la libreria `mobilint` son propietarios, lo que ata el despliegue al runtime `aries-rb`; para usar el modelo en otro stack sera necesario partir del checkpoint original de `timm` en PyTorch/ONNX.
- La model card no documenta terminos del dataset de entrenamiento (ImageNet-1k); conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- No se han publicado datos de latencia, throughput ni consumo energetico, imprescindibles para dimensionar un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet33ts_ra2_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/resnet33ts.ra2_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet33ts_ra2_in1k
