# mobilint/resnetaa50d_sw_in12k_ft_in1k

## Resumen

`resnetaa50d_sw_in12k_ft_in1k` es una red neuronal convolucional ResNet-Aa50d para clasificacion de imagenes, derivada del checkpoint de timm `resnetaa50d.sw_in12k_ft_in1k` y empaquetada por Mobilint en formato ONNX/MXQ para su despliegue en hardware de aceleracion propio (linea Aries-RB). El modelo original de timm se preentreno en ImageNet-12k y se ajusto fino en ImageNet-1k, lo que le proporciona una capacidad de representacion superior a las ResNet-50 entrenadas solo con ImageNet-1k.

Esta ficha corresponde a la variante publicada por Mobilint, que no distribuye pesos en PyTorch sino un artefacto compilado MXQv7 de 26.846.112 bytes con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. El modelo alcanza un 82,552 % de top-1 accuracy sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,93 % respecto al checkpoint de referencia, segun la release check 1.5.1 de Mobilint.

Su relevancia actual es practica: permite desplegar una ResNet de alta precision en aceleradores de borde o inferencia dedicados sin pasar por el stack de PyTorch, manteniendo licencia Apache-2.0 y un tamano de artefacto de unos 26,8 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-Aa50d (CNN residual con atencion espacial y de canal, familia ResNet-Aa de timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto ONNX/MXQ de Mobilint); checkpoint original de timm en PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-Aa50d, variante de la familia ResNet-Aa introducida en timm que incorpora modulos de atencion (attention-augmented) sobre los bloques residuales, mejorando la selectividad de caracteristicas sin cambiar el esquema convolucional clasico. El sufijo `sw` indica pesos entrenados con el esquema de aumento de datos y regularizacion de timm (random erasing, mixup/cutmix, etc.) y `in12k_ft_in1k` indica preentrenamiento en ImageNet-12k seguido de fine-tuning en ImageNet-1k.

El entrenamiento se realizo sobre ImageNet-12k (conjunto ampliado de aproximadamente 12.000 clases) y posteriormente se ajusto en las 1.000 clases de ImageNet-1k. No se dispone de informacion sobre el numero exacto de tokens o imagenes vistas, hiperparametros, ni sobre el uso de tecnicas de destilacion o RLHF (no aplica en vision). La innovacion destacable de esta publicacion concreta es la compilacion a MXQv7 para el runtime de Mobilint, con comprobacion de retencion de precision (99,93 % de top-1 respecto al modelo de referencia) y soporte de varios modos de ejecucion en el acelerador.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de proposito general (backbone convolucional reutilizable para tareas downstream como deteccion, segmentacion o recuperacion).
- Inferencia en aceleradores Mobilint Aries-RB mediante el runtime `mobilint`, con modos `single`, `multi`, `global4` y `global8`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de vision, no un modelo de lenguaje).
- No dispone de capacidades multilingues, de generacion de texto, de vision-lenguaje ni de modo de razonamiento extendido.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores de borde: el artefacto MXQv7 de 26,8 MB se ejecuta en hardware Aries-RB de Mobilint, adecuado para camaras inteligentes, inspeccion industrial o dispositivos IoT donde no cabe un stack de PyTorch completo.
- Filtrado y moderacion de contenido visual: con un 82,55 % de top-1 en ImageNet, el modelo sirve como primera etapa para clasificar imagenes entrantes en categorias genericas antes de pasar a un modelo mas especifico.
- Extraccion de embeddings para busqueda visual: se puede usar la salida de la penultima capa como descriptor de imagen para recuperacion por similitud en catalogos, archivos fotograficos o sistemas de recomendacion visual.
- Backbone para fine-tuning en dominios especificos: al estar preentrenado en ImageNet-12k y ajustado en ImageNet-1k, ofrece una base solida para reentrenar en conjuntos propios (medico, satelital, industrial) cuando se dispone del checkpoint original de timm.
- Clasificacion de bajo consumo en dispositivos empotrados: los modos `global4` y `global8` permiten ajustar el paralelismo de ejecucion en el acelerador segun la carga y el presupuesto de latencia.
- Validacion de pipelines de despliegue: el modelo y su release check (run `20261205T111608Z-2db36532`, toolchain `2ce0bc8a4676`) sirven como referencia reproducible para verificar que un nuevo runtime o compilador de Mobilint mantiene la precision esperada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k (validacion) | Top-1 accuracy | 0,82552 (82,552 %) | 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-2db36532` |
| Retencion frente al checkpoint de referencia | Top-1 accuracy | 99,9322 % | 50.000 muestras | Respecto al modelo timm original |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 26.846.112 bytes (aproximadamente 25,6 MiB), por lo que el modelo es muy ligero y cabe holgadamente en cualquier acelerador o GPU moderna.
- GPU recomendadas: el artefacto esta compilado para aceleradores Mobilint Aries-RB; para ejecutar el checkpoint original de timm en PyTorch se recomienda cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4, A10, A100, H100).
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 4 GB o mas de VRAM para la version PyTorch; para la version MXQv7 se requiere hardware compatible con el runtime de Mobilint.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en la model card) para el artefacto MXQv7; para el checkpoint original de timm, PyTorch, ONNX Runtime, TensorRT o cualquier backend que soporte el grafo exportado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnetaa50d_sw_in12k_ft_in1k (este) | no disponible (~25-30 M estimado por tamano) | Imagen 224x224 (no confirmado) | 82,552 % | Apache-2.0 | HF (Mobilint, MXQv7) y timm (PyTorch) |
| ResNet-50 (timm, in1k) | ~25,6 M | Imagen 224x224 | ~76-80 % | Apache-2.0 | HF / timm |
| ConvNeXt-Tiny (in1k) | ~28,6 M | Imagen 224x224 | ~82,1 % | Apache-2.0 | HF / timm |
| EfficientNet-B3 (in1k) | ~12,2 M | Imagen 300x300 | ~81,6 % | Apache-2.0 | HF / timm |

Nota: los valores de los modelos comparables son aproximados y provienen de referencias publicas de timm; no se dispone de una comparativa oficial en la informacion proporcionada. El modelo de este ficha destaca por su preentrenamiento en ImageNet-12k, que le otorga una precision superior a las ResNet-50 estandar y competitiva con ConvNeXt-Tiny, con un coste de despliegue inferior al requerir solo el runtime de Mobilint.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-12k e ImageNet-1k, hereda los sesgos de esas bases de datos (representacion desigual de clases, sesgos geograficos y culturales en las anotaciones). No se ha publicado una evaluacion de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion o con clases ambiguas.
- Limitaciones de contexto o idioma: es un clasificador de vision; no procesa texto ni tiene capacidades linguisticas. La resolucion de entrada esperada no se detalla en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion. El checkpoint original de timm mantiene su licencia Apache-2.0; la publicacion de Mobilint no concede derechos adicionales. No se registraron terminos especificos del dataset de entrenamiento (ImageNet-1k/12k) en el onboarding, por lo que conviene revisar los terminos de uso de ImageNet para usos comerciales.
- Caveats para produccion: el artefacto MXQv7 solo se ejecuta en el runtime y hardware soportados por Mobilint (Aries-RB); no es portable a otras GPU sin recompilar desde el checkpoint original. El modelo no incluye cabecera de deteccion ni segmentacion, solo clasificacion. La release check se ejecuto con una toolchain concreta (`2ce0bc8a4676`); cambios de version del compilador pueden alterar ligeramente la precision.

## Enlaces

- Hugging Face (Mobilint): https://huggingface.co/mobilint/resnetaa50d_sw_in12k_ft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/resnetaa50d.sw_in12k_ft_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetaa50d_sw_in12k_ft_in1k
