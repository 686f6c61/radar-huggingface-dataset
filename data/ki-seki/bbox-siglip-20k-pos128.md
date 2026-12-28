# Ki-Seki/BBox-SigLIP-20k-pos128

## Resumen

BBox-SigLIP-20k-pos128 es un modelo de codificacion multimodal desarrollado por Ki-Seki, derivado de google/siglip2-base-patch16-naflex mediante ajuste fino. Su proposito es la recuperacion de imagenes (image retrieval) a partir de una caja delimitadora (bounding box) y una descripcion textual, es decir, buscar la imagen que corresponde a una region concreta con un texto asociado. El modelo difiere de BBox-SigLIP-20k en que la tabla de posiciones de texto de SigLIP2 se ha estirado de 64 a 128 posiciones mediante interpolacion, de modo que una descripcion puede ocupar hasta 128 tokens.

Con 376.744.450 parametros y un repositorio de 1,5 GB, se distribuye en safetensors bajo licencia Apache-2.0. Su relevancia practica radica en que permite consultas combinadas de caja y texto con descripciones mas largas que la variante original, manteniendo un rendimiento cercano: 0,526 de nDCG@10 medio en las tres galerias de prueba, frente a 0,534 de la variante de 64 posiciones y 0,513 de la variante que serializa caja y descripcion como un unico JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (ViT base con patch16 y resolucion naflex, con cabezal de proyeccion texto-imagen y soporte de bounding boxes) |
| Parametros totales | 376.744.450 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 tokens de texto (tabla de posiciones interpolada de 64 a 128); hasta 1024 patches de imagen segun el ejemplo de uso (`max_num_patches=1024`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el autor no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-naflex, un encoder multimodal de tipo ViT en su rama de imagen y un encoder de texto, con objetivo de contraste texto-imagen al estilo SigLIP. Sobre esa base, Ki-Seki anade un codificador de cajas delimitadoras que permite codificar consultas compuestas por una caja (coordenadas x1, y1, x2, y2 expresadas en milesimas del ancho y alto de la imagen) y un texto descriptivo, produciendo un embedding de consulta comparable con los embeddings de imagen.

La innovacion concreta respecto a las variantes hermanas es la interpolacion de la tabla de posiciones de texto de SigLIP2 de 64 a 128 posiciones. El proceso de ajuste fino consta de 20.000 pasos de entrenamiento, segun se indica en la model card. No se especifican la composicion del dataset, el numero de tokens de entrenamiento ni el uso de RLHF o DPO; esa informacion no esta disponible. Adicionalmente, el modelo declara `custom_code`, por lo que requiere `trust_remote_code=True` al cargarse con Transformers.

## Capacidades

- Recuperacion de imagenes a partir de una caja delimitadora y una descripcion textual combinadas (image retrieval y text-to-image retrieval).
- Codificacion de consultas con `encode_queries` (texto mas cajas) y codificacion de imagenes con `encode_images` para calcular puntuaciones por producto escalar.
- Extraccion de features de imagen (pipeline `image-feature-extraction`).
- Descripciones de hasta 128 tokens de longitud, frente a los 64 de la variante BBox-SigLIP-20k.
- Procesamiento de imagenes con hasta 1024 patches mediante el procesador (resolucion naflex).
- Generacion de texto o razonamiento: no disponible; el modelo es exclusivamente de representacion/recuperacion.

## Casos de uso

- Busqueda de productos por region: el usuario selecciona una caja en una imagen y escribe una descripcion; el modelo devuelve la imagen o productos correspondientes de un catalogo, usando `encode_queries` con las coordenadas en milesimas y descripciones de hasta 128 tokens.
- Anotacion y cotejo de datasets de imagen: dado un conjunto de imagenes anotadas con cajas, recuperar las imagenes que coinciden con una region descrita, para depuracion o ampliacion de datasets.
- Recuperacion visual en archivos documentales: localizar paginas o recortes que contienen una figura concreta descrita por texto y localizada en una caja.
- Sistemas de recomendacion visual basados en regiones: generar embeddings de region descrita y comparar contra un indice de embeddings de imagen precalculados.
- Analisis de contenido audiovisual: dado un fotograma y una caja de un objeto, recuperar fotogramas similares en una galeria con descripciones largas (hasta 128 tokens).
- Evaluacion de modelos de grounding: emplear las puntuaciones de consulta caja-texto contra imagenes como metrica auxiliar en tareas de localizacion.
- Indexado de imagenes medicas o tecnicas: recuperar imagenes donde una region concreta coincide con una descripcion textual, siempre que el dominio este alineado con los datos de entrenamiento no documentados.

## Benchmarks y rendimiento

Datos publicados en la model card (nDCG@10 medio sobre tres galerias de prueba, con 20.000 pasos de entrenamiento):

| Variante | Codificacion de consulta | nDCG@10 medio |
|---|---|---:|
| BBox-SigLIP-20k-json | Caja y descripcion como un unico texto JSON, 128 posiciones | 0,513 |
| BBox-SigLIP-20k-pos128 | Encoder de cajas, 128 posiciones | 0,526 |
| BBox-SigLIP-20k | Encoder de cajas, 64 posiciones | 0,534 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia: 376,7 millones de parametros; en float16 o bfloat16 el peso de los parametros ronda los 0,75 GB, y el repositorio completo ocupa 1,5 GB. Con overhead de activaciones y procesador, una GPU con 2-4 GB de VRAM resulta suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante, RTX 4090, series 20xx); en datacenter, A100 o H100 sobran para esta carga.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM, aunque la VRAM exacta no esta documentada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` segun el ejemplo; el autor no documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | nDCG@10 (tres galerias) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| BBox-SigLIP-20k-pos128 (este modelo) | 376.744.450 | 128 tokens | 0,526 | Apache-2.0 | Hugging Face |
| BBox-SigLIP-20k | no disponible (mismo base) | 64 tokens | 0,534 | Apache-2.0 | Hugging Face |
| BBox-SigLIP-20k-json | no disponible (mismo base) | 128 tokens | 0,513 | Apache-2.0 | Hugging Face |

Los tres modelos comparten base google/siglip2-base-patch16-naflex y el mismo presupuesto de 20.000 pasos; la diferencia es la codificacion de la consulta y la longitud de la tabla de posiciones de texto. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo no genera texto, por lo que el riesgo se traslada a falsos positivos en la recuperacion de imagenes; no se documenta una calibracion de puntuaciones.
- Sesgos: no hay informacion sobre la composicion del dataset de ajuste, por lo que no se pueden evaluar sesgos de dominio, idioma o demografia.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- Longitud de contexto: aunque se amplia a 128 tokens, la ampliacion se obtiene por interpolacion de la tabla de posiciones original de 64, lo que puede degradar la calidad en textos cercanos al limite.
- Formato de cajas: las coordenadas deben expresarse en milesimas del ancho y alto de la imagen; un formato incorrecto invalida la consulta.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo parte de SigLIP2 y el autor no detalla condiciones adicionales de redistribucion.
- `custom_code` y `trust_remote_code=True`: obliga a revisar el codigo remoto antes de ejecutarlo en produccion.
- Adopcion: 39 descargas y 0 likes en el Hub; el modelo es muy reciente (creado el 22 de diciembre de 2026) y no cuenta con validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-pos128
- Variante original de 64 posiciones: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k
- Variante con consulta JSON: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-json
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Codigo, entrenamiento y evaluacion: https://github.com/Ki-Seki/bbox-siglip
