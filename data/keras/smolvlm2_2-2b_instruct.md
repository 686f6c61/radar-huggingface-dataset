# keras/smolvlm2_2.2b_instruct

## Resumen

SmolVLM2 2.2B Instruct es un modelo multimodal ligero publicado por Hugging Face dentro de la familia SmolVLM2, que incluye variantes de 256M, 500M y 2.2B parametros. Este checkpoint concreto corresponde a la variante mas grande, con 2,25B parametros, y ha sido empaquetado por el equipo de Keras para su uso a traves de KerasHub, la libreria de modelos de Keras. El modelo acepta como entrada texto, imagenes individuales, multiples imagenes y fotogramas de video de forma intercalada, y genera texto como salida.

La arquitectura sigue el diseno Idefics3: combina un codificador visual SigLIP-SO400M con un decodificador de texto SmolLM2-1.7B. Esto lo posiciona como una alternativa de vision-lenguaje de bajo coste computacional, pensada para ejecutarse en hardware con recursos limitados. Sus aplicaciones naturales son el subtitulado de imagenes y video, la respuesta a preguntas visuales, la comprension de documentos y graficos, y la deteccion de momentos destacados en video.

La relevancia de este checkpoint reside en su integracion con KerasHub, que permite cargarlo y ejecutarlo indistintamente sobre los backends JAX, TensorFlow o PyTorch con el mismo codigo de alto nivel. Los pesos se distribuyen bajo licencia Apache 2.0, lo que facilita su adopcion en entornos comerciales, aunque el modelo no genera imagenes ni video y el editor lo desaconseja explicitamente para decisiones de alto impacto sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer tipo Idefics3: codificador visual SigLIP-SO400M + decodificador de texto SmolLM2-1.7B |
| Parametros totales | 2,25B (2.25B segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en el formato nativo de KerasHub; el repo ocupa 9,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); codigo de Keras bajo Apache 2 |
| Formato de pesos | Formato nativo de KerasHub (no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Idefics3, compuesta por un encoder visual SigLIP-SO400M que procesa las imagenes y un decoder de lenguaje SmolLM2-1.7B que genera la respuesta textual. Las imagenes se dividen en multiples crops, cada uno de los cuales consume `image_seq_len` tokens en la secuencia de entrada, de modo que el prompt efectivo puede crecer considerablemente al incluir imagenes de alta resolucion. Para video, se pasan los fotogramas como un array de forma `(num_frames, height, width, 3)` junto con metadatos de FPS.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal. La variante de 2.2B esta instruction-tuned para comprension de imagen, multi-imagen y video, mientras que las variantes de 256M y 500M emplean el encoder SigLIP-B/16 mas pequeno. El soporte de video en KerasHub es exclusivamente de inferencia; el ajuste fino (`fit()`) se demuestra solo sobre texto.

## Capacidades

- Generacion de texto condicionada por imagen, multi-imagen y video.
- Respuesta a preguntas visuales (VQA) sobre escenas, objetos y atributos.
- Subtitulado y descripcion de imagenes y fotogramas de video.
- Comprension de documentos y graficos (lectura de tablas, ejes y leyendas).
- Deteccion de momentos destacados en video (video highlight detection).
- Entrada intercalada de texto e imagenes en un mismo prompt.
- Soporte de plantilla de chat con formato `<|im_start|>User:` y token de fin de turno.
- Muestreo configurable (greedy por defecto, top-k, top-p con temperatura).
- Generacion por lotes de prompts.
- Ajuste fino sobre texto mediante `fit()` en KerasHub.
- No genera imagenes ni video.

## Casos de uso

- Subtitulado automatico de imagenes en plataformas de contenido: el modelo describe el contenido visual de cada imagen y permite generar alt-text accesible a escala con un coste computacional bajo.
- Respuesta a preguntas sobre documentos y graficos: se le pasa una captura de un informe o una tabla y se le pregunta por valores concretos, aprovechando su encoder SigLIP-SO400M para resolver detalles finos.
- Moderacion y catalogacion de video: procesando fotogramas muestreados a una FPS baja se pueden identificar momentos destacados o escenas relevantes sin necesidad de un modelo de mayor tamano.
- Asistente de accesibilidad en dispositivos: al caber en GPUs de consumo, puede desplegarse localmente para describir el entorno capturado por la camara en aplicaciones de asistencia.
- Analisis de imagenes medicas o industriales de baja criticidad: para triaje preliminar o inspeccion visual no critica, siempre con supervision humana dado el aviso del editor sobre decisiones de alto impacto.
- Prototipado rapido en KerasHub: investigadores que ya trabajan con Keras pueden integrar el modelo en pipelines JAX, TensorFlow o PyTorch sin cambiar de framework, gracias al mismo codigo de carga y generacion.
- Extraccion de informacion de capturas de pantalla: dado un pantallazo de una interfaz, el modelo puede describir elementos y responder preguntas sobre el estado de la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,0 GB, lo que sugiere pesos en precision alta; en fp16 el modelo de 2,25B requeriria en torno a 4,5 GB solo para pesos, mas el coste del encoder visual y de los tokens de imagen. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU con 8-16 GB de VRAM deberia ser suficiente en fp16, aunque no se confirma.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en fp16, aunque no se aportan datos oficiales.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2 2.2B Instruct (KerasHub) | 2,25B | no disponible | Texto + imagen + video | Apache 2.0 | Hugging Face (keras/smolvlm2_2.2b_instruct) |
| SmolVLM2 500M Video Instruct | 507,48M | no disponible | Texto + imagen + video | Apache 2.0 | Hugging Face (KerasHub) |
| SmolVLM2 256M Video Instruct | 256,48M | no disponible | Texto + imagen + video | Apache 2.0 | Hugging Face (KerasHub) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros editores.

## Limitaciones y advertencias

- El editor indica que el modelo no esta pensado para decisiones de alto impacto que afecten al bienestar o los medios de vida de una persona.
- No genera imagenes ni video; su salida es exclusivamente texto.
- La longitud de contexto no esta documentada; con imagenes de alta resolucion el prompt puede crecer mucho porque cada crop consume `image_seq_len` tokens.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se documentan sesgos conocidos ni tasas de alucinacion; como todo modelo de lenguaje, existe riesgo de alucinacion, especialmente en tareas de lectura de documentos densos.
- El soporte de video es solo de inferencia; no se puede ajustar el modelo sobre video a traves de KerasHub.
- El repo tiene 52 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion todavia muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base SmolVLM2 en Hugging Face.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/keras/smolvlm2_2.2b_instruct
- Model card original de SmolVLM2 2.2B Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Documentacion de la API SmolVLM2 en KerasHub: https://keras.io/keras_hub/api/models/smolvlm2/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Coleccion SigLIP: https://huggingface.co/collections/google/siglip-659d5e62f0ae1a57ae0e83ba
- Coleccion SmolLM2: https://huggingface.co/collections/HuggingFaceTB/smollm2-6723884218bcda64b34d7db9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Sitio de Keras: https://keras.io/
