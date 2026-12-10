# keras/shieldstral_1.0_3b_en

## Resumen

Shieldstral es un clasificador de seguridad multimodal de 3.850 millones de parametros (3,85B) publicado originalmente por Mistral AI y redistribuido en formato Keras por el equipo de Keras Hub bajo el identificador `keras/shieldstral_1.0_3b_en`. A diferencia de los modelos de moderacion tradicionales, que predicen una taxonomia fija de categorias, Shieldstral evalua el contenido contra una politica de seguridad escrita en lenguaje natural y devuelve una puntuacion continua de seguridad en un unico pase forward. Esto permite reorientar el mismo checkpoint a nuevas politicas en tiempo de inferencia sin reentrenar.

El modelo se construye sobre Ministral-3-3B-Base-2512 e incorpora un codificador de vision nativo Pixtral, de modo que puede moderar entradas solo de texto, solo de imagen o texto mas imagen. Cubre 12 idiomas y fue entrenado con secuencias de hasta 32.000 tokens. No es un modelo de proposito general ni de chat: su funcion es responder a una unica pregunta si/no sobre un documento y devolver la probabilidad renormalizada de "yes" frente a "no" como puntuacion de seguridad.

La relevancia actual de esta ficha radica en que ofrece moderacion ligera y en tiempo real (moderacion de prompts de usuario, de respuestas de modelo y clasificacion de rechazos) con una licencia Apache 2.0 en los pesos y en el codigo Keras, lo que facilita su integracion en pipelines de produccion sin ataduras de licencia propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Mistral3) con codificador de vision Pixtral; 26 capas |
| Parametros totales | 3,85B (3.850 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32k tokens (entrenado con secuencias de hasta 32.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 12 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | Keras Hub (preset `shieldstral_1.0_3b_en`); tamano del repo 8,5 GB |

## Arquitectura y entrenamiento

Shieldstral emplea una arquitectura transformer causal servida a traves de la implementacion Mistral3 de Keras Hub, con 26 capas y un total de 3,85B de parametros. Sobre la base Ministral-3-3B-Base-2512 se anade un codificador de vision nativo Pixtral que permite procesar imagenes junto al texto. El modelo no genera respuestas libres: se formula como una tarea de clasificacion si/no, donde la puntuacion de seguridad se obtiene renormalizando las probabilidades de los tokens "yes" y "no" en la primera posicion de respuesta, tal como refleja el codigo de referencia de Mistral incluido en la model card.

El entrenamiento se realizo sobre secuencias de hasta 32.000 tokens y cubre 12 idiomas, segun la informacion disponible. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es el enfoque de politica adaptativa: en lugar de aprender categorias fijas, el modelo evalua el contenido contra una politica en lenguaje natural proporcionada en el prompt, lo que permite reutilizar un unico checkpoint para distintas politicas sin reentrenamiento.

## Capacidades

- Clasificacion de seguridad multimodal: evalua entradas solo de texto, solo de imagen y combinaciones texto mas imagen.
- Puntuacion continua de seguridad: devuelve un valor entre 0 y 1 derivado de la probabilidad renormalizada de "yes" frente a "no".
- Politica adaptativa en inferencia: acepta una politica de seguridad escrita en lenguaje natural y responde a una pregunta si/no por llamada.
- Moderacion de prompts de usuario, respuestas de modelo y clasificacion de rechazos.
- Cobertura multilingue de 12 idiomas (lista concreta no disponible).
- Procesamiento de contexto largo de hasta 32k tokens, util para documentos extensos o imagenes de alta resolucion que se expanden a miles de tokens de placeholder.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No es un modelo de chat ni de generacion general; no se debe usar para conversacion abierta.

## Casos de uso

- Moderacion de prompts de usuario en tiempo real: el modelo evalua cada mensaje entrante contra una politica en lenguaje natural y devuelve una puntuacion que permite filtrar contenido antes de que llegue al modelo generativo principal, aprovechando su baja latencia por ser un clasificador de 3,85B.
- Moderacion de respuestas de modelo: se puede insertar como capa de control de salida para detectar respuestas que vulneren la politica de seguridad, con la ventaja de que la politica se puede actualizar sin reentrenar el checkpoint.
- Clasificacion de rechazos (refusal classification): permite determinar si una respuesta del modelo constituye un rechazo adecuado o si ha eludido la politica, integrandose en sistemas de evaluacion de calidad y seguridad.
- Moderacion de contenido visual en plataformas: gracias al codificador Pixtral, puede analizar imagenes subidas por usuarios junto a texto asociado para detectar contenido prohibido en foros, redes sociales o marketplaces.
- Filtrado en pipelines de datos de entrenamiento: se puede usar para puntuar y filtrar grandes volumenes de documentos e imagenes antes de incorporarlos a datasets de entrenamiento, con contexto de hasta 32k tokens por documento.
- Cumplimiento normativo multilingue: al cubrir 12 idiomas, sirve para aplicar una misma politica de seguridad en productos con audiencias internacionales sin necesidad de modelos separados por idioma.
- Moderacion en entornos con recursos limitados: su tamano de 3,85B y su licencia Apache 2.0 permiten desplegarlo en infraestructura propia para aplicaciones de moderacion ligera y en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,85B de parametros, en precision FP16 se situaria en torno a 8 GB solo de pesos, y el repo de 8,5 GB es coherente con ese orden de magnitud.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, GPUs de gama alta consumer y profesionales (por ejemplo, RTX 4090, A100, H100) serian candidatas, pero no hay confirmacion oficial.
- Cabida en GPU consumer: probable en GPUs con 12-16 GB o mas en FP16, aunque no hay datos oficiales; la cuantizacion no esta documentada.
- Opciones de despliegue: Keras Hub con backend JAX, TensorFlow o Torch (segun la guia de instalacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este preset.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros clasificadores de seguridad multimodales que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- No es un modelo de chat ni de generacion general: usarlo para conversacion abierta produciria resultados no validos.
- Requiere formular una unica pregunta si/no por llamada y una politica en lenguaje natural; un uso incorrecto del formato de prompt invalida la puntuacion.
- La lista concreta de los 12 idiomas soportados no esta disponible, lo que impide garantizar cobertura para un idioma especifico sin verificacion previa.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El procesamiento de imagenes de alta resolucion expande la entrada a miles de tokens de placeholder, lo que exige longitudes de secuencia mayores (el ejemplo usa 4096) y aumenta el coste computacional.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la model card original de Mistral AI para los pesos base.
- El umbral de decision (0,5 por defecto en el ejemplo) debe calibrarse para cada politica y dominio en produccion.
- No hay datos publicados de cuantizacion, lo que limita las estimaciones de despliegue en hardware restringido.

## Enlaces

- Hugging Face: https://huggingface.co/keras/shieldstral_1.0_3b_en
- Model card original de Mistral: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Documentacion de la API Mistral3 en Keras Hub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de Keras Hub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en Keras Hub: https://keras.io/guides/keras_hub/upload/
- Licencia del codigo Keras Hub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
- Mistral AI: https://mistral.ai/
