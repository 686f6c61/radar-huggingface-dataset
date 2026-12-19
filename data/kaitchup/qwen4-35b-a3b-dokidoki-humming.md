# kaitchup/Qwen4-35B-A3B-dokidoki-humming

## Resumen

Qwen4-35B-A3B-dokidoki-humming es una variante cuantizada en precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida. El nombre indica una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, aunque estos datos no estan confirmados de forma explicita en la informacion disponible.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, los modelos MoE de gran tamano total pero bajo coste de inferencia por token, y por otro, tecnicas de cuantizacion en precision mixta (mixed-precision) orientadas a despliegue con vLLM. El repo ocupa 88,8 GB, lo que sugiere pesos en safetensors sin cuantizar a 8 bits o en formato de precision mixta con algunos tensores en mayor precision.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar. La licencia declarada es Apache 2.0. No hay informacion publicada sobre idiomas soportados, benchmarks ni detalles de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 35.000 millones (segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixed-precision (precision mixta); no se detallan los esquemas concretos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text (entrada imagen + texto, salida texto) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 88,8 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, heredada del modelo base Qwen/Qwen4-35B-A3B. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un decoder de lenguaje, aunque no se especifican los detalles del componente de vision ni la resolucion de imagen soportada.

Esta variante concreta ha sido sometida a un proceso de cuantizacion en precision mixta (mixed-precision), presumiblemente para reducir el peso del checkpoint y mejorar el rendimiento en inferencia con vLLM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base fue sometido a RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La referencia al paper arXiv:2505.22988 aparece en los tags, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text).
- Razonamiento multimodal: descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos graficos.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking mode): no disponible.
- Despliegue optimizado para vLLM, segun los tags del repositorio.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir una imagen de un documento y generar texto estructurado o resumenes. Es adecuado por su pipeline image-text-to-text y su tamano MoE, que reduce el coste por token en inferencia.
- Atencion al cliente con soporte visual: integracion en chats donde el usuario envia capturas de pantalla o fotos de productos y el modelo responde en texto. La ventana de contexto no esta confirmada, por lo que la gestion de conversaciones largas debe validarse.
- Extraccion de informacion de graficos y tablas: a partir de imagenes de informes, el modelo puede generar descripciones o datos estructurados. Requiere evaluar la fidelidad de la extraccion antes de usarlo en produccion.
- Generacion de descripciones accesibles: creacion automatica de texto alternativo para imagenes en plataformas de contenido, aprovechando la modalidad image-text-to-text.
- Prototipado de asistentes multimodales: despliegue con vLLM para experimentar con aplicaciones que combinan vision y lenguaje, gracias a los tags de vLLM y mixed-precision.
- Clasificacion y moderacion de contenido visual: el modelo puede generar etiquetas o descripciones de imagenes para pipelines de moderacion, aunque no hay datos de rendimiento que lo respalden.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta en modelos MoE de 35B, dado el interes del autor (kaitchup) en tecnicas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 88,8 GB en safetensors, por lo que la carga completa en precision mixta requiere al menos esa cantidad de memoria, mas overhead de activaciones y KV cache. No se dispone de cifras exactas de cuantizacion a 4 u 8 bits.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint, se necesitarian GPUs de clase A100 80GB, H100 80GB o configuraciones multi-GPU.
- Cabe en GPU consumer: no de forma completa en una unica GPU consumer (el checkpoint supera los 80 GB). Requeriria cuantizacion adicional o descarga por capas.
- Opciones de despliegue: vLLM (segun los tags del repositorio). Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-dokidoki-humming | 35B totales / ~3B activos (segun nombre) | no disponible | Apache 2.0 | gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (segun nombre) | no disponible | no disponible | no disponible |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de extraccion visual y generacion de texto libre el riesgo debe asumirse como presente hasta validacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el checkpoint es una cuantizacion de terceros (kaitchup) sobre el modelo base Qwen/Qwen4-35B-A3B; no hay garantia de que el rendimiento se mantenga respecto al modelo original. El repo tiene 0 descargas y 1 like, por lo que no existe validacion comunitaria. El tamano de 88,8 GB implica requisitos de hardware elevados y tiempos de carga considerables. No se dispone de informacion sobre el proceso de cuantizacion ni de evaluaciones de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper referenciado en tags: https://arxiv.org/abs/2505.22988
