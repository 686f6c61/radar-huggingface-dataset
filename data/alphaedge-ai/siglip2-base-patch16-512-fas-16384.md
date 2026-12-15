# alphaedge-ai/siglip2-base-patch16-512-fas-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-fas-16384` es una version recortada por vocabulario ("trimming") del modelo de vision-lenguaje `google/siglip2-base-patch16-512` de Google, especializada en el idioma persa (`fa`). El recorte reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens, lo que elimina el 93,60 % de las entradas y reduce el numero total de parametros de 375.823.874 a 191.798.786 (un 48,97 % menos), con un tamano de repositorio de 0,8 GB.

El modelo mantiene la tarea original de SigLIP 2: clasificacion de imagenes zero-shot y calculo de similitud texto-imagen mediante embeddings conjuntos. Al conservar solo los tokens relevantes para persa, el modelo reduce su huella de memoria y su coste de despliegue, a cambio de perder cobertura en otros idiomas. Es relevante para despliegues en produccion que necesiten un codificador vision-lenguaje ligero para persa, ya que permite ejecutar la tarea en hardware mas modesto que el modelo original.

La arquitectura subyacente es la de SigLIP 2 (vision transformer con encoder de texto emparejado y funcion de perdida sigmoidea), con parches de 16x16 y resolucion de entrada de 512x512. El modelo se distribuye en formato safetensors y es compatible con las librerias `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + encoder de texto, perdida sigmoidea) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de texto con limite de tokens no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como cuantizado respecto al original) |
| Idiomas soportados | persa (`fa`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 descrita en el paper arXiv:2502.14786: un encoder de vision basado en transformer con parches de 16x16 sobre imagenes de 512x512 y un encoder de texto emparejado, entrenados con una funcion de perdida sigmoidea en lugar de softmax contrastivo. SigLIP 2 incorpora mejoras de comprension semantica, localizacion y caracteristicas densas respecto a la version original.

El proceso de trimming se aplico sobre el vocabulario del tokenizador usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en persa. Se conservaron 16.384 tokens de los 256.000 originales. No se especifica en la informacion disponible si hubo reentrenamiento adicional tras el recorte, ni el numero de tokens de entrenamiento del modelo base, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo recortado deberia comportarse de forma similar al original en persa, pero puede rendir peor en otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en persa.
- Calculo de similitud texto-imagen mediante embeddings conjuntos (sentence-transformers).
- Generacion de embeddings de imagen y de texto para busqueda y recuperacion multimodal.
- Capacidad multilingue limitada al persa tras el recorte de vocabulario.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generativa ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion automatica de imagenes en persa: el modelo permite etiquetar imagenes con categorias definidas en persa sin entrenamiento adicional, usando el pipeline `zero-shot-image-classification` de `transformers`.
- Busqueda multimodal en persa: generando embeddings de imagen y texto con `sentence-transformers`, se puede construir un indice de recuperacion para consultas en persa sobre un catalogo de imagenes.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes contra etiquetas de politica en persa para filtrar contenido en plataformas dirigidas a ese idioma.
- Organizacion de archivos fotograficos: agrupacion y etiquetado automatico de imagenes con descripciones en persa, aprovechando el menor tamano del modelo para ejecucion en local.
- Sistemas de recomendacion visual: calculo de similitud entre imagenes de producto y descripciones textuales en persa para ranking de resultados.
- Despliegue en entornos con recursos limitados: al reducir el modelo un 48,97 % en parametros y ocupar 0,8 GB en disco, es adecuado para inferencia en GPU de consumo o en servidores con memoria restringida.
- Prototipado de pipelines vision-lenguaje en persa: su compatibilidad con `transformers` y `sentence-transformers` facilita integrarlo en pruebas rapidas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 191.798.786 parametros en safetensors, la inferencia en fp32 requiere aproximadamente 0,77 GB solo de pesos, mas activaciones; en fp16/bf16 aproximadamente 0,38 GB de pesos.
- GPU recomendadas: no disponible; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y en GPU de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: si, por el tamano reducido del modelo (0,8 GB de repositorio).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tamano repo |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-fas-16384 | 191.798.786 | 16.384 | persa | apache-2.0 | 0,8 GB |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingue | no disponible en la informacion | no disponible |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado principal es su base `google/siglip2-base-patch16-512`, del que se reduce el 48,97 % de parametros y el 93,60 % del vocabulario. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en persa, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- La model card advierte de que el modelo puede no funcionar bien para idiomas distintos del persa.
- Riesgo de alucinacion en clasificacion zero-shot: al ser un modelo de similitud, las etiquetas candidatas mal formuladas o fuera de dominio pueden producir puntuaciones poco fiables.
- No se documentan sesgos conocidos especificos; al derivar de SigLIP 2 y de datos de fineweb-2, puede heredar sesgos del dataset de mineria.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset utilizado para el trimming.
- No se especifica la longitud de contexto del encoder de texto, lo que limita el diseno de consultas largas.
- El modelo no genera texto ni razona; es un codificador de embeddings, no un modelo de lenguaje generativo.
- La informacion sobre cuantizacion y despliegue en motores de inferencia alternativos no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-fas-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
