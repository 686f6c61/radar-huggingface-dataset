# mobilint/efficientnetv2_rw_s_ra2_in1k

## Resumen

`mobilint/efficientnetv2_rw_s_ra2_in1k` es una redistribucion en formato MXQ del checkpoint `efficientnetv2_rw_s.ra2_in1k` del repositorio `pytorch-image-models` (timm), un clasificador de imagenes EfficientNetV2 de la variante "rw_s" (re-weighting, tamano S) entrenado sobre ImageNet-1k con el esquema de aumento de datos RA2 (RandAugment con dos capas de augmentacion). El modelo original lo mantiene el equipo de timm (Hugging Face), mientras que esta publicacion la realiza mobilint como parte de su catalogo de modelos compilados para su toolchain.

El modelo resuelve el problema de clasificacion de imagenes en 1.000 clases de ImageNet. Su relevancia aqui no esta en el algoritmo (EfficientNetV2 es una arquitectura conocida de 2021) sino en el empaquetado: mobilint distribuye el checkpoint como fichero MXQv7 de 34.102.801 bytes (aproximadamente 32,5 MiB), verificado con un script de release check que reporta una precision top-1 de 0,83196 sobre las 50.000 imagenes de validacion de ImageNet y una retencion del 99,25 % respecto al modelo de referencia.

La ficha describe tanto el modelo subyacente (EfficientNetV2-S con re-weighting, entrenado con RA2 en ImageNet-1k) como el artefacto concreto publicado por mobilint, incluyendo sus modos de inferencia soportados (`single`, `multi`, `global4`, `global8`). No se trata de un modelo de lenguaje: no tiene parametros activos tipo MoE, ni contexto, ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2, variante rw_s (re-weighting, tamano S); red convolucional con bloques Fused-MBConv y MBConv y atencion squeeze-and-excitation |
| Parametros totales | no disponible en la informacion proporcionada (la variante rw_s de timm ronda los 48 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un fichero MXQv7 de 34.102.801 bytes con modos de inferencia `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (codigo timm); la model card del checkpoint declara Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el checkpoint original de timm esta en formato PyTorch/safetensors, no incluido en este repo |

## Arquitectura y entrenamiento

EfficientNetV2 es una familia de redes convolucionales que combina bloques Fused-MBConv en las primeras etapas (para acelerar el entrenamiento en GPU) con bloques MBConv con atencion squeeze-and-excitation en las etapas profundas. La variante `rw_s` aplica re-weighting sobre la arquitectura EfficientNetV2-S, un esquema de escalado de pesos por capa introducido en timm que mejora la transferencia sin cambiar el coste de inferencia. El sufijo `ra2_in1k` indica que el checkpoint se entreno sobre ImageNet-1k con RandAugment en su configuracion RA2 y regularizacion por etiquetas suavizadas, siguiendo la receta estandar de timm.

No se dispone de datos sobre el numero exacto de tokens (no aplica), la composicion detallada del dataset ni si hubo tecnicas de optimizacion posteriores al preentrenamiento supervisado. La model card solo declara `imagenet-1k` como conjunto de entrenamiento. El artefacto publicado por mobilint anade una capa de compilacion: el modelo se convierte a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, ejecucion `20261205T111608Z-b7a0ad16`) y se valida en los cuatro modos de inferencia citados.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (top-1 reportado de 0,83196 sobre 50.000 muestras de validacion).
- Extraccion de caracteristicas visuales intermedias (el checkpoint es una CNN, por lo que puede usarse como backbone congelado o fine-tuneado).
- Inferencia en cuatro modos de ejecucion del toolchain de mobilint: `single`, `multi`, `global4` y `global8`.
- No soporta tool calling, function calling ni agentes: no es un modelo de lenguaje.
- No tiene capacidades multilingues, de generacion de texto, de razonamiento simbolico ni de vision-lenguaje (no es un VLM).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion con aceleracion hardware de mobilint: el fichero MXQv7 esta compilado para el runtime de mobilint, por lo que se usaria como endpoint de inferencia de bajo coste en dispositivos compatibles con su toolchain, aprovechando los modos `single`/`multi`/`global4`/`global8` segun el presupuesto de latencia.
- Filtrado y moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias de ImageNet como primer filtro antes de un modelo mas costoso; la precision top-1 de 0,832 es suficiente para descartar categorias con alta confianza.
- Etiquetado automatico de catalogos de producto: asignar categorias gruesas (por ejemplo, clases de electrodomesticos, ropa o alimentos presentes en ImageNet) a imagenes de inventario para prellenar metadatos.
- Backbone para fine-tuning en dominios especificos: partir del checkpoint EfficientNetV2-S re-weighting y reentrenar la cabeza sobre un dataset propio (deteccion de defectos, clasificacion medica de baja resolucion, etc.) cuando se necesita una CNN ligera y bien entrenada.
- Clasificacion en el borde (edge) con requisitos de memoria ajustados: el artefacto ocupa unos 32,5 MiB, lo que permite desplegarlo en dispositivos con poca memoria frente a alternativas tipo ViT.
- Pipeline de evaluacion y regresion de modelos: usar el script de release check de mobilint (conjunto `imagenet/val/all-50000` y hashes de anotaciones y lista de muestras) para comparar precision entre versiones del toolchain o entre modos de inferencia.
- Preprocesado para sistemas de recuperacion visual: generar embeddings o logits de ImageNet como representacion barata antes de un reranking con un modelo mayor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del release check de mobilint sobre ImageNet (50.000 muestras de validacion):

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,83196 | `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000` |
| Retencion top-1 respecto al modelo de referencia | 99,2508 % | `retention_percent.top1_accuracy` |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El fichero MXQv7 ocupa 34.102.801 bytes (unos 32,5 MiB), por lo que el peso en memoria es reducido; el pico depende del tamano de lote y de la resolucion de entrada, no especificados.
- GPU recomendadas: no disponible. El artefacto esta compilado para el runtime de mobilint (etiqueta `aries-rb`), por lo que el hardware objetivo son los aceleradores soportados por su toolchain, no GPUs genericas.
- Cabe en GPU de consumo: no se puede confirmar con la informacion disponible; el checkpoint original de timm (EfficientNetV2-S) si es ejecutable en GPUs de consumo, pero esta publicacion concreta esta en formato MXQv7 y no en PyTorch.
- Opciones de despliegue: runtime de mobilint con los modos `single`, `multi`, `global4` y `global8`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes). Para el checkpoint original de timm se usaria PyTorch/timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/efficientnetv2_rw_s_ra2_in1k (este) | no disponible (variante rw_s de EfficientNetV2-S) | imagen, sin contexto textual | top-1 0,83196 en ImageNet val (50.000 muestras) | Apache-2.0 | MXQv7, runtime mobilint |
| timm/efficientnetv2_rw_s.ra2_in1k | misma arquitectura rw_s | imagen | referencia del release check (retencion 99,25 %) | Apache-2.0 | PyTorch/timm en Hugging Face |
| EfficientNetV2-S estandar (timm) | ~48 M (dato no confirmado en la ficha) | imagen | no disponible en la informacion proporcionada | Apache-2.0 | PyTorch/timm |
| ViT-B/16 (referencia de la misma categoria) | ~86 M (dato no confirmado en la ficha) | imagen | no disponible en la informacion proporcionada | Apache-2.0 en timm | PyTorch/timm |

La comparativa se limita a la familia EfficientNetV2 de timm porque la informacion proporcionada no incluye resultados de otros modelos. La diferencia practica entre este artefacto y el checkpoint original es el formato (MXQv7 compilado frente a PyTorch) y el runtime (mobilint frente a timm/PyTorch).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al entrenarse solo con ImageNet-1k, hereda los sesgos de etiquetado y de representacion de ese dataset (clases desbalanceadas, sesgo geografico y cultural en las imagenes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio; la precision top-1 de 0,832 implica un 16,8 % de errores top-1 en ImageNet.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin componente linguistico ni ventana de contexto. La resolucion de entrada no se especifica en la ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia. La model card indica que la licencia del codigo timm (Apache-2.0) sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- Caveats para produccion: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` son especificos del toolchain de mobilint (release check 1.5.1, toolchain `2ce0bc8a4676`); no hay garantia de portabilidad a otros runtimes. El repositorio tiene 0 descargas y 0 likes, y el tamano de repo reportado es 0.0 GB, lo que sugiere que el peso puede no estar disponible de forma efectiva en el momento de la consulta. La variante `baseline-setcal` y el campo `compile.inference_scheme: "all"` indican que el artefacto se genero en un proceso de calibracion concreto; cambios de toolchain pueden alterar la precision reportada.
- Integridad: SHA-256 del fichero `9299ebd7c9c312ece3be3e1cfdb232a48289d2f211a5e2095f9bf23dbd81ba10` (34.102.801 bytes); conviene verificarlo tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/efficientnetv2_rw_s_ra2_in1k
- Checkpoint original de timm: https://huggingface.co/timm/efficientnetv2_rw_s.ra2_in1k
- Model card del checkpoint original (commit referenciado): https://huggingface.co/timm/efficientnetv2_rw_s.ra2_in1k/blob/ee38fe1c4e8ca084db9b6ec22c3d6a7d02990704/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnetv2_rw_s_ra2_in1k
