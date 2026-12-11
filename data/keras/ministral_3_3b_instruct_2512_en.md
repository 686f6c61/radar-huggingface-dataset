# keras/ministral_3_3b_instruct_2512_en

## Resumen

Ministral 3 3B Instruct es la variante de instrucciones del modelo mas pequeno de la familia Ministral 3, publicada por Mistral AI y empaquetada por el equipo de Keras para su uso con KerasHub. Se trata de un modelo de lenguaje multimodal de 3,85 mil millones de parametros que combina un decodificador de texto de 3,4B con un codificador de vision Pixtral de 0,4B, lo que le permite procesar imagenes junto a texto. Esta pensado para despliegue en el borde y entornos de bajos recursos, manteniendo una ventana de contexto de 256k tokens y soporte para decenas de idiomas.

La relevancia de esta ficha radica en que ofrece una implementacion lista para usar dentro del ecosistema Keras (con backend JAX, TensorFlow o PyTorch), lo que facilita la integracion en flujos de trabajo ya existentes en ese framework. El checkpoint incluye soporte para system prompts, function calling nativo y salida en JSON, lo que lo hace apto para casos de uso agenticos. Frente a la version base, esta variante ha sido ajustada para seguir instrucciones y mantener conversaciones multi-turno.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 8,5 GB y esta disponible en formato de pesos Keras, no en safetensors ni GGUF, lo que condiciona las opciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con codificador de vision Pixtral; embeddings rotatorios escalados con YaRN |
| Parametros totales | 3,85B (3,4B decodificador de texto + 0,4B codificador de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe (entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras (preset de KerasHub); no se indica safetensors ni GGUF |
| Capas | 26 |
| Entradas | Texto e imagenes (marcador `[IMG]` por imagen) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 26 capas con 3,4B parametros en el decodificador y un codificador de vision Pixtral de 0,4B. La integracion multimodal se realiza mediante marcadores `[IMG]` en el prompt, donde cada imagen se expande a varios cientos de tokens. Los embeddings rotatorios estan escalados con YaRN, lo que permite extender la ventana de contexto hasta 256k tokens. La implementacion en KerasHub se sirve a traves de la arquitectura `Mistral3CausalLM`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta variante. La model card indica que existen tres variantes por tamano (base, instruct y reasoning), lo que sugiere que la variante instruct ha pasado por un proceso de ajuste supervisado y posiblemente optimizacion de preferencias, pero no se aportan cifras concretas. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno con seguimiento de instrucciones.
- Razonamiento y respuesta a preguntas, incluyendo tareas de matematicas y STEM en la variante reasoning (no en esta variante instruct, que esta orientada a chat).
- Procesamiento de imagenes: acepta imagenes junto a texto mediante marcadores `[IMG]`, con un codificador de vision Pixtral de 0,4B.
- Soporte de system prompts para definir el comportamiento del asistente.
- Function calling nativo y salida en formato JSON, orientado a uso agentico.
- Capacidades multilingues en decenas de idiomas, incluyendo espanol, frances, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Generacion por lotes (batched prompts) y muestreo configurable (greedy, top-k con temperatura).
- Ajuste fino sobre un solo lote mediante `fit()` en KerasHub.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256k tokens de ventana, manteniendo el hilo de la conversacion y consultando historiales extensos sin truncar.
- Analisis de documentos con imagenes: en escenarios de digitalizacion de facturas, tickets o formularios, el modelo puede recibir la imagen y el texto asociado y extraer informacion estructurada en JSON gracias a su soporte de salida JSON.
- Asistentes agenticos con function calling: integrado en un orquestador de agentes, el modelo puede decidir que herramienta invocar y devolver argumentos en JSON, lo que facilita pipelines de automatizacion de tareas.
- Generacion de codigo asistida: aunque no es su especialidad principal, el modelo puede generar fragmentos de codigo y explicaciones en un IDE o en un chatbot de documentacion tecnica, con la ventaja de ejecutarse en KerasHub.
- Procesamiento de imagenes medicas o tecnicas en el borde: al ser un modelo de 3,85B, puede desplegarse en entornos con recursos limitados para tareas de descripcion de imagenes o respuesta a preguntas visuales.
- Traduccion y localizacion multilingue: con soporte para mas de diez idiomas, puede emplearse en pipelines de traduccion de contenido o atencion al cliente en varios idiomas.
- Clasificacion y etiquetado de contenido: la salida JSON y el seguimiento de instrucciones permiten usarlo para etiquetar textos o imagenes segun categorias predefinidas en un pipeline de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 3,85B parametros en precision FP16 requiere aproximadamente 7,7 GB solo para los pesos, a lo que hay que sumar la cache KV para contextos largos; en cuantizacion de 8 bits rondaria los 3,9 GB y en 4 bits unos 2 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en GPUs de consumo como RTX 3090 o RTX 4090 en FP16, y en GPUs profesionales A100 o H100 para despliegues con contexto largo.
- Si cabe en consumer GPU: probablemente si en GPUs con 8 GB o mas de VRAM en cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral 3 3B Instruct (este) | 3,85B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | Keras |
| Ministral 3 8B Instruct | 8,92B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | Keras |
| Ministral 3 14B Instruct | 13,95B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | Keras |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes ni frente a modelos de otros fabricantes. La comparativa se limita a las tres tallas de la misma familia, todas con la misma licencia y ventana de contexto.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan tasas de alucinacion ni evaluaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de Mistral AI en su model card oficial.
- El formato de pesos es Keras, no safetensors ni GGUF, lo que limita las opciones de despliegue a KerasHub y a los backends compatibles (JAX, TensorFlow, PyTorch); no se puede usar directamente con llama.cpp, Ollama o vLLM sin conversion.
- No se detallan limitaciones de contexto o idioma mas alla de la lista de idiomas soportados; el rendimiento en idiomas distintos del ingles no esta cuantificado.
- El modelo es la variante instruct, no la reasoning; para tareas de matematicas o STEM complejas puede ser mas adecuada la variante reasoning de la misma familia.
- El repositorio tiene 38 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keras/ministral_3_3b_instruct_2512_en
- Model card oficial de Mistral AI: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Sitio de Mistral AI: https://mistral.ai/
