# keras/smolvlm2_500m_video_instruct

## Resumen

SmolVLM2 es una familia de modelos multimodales ligeros publicada por Hugging Face en tamanos de 256M, 500M y 2.2B parametros. Esta ficha cubre la variante de 500M, empaquetada por el equipo de Keras para su uso a traves de KerasHub. El modelo combina un codificador de vision SigLIP-B/16 con un decodificador de texto SmolLM2, siguiendo la arquitectura Idefics3, y acepta como entrada texto intercalado, una o varias imagenes y fotogramas de video para generar texto.

El modelo resuelve tareas de comprension visual en hardware con recursos limitados: captioning de imagenes y video, respuesta a preguntas visuales, comprension de documentos y graficos, y deteccion de momentos destacados en video. Su tamano de 507,48M parametros lo hace desplegable en GPUs de consumo e incluso en CPU con cuantizacion, lo que resulta relevante para pipelines de vision por computador de bajo coste.

La relevancia actual de esta variante concreta radica en su integracion en KerasHub: permite cargar el modelo con `from_preset("smolvlm2_500m_video_instruct")` y ejecutarlo sobre los backends JAX, TensorFlow o Torch, lo que facilita su adopcion en entornos Keras existentes. Los pesos se publican bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Idefics3: codificador de vision SigLIP-B/16 + decodificador de texto SmolLM2 |
| Parametros totales | 507,48M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2 |
| Formato de pesos | Checkpoints KerasHub (preset); no se especifica safetensors ni GGUF |
| Entrada | Texto, imagenes (una o varias) y fotogramas de video |
| Salida | Texto |
| Tamano del repo | 2,0 GB |

## Arquitectura y entrenamiento

SmolVLM2 sigue la arquitectura Idefics3: un codificador visual SigLIP-B/16 que procesa las imagenes y las proyecta en el espacio de embeddings del decodificador de texto SmolLM2. En la variante de 500M, el decodificador es una version reducida de SmolLM2, mientras que el modelo de 2.2B emplea SigLIP-SO400M y SmolLM2-1.7B. Las imagenes se dividen en multiples recortes (crops), cada uno de los cuales consume `image_seq_len` tokens en el contexto, por lo que se recomienda ampliar `max_length` al trabajar con imagenes. El video se pasa como un array de forma `(num_frames, height, width, 3)` y se marca con el placeholder de video; la entrada de video es solo para inferencia.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la variante esta instruction-tuned para comprension de imagenes y video, y que el codigo Keras se publica en el repositorio keras-team/keras-hub. La innovacion practica principal es la integracion nativa en KerasHub con soporte para los tres backends principales (JAX, TensorFlow y Torch) y una API unificada de `generate()` que acepta prompts multimodales.

## Capacidades

- Generacion de texto condicionada por imagenes: respuesta a preguntas visuales (VQA) sobre una imagen.
- Comprension de multiples imagenes en un mismo prompt (interleaved text e imagenes).
- Descripcion y comprension de video a partir de fotogramas, con metadatos de FPS.
- Captioning de imagenes y video.
- Comprension de documentos y graficos.
- Deteccion de momentos destacados en video (video highlight detection).
- Generacion de texto puro con prompts en formato chat de SmolVLM (`<|im_start|>User: ... <end_of_utterance>\nAssistant:`).
- Soporte de muestreo configurable: greedy por defecto, top-k y top-p con temperatura.
- Ajuste fino ligero sobre un batch de texto mediante `fit()`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede responder preguntas sobre capturas de pantalla o imagenes enviadas por el usuario en un chat multi-turno, usando el formato de prompt de SmolVLM y un `max_length` ampliado para acomodar los tokens de imagen.
- Generacion automatica de descripciones (alt text) para catalogos de imagenes: se procesa cada imagen con el placeholder `<image>` y se genera un caption en texto, adecuado para accesibilidad web y SEO.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios para detectar contenido inapropiado, aprovechando el bajo coste de inferencia del modelo de 500M.
- Analisis de documentos y graficos: extraccion de informacion de capturas de dashboards o tablas escaneadas mediante VQA, util en pipelines de digitalizacion.
- Resumen de video de vigilancia o reuniones: paso de fotogramas muestreados a 2 FPS y generacion de una descripcion textual de los eventos principales, gracias al soporte de entrada de video.
- Deteccion de momentos destacados en contenido audiovisual: identificacion de fragmentos relevantes en videos largos para generar clips o indices, una de las tareas declaradas por el publicador.
- Prototipado rapido en entornos Keras: integracion en notebooks de Kaggle o pipelines existentes de TensorFlow/JAX sin salir del ecosistema Keras, cargando el preset con una linea de codigo.
- Asistencia visual en el borde (edge): despliegue en dispositivos con poca VRAM para tareas de captioning en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 507,48M parametros; en precision completa (fp32) requiere aproximadamente 2 GB solo para pesos, y en fp16/bf16 alrededor de 1 GB, mas el coste de activaciones y del codificador visual. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutar el modelo en fp16; GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o Torch. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Video | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolVLM2 500M (esta ficha) | 507,48M | No disponible | Si (SigLIP-B/16) | Si | Apache 2.0 | KerasHub |
| SmolVLM2 256M | 256,48M | No disponible | Si (SigLIP-B/16) | Si | Apache 2.0 | KerasHub |
| SmolVLM2 2.2B | 2,25B | No disponible | Si (SigLIP-SO400M) | Si | Apache 2.0 | KerasHub / Hugging Face |

La comparativa con modelos de otros autores (por ejemplo, variantes ligeras de LLaVA o Qwen-VL de pequeno tamano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El publicador declara que el modelo no esta destinado a decisiones de alto riesgo que afecten al bienestar o los medios de vida de una persona.
- No genera imagenes ni video; solo produce texto.
- La entrada de video es solo para inferencia, no para entrenamiento o ajuste fino.
- Cada imagen se divide en multiples recortes que consumen `image_seq_len` tokens cada uno, lo que puede agotar el contexto en prompts con varias imagenes si no se ajusta `max_length`.
- Riesgo de alucinacion en descripciones visuales y VQA, especialmente con imagenes ambiguas o de baja calidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingue.
- Restricciones de licencia: los pesos son Apache 2.0, lo que permite uso comercial; el codigo Keras tambien es Apache 2. No se indican restricciones adicionales.
- El numero de descargas (54) y likes (0) sugiere una adopcion muy temprana; conviene validar el comportamiento en produccion antes de depender de este preset.
- No se especifican formatos de cuantizacion ni pesos GGUF, por lo que el despliegue fuera del ecosistema Keras puede requerir conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/smolvlm2_500m_video_instruct
- Model card original de SmolVLM2: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Documentacion de la API en Keras: https://keras.io/keras_hub/api/models/smolvlm2/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Codificador SigLIP: https://huggingface.co/collections/google/siglip-659d5e62f0ae1a57ae0e83ba
- Decodificador SmolLM2: https://huggingface.co/collections/HuggingFaceTB/smollm2-6723884218bcda64b34d7db9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
