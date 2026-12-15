# mobilint/gmlp_s16_224_ra3_in1k

## Resumen

`gmlp_s16_224_ra3_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura gMLP (MLP con compuertas), originalmente publicado en la libreria `timm` (PyTorch Image Models) de Hugging Face y reempaquetado por Mobilint para su despliegue en su toolchain propietaria y en sus aceleradores Aries. El modelo trabaja sobre recortes de 224x224 pixeles con parches de 16x16 (de ahi "s16_224") y fue entrenado sobre ImageNet-1k con la receta de aumento de datos y regularizacion `ra3` (RandAugment 3).

El paquete distribuido por Mobilint contiene un unico fichero en formato MXQv7 de 29.299.384 bytes (aproximadamente 29 MB), lo que corresponde a un checkpoint cuantizado y compilado para inferencia, no a los pesos originales en punto flotante. Segun la model card, el modelo alcanza un 79,582 % de top-1 accuracy sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,917 % respecto al modelo de referencia.

Es relevante porque muestra el patron habitual de publicacion de checkpoints optimizados para hardware especifico: el modelo original es abierto (Apache-2.0) y reproducible via `timm`, pero esta variante solo es directamente ejecutable con la libreria `mobilint` y sus modos de compilacion (`single`, `multi`, `global4`, `global8`). Para un desarrollador que quiera clasificacion de imagenes en produccion sobre aceleradores Aries, es un artefacto listo para usar; para cualquier otro entorno, conviene acudir al checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gMLP (MLP con compuertas, familia MLP-Mixer), variante s16_224 |
| Parametros totales | no disponible (el artefacto MXQv7 pesa 29.299.384 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 con parches de 16x16) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (29.299.384 bytes); SHA-256 `9549ad7ef7a2ae91bea3ea98a5bbbba7a93f24b05a3242fc36795f6a684c5cd9` |

## Arquitectura y entrenamiento

gMLP es una arquitectura de vision sin atencion: sustituye los bloques transformer por bloques MLP con una unidad de compuerta espacial (spatial gating unit) que modula las activaciones a lo largo de la dimension espacial. En la variante `s16_224`, la imagen de entrada de 224x224 se divide en parches de 16x16 (14x14 = 196 tokens) que se proyectan y procesan mediante bloques gMLP apilados. La familia gMLP fue propuesta en el paper "Pay Attention to MLPs" (Liu et al., 2021) como alternativa a ViT con coste cuadratico menor en secuencias largas.

El entrenamiento se realizo sobre ImageNet-1k con la receta `ra3_in1k` de `timm`, que combina RandAugment con magnitud 3, mezcla de datos y regularizacion estandar de la libreria. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo fases de ajuste fino adicionales; solo indica "Training data per model card: imagenet-1k". El artefacto publicado por Mobilint es el resultado de compilar el checkpoint de `timm` con su toolchain (hash `2ce0bc8a4676`, release 1.5.1) y el esquema de inferencia `all`, generando los modos `single`, `multi`, `global4` y `global8` para distintos niveles de paralelismo en el acelerador.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k sobre recortes de 224x224 pixeles.
- Extraccion de caracteristicas visuales intermedias (representaciones de los bloques gMLP), util como backbone congelado.
- Inferencia compilada para aceleradores Aries de Mobilint en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de pensamiento: es un clasificador de imagenes puro.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Aries: el artefacto MXQv7 esta compilado para los modos `single`, `multi`, `global4` y `global8`, por lo que puede desplegarse directamente en el toolchain de Mobilint sin conversion adicional y con un unico fichero de 29 MB.
- Etiquetado automatico de catalogos de producto: con un top-1 del 79,6 % en ImageNet-1k, el modelo sirve para preetiquetar imagenes de e-commerce en las 1.000 clases cubiertas y derivar despues un ajuste fino sobre las clases propias del negocio.
- Filtrado y moderacion de contenido visual: como clasificador rapido de primera etapa en pipelines donde se descartan imagenes irrelevantes antes de pasar a un modelo mas costoso.
- Backbone congelado para transfer learning: al ser un gMLP sin atencion, el coste de extraccion de caracteristicas es bajo y las representaciones intermedias pueden alimentar cabezales lineales o clasificadores ligeros en dominios especificos.
- Prototipado de modelos de vision sin atencion: util para investigadores que quieran comparar gMLP frente a ViT o MLP-Mixer en tareas de clasificacion con un checkpoint ya validado y con accuracy publicado.
- Benchmark de rendimiento de hardware: el artefacto incluye metricas de release check (top-1 0,79582 sobre 50.000 muestras), por lo que sirve como referencia reproducible para medir latencia y throughput de los aceleradores Aries en los cuatro modos soportados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,79582 (79,582 %) | `imagenet/imagenet-top1@1` |
| ImageNet-1k (val, 50.000 muestras) | Retencion top-1 | 99,917 % | respecto al modelo de referencia |

Datos de la release check 1.5.1, run `20261205T111608Z-f038675a`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El artefacto pesa 29,3 MB, por lo que el peso en memoria es reducido; el consumo real depende del runtime de Mobilint y del modo de compilacion elegido.
- GPU recomendadas: el artefacto esta compilado para aceleradores Aries de Mobilint; no se indica compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU consumer: no disponible; la model card no documenta ejecucion sobre GPU de consumo.
- Opciones de despliegue: libreria `mobilint` (library_name declarado) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/gmlp_s16_224_ra3_in1k` | gMLP s16_224 | no disponible (artefacto 29,3 MB) | 224x224, parches 16x16 | 79,582 % | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/gmlp_s16_224.ra3_in1k` | gMLP s16_224 | no disponible en la informacion | 224x224, parches 16x16 | no disponible en la informacion | Apache-2.0 | Hugging Face, pesos `timm` |
| ViT-S/16 (referencia de la familia) | Transformer de vision | no disponible en la informacion | 224x224, parches 16x16 | no disponible en la informacion | Apache-2.0 (timm) | Hugging Face, `timm` |
| MLP-Mixer-B/16 (referencia de la familia) | MLP-Mixer | no disponible en la informacion | 224x224, parches 16x16 | no disponible en la informacion | Apache-2.0 (timm) | Hugging Face, `timm` |

La comparativa se limita a la familia de referencia porque la model card no incluye resultados de modelos alternativos. El checkpoint original de `timm` es el equivalente directo en punto flotante; esta variante de Mobilint es el mismo modelo recompilado para su toolchain.

## Limitaciones y advertencias

- El artefacto esta en formato MXQv7 y depende de la libreria `mobilint` y del toolchain asociado; no es un checkpoint portable a PyTorch, ONNX Runtime o TensorFlow sin conversion.
- La model card no documenta sesgos especificos, pero al entrenarse solo sobre ImageNet-1k hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geograficos y culturales en las anotaciones).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de dominio; no se documenta calibracion de probabilidades.
- El modelo solo reconoce las 1.000 clases de ImageNet-1k; cualquier uso en otro dominio requiere ajuste fino o un cabezal nuevo.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que "the upstream license remains applicable; publication grants no additional rights" y que no se registro un finding de terminos del dataset de entrenamiento (ImageNet-1k), por lo que conviene revisar los terminos de uso de ImageNet antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-15; es un artefacto reciente sin validacion externa documentada.
- No se documenta soporte multilingue ni de texto: es exclusivamente un clasificador de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gmlp_s16_224_ra3_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/gmlp_s16_224.ra3_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gmlp_s16_224_ra3_in1k
