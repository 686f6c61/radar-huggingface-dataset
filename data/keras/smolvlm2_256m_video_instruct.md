# keras/smolvlm2_256m_video_instruct

## Resumen

SmolVLM2 es una familia de modelos multimodales ligeros publicada por Hugging Face, disponible en tamanos de 256M, 500M y 2.2B parametros. Cada modelo combina un codificador de imagen SigLIP con un decodificador de texto SmolLM2, siguiendo la arquitectura Idefics3. El modelo que nos ocupa, `smolvlm2_256m_video_instruct`, es la variante mas pequena (256,48M parametros) y esta ajustada por instrucciones para comprension de imagenes y video. Acepta texto, imagenes (una o varias) y fotogramas de video intercalados, y genera texto.

La relevancia de esta ficha concreta es que se trata de la implementacion en KerasHub del modelo original de Hugging Face: los pesos estan empaquetados para su uso con la libreria `keras-hub`, lo que permite cargarlos y ejecutarlos sobre cualquiera de los backends de Keras 3 (JAX, PyTorch, TensorFlow). Esto facilita la integracion en pipelines existentes de Keras y el despliegue en entornos con recursos limitados.

El modelo esta pensado para tareas como subtitulado de imagenes y video, respuesta a preguntas visuales, comprension de documentos y graficos, y deteccion de momentos destacados en video, todo ello en hardware modesto. No genera imagenes ni video. El publicador indica que no esta destinado a decisiones de alto impacto que afecten al bienestar o al sustento de una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal Idefics3: codificador de vision SigLIP-B/16 + decodificador de texto SmolLM2 |
| Parametros totales | 256,48M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no la declara; los ejemplos usan `max_length` de hasta 2048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2 |
| Formato de pesos | checkpoints de KerasHub (repo de 1,0 GB); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Idefics3: un codificador visual SigLIP-B/16 procesa las imagenes, que se dividen en varios recortes, cada uno de los cuales consume `image_seq_len` tokens en la secuencia del decodificador. El decodificador de texto es un SmolLM2 de menor tamano. La entrada admite texto, imagenes y fotogramas de video intercalados; el video se pasa como un array de forma `(num_frames, height, width, 3)` y se marca con el placeholder de video, acompanado de metadatos como los FPS. La entrada de video es solo para inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. Lo que si se explicita es el ajuste por instrucciones para comprension de imagen y video, y que el modelo es solo de generacion de texto (no genera imagenes ni video).

## Capacidades

- Generacion de texto condicionada por imagen, multiples imagenes y video.
- Respuesta a preguntas visuales (VQA) sobre una o varias imagenes.
- Subtitulado y descripcion de imagenes y de fotogramas de video.
- Comprension de documentos y graficos.
- Deteccion de momentos destacados en video.
- Procesamiento de prompts por lotes (batched prompts) mediante `generate()`.
- Muestreo configurable: greedy por defecto, y samplers como top-k y top-p con temperatura.
- Ajuste fino sobre un lote de texto mediante `fit()`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Subtitulado automatico de imagenes en catalogos de producto: el modelo recibe una imagen y genera una descripcion textual, adecuado por su bajo coste computacional para procesar lotes grandes.
- Respuesta a preguntas sobre documentos y graficos: se le pasa la imagen de un grafico o una pagina escaneada y se le pregunta por valores o tendencias concretas, aprovechando la comprension visual del codificador SigLIP.
- Descripcion de video para accesibilidad: se extraen fotogramas a una tasa de FPS configurable y se pasan como array junto con el placeholder de video para generar una narracion textual.
- Deteccion de momentos destacados en video: analizando secuencias de fotogramas, el modelo puede describir que ocurre en cada tramo y ayudar a localizar escenas relevantes.
- Asistente visual en dispositivos con recursos limitados: al tener solo 256M parametros, puede ejecutarse en entornos donde modelos multimodales mayores no caben, integrado via KerasHub sobre JAX, PyTorch o TensorFlow.
- Prototipado rapido de pipelines multimodales en Keras: al cargarse con `from_preset()`, permite experimentar con entrada de imagen y video y ajuste fino ligero sin salir del ecosistema Keras.
- Clasificacion y anotacion semiautomatica de imagenes en investigacion: generar descripciones para conjuntos de datos de imagen antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 256,48M parametros y un repo de 1,0 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas en la informacion; por tamano, es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, y para aceleradores en la nube (A100, H100) sin problema de capacidad.
- Cabe en GPU de consumo: si, por el reducido numero de parametros.
- Opciones de despliegue: KerasHub (`keras_hub.models.SmolVLM2CausalLM.from_preset`) sobre backends JAX, PyTorch o TensorFlow. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smolvlm2_256m_video_instruct (esta ficha) | 256,48M | no disponible | Apache 2.0 | KerasHub |
| smolvlm2_500m_video_instruct | 507,48M | no disponible | Apache 2.0 | KerasHub |
| smolvlm2_2.2b_instruct | 2,25B | no disponible | Apache 2.0 | KerasHub |

Los tres pertenecen a la misma familia SmolVLM2 y comparten arquitectura Idefics3; se diferencian en el tamano del codificador y del decodificador. El de 2.2B usa SigLIP-SO400M y SmolLM2-1.7B, mientras que el de 256M y el de 500M usan SigLIP-B/16 con un decodificador SmolLM2 menor. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No genera imagenes ni video; solo produce texto.
- El publicador declara que no esta destinado a decisiones de alto impacto que afecten al bienestar o al sustento de una persona.
- Riesgo de alucinacion: no documentado de forma explicita, pero inherente a los modelos generativos de este tipo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no declaradas; los ejemplos de la model card usan `max_length` de hasta 2048 tokens, y el coste en tokens de cada imagen depende de `image_seq_len`, por lo que conviene mantener `max_length` amplio.
- La entrada de video es solo para inferencia, no para entrenamiento.
- El prompt debe contener exactamente un placeholder de imagen cuando se pasa una imagen.
- Licencia Apache 2.0 para los pesos, lo que permite uso comercial; el codigo Keras se distribuye bajo Apache 2.
- Los checkpoints estaban en proceso de subida segun la model card, y la tabla de presets remite al PR #3096 de KerasHub; conviene verificar la disponibilidad efectiva del preset antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/keras/smolvlm2_256m_video_instruct
- Model card original de SmolVLM2: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Documentacion de la API SmolVLM2 en Keras: https://keras.io/keras_hub/api/models/smolvlm2/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos de KerasHub: https://keras.io/guides/keras_hub/upload/
- Codificador SigLIP: https://huggingface.co/collections/google/siglip-659d5e62f0ae1a57ae0e83ba
- Decodificador SmolLM2: https://huggingface.co/collections/HuggingFaceTB/smollm2-6723884218bcda64b34d7db9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
