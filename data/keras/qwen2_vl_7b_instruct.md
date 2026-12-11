# keras/qwen2_vl_7b_instruct

## Resumen

Qwen2-VL es una familia de modelos abiertos de vision-lenguaje desarrollada por el equipo Qwen de Alibaba Cloud. Combina un codificador Vision Transformer con un decodificador de lenguaje Qwen2 de tipo decoder-only, lo que le permite responder preguntas sobre imagenes y videos, leer texto, graficos y documentos, y mantener conversaciones multiturno y multilingues fundamentadas en entrada visual. Esta ficha corresponde al checkpoint `keras/qwen2_vl_7b_instruct`, una conversion a KerasHub del modelo instructivo de 7B (8,29B parametros reales) publicada por el equipo de Keras.

La arquitectura destaca por dos innovaciones: la resolucion dinamica nativa (Naive Dynamic Resolution), que procesa cada imagen a su resolucion original mapeandola a un numero variable de tokens visuales en lugar de una rejilla fija, y el Multimodal Rotary Position Embedding (M-RoPE), que descompone el embedding rotatorio en componentes temporal, de altura y de anchura para cubrir texto, imagenes y fotogramas de video con un unico esquema posicional.

Este checkpoint es relevante porque expone el modelo en el ecosistema KerasHub mediante la clase `Qwen2VLCausalLM`, con preprocesador integrado que tokeniza texto y convierte imagenes y videos en parches, expandiendo los marcadores de imagen y video al numero correcto de tokens visuales. Permite entrenamiento e inferencia sobre JAX, TensorFlow y Torch desde una unica API de Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder) + Qwen2 decoder-only (LLM), con Naive Dynamic Resolution y M-RoPE |
| Parametros totales | 8,29B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona conversaciones multilingues sin detallar idiomas) |
| Licencia | Apache 2.0 (pesos); Apache 2.0 (codigo Keras) |
| Formato de pesos | no disponible (formato nativo de KerasHub; el repo ocupa 17,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos torres: un codificador Vision Transformer que procesa imagenes y fotogramas de video, y un decodificador de lenguaje Qwen2 de tipo decoder-only. La resolucion dinamica nativa permite que cada imagen se tokenice a su resolucion original, generando un numero variable de tokens visuales; esto implica que imagenes grandes consumen mas tokens y, por tanto, mas contexto y computo. El esquema M-RoPE divide la posicion rotatoria en tres componentes (temporal, altura y anchura), de modo que un mismo mecanismo posicional sirve para texto plano, imagenes y secuencias de video.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la variante instructiva. La model card remite a la model card original de Qwen para benchmarks, datos de entrenamiento y casos de uso previstos. En KerasHub, el modelo se expone como `Qwen2VLCausalLM`, con un preprocesador que expande los marcadores `<|image_pad|>` y `<|video_pad|>` al numero adecuado de tokens visuales y un conversor de imagenes con parametro `max_pixels` para controlar el coste en tokens.

## Capacidades

- Generacion de texto autoregresiva con prompts simples y por lotes.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y razonamiento sobre el contenido.
- Comprension de video: procesa secuencias de fotogramas como array `(num_frames, height, width, 3)`.
- Lectura de texto en imagenes, graficos y documentos (OCR y comprension de documentos, segun la model card).
- Conversacion multiturno fundamentada en entrada visual.
- Capacidades multilingues (mencionadas de forma generica, sin listado de idiomas).
- Muestreo configurable: greedy por defecto, top-k y top-p con temperatura mediante `compile(sampler=...)`.
- Ajuste fino sobre lotes de texto mediante `fit()` en Keras.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en pipelines de gestion de activos digitales: se inserta el marcador de imagen y un prefijo de texto, y el modelo genera la descripcion; conviene ajustar `max_pixels` para controlar el coste en tokens en imagenes de alta resolucion.
- Extraccion de datos de documentos escaneados: la resolucion dinamica nativa permite alimentar facturas o formularios a su resolucion original y consultar campos concretos mediante preguntas en lenguaje natural.
- Analisis de fotogramas de video para moderacion o etiquetado: se pasan los fotogramas como array y se pide al modelo que describa eventos o detecte contenido relevante en la secuencia.
- Asistente conversacional con soporte visual en atencion al cliente: el modelo mantiene conversaciones multiturno con contexto visual, util para soporte tecnico donde el usuario envia capturas de pantalla.
- Prototipado e investigacion en Keras/JAX: al estar integrado en KerasHub, permite experimentar con ajuste fino (`fit()`) y cambiar de backend (JAX, TensorFlow, Torch) sin reescribir el codigo.
- Generacion de descripciones accesibles para imagenes en sitios web: integrable en un servicio de inferencia que recibe la imagen y devuelve texto alternativo, con muestreo top-p para variar el estilo.
- Evaluacion comparativa de modelos vision-lenguaje en entornos academicos: el checkpoint instructivo de 7B sirve como linea base reproducible dentro del ecosistema Keras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,29B parametros, en precision de 16 bits serian necesarios aproximadamente 16-17 GB solo para pesos, mas memoria para activaciones y tokens visuales, que crecen con la resolucion de imagen.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo encaja en GPU de 24 GB o mas en fp16, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; probablemente en GPUs de 24 GB con cuantizacion, pero no hay datos oficiales en la informacion disponible.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o Torch; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2-VL 7B Instruct (este checkpoint, KerasHub) | 8,29B | no disponible | Apache 2.0 | Hugging Face (keras/qwen2_vl_7b_instruct) |
| Qwen2-VL 7B Instruct (original Qwen) | 8,29B | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen2-VL-7B-Instruct) |
| Qwen2-VL 2B Instruct (KerasHub) | 2,21B | no disponible | Apache 2.0 | Hugging Face (keras/qwen2_vl_2b_instruct) |

La informacion proporcionada no incluye datos de contexto ni benchmarks que permitan una comparacion cuantitativa con modelos de otros fabricantes; los unicos comparables documentados son los propios presets de la familia Qwen2-VL.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos presentes en esos datos.
- Riesgo de alucinacion en la descripcion de imagenes y videos, especialmente con contenido ambiguo o de baja calidad.
- La resolucion dinamica nativa implica que imagenes grandes consumen muchos tokens; sin ajustar `max_pixels` o `max_length`, se puede agotar el contexto o disparar el coste computacional.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar despliegues con entradas largas.
- No se listan los idiomas soportados; la afirmacion de multilingueismo es generica y no verificable con los datos aportados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card original de Qwen para condiciones adicionales de uso aceptable.
- El checkpoint tiene muy pocas descargas y likes (56 y 0 en el momento de la consulta), por lo que la validacion comunitaria es escasa.
- El ajuste fino con `fit()` sobre un solo lote es un ejemplo de la model card; no se documenta el rendimiento del ajuste a mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/keras/qwen2_vl_7b_instruct
- Model card original Qwen2-VL 7B Instruct: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Repositorio Qwen2-VL en GitHub: https://github.com/QwenLM/Qwen2-VL
- Documentacion de la API en Keras: https://keras.io/keras_hub/api/models/qwen2_vl/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
