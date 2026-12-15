# alphaedge-ai/siglip2-large-patch16-512-kor-16384

## Resumen

`alphaedge-ai/siglip2-large-patch16-512-kor-16384` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-large-patch16-512`, especializada en coreano mediante reduccion del vocabulario de 256.000 a 16.384 tokens. Lo publica el usuario `alphaedge-ai` y se distribuye bajo licencia Apache 2.0 con pesos en safetensors para las librerias `sentence-transformers` y `transformers`.

El modelo resuelve un problema de eficiencia: el SigLIP 2 original tiene 882.313.218 parametros y un vocabulario muy amplio que encarece memoria y almacenamiento. Al eliminar los tokens poco relevantes para el coreano, el checkpoint baja a 636.946.434 parametros (un 27,81% menos) y el repositorio ocupa 2,5 GB, manteniendo el pipeline de clasificacion zero-shot de imagenes y la similitud texto-imagen.

Es relevante porque permite desplegar un encoder SigLIP 2 de calidad en entornos con restricciones de memoria para aplicaciones en coreano, aunque a costa de perder cobertura multilingue. Su uso previsto es la clasificacion zero-shot de imagenes y la recuperacion o comparacion texto-imagen en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje basado en transformer, patch 16, resolucion 512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-large-patch16-512`, un encoder vision-lenguaje de la familia SigLIP 2 con parches de 16x16 y entrada de imagen a 512 pixeles. SigLIP 2 combina un encoder de vision y un encoder de texto entrenados con una funcion de perdida sigmoidea sobre pares imagen-texto, lo que produce representaciones alineadas utiles para clasificacion zero-shot y similitud multimodal.

La modificacion aplicada es el metodo de trimming: se reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens (un 93,60% menos) seleccionando los tokens relevantes para el coreano a partir de un proceso de minado sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Como consecuencia, la matriz de embeddings del encoder de texto se recorta y el numero total de parametros cae un 27,81%. No se documenta un reentrenamiento completo ni datos sobre RLHF; el modelo es una adaptacion por recorte del checkpoint base.

## Capacidades

- Clasificacion zero-shot de imagenes con etiquetas candidatas en coreano.
- Generacion de embeddings de imagen y de texto para calcular similitud texto-imagen.
- Recuperacion y ranking multimodal (busqueda de imagenes por descripcion en coreano y viceversa).
- Soporte nativo en `transformers` mediante el pipeline `zero-shot-image-classification`.
- Soporte en `sentence-transformers` con los metodos `encode` y `similarity`.
- Capacidad multilingue limitada: el recorte de vocabulario degrada el rendimiento fuera del coreano.
- No es un modelo generativo: no produce texto, codigo ni razonamiento conversacional.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en coreano: etiquetar productos, fotos o contenidos con categorias definidas en coreano sin entrenamiento especifico, usando el pipeline zero-shot.
- Moderacion de contenido visual: comparar imagenes contra una lista de etiquetas candidatas en coreano para detectar categorias sensibles en plataformas coreanas.
- Busqueda multimodal en comercio electronico: indexar imagenes de catalogo con embeddings y recuperarlas a partir de consultas de texto en coreano.
- Organizacion de archivos fotograficos: agrupar y etiquetar imagenes por similitud con descripciones textuales en coreano.
- Filtrado de datasets: usar la similitud texto-imagen para depurar pares imagen-texto en corpus coreanos antes de entrenar otros modelos.
- Sistemas de recomendacion visual: calcular afinidad entre imagenes y descripciones de usuario en coreano para ranking de contenido.
- Prototipado rapido en entornos con poca memoria: al ocupar un 27,81% menos que el original, es adecuado para pruebas en GPUs de gama media o en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo recortado deberia comportarse de forma similar al original, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 a 3 GB en precision completa (fp32/fp16 segun el checkpoint) para los 636.946.434 parametros; el repositorio pesa 2,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y previsiblemente en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-kor-16384 | 636.946.434 | 16.384 | coreano | apache-2.0 | Version recortada, 27,81% mas pequena |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | multilingue | no disponible en la informacion | Modelo base original |
| Otros recortes de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en coreano, por lo que el rendimiento fuera de ese idioma puede degradarse notablemente.
- No es un modelo generativo: no sirve para tareas de texto libre, codigo, matematicas ni conversacion.
- Riesgo de alucinacion en el sentido de etiquetas mal asignadas en clasificacion zero-shot cuando las etiquetas candidatas no se ajustan al dominio de la imagen.
- No se han publicado cifras de evaluacion que confirmen el rendimiento tras el recorte; la afirmacion de que "deberia rendir de forma similar" no esta respaldada con datos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/siglip2-large-patch16-512`, cuyo detalle de licencia no aparece en la informacion proporcionada.
- El modelo tiene pocas descargas (24) y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se documentan sesgos especificos; al derivar de un encoder entrenado con datos web, es esperable heredar sesgos del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-kor-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
