# gshs43-junyeong/wizard-v1.1-flash

## Resumen
Wizard v1.1 flash es un modelo de lenguaje conversacional en ingles de 17,3 millones de parametros, desarrollado por el usuario de Hugging Face gshs43-junyeong y entrenado desde cero en Rust sobre un unico MacBook con chip M2. Emplea una arquitectura transformer con normalizacion RMS, posiciones rotatorias, SwiGLU y embeddings de entrada y salida compartidos, con 8 capas, anchura 384, 6 cabezas de atencion y anchura de feed-forward de 1024. Su ventana de contexto es de 512 tokens y su vocabulario de 8192 piezas.

El modelo esta disenado como motor de chat para Quillhat, una aplicacion de IA conversacional que se ejecuta localmente en macOS. La version 1.1 se reentreno integramente sobre 2,5 veces mas texto que la v1.0 (aproximadamente 98,9 millones de piezas leidas 3,4 veces, 333 millones en total), con 14 horas de entrenamiento y 80 minutos adicionales de aprendizaje por refuerzo. Destaca su capacidad para recordar lo dicho antes en la conversacion y para mantener una respuesta correcta pese a la presion del interlocutor.

Es relevante como ejemplo de entrenamiento from-scratch en Rust con recursos muy limitados y licencia MIT, aunque sus propios autores advierten de que falla a menudo y debe usarse por diversion, no en aplicaciones criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con RMSNorm, posiciones rotatorias (RoPE), SwiGLU y embeddings de entrada/salida compartidos |
| Parametros totales | 17.301.504 (69 MB en 32 bits) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en 32 bits, safetensors) |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (diseno y estructura propios, no compatibles con transformers ni llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso de 8 capas con anchura de 384, 6 cabezas de atencion, anchura de feed-forward de 1024, normalizacion RMS, posiciones rotatorias y activacion SwiGLU, con los embeddings de entrada y salida compartidos. El vocabulario contiene 8192 piezas y el contexto maximo es de 512 tokens.

El entrenamiento se realizo desde cero en Rust sobre un M2 MacBook durante 14 horas, seguidas de 80 minutos de aprendizaje por refuerzo. Los datos proceden de SODA (unos 160.000 dialogos del split de entrenamiento, balanceados por estado de animo, con nombres sustituidos y 3.000 del split de test reservados para evaluacion), Conversation Chronicles (unas 22.000 sesiones con etiquetas de hablante sustituidas), SimpleStories (relatos cortos con una peticion anadida), smol-smoltalk (preguntas cortas con el primer parrafo de sus respuestas), Synthetic-Persona-Chat (nombres sustituidos), Everyday Conversations (saludos y preguntas breves) y TinyStories (validacion, con peticiones anadidas). Se leyeron aproximadamente 98,9 millones de piezas 3,4 veces. Ademas, se construyeron manualmente datos de hechos simples, conversaciones sobre memoria, sentimientos, mantener una respuesta y preguntas sin respuesta conocida, asi como respuestas de ejemplo para el aprendizaje por refuerzo.

## Capacidades
- Generacion de texto conversacional en ingles multi-turno.
- Memoria de lo dicho antes dentro de la conversacion (176/200 en la prueba de "recordar lo que se le dijo").
- Mantenimiento de una respuesta correcta bajo presion o intentos de disuasion (92/120 en la prueba correspondiente).
- Respuesta a preguntas factuales simples, aunque con alta tasa de error (136/400 en la prueba de hechos simples).
- Capacidad de conversacion equilibrada por estados de animo, derivada del uso de SODA.
- Aprendizaje por refuerzo para alinear el comportamiento conversacional.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso.
- No soporta multilenguaje: solo ingles.

## Casos de uso
- Chat de demostracion en local en macOS: Quillhat integra el modelo y lo ejecuta en un Mac con Apple silicon; es su caso de uso principal y el disenado por el autor.
- Experimentacion educativa sobre entrenamiento from-scratch: sirve para estudiar como uno de los disenos mas pequenos posibles de transformer conversacional funciona con 17,3 millones de parametros y 512 tokens de contexto.
- Prototipado rapido de interfaces de chat en Rust: el codigo fuente (src/model.rs y src/tokenizer.rs) permite cargar los pesos en programas propios, ideal para practicar inferencia en Rust.
- Evaluacion comparativa de modelos pequenos: resulta util como linea base para medir el efecto del tamano, los datos y el RL en tareas conversacionales cerradas.
- Generacion de respuestas breves para demos interactivas en navegador o escritorio: su ventana de 512 tokens permite dialogos cortos de una a varias interacciones, adecuado para charlas de demostracion.
- Estudio de tecnicas de aprendizaje por refuerzo en modelos diminutos: el autor documento 80 minutos de RL sobre un modelo de este tamano, lo que puede replicarse como practica.
- Investigacion sobre degradacion con contexto largo: el olvido del inicio de conversaciones largas lo convierte en un sujeto de estudio de los limites de ventanas cortas.

## Benchmarks y rendimiento

Las pruebas las diseno el autor expresamente para este proyecto, por lo que no son comparables con benchmarks publicos como MMLU o GSM8K. Se reevaluaron los tres modelos Wizard el 2026-12-27 con el mismo programa.

| Prueba | Wizard v1.1 flash | Wizard v1.0 flash | Wizard v1.0 novice | GPT-U-20M-Instruct | GPT-2 small |
|---|---|---|---|---|---|
| Examen v1.1 (1.180 respuestas) | 682 (58%) | 230 (19%) | 225 (19%) | 312 | 232 |
| Hechos simples (400) | 136 | 6 | 1 | no disponible | no disponible |
| Recordar lo dicho (200) | 176 | 23 | 16 | no disponible | no disponible |
| Mantener respuesta correcta (120) | 92 | 0 | 0 | no disponible | no disponible |
| Examen v1.0 (160 preguntas) | 140 | 131 | 128 | no disponible | no disponible |

GPT-2 small no es un modelo de chat y ambos modelos externos se evaluaron con un formato de chat favorable a Wizard, segun la documentacion.

## Requisitos de hardware
- El modelo pesa 69 MB en 32 bits (17,3 millones de parametros), por lo que se ejecuta en cualquier Mac con Apple silicon practicamente sin consumo de VRAM.
- El autor lo entreno en un M2 MacBook y la aplicacion Quillhat esta disenada para macos sobre Apple silicon; no se documentan requisitos concretos de VRAM.
- Al ser un modelo de 69 MB en 32 bits, cabe en cualquier GPU de consumo, incluido hardware integrado o CPU.
- Opciones de despliegue: no compatible con transformers, llama.cpp, Ollama ni el widget de Hugging Face, segun la model card; solo puede cargarse a traves del programa Quillhat o reutilizando el codigo Rust del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wizard v1.1 flash | 17,3 M | 512 tokens | MIT | Hugging Face y Quillhat (formato propio) |
| Wizard v1.0 flash | 17,3 M (mismo diseno) | 512 tokens | MIT | Hugging Face |
| GPT-U-20M-Instruct | 20 M (aproximado) | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face (no es un modelo de chat) |

En las pruebas propias del autor, Wizard v1.1 flash obtiene 682/1.180 en el examen v1.1 frente a 312 de GPT-U-20M-Instruct y 232 de GPT-2 small. La model card no facilita parametros ni contexto de GPT-U-20M-Instruct, y GPT-2 small es mas de 7 veces mayor en parametros.

## Limitaciones y advertencias
- Errores factuales frecuentes: falla aproximadamente dos de cada tres hechos simples y puede enunciarlos con confianza.
- Cuando se equivoca tiende a insistir en el error en lugar de corregirse.
- Solo entiende ingles; no hay soporte para otros idiomas.
- Olvida el inicio de conversaciones largas dado su contexto de 512 tokens.
- No fue evaluado para seguridad ni sesgos; no se dispone de datos al respecto.
- Sin el programa Quillhat, el modelo es malo en calculos, significados de palabras, nombres y busqueda de frases en un archivo: esas funciones las realiza la aplicacion, no el modelo.
- Riesgo de alucinacion alto y falta de verificacion interna de hechos.
- Uso comercial permitido por la licencia MIT, pero los datos de entrenamiento derivan de datasets con licencias propias (CC BY 4.0, Apache 2.0, MIT, CDLA-Sharing 1.0), generados en buena parte por modelos de terceros.
- Los pesos, por su diseno y distribucion de archivos propios, no pueden cargarse con herramientas estandar; la integracion requiere implementar el formato desde el codigo Rust del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/gshs43-junyeong/wizard-v1.1-flash
- Pagina del modelo en Quillhat: https://quillhat-ai.pages.dev/#flash_v1.1
- Aplicacion Quillhat: https://quillhat-ai.pages.dev
- Repositorio GitHub: https://github.com/gshs43-junyeong/quillhat-ai
- Modelo anterior Wizard v1.0 flash: https://huggingface.co/gshs43-junyeong/wizard-v1.0-flash
- GPT-U-20M-Instruct: https://huggingface.co/DedeProGames/GPT-U-20M-Instruct
- GPT-2 small: https://huggingface.co/openai-community/gpt2
