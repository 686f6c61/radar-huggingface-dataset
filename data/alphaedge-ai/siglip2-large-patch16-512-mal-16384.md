# alphaedge-ai/siglip2-large-patch16-512-mal-16384

## Resumen

`siglip2-large-patch16-512-mal-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512`, adaptada especificamente al malayalam mediante reduccion del vocabulario de 256.000 a 16.384 tokens. Lo publica `alphaedge-ai` bajo licencia Apache 2.0 y se distribuye en formato safetensors con la libreria `sentence-transformers`, con pipeline `zero-shot-image-classification`.

El modelo conserva la arquitectura SigLIP 2 (encoder de vision y texto con perdida sigmoidea) pero elimina el 93,60% de los tokens del vocabulario que no son relevantes para el malayalam, lo que reduce el numero de parametros un 27,81% (de 882.313.218 a 636.946.434) y el tamano del repositorio a 2,5 GB. El objetivo es desplegar clasificacion de imagenes zero-shot y busqueda imagen-texto en malayalam con una huella de memoria mucho menor que el modelo original.

Es relevante ahora porque el recorte de vocabulario es una tecnica emergente para abaratar el despliegue de modelos multimodales en idiomas de bajos recursos, y este modelo sirve como caso practico de hasta que punto se puede comprimir un SigLIP 2 sin perder la funcionalidad de alineamiento imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer dual con perdida sigmoidea) |
| Parametros totales | 636.946.434 (modelo recortado); 882.313.218 en el original |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el original usa parches de 16x16 a 512 px; longitud de secuencia de texto no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | malayalam (`ml`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`: un encoder de vision ViT con parches de 16x16 a resolucion 512 y un encoder de texto, entrenados con una funcion de perdida sigmoidea en lugar de softmax contrastivo. El modelo base fue entrenado por Google con tecnicas de comprension semantica, localizacion y caracteristicas densas descritas en el paper de SigLIP 2 (arXiv:2502.14786).

Sobre esa base, el autor aplico la tecnica de *trimming* descrita en el blog de Hugging Face: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente usados en malayalam, se recorto el vocabulario de 256.000 a 16.384 tokens y se reajustaron las matrices de embedding y proyeccion del encoder de texto. No se indica si hubo reentrenamiento posterior ni cuantos pasos de ajuste se realizaron; el modelo card solo afirma que "deberia comportarse de forma similar al original" con una huella de memoria mucho menor.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en malayalam.
- Similitud imagen-texto y generacion de embeddings multimodales (via `SentenceTransformer`).
- Recuperacion y busqueda semantica imagen-texto en malayalam.
- Alineamiento vision-lenguaje heredado de SigLIP 2 (localizacion y caracteristicas densas, segun el paper base).
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al malayalam; el recorte de vocabulario degrada el rendimiento en otros idiomas.

## Casos de uso

- Clasificacion automatica de imagenes en malayalam: usar `pipeline(task="zero-shot-image-classification")` con etiquetas candidatas escritas en malayalam para etiquetar fotos de producto, documentos o contenido de redes sociales sin entrenar un clasificador especifico.
- Busqueda visual en catalogo en malayalam: indexar embeddings de imagenes con `SentenceTransformer.encode` y consultar con descripciones de texto en malayalam para recuperar productos o articulos relevantes.
- Moderacion de contenido multimodal: comparar imagenes subidas por usuarios con etiquetas de texto en malayalam para detectar contenido no permitido en plataformas locales.
- Organizacion de archivos y galerias: generar embeddings de imagenes y agruparlas por similitud con descripciones en malayalam para etiquetado automatico de archivos.
- Accesibilidad y descripcion de imagenes: alinear imagenes con frases en malayalam para sistemas que sugieren descripciones o etiquetas a usuarios malayalam-parlantes.
- Despliegue en entornos con recursos limitados: al ser un 27,81% mas pequeno que el SigLIP 2 large original, cabe en GPUs de consumo y reduce el coste de servir un codificador multimodal en produccion.
- Investigacion sobre trimming de vocabulario: servir como referencia reproducible para evaluar la perdida de rendimiento al recortar vocabularios en modelos vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card solo reporta estadisticas de tamano (vocabulario 256.000 -> 16.384 tokens, reduccion del 93,60%; parametros 882.313.218 -> 636.946.434, reduccion del 27,81%) y no incluye metricas de exactitud, recall ni comparaciones numericas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en fp16/bf16 para los 636.946.434 parametros (el repositorio ocupa 2,5 GB en safetensors); en cuantizacion de 8 bits rondaria 1,3-1,5 GB y en 4 bits unos 0,7-0,9 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y el modelo no satura ninguna de ellas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embedding como TGI o vLLM (no se confirma soporte explicito en la informacion disponible). No hay GGUF publicado para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / resolucion |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-mal-16384` | 636.946.434 | 16.384 | malayalam | apache-2.0 | parches 16x16 a 512 px |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | multilingue | apache-2.0 | parches 16x16 a 512 px |
| Otros SigLIP 2 trimmed para idiomas concretos | no disponible | no disponible | segun idioma | apache-2.0 (segun familia) | no disponible |

La comparativa principal es frente al modelo base: el recortado reduce parametros un 27,81% y vocabulario un 93,60%, a cambio de perder cobertura multilingue y quedarse solo en malayalam. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en malayalam, por lo que el rendimiento en otros idiomas puede degradarse severamente; no debe usarse como modelo multilingue general.
- No hay benchmarks publicados que confirmen que el rendimiento en malayalam sea equivalente al del modelo original; el model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas erroneas con alta confianza si las etiquetas candidatas no cubren bien el dominio.
- Sesgos: heredados del modelo base SigLIP 2 y de los 200.000 textos usados para minar el vocabulario (`lbourdois/fineweb-2-trimming`); no se documentan analisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base y del dataset de minado.
- Caveat de produccion: el modelo solo genera embeddings y puntuaciones de similitud; no produce texto, por lo que no sirve para tareas generativas ni de razonamiento.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita su despliegue en entornos sin GPU o con `llama.cpp`/`Ollama`.
- El modelo tiene 35 descargas y 0 likes en el Hub, sin validacion comunitaria ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mal-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
