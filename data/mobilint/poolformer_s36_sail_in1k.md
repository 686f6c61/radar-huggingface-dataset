# mobilint/poolformer_s36_sail_in1k

## Resumen

`poolformer_s36_sail_in1k` es un modelo de clasificación de imágenes basado en la arquitectura PoolFormer, publicada por Sea AI Lab (SAIL) y disponible originalmente en la librería `timm` de Hugging Face (checkpoint `timm/poolformer_s36.sail_in1k`). Esta ficha concreta corresponde a la republicación que hace Mobilint del checkpoint en formato MXQv7 para su plataforma de aceleración ARIES-RB, con pipeline `image-classification` y licencia Apache-2.0.

PoolFormer sustituye los bloques de self-attention por operaciones de *average pooling* como token mixer, lo que reduce la complejidad computacional frente a un ViT estándar manteniendo una estructura de red de tipo transformer con conexiones residuales. La variante `s36` corresponde al tamaño más grande de la familia PoolFormer (aproximadamente 31 millones de parámetros) entrenada sobre ImageNet-1k con receta SAIL.

El interés práctico de esta publicación es doble: por un lado, ofrece un checkpoint de clasificación de imágenes con un rendimiento declarado de 0,81152 de top-1 accuracy sobre las 50.000 muestras de validación de ImageNet; por otro, lo empaqueta en un formato propietario de Mobilint (MXQv7) con modos de ejecución específicos, orientado a despliegue en hardware ARIES-RB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PoolFormer (transformer sin self-attention, con average pooling como token mixer) |
| Parametros totales | No disponible en la informacion proporcionada (la variante PoolFormer-S36 de timm ronda los 31 M, dato no confirmado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | No disponible (formato MXQv7 propietario de Mobilint; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); el checkpoint upstream en timm esta en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

PoolFormer es una arquitectura de vision que mantiene el esqueleto de un transformer (bloques con normalizacion, conexiones residuales y un MLP feed-forward) pero reemplaza la self-attention por una operacion de *average pooling* sobre ventanas locales como mecanismo de mezcla de tokens. Esta eleccion reduce el coste computacional y la memoria frente a ViT, y sirve como evidencia empirica de que la self-attention no es imprescindible para obtener buenos resultados en vision. La variante `s36` es la de mayor profundidad y anchura de la familia PoolFormer.

El entrenamiento se realizo sobre ImageNet-1k con la receta SAIL (Sea AI Lab) y el modelo se distribuye a traves de `timm`. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si hubo tecnicas de aumento de datos o regularizacion especificas mas alla de la referencia a ImageNet-1k. La informacion de evaluacion proporcionada corresponde a un *release check* de Mobilint (version 1.5.1, run `20261205T111608Z-9e95bf13`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validacion de ImageNet.

La publicacion de Mobilint incluye el modelo en formato MXQv7 con modos de ejecucion soportados `single`, `multi`, `global4` y `global8`, y un esquema de inferencia `all`. El artefacto pesa 52.253.450 bytes (aproximadamente 0,05 GB) con SHA-256 `f22488d60de5af7e78f72820493b57852cc9b35774fe45bca1ad2e78e96f2da8`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes individuales con un unico *forward pass* (pipeline `image-classification`).
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint (orientados a distintos esquemas de paralelismo o lotes).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, capacidades multilingues ni modo de razonamiento.
- No es un modelo multimodal ni conversacional: su unica salida es una distribucion de probabilidad sobre las clases de ImageNet.

## Casos de uso

- Clasificacion automatica de imagenes en pipelines de vision por computador: el modelo puede etiquetar imagenes en 1.000 categorias de ImageNet como paso previo a un sistema de filtrado o indexado, con un top-1 de 0,81152 sobre el conjunto de validacion.
- Moderacion y triaje de contenido visual: como clasificador generico de objetos y escenas, puede usarse para prefiltrar imagenes antes de un modelo mas especifico o de una revision humana.
- Etiquetado asistido de datasets: generar etiquetas preliminares sobre imagenes no anotadas para acelerar la construccion de conjuntos de datos, revisando despues las predicciones de baja confianza.
- Benchmarking de hardware de inferencia: al estar empaquetado en MXQv7 para ARIES-RB, sirve como carga de referencia para medir latencia y throughput de la plataforma con un modelo de complejidad media.
- Prototipado rapido de aplicaciones de vision: al ser un checkpoint pequeno (repo de 0,1 GB) y con licencia Apache-2.0, es adecuado para pruebas de concepto en clasificacion de imagenes sin coste de licencia.
- Componente de extraccion de caracteristicas: los mapas intermedios de PoolFormer pueden emplearse como backbone congelado para tareas downstream (deteccion, segmentacion, recuperacion de imagenes), aunque esta publicacion concreta solo expone la cabeza de clasificacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,81152 | ImageNet-1k, 50.000 muestras de validacion | Release check 1.5.1 de Mobilint, run `20261205T111608Z-9e95bf13` |
| Retencion de top-1 | 99,6537 % | ImageNet-1k | Retencion respecto al checkpoint de referencia segun el release check |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible. No se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa aproximadamente 0,05 GB (52.253.450 bytes); el checkpoint upstream en timm ronda los 0,1 GB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible. La publicacion esta orientada a la plataforma ARIES-RB de Mobilint, no a GPU de proposito general.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible. Por tamano del modelo (decenas de millones de parametros) es plausible que quepa en GPUs de consumo, pero no hay datos que lo confirmen para este artefacto.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`) con modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poolformer_s36_sail_in1k (esta ficha) | No disponible (variante S36 de PoolFormer) | Imagen, 224x224 (estandar en timm) | Top-1 0,81152 en ImageNet-1k (release check Mobilint) | Apache-2.0 | Hugging Face (Mobilint) y timm |
| poolformer_s24_sail_in1k | No disponible | Imagen | No disponible en esta ficha | Apache-2.0 | timm / Hugging Face |
| poolformer_m36_sail_in1k | No disponible | Imagen | No disponible en esta ficha | Apache-2.0 | timm / Hugging Face |
| ViT-B/16 (referencia) | No disponible en esta ficha | Imagen | No disponible en esta ficha | Apache-2.0 (timm) | timm / Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la familia PoolFormer y a la disponibilidad en timm.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento.
- No dispone de capacidades de texto, dialogo, codigo ni razonamiento; no debe evaluarse como modelo de lenguaje.
- Sesgos conocidos: los derivados del dataset ImageNet-1k (sesgos de representacion de clases, geograficos y culturales), no documentados en la model card.
- Riesgo de alucinacion en el sentido de predicciones erroneas con alta confianza; se recomienda umbral de confianza y revision humana en aplicaciones sensibles.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y esta publicacion no concede derechos adicionales.
- El formato MXQv7 y los modos de ejecucion (`single`, `multi`, `global4`, `global8`) son especificos del runtime de Mobilint; la portabilidad a otros frameworks no esta documentada.
- No se registraron terminos de uso del dataset en el onboarding, segun la propia model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/poolformer_s36_sail_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/poolformer_s36.sail_in1k/blob/a24048f08657fb0800b5cd7a2455933f919f2802/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/poolformer_s36_sail_in1k
