# keras/qwen2_vl_2b_instruct

## Resumen

Qwen2-VL es una familia de modelos de vision-lenguaje desarrollada por el equipo Qwen de Alibaba Cloud. Combina un codificador Vision Transformer con un decodificador de lenguaje Qwen2 de tipo decoder-only, lo que le permite responder preguntas sobre imagenes y videos, leer texto, graficos y documentos presentes en imagenes, y mantener conversaciones multiturno multilingues ancladas en entrada visual. Esta ficha se centra en el preset `qwen2_vl_2b_instruct`, la variante de 2.21B parametros afinada por instrucciones, empaquetada por el equipo de Keras para su uso a traves de KerasHub.

La arquitectura introduce dos innovaciones destacables: Naive Dynamic Resolution, que procesa cada imagen a su resolucion nativa mapeandola a un numero variable de tokens visuales en lugar de una rejilla fija, y Multimodal Rotary Position Embedding (M-RoPE), que divide el embedding rotatorio en componentes temporal, de altura y de anchura para cubrir con un unico esquema posicional texto, imagenes y fotogramas de video. El modelo se expone en KerasHub como `Qwen2VLCausalLM`, con un preprocesador que tokeniza texto, convierte imagenes y videos en parches y expande los marcadores de imagen y video al numero correcto de tokens visuales.

Su relevancia actual radica en que ofrece capacidades multimodales de imagen y video en un tamano de 2.21B parametros, lo que lo hace apto para entornos con recursos limitados y para despliegue en frameworks de Keras (JAX, TensorFlow o PyTorch como backends). El repositorio ocupa 5.8 GB y acumula 58 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (codificador) + Qwen2 decoder-only (lenguaje), con Naive Dynamic Resolution y M-RoPE |
| Parametros totales | 2.21B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona conversaciones multilingues sin detallar idiomas) |
| Licencia | Apache 2.0 (pesos); Apache 2.0 (codigo Keras) |
| Formato de pesos | no disponible (preset de KerasHub; el repo ocupa 5.8 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un codificador Vision Transformer que transforma imagenes y fotogramas de video en tokens visuales, acoplado a un decodificador de lenguaje Qwen2 de tipo decoder-only. La innovacion Naive Dynamic Resolution permite procesar imagenes a su resolucion nativa, generando un numero variable de tokens visuales en funcion del tamano de la imagen, lo que evita la perdida de informacion asociada a rejillas fijas pero incrementa el coste en tokens para imagenes grandes. El esquema M-RoPE descompone el embedding rotatorio en tres ejes (temporal, altura y anchura), de modo que un unico mecanismo posicional modela texto, imagenes y secuencias de video.

El preprocesador de KerasHub tokeniza el texto, convierte imagenes y videos en parches y expande los marcadores `<|image_pad|>` y `<|video_pad|>` al numero adecuado de tokens visuales. La variante `instruct` esta afinada por instrucciones para comprension de imagen y video; el preset `base` no incluye ese ajuste. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multiturno.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y lectura de texto, graficos y documentos en imagenes.
- Comprension de video: procesamiento de secuencias de fotogramas para responder preguntas sobre el contenido.
- Procesamiento de imagenes a resolucion nativa mediante Naive Dynamic Resolution.
- Capacidades multilingues en conversaciones ancladas en entrada visual (idiomas concretos no detallados).
- Generacion con muestreo configurable (greedy por defecto; top-k, top-p con temperatura).
- Ajuste fino sobre lotes de texto mediante `fit()` en KerasHub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes (image captioning): el modelo acepta el marcador `<|vision_start|><|image_pad|><|vision_end|>` seguido de un prefijo de texto y genera una descripcion; util para etiquetado de catalogos o accesibilidad.
- Preguntas y respuestas sobre documentos escaneados: al leer texto y graficos en imagenes a resolucion nativa, puede extraer datos de facturas, formularios o capturas de pantalla.
- Analisis de video para resumenes: pasando los fotogramas como un array `(num_frames, height, width, 3)` con el marcador `<|video_pad|>`, permite describir o responder preguntas sobre clips cortos.
- Asistentes conversacionales con entrada visual: mantiene conversaciones multiturno ancladas en imagenes, adecuado para soporte tecnico que requiera ver capturas del usuario.
- Prototipado e investigacion en Keras: al integrarse en KerasHub con backends JAX, TensorFlow o PyTorch, facilita experimentos de vision-lenguaje y ajuste fino sobre lotes pequenos.
- Despliegue en entornos con recursos limitados: con 2.21B parametros, es viable en hardware mas modesto que las variantes de 7B u 8.29B de la misma familia.
- Extraccion de informacion de graficos y tablas en imagenes: su lectura de charts y documentos lo hace util para digitalizar datos visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.21B parametros y pesos en el repo de 5.8 GB, se requiere al menos esa magnitud de memoria, ampliable segun la resolucion de imagen y la longitud de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el tamano de 2.21B sugiere viabilidad en GPUs de consumo con memoria suficiente, pero no se aportan datos concretos.
- Opciones de despliegue: KerasHub (`Qwen2VLCausalLM.from_preset`), con backends JAX, TensorFlow o PyTorch. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2-VL 2B Instruct (este) | 2.21B | no disponible | Apache 2.0 | Variante pequena multimodal de la familia Qwen2-VL |
| Qwen2-VL 7B Instruct | 8.29B | no disponible | Apache 2.0 | Misma familia, mayor capacidad; preset `qwen2_vl_7b_instruct` |
| Qwen2-VL 2B Base | 2.21B | no disponible | Apache 2.0 | Misma arquitectura sin ajuste por instrucciones |

No se dispone de datos de rendimiento comparado (benchmarks) en la informacion proporcionada para establecer diferencias cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo, puede producir descripciones o respuestas inexactas sobre el contenido visual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas concretos no se detallan; la model card solo menciona capacidad multilingue generica.
- Coste en tokens con imagenes grandes: al procesar a resolucion nativa, las imagenes de gran tamano consumen mas tokens; la propia model card recomienda aumentar `max_length` o reducir `image_converter.max_pixels`.
- Restricciones de licencia: pesos bajo Apache 2.0, lo que permite uso comercial; el codigo Keras tambien es Apache 2.0. Verificar terminos de la familia Qwen2-VL original para cualquier condicion adicional.
- Caveat de produccion: el preset esta empaquetado para KerasHub; el soporte en otros motores de inferencia (vLLM, llama.cpp, TGI) no esta confirmado en la informacion disponible.
- El preset `base` no esta afinado por instrucciones; para tareas conversacionales debe usarse la variante `instruct`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keras/qwen2_vl_2b_instruct
- Repositorio oficial Qwen2-VL (GitHub): https://github.com/QwenLM/Qwen2-VL
- Documentacion de la API en Keras: https://keras.io/keras_hub/api/models/qwen2_vl/
- Model card original Qwen2-VL 7B Instruct: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
