# alphaedge-ai/siglip2-so400m-patch16-512-kan-32768

## Resumen

`siglip2-so400m-patch16-512-kan-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo conserva la arquitectura y los pesos del original, pero reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que elimina un 87,20% de las entradas del vocabulario y reduce el numero de parametros de 1.136.555.698 a 879.392.434 (un 22,63% menos). El objetivo es especializar el modelo en kannada (`kn`) para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen, con una huella de memoria notablemente menor.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario son relevantes para el idioma objetivo. El resultado es un modelo de la familia SigLIP 2 (arquitectura ViT + encoder de texto con atencion sigmoide) que mantiene la licencia Apache 2.0 del original y se distribuye en formato safetensors para su uso con `transformers` y `sentence-transformers`.

Su relevancia radica en que permite desplegar un codificador vision-lenguaje de 879 millones de parametros en entornos con restricciones de memoria, a cambio de perder cobertura multilingue fuera del kannada. Es un ejemplo de especializacion por vocabulario que reduce el tamano del repositorio a 3,5 GB sin reentrenar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT + encoder de texto con atencion sigmoide), patch size 16, resolucion 512 |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base esta etiquetado como quantized en el Hub) |
| Idiomas soportados | kannada (`kn`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repositorio 3,5 GB, 34 descargas, 0 likes, creado el 2026-06-05 y actualizado el 2026-12-15. Etiquetas: `sentence-transformers`, `siglip`, `trimmed`, `zero-shot-image-classification`, `kn`, `region:eu`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`: un encoder de vision basado en Vision Transformer con parches de 16x16 a resolucion 512 y un encoder de texto, ambos entrenados con la funcion de perdida sigmoide que caracteriza a la familia SigLIP (en lugar de softmax contrastivo). SigLIP 2 introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786.

No se ha realizado ningun reentrenamiento de los pesos: la intervencion consiste exclusivamente en el podado del vocabulario del tokenizador. Se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar que tokens son frecuentes en kannada y conservar solo los 32.768 mas relevantes. La matriz de embeddings del encoder de texto se recorta en consecuencia, lo que explica la reduccion de 257.163.264 parametros (22,63%). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo RLHF o DPO, ya que el modelo base es un codificador contrastivo y no un modelo generativo.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar una imagen a etiquetas candidatas arbitrarias expresadas en kannada, sin entrenamiento especifico por clase.
- Similitud texto-imagen: genera embeddings de imagen y de texto en un espacio comun para calcular similitudes coseno.
- Recuperacion y ranking multimodal: util para buscar imagenes a partir de descripciones textuales en kannada y viceversa.
- Extraccion de caracteristicas visuales: los embeddings de imagen pueden usarse como representaciones para tareas posteriores (clustering, deteccion, segmentacion con cabezales adicionales).
- Capacidades multilingues: limitadas al kannada; el propio autor advierte que el rendimiento puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificacion automatica de imagenes en kannada: en un sistema de moderacion o catalogacion, se pasan etiquetas candidatas en kannada (por ejemplo, categorias de producto) y el modelo devuelve la probabilidad de cada una, aprovechando que el vocabulario podado cubre el idioma.
- Busqueda multimodal en kannada: indexar un catalogo de imagenes con embeddings del modelo y permitir consultas en texto en kannada, recuperando las imagenes mas similares por similitud coseno.
- Etiquetado de datasets para aprendizaje supervisado: usar el modelo para preetiquetar imagenes con clases en kannada antes de entrenar un clasificador especifico, reduciendo el coste de anotacion manual.
- Verificacion de contenido en redes sociales: comprobar si una imagen coincide con descripciones textuales en kannada (por ejemplo, para detectar contenido enganoso o mal etiquetado).
- Sistemas de accesibilidad: generar descripciones o etiquetas en kannada para imagenes en aplicaciones locales, usando el modelo como componente de un pipeline de captioning asistido.
- Despliegue en entornos con memoria limitada: al tener un 22,63% menos de parametros que el original, es adecuado para servidores con GPU de gama media o para inferencia en CPU con cuantizacion, en escenarios donde solo se necesita kannada.
- Filtrado de imagenes en pipelines de datos: clasificar rapidamente imagenes de un corpus segun categorias predefinidas en kannada antes de pasarlas a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de poda (vocabulario 256.000 -> 32.768 tokens, 87,20% de reduccion; parametros 1.136.555.698 -> 879.392.434, 22,63% de reduccion) y afirma que el modelo podado "deberia rendir de forma similar al original" en el idioma objetivo, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 879.392.434 parametros en precision completa (fp32) se necesitarian aproximadamente 3,5 GB solo para pesos; en fp16/bf16, unos 1,75 GB; en int8, unos 0,9 GB. A esto hay que sumar la memoria de activaciones, que depende de la resolucion de imagen (512x512) y del tamano de lote.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque no hay datos oficiales de latencia ni de consumo.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de embeddings y no generativo, las opciones habituales de servidor de LLM no aplican directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-kan-32768` | 879.392.434 | 32.768 | kannada | apache-2.0 | no disponible | no disponible |
| `google/siglip2-so400m-patch16-512` (base) | 1.136.555.698 | 256.000 | multilingue | apache-2.0 | no disponible | no disponible en la informacion |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: el podado reduce un 22,63% los parametros y un 87,20% el vocabulario, a cambio de perder cobertura fuera del kannada. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente al original ni frente a otros codificadores vision-lenguaje.

## Limitaciones y advertencias

- Sesgos: al derivar de SigLIP 2 entrenado con datos web, puede heredar sesgos de genero, raza y cultura presentes en el dataset original; no se han publicado analisis de sesgo especificos para esta version podada.
- Riesgo de alucinacion: al ser un modelo de clasificacion y similitud, no genera texto, pero puede asignar etiquetas incorrectas con alta confianza en imagenes ambiguas o fuera de distribucion.
- Limitaciones de idioma: el vocabulario se ha reducido a 32.768 tokens orientados al kannada; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique que se han realizado cambios (la poda del vocabulario).
- Caveats para produccion: no hay benchmarks publicados que validen la afirmacion de rendimiento similar al original; conviene evaluar en el dominio concreto antes de desplegar. El modelo no es generativo, por lo que no sirve para tareas de captioning libre ni de razonamiento. La informacion sobre contexto, cuantizacion y latencia no esta disponible en la model card.
- El modelo esta etiquetado como `region:eu` y `base_model_relation: quantized`, lo que sugiere un origen europeo y una relacion de cuantizacion con el base, aunque no se detalla el tipo de cuantizacion aplicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-kan-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-so400m-patch16-512-32768.png
