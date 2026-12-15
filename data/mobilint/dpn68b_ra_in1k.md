# mobilint/dpn68b_ra_in1k

## Resumen

`mobilint/dpn68b_ra_in1k` es un paquete de despliegue del clasificador de imagenes DPN-68b entrenado con el esquema de aumento de datos RandAugment sobre ImageNet-1k (el checkpoint original es `timm/dpn68b.ra_in1k`, de la coleccion `pytorch-image-models` de Hugging Face). Lo publica la empresa Mobilint y no contiene pesos en formato PyTorch, sino un artefacto compilado propietario denominado MXQ (version MXQv7) destinado a su runtime y a su hardware de aceleracion Aries-RB.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet. Su relevancia practica no esta en la arquitectura en si, sino en que permite ejecutar un backbone DPN (Dual Path Network) ya compilado sobre el stack de Mobilint con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), lo que facilita evaluar el rendimiento del acelerador sin necesidad de recompilar el grafo.

El paquete reporta una precision top-1 de 0,78944 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,49 % respecto al modelo de referencia, y ocupa aproximadamente 74,5 MB (0,1 GB de repositorio). La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPN (Dual Path Network), variante 68b con entrenamiento RandAugment (`ra_in1k`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (artefacto precompilado MXQv7; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7), 74.538.756 bytes; SHA-256 `84db6c7df4af98ae43a609185ad495d6e464527b1bdb37c5b0bb8ab164ce711d` |
| Libreria | `mobilint` |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia | `all` |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

DPN (Dual Path Network) es una familia de redes convolucionales que combina la agregacion por caminos multiples de ResNeXt con la reutilizacion de caracteristicas de DenseNet: cada bloque bifurca la senal en una rama de convolucion densa y una rama residual, y fusiona ambas salidas. La variante 68b corresponde a una profundidad de 68 capas en la configuracion "b" de ancho. El sufijo `ra_in1k` indica que el checkpoint se entreno sobre ImageNet-1k con RandAugment como politica de aumento de datos, dentro del recetario de entrenamiento de `timm`.

No se dispone de informacion detallada sobre el numero de tokens o imagenes vistas, la composicion exacta del dataset mas alla de ImageNet-1k, ni sobre si se aplico destilacion, recorte de canales o ajuste fino posterior. El paquete publicado por Mobilint no incluye los pesos originales en safetensors ni en GGUF: contiene unicamente el grafo compilado MXQv7 generado por su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-42cdfacd`), con el esquema de inferencia configurado en `all`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales si el runtime expone la salida de la capa previa al clasificador (no documentado en la model card).
- Ejecucion en cuatro modos de compilacion: `single`, `multi`, `global4` y `global8`, orientados a distintos grados de paralelismo o reparto de carga en el acelerador Aries-RB.
- Inferencia precompilada sin necesidad de recompilar el grafo en el dispositivo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de vision-lenguaje: es un clasificador de imagen puro.

## Casos de uso

- Clasificacion de imagenes en el borde: el artefacto MXQ de 74,5 MB cabe en memoria de un acelerador Aries-RB y permite etiquetar fotogramas o imagenes en dispositivos con recursos limitados, sin dependencia de un framework de deep learning completo en produccion.
- Filtrado previo en pipelines de vision: usar el modelo como primera etapa para descartar o enrutar imagenes por clase antes de pasar a modelos mas costosos (deteccion, segmentacion, OCR), reduciendo el computo total.
- Verificacion de calidad de datos: clasificar grandes lotes de imagenes de un dataset interno y detectar clases mal etiquetadas o fuera de distribucion comparando la prediccion con la etiqueta declarada.
- Benchmarking de hardware: los cuatro modos (`single`, `multi`, `global4`, `global8`) permiten medir throughput y latencia del acelerador Aries-RB con una carga de referencia reproducible (ImageNet top-1 = 0,78944) y comparar configuraciones de despliegue.
- Moderacion de contenido basica: clasificacion en clases de ImageNet para senalar categorias sensibles en un flujo de subida de imagenes, como filtro preliminar que despues revisa un modelo especifico.
- Clasificacion de producto en catalogo: asignar categorias visuales a imagenes de inventario o e-commerce cuando las clases de interes se mapean razonablemente a las 1.000 clases de ImageNet.
- Sistema de recuperacion visual: usar el modelo como extractor de embeddings para busqueda por similitud si el runtime permite acceder a la representacion intermedia (requiere verificacion en el SDK de Mobilint).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,78944 | 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-42cdfacd` |
| ImageNet-1k | Retencion top-1 | 99,49 % | 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de top-5, throughput, latencia ni comparativas con otros modelos. La evaluacion se realizo con el protocolo `imagenet/imagenet-top1@1` sobre el conjunto `imagenet/val/all-50000`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto pesa 74,5 MB, por lo que la huella en memoria del acelerador sera del orden de decenas de MB mas las activaciones, que dependen de la resolucion de entrada (no documentada).
- GPU recomendadas: el paquete esta compilado para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU NVIDIA, AMD ni Apple.
- GPU de consumo: no disponible; no hay constancia de que el artefacto MXQv7 pueda ejecutarse en RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: runtime y libreria `mobilint` sobre hardware Aries-RB. No se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/dpn68b_ra_in1k | no disponible | imagen (resolucion no disponible) | 0,78944 (segun release check) | Apache-2.0 | MXQv7 | Hugging Face, runtime Mobilint |
| timm/dpn68b.ra_in1k | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | safetensors / PyTorch | Hugging Face, timm |
| Otras variantes DPN de timm (dpn68, dpn92, dpn107) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | safetensors / PyTorch | Hugging Face, timm |

La comparativa se limita al modelo upstream de `timm` y a otras variantes de la misma familia, ya que no se han proporcionado datos de benchmarks de alternativas. La diferencia clave frente a `timm/dpn68b.ra_in1k` es el formato: el paquete de Mobilint esta compilado para su acelerador y no es portable a otros runtimes sin recompilacion.

## Limitaciones y advertencias

- El artefacto es un grafo compilado MXQv7 para el acelerador Aries-RB; no es un checkpoint PyTorch reutilizable ni convertible directamente con herramientas estandar como `optimum` o `llama.cpp`.
- La model card no documenta la resolucion de entrada, el preprocesado exacto (media, desviacion, recorte) ni el mapeo de indices a nombres de clase; es necesario consultar el codigo de `timm` para reproducir la evaluacion.
- La precision top-1 reportada (0,78944) procede de un release check interno de Mobilint y no de una evaluacion independiente; no se aporta top-5 ni intervalo de confianza.
- La retencion del 99,49 % indica una perdida pequena pero no nula respecto al modelo de referencia tras la compilacion.
- El modelo solo reconoce las 1.000 clases de ImageNet-1k; cualquier uso en dominios fuera de esa taxonomia requiere reentrenamiento o modelos adicionales.
- No se documentan sesgos especificos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geograficos y culturales en las anotaciones).
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicacion no concede derechos adicionales sobre el codigo de `timm` y que no se registraron terminos de dataset en el onboarding; conviene revisar las condiciones de ImageNet-1k para uso comercial.
- No hay informacion sobre cuantizacion, por lo que no se puede estimar el impacto de precision reducida en la exactitud.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dpn68b_ra_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/dpn68b.ra_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dpn68b_ra_in1k
