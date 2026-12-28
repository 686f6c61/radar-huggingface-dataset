# mobilint/spnasnet_100_rmsp_in1k

## Resumen

`mobilint/spnasnet_100_rmsp_in1k` es una conversión y publicación del clasificador de imágenes SPNASNet-100 entrenado con el receta `rmsp_in1k` de la librería `timm` (pytorch-image-models). Lo publica el fabricante de aceleradores mobilint, que distribuye el checkpoint en su formato propietario MXQv7 bajo el directorio `aries-rb/` y acompañado de una verificación de release reproducible. No es un modelo nuevo: es una reempaquetado de un modelo de visión preexistente para su despliegue en el hardware y el toolchain de mobilint.

El modelo resuelve clasificación de imágenes en ImageNet-1k (1000 clases) con una arquitectura de búsqueda neural (NAS) de la familia SPNASNet, de muy bajo coste computacional. El repositorio ocupa 0,0 GB y el fichero MXQ pesa 5.423.722 bytes (unos 5,4 MB), lo que indica una red compacta. La relevancia actual es acotada pero concreta: interesa a quien necesite ejecutar un clasificador de 1000 clases en el runtime de mobilint (modos `single`, `multi`, `global4` y `global8`) con una exactitud top-1 verificada de 0,73826 sobre las 50.000 muestras de validación de ImageNet.

La información disponible es únicamente la ficha de Hugging Face y la model card; no hay paper propio ni dataset de entrenamiento distinto de ImageNet-1k declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPNASNet (red neuronal de arquitectura buscada por NAS, familia Single-Path NAS / spnasnet_100) |
| Parametros totales | no disponible (el fichero MXQ ocupa 5.423.722 bytes, lo que sugiere una red del orden de ~1-2 M de parametros en cuantizacion, sin dato confirmado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen, tamaño no especificado en la informacion disponible) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); no se detalla el esquema de cuantizacion |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); el origen es un checkpoint de `timm` |

Otros datos tecnicos:

| Parametro | Valor |
|---|---|
| Tarea (pipeline) | image-classification |
| Dataset de entrenamiento declarado | imagenet-1k |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de inferencia (compile) | `all` |
| Release check | 1.5.1, run `20261205T111608Z-9c9e15c0`, toolchain `2ce0bc8a4676` |
| SHA-256 | `891ef35edfd335d1f59f95d63b68a0700979a1cfddc9eb7790fd5eab4f62cbfb` |
| Libreria | mobilint |

## Arquitectura y entrenamiento

La arquitectura subyacente es SPNASNet-100, una red convolucional obtenida mediante búsqueda de arquitectura neuronal (Single-Path NAS), pensada para maximizar exactitud con un coste de cómputo y número de parámetros muy reducidos. El sufijo `rmsp_in1k` corresponde a la receta de entrenamiento de `timm` sobre ImageNet-1k con aumentado de datos y regularización propios de esa receta (Random Erasing, Mixup/CutMix según la configuración estándar de `timm` para `in1k`). No se documenta en la información disponible el número exacto de épocas, tokens de entrenamiento (no aplica a visión), tamaño de batch, ni el uso de técnicas de refinamiento posteriores.

La aportación del repositorio no es arquitectónica sino de despliegue: mobilint compila el checkpoint original de `timm` a su formato MXQv7 y verifica la exactitud resultante. El release check reporta una retención del 99,657 % de la exactitud top-1 respecto al modelo de referencia, lo que indica una degradación mínima por la conversión. El fichero resultante de 5.423.722 bytes se puede ejecutar en cuatro modos de paralelismo/agrupación (`single`, `multi`, `global4`, `global8`), orientados a distintos tamaños de lote o dispositivos.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia en los cuatro modos declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución bajo la librería `mobilint` en el runtime `aries-rb`.
- No se documentan capacidades de detección, segmentación, generación de texto, visión-lenguaje, tool calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No se declaran capacidades multilingües ni de audio.

## Casos de uso

- Clasificación de imágenes en el borde (edge): con un fichero MXQ de 5,4 MB y una arquitectura NAS de bajo coste, el modelo es apto para ejecutarse en dispositivos con recursos muy limitados donde no cabe un ResNet-50 o un ViT.
- Filtrado y moderación de contenido en pipelines de ingestión: etiquetar imágenes entrantes con 1000 clases y descartar automáticamente categorías no permitidas antes de almacenarlas.
- Etiquetado previo para datasets de visión: generar etiquetas iniciales a gran escala sobre colecciones de imágenes, que luego se revisan manualmente, aprovechando el throughput alto de una red pequeña.
- Clasificación de producto en catálogos de comercio electrónico: mapear fotografías de producto a categorías gruesas (1000 clases de ImageNet) como primera capa de un sistema de taxonomía más fino.
- Monitorización de flujos de cámara: clasificación por fotograma en aplicaciones de vigilancia o control de procesos industriales donde la latencia importa más que la precisión fina.
- Componente de comparación en pipelines de destilación o búsqueda de arquitecturas: sirve como referencia verificada para contrastar la exactitud de modelos más pequeños o más agresivamente cuantizados.
- Clasificación de imágenes en entornos aislados: el fichero MXQ con SHA-256 publicado y un release check trazable facilitan la auditoría y el despliegue en entornos sin acceso al Hub de `timm`.

## Benchmarks y rendimiento

Datos disponibles del release check 1.5.1 (run `20261205T111608Z-9c9e15c0`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación de ImageNet (50.000 muestras):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0,73826 |
| Retencion de top-1 frente a la referencia | 99,657 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Conjunto de evaluacion | imagenet/val/all-50000 |
| Muestras evaluadas | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput, otras tareas) en la información disponible. Tampoco se proporcionan comparaciones con ResNet-50, MobileNet u otros clasificadores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible. El tamaño del artefacto (5,4 MB) sugiere requisitos muy bajos, compatibles con memoria en el rango de decenas a pocos cientos de MB incluyendo buffers de activación, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. El runtime objetivo es el ecosistema `aries-rb` de mobilint; no se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con A100/H100 vía CUDA.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es propietario y no hay evidencia en la información proporcionada de ejecución en GPUs genéricas.
- Opciones de despliegue: librería `mobilint` (modos `single`, `multi`, `global4`, `global8`). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI; son herramientas orientadas a modelos de lenguaje y no aparecen en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, los clasificadores ImageNet-1k de tamaño reducido habituales son SPNASNet-100 original de `timm` (misma arquitectura, licencia Apache-2.0), MnasNet, MobileNetV2/V3 y EfficientNet-B0; sin embargo, no se aportan datos de parámetros, contexto ni rendimiento de esos modelos en la información proporcionada para construir una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/spnasnet_100_rmsp_in1k | no disponible | no disponible | 0,73826 (50.000 muestras) | Apache-2.0 | MXQv7 |
| timm/spnasnet_100.rmsp_in1k (origen) | no disponible | no disponible | no disponible en la informacion | Apache-2.0 | checkpoint timm |
| Alternativas (MnasNet, MobileNetV3, EfficientNet-B0) | no disponible | no disponible | no disponible | variable | safetensors/ONNX |

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet-1k: no genera texto, no responde preguntas y no detecta objetos ni segmenta. Cualquier uso fuera de clasificación de imagen es inadecuado.
- Formato propietario MXQv7 y librería `mobilint`: existe dependencia del runtime y del hardware `aries-rb`; la portabilidad fuera de ese ecosistema no está documentada en la información disponible.
- Exactitud top-1 de 0,73826: adecuada para una red compacta, pero notablemente inferior a modelos de mayor tamaño; puede ser insuficiente en dominios con clases finas o imágenes fuera de la distribución de ImageNet.
- Sesgos: hereda los sesgos de ImageNet-1k y de la receta de entrenamiento de `timm`; no se documenta ningún análisis de sesgo ni de robustez.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones erróneas con confianza alta sobre clases no representadas en el conjunto de entrenamiento.
- Licencia: Apache-2.0 declarada tanto para el código de `timm` como para la model card del checkpoint. La model card advierte de que no se registró un hallazgo de términos del dataset de entrenamiento (ImageNet-1k), por lo que el uso comercial debe revisarse contra los términos de ImageNet.
- Repositorio con 12 descargas y 0 likes en el momento de la consulta: ecosistema muy poco adoptado, sin comunidad ni soporte documentado fuera del propio autor.
- No hay documentación sobre el tamaño de entrada esperado, normalización, ni sobre cómo interpretar las salidas en cada modo (`single`, `multi`, `global4`, `global8`).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/spnasnet_100_rmsp_in1k
- Modelo de origen en `timm`: https://huggingface.co/timm/spnasnet_100.rmsp_in1k/blob/090f084f490afaed0296b2a37af668b1e2f2b72b/README.md
- Repositorio `timm` (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Directorio de modelos de mobilint (mblt-model-arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/spnasnet_100_rmsp_in1k
