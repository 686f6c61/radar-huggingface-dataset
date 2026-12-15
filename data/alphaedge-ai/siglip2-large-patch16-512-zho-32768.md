# alphaedge-ai/siglip2-large-patch16-512-zho-32768

## Resumen

`siglip2-large-patch16-512-zho-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo aplica la tecnica de trimming de vocabulario para reducir el tokenizador de 256.000 a 32.768 tokens, especializandolo para chino (`zh`). El resultado es un modelo un 25,91 % mas pequeno en numero de parametros (653.723.650 frente a 882.313.218) y con un repo de 2,6 GB.

El modelo mantiene la tarea original de SigLIP 2: clasificacion de imagenes zero-shot y calculo de similitud imagen-texto mediante embeddings. Al eliminar los tokens poco frecuentes en chino, se reduce la huella de memoria del tokenizador y de la matriz de embeddings, a costa de perder cobertura en otros idiomas. Es relevante para despliegues en produccion donde se necesita un codificador multimodal compacto y especializado en un unico idioma, con licencia Apache 2.0.

La arquitectura subyacente es SigLIP 2 (vision-language encoder con atencion SigLIP), con patch size 16 y resolucion de 512. La ficha se centra en el uso como modelo de embeddings y clasificacion zero-shot, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch 16, resolucion 512) |
| Parametros totales | 653.723.650 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base figura como `base_model:quantized` pero no se detalla el esquema) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | zero-shot-image-classification |
| Libreria | sentence-transformers |
| Vocabulario | 32.768 tokens (original: 256.000) |
| Tamano del repo | 2,6 GB |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo es un SigLIP 2 de la familia `large` con patch size 16 y resolucion de entrada 512, tal como indica su nombre. SigLIP 2 es un codificador vision-lenguaje que sustituye la perdida contrastiva clasica por una perdida sigmoide, lo que permite entrenar con pares imagen-texto de forma mas eficiente y mejora la comprension semantica, la localizacion y las caracteristicas densas segun el paper de referencia (arXiv:2502.14786).

El proceso de trimming consiste en reducir el vocabulario del tokenizador eliminando los tokens menos frecuentes en chino, minados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Esto reduce la matriz de embeddings y, por tanto, el numero total de parametros en un 25,91 %. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original de SigLIP 2 ni si hubo etapas de RLHF o DPO, ya que el modelo es un derivado recortado del base y no se reentrena desde cero.

## Capacidades

- Clasificacion de imagenes zero-shot: dado un conjunto de etiquetas candidatas en chino, devuelve la probabilidad de cada etiqueta para una imagen.
- Calculo de similitud imagen-texto: genera embeddings de imagen y de texto y permite compararlos mediante similitud coseno.
- Recuperacion multimodal (image-text retrieval) en chino.
- Codificacion de imagenes a resolucion 512 con patch size 16.
- No es un modelo generativo: no produce texto libre ni admite tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al chino tras el trimming; el rendimiento en otros idiomas puede degradarse.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en chino: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en chino para etiquetar productos sin entrenamiento adicional, aprovechando el vocabulario especializado.
- Moderacion de contenido visual: comparar imagenes con descripciones textuales en chino para detectar contenido no deseado mediante similitud de embeddings.
- Busqueda multimodal en chino: indexar imagenes con embeddings y recuperarlas a partir de consultas textuales en chino usando `SentenceTransformer.similarity`.
- Organizacion de bibliotecas de imagenes: agrupar imagenes por similitud semantica con etiquetas en chino, reduciendo el coste de memoria frente al modelo original gracias al vocabulario recortado.
- Sistemas de recomendacion visual: calcular afinidad entre imagenes y descripciones de producto en chino para ranking de resultados.
- Clasificacion de imagenes medicas o industriales con etiquetas en chino: el modelo puede servir como base zero-shot para prototipos rapidos sin reentrenamiento, siempre que el dominio este cubierto por el vocabulario chino.
- Deteccion de duplicados y near-duplicates en repositorios de imagenes: usar los embeddings de imagen para calcular similitud entre elementos y deduplicar colecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 653.723.650 parametros; en precision completa (fp32) requeriria aproximadamente 2,6 GB de pesos, y en fp16/bf16 alrededor de 1,3 GB. El repo ocupa 2,6 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; GPU de gama consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para lotes grandes o resolucion 512, se recomienda RTX 4090 o GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y potencialmente `vLLM` o `TGI` no estan confirmados para este modelo de embeddings; `llama.cpp`/`Ollama` no aplican al no ser un modelo GGUF de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-zho-32768` | 653.723.650 | 32.768 | zh | Apache 2.0 | Version recortada para chino |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | Multilingue | Apache 2.0 | Modelo base original |
| `google/siglip2-base-patch16-512` | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Variante base de la familia SigLIP 2 |
| `google/siglip2-so400m-patch14-384` | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Variante SO400M de SigLIP 2 |

La comparativa se limita a variantes de la familia SigLIP 2; no se dispone de datos de rendimiento para comparar con alternativas como CLIP o SigLIP 1 en la informacion proporcionada.

## Limitaciones y advertencias

- El trimming elimina tokens no frecuentes en chino, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Al ser un modelo derivado del base, puede heredar sesgos presentes en los datos de entrenamiento de SigLIP 2; no se detallan sesgos especificos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza si las etiquetas candidatas no cubren bien la imagen.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base `google/siglip2-large-patch16-512`.
- No se dispone de informacion sobre cuantizacion, contexto o latencia, lo que limita la planificacion de despliegues en produccion.
- El modelo tiene pocas descargas (20) y 0 likes, lo que sugiere poca validacion comunitaria; se recomienda evaluar en el dominio objetivo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-zho-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
