# mobilint/gcresnext26ts_ch_in1k

## Resumen

`mobilint/gcresnext26ts_ch_in1k` es un checkpoint de clasificacion de imagenes basado en la arquitectura GC-ResNeXt-26TS (variante `ch` de canales estrechos, entrenada sobre ImageNet-1k con resolucion 224 px), originalmente publicada en el repositorio `pytorch-image-models` (timm) de Hugging Face. Mobilint lo redistribuye en su formato propietario MXQv7 junto con los ficheros fuente de su pipeline de compilacion, orientado a sus aceleradores NPU de la familia Aries-RB.

El modelo resuelve la tarea de clasificacion de imagen en 1.000 clases de ImageNet-1k, alcanzando un 78,034 % de top-1 accuracy sobre las 50.000 imagenes de validacion (retencion del 99,51 % respecto al checkpoint original de timm). Es relevante porque demuestra el flujo de portabilidad de un modelo de vision de timm a un formato de despliegue de hardware especifico, con metricas de verificacion reproducibles (hash de toolchain, hashes de anotaciones y listas de muestras).

No es un modelo de lenguaje: no tiene parametros activos tipo MoE, ni ventana de contexto, ni capacidades generativas. La ficha se adapta a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GC-ResNeXt-26TS (variante `ch`, canales estrechos), red convolucional con modulos de agrupacion de canales (grouped channels) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); cuantizacion adicional no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (fichero de 20.736.484 bytes, SHA-256 `d6de85d63f93c08918a946205c16bb1a50b670c68309033ce6841148956ac7ed`) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |
| Metrica principal | top-1 accuracy 0,78034 (50.000 muestras de validacion) |
| Repositorio | 0,0 GB (peso MXQv7 ~20,7 MB) |

## Arquitectura y entrenamiento

GC-ResNeXt-26TS pertenece a la familia GCNet (Global Context) combinada con ResNeXt, donde cada bloque residual incorpora un modulo de contexto global que modela dependencias de largo alcance mediante atencion simplificada sobre mapas de caracteristicas. La variante `ch` reduce el numero de canales por bloque respecto a la version estandar, lo que rebaja el coste computacional a cambio de una ligera perdida de precision. El modelo se entrena sobre ImageNet-1k a 224x224 con las recetas estandar de timm (aumento de datos, optimizador SGD/AdamW segun la receta original; detalles exactos no disponibles en la informacion proporcionada).

La innovacion principal de esta publicacion no esta en el entrenamiento, sino en el pipeline de despliegue: Mobilint compila el checkpoint a MXQv7 para sus aceleradores Aries-RB, con verificacion de release (release 1.5.1, run `20261205T111608Z-f66aaee0`, toolchain `2ce0bc8a4676`) que reporta la precision tras la compilacion (0,78034 top-1) y la retencion frente al modelo original (99,51 %). No se documenta en la informacion disponible si hubo destilacion, poda o cuantizacion adicional durante la conversion.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia en modo `single` (una imagen), `multi` (lote) y modos `global4`/`global8` que agrupan procesamiento a nivel de dispositivo.
- Ejecucion sobre aceleradores NPU Aries-RB de Mobilint mediante el formato MXQv7.
- Extraccion de caracteristicas intermedias (backbone convolucional) para tareas downstream, si el runtime lo expone (no confirmado en la informacion disponible).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking ni de capacidades de vision generativa (solo clasificacion).

## Casos de uso

- Clasificacion de imagenes en produccion sobre NPU Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta en el acelerador de Mobilint con los modos `single`/`multi`, adecuado para pipelines de vision embebida donde el consumo y la latencia importan mas que la precision maxima.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet como paso previo a revision humana, aprovechando los ~20,7 MB del fichero MXQv7 para despliegue en dispositivos con almacenamiento limitado.
- Etiquetado automatico de datasets: generar etiquetas top-1/top-5 sobre grandes volumenes de imagenes para pre-anotacion en proyectos de vision por computador, con una precision del 78 % top-1 que sirve como filtro inicial.
- Clasificacion en el borde (edge): el tamano reducido del checkpoint y la variante `ch` de canales estrechos lo hacen apto para dispositivos con presupuesto de memoria bajo, siempre que el runtime MXQv7 este disponible.
- Benchmark de portabilidad: usar este checkpoint como referencia para validar el pipeline de compilacion de Mobilint (release check 1.5.1) y comparar la retencion de precision (99,51 %) frente al modelo timm original al portar nuevos modelos.
- Base para transfer learning: reutilizar el backbone GC-ResNeXt-26TS como extractor de caracteristicas en tareas de clasificacion especificas (defectos industriales, especies, documentos) reentrenando la cabeza, si se dispone del checkpoint en formato timm/PyTorch (no incluido en este repo).
- Seleccion rapida en pipelines de vision: integrar el modelo como clasificador de primera etapa en sistemas de recuperacion o deteccion, descartando imagenes irrelevantes antes de modelos mas costosos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,78034 | Release check 1.5.1, run `20261205T111608Z-f66aaee0`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retencion top-1 vs. original | 99,505 % | Respecto al checkpoint timm de origen |
| Otros benchmarks (top-5, throughput, latencia) | no disponible | no disponible | No publicados en la informacion disponible |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia por dispositivo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero MXQv7 ocupa 20.736.484 bytes (~20,7 MB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no aplica directamente; el formato MXQv7 esta orientado a NPU Aries-RB de Mobilint. Para ejecucion en GPU seria necesario convertir el checkpoint al formato timm/PyTorch original (no incluido en este repo).
- Cabe en GPU consumer: si se dispone del checkpoint timm equivalente, si; el modelo GC-ResNeXt-26TS `ch` es de tamano pequeno y cabe en GPUs consumer (RTX 3060/4060 o superiores) con amplio margen. Con el fichero MXQv7 tal cual, no es ejecutable en GPU sin el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (MXQv7, modos `single`, `multi`, `global4`, `global8`). Para despliegue en GPU/CPU habria que usar el checkpoint original de timm (`timm/gcresnext26ts.ch_in1k`) con PyTorch, ONNX Runtime, TensorRT o similar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/gcresnext26ts_ch_in1k (MXQv7) | no disponible | imagen 224x224 | 0,78034 | Apache-2.0 | Hugging Face (repo Mobilint), formato MXQv7 |
| timm/gcresnext26ts.ch_in1k (origen) | no disponible | imagen 224x224 | ~0,784 (inferido de la retencion del 99,51 %) | Apache-2.0 | Hugging Face (timm), formato PyTorch/safetensors |
| ResNet-50 (referencia) | ~25,6 M | imagen 224x224 | ~0,76 | Apache-2.0 / BSD | Amplia disponibilidad |
| EfficientNet-B0 (referencia) | ~5,3 M | imagen 224x224 | ~0,77 | Apache-2.0 | Amplia disponibilidad |

Nota: los valores de ResNet-50 y EfficientNet-B0 son referencias habituales de la literatura y no provienen de la informacion proporcionada; se incluyen solo como contexto orientativo. Los parametros exactos de GC-ResNeXt-26TS `ch` no estan disponibles en la informacion recibida.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no razona, no soporta tool calling ni agentes.
- El formato MXQv7 es propietario de Mobilint y requiere su runtime y hardware Aries-RB; no es directamente ejecutable en PyTorch, ONNX Runtime, vLLM, llama.cpp ni Ollama.
- La precision reportada (0,78034 top-1) corresponde a la evaluacion del release check sobre ImageNet-1k; no hay datos de top-5 ni de rendimiento en dominios fuera de ImageNet.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k (clases desbalanceadas, sesgos geograficos y culturales en las anotaciones); no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion; se recomienda umbral de confianza y validacion humana en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del checkpoint original de timm y del codigo deben respetarse; la publicacion de Mobilint no otorga derechos adicionales sobre el modelo upstream.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB pese a contener un fichero de ~20,7 MB; conviene verificar la integridad con el SHA-256 indicado.
- No se documentan terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding; revisar las condiciones de uso de ImageNet antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gcresnext26ts_ch_in1k
- Checkpoint original (timm): https://huggingface.co/timm/gcresnext26ts.ch_in1k
- README del checkpoint original: https://huggingface.co/timm/gcresnext26ts.ch_in1k/blob/a69bddf457bbc982dbe309758c5741dd092460e5/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de modelos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gcresnext26ts_ch_in1k
