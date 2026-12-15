# alphaedge-ai/siglip2-base-patch16-512-por-16384

## Resumen

`siglip2-base-patch16-512-por-16384` es una version recortada (trimmed) del modelo vision-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai` y optimizada para portugues mediante reduccion del vocabulario. El proceso de trimming elimina los tokens del vocabulario original que no resultan relevantes para el idioma objetivo, pasando de 256.000 a 16.384 tokens (una reduccion del 93,60%) y reduciendo el numero de parametros de 375.823.874 a 191.798.786 (un 48,97% menos).

El modelo conserva la tarea original de SigLIP 2: clasificacion de imagenes zero-shot y calculo de similitud imagen-texto mediante embeddings. Al compartir arquitectura y pesos con el modelo base, mantiene el comportamiento funcional esperado para portugues, pero con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados.

Es relevante ahora porque el recorte de vocabulario es una tecnica de compresion emergente que permite adaptar modelos multimodales grandes a un idioma concreto sin reentrenar desde cero, reduciendo costes de almacenamiento e inferencia. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, integrable con `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de pares imagen-texto) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | portugues (pt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un encoder vision-lenguaje de tipo transformer con objetivo de aprendizaje por pares imagen-texto (contrastivo sigmoide, en lugar del softmax clasico de CLIP). El modelo base `google/siglip2-base-patch16-512` emplea parches de 16x16 y resolucion de 512, y esta disenado para tareas de comprension semantica, localizacion y caracteristicas densas, segun el paper de SigLIP 2 (arXiv:2502.14786).

El ajuste realizado por `alphaedge-ai` no es un reentrenamiento completo, sino un proceso de trimming del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en portugues y recortar el vocabulario del tokenizer de 256.000 a 16.384 entradas. Como consecuencia, los parametros de la capa de embedding se reducen drasticamente, lo que explica la caida del 48,97% en el total de parametros. No se documenta en la model card si hubo fine-tuning posterior, RLHF ni ajuste de los pesos del encoder visual; la relacion declarada con el modelo base es `quantized` en los metadatos del Hub, lo que sugiere que el recorte se aplico sobre los pesos existentes.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en portugues.
- Calculo de similitud imagen-texto mediante embeddings conjuntos (encode de imagenes y textos por separado y comparacion).
- Recuperacion multimodal (image-text retrieval) en portugues.
- Generacion de embeddings de imagen y de texto para busqueda semantica.
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del portugues puede degradarse.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Clasificacion automatica de imagenes en portugues: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en portugues para etiquetar catalogos de producto o contenido multimedia sin entrenamiento especifico.
- Busqueda semantica multimodal en portugues: generar embeddings de imagenes y de consultas textuales para un motor de busqueda interno que recupere imagenes relevantes a partir de descripciones en portugues.
- Moderacion de contenido visual: clasificar imagenes en categorias predefinidas (por ejemplo, contenido sensible) mediante etiquetas zero-shot, aprovechando la reduccion de memoria para desplegar en servidores modestos.
- Organizacion de bibliotecas de imagenes: agrupar y etiquetar automaticamente fotos o ilustraciones por tema usando similitud imagen-texto con descripciones en portugues.
- Filtrado de datasets: usar el modelo para puntuar pares imagen-texto y descartar muestras con baja similitud semantica en corpus en portugues.
- Sistemas de recomendacion visual: calcular embeddings de imagenes de catalogo y comparar con preferencias textuales del usuario expresadas en portugues.
- Despliegue en entornos con VRAM limitada: al reducir el tamano del modelo un 48,97%, es adecuado para inferencia en GPU de consumo o incluso CPU para tareas de clasificacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors; con pesos en fp16 se estima un consumo en torno a 1-2 GB de VRAM, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en GPU de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, dado el tamano reducido (191,8 M de parametros).
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification) y `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo, por lo que estas herramientas no aplican directamente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-por-16384` | 191.798.786 | no disponible | apache-2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` (base original) | 375.823.874 | no disponible | apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 recortados para portugues | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base original: el recorte reduce parametros un 48,97% y vocabulario un 93,60%, a cambio de perder cobertura multilingue fuera del portugues. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del portugues puede degradarse significativamente.
- No se han publicado benchmarks que confirmen que el rendimiento en portugues sea equivalente al del modelo original; la model card afirma que "deberia" comportarse de forma similar, pero no lo demuestra con metricas.
- Riesgo de alucinacion: al ser un modelo de clasificacion y similitud, no genera texto, pero puede asignar etiquetas incorrectas con alta confianza en imagenes ambiguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base de Google.
- El modelo no es generativo: no debe usarse para tareas de generacion de texto, razonamiento, codigo ni agentes.
- El proceso de trimming se basa en 200.000 textos de un dataset concreto (`lbourdois/fineweb-2-trimming`); la cobertura del vocabulario puede sesgarse hacia el dominio de ese corpus.
- No se documentan cuantizaciones oficiales ni soporte para despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-por-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-base-patch16-512-16384.png
