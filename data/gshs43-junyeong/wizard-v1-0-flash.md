# gshs43-junyeong/wizard-v1.0-flash

## Resumen

Wizard v1.0 flash es un modelo de lenguaje conversacional en inglés de 17,3 millones de parámetros, desarrollado por el usuario gshs43-junyeong y entrenado desde cero en Rust sobre un único MacBook con chip M2 en 6 horas y 12 minutos. No se trata de un ajuste fino de otro modelo, sino de un transformer propio con normalización RMS, posiciones rotatorias, SwiGLU y embeddings de entrada y salida compartidos. Su contexto es de 512 tokens y su vocabulario de 8.192 piezas.

El modelo está pensado como el motor detrás de Quillhat, una aplicación de chat local para macOS. Es relevante ahora como ejemplo de entrenamiento completo de un SLM (small language model) en hardware de consumo, con un pipeline que incluye preentrenamiento y una fase de aprendizaje por refuerzo, y como caso práctico de un formato de pesos y arquitectura propios que no son compatibles con `transformers` ni con llama.cpp.

Sus capacidades son muy limitadas: el propio autor advierte que se equivoca a menudo y que debe usarse por diversión, no para tareas importantes. La licencia es MIT, lo que permite uso comercial, aunque el autor señala que no se han verificado las condiciones derivadas de los modelos que generaron parte de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con normalización RMS, posiciones rotatorias (RoPE), SwiGLU y embeddings de entrada y salida compartidos |
| Parametros totales | 17.301.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en 32 bits, 69 MB); no se documentan cuantizaciones GGUF ni de otro tipo |
| Idiomas soportados | Inglés únicamente |
| Licencia | MIT |
| Formato de pesos | safetensors, con diseño y disposición de archivos propios no compatibles con `transformers`, llama.cpp ni el widget de Hugging Face |
| Capas | 8 |
| Dimensión del modelo (width) | 384 |
| Cabezas de atención | 6 |
| Dimensión feed-forward | 1.024 |
| Vocabulario | 8.192 piezas |
| Tokens de entrenamiento | Aproximadamente 39,9 millones de piezas |
| Tiempo de entrenamiento | 4 h 50 min de entrenamiento + 1 h 22 min de aprendizaje por refuerzo |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 8 capas, anchura 384, 6 cabezas de atención y anchura feed-forward de 1.024, con normalización RMS, posiciones rotatorias, activación SwiGLU y pesos compartidos entre la capa de entrada y la de salida. El entrenamiento se realizó íntegramente en Rust sobre un MacBook con chip M2, con un total de 6 horas y 12 minutos divididas en dos fases: 4 horas y 50 minutos de preentrenamiento sobre aproximadamente 39,9 millones de piezas de texto, y 1 hora y 22 minutos de aprendizaje por refuerzo.

Los datos de entrenamiento provienen de cinco conjuntos públicos: SODA (Allen Institute for AI, CC BY 4.0, solo el archivo de validación, con nombres sustituidos y preguntas sobre archivos generadas a partir de sus historias), Synthetic-Persona-Chat (Google, CC BY 4.0, con nombres sustituidos), Everyday Conversations (Hugging Face, Apache 2.0, saludos y preguntas cortas), TinyStories (Ronen Eldan y Yuanzhi Li, CDLA-Sharing 1.0, solo validación, con historias cortas seleccionadas y una petición añadida a cada una) y smol-smoltalk (Hugging Face, Apache 2.0, solo el archivo de test, con preguntas cortas y el primer párrafo de sus respuestas). Los chats básicos y las respuestas de ejemplo para el aprendizaje por refuerzo se crearon para el proyecto con ayuda de Claude. El autor indica que el código, la documentación, la model card y los chats de ejemplo se elaboraron con Claude, con supervisión humana en las decisiones y en la evaluación.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno cortos.
- Comportamientos entrenados específicamente mediante refuerzo: disculparse, admitir lo que no sabe y mantener una respuesta correcta.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidad multilingüe nula: solo inglés.
- No tiene visión, audio ni modo de razonamiento extendido.
- En la aplicación Quillhat, el programa (no el modelo) realiza los cálculos, la búsqueda de significados, la gestión de nombres y la localización de frases en archivos; el modelo por sí solo es malo en esas tareas.

## Casos de uso

- Chat local de demostración en macOS: el modelo es el motor de Quillhat, una aplicación que se ejecuta íntegramente en un Mac con Apple silicon y que permite conversar sin conexión con un modelo de 69 MB en pesos de 32 bits.
- Prototipado educativo de entrenamiento de LLM: sirve como referencia reproducible para estudiar un pipeline completo de preentrenamiento más aprendizaje por refuerzo en hardware de consumo, con código en Rust disponible en GitHub.
- Evaluación de arquitecturas de transformers pequeños: su configuración (8 capas, 384 de anchura, RoPE, SwiGLU, embeddings compartidos) permite experimentar con variantes y comparar curvas de entrenamiento en un portátil.
- Generación de respuestas conversacionales breves en inglés: adecuado para diálogos de saludos, preguntas simples y respuestas de una o dos frases, siempre que el contexto no supere los 512 tokens.
- Base para experimentos de ajuste con datos propios: al ser entrenado desde cero y con licencia MIT, puede servir como punto de partida para investigar ajuste fino en dominios muy acotados, aunque el formato de pesos propio obliga a usar el código Rust del proyecto.
- Pruebas de comportamiento social del modelo: los tests propios del autor evalúan disculpas, reconocimiento de límites y persistencia en una respuesta correcta, lo que lo hace útil como banco de pruebas para medir hasta qué punto un SLM de 17 millones de parámetros aprende esos comportamientos.

## Benchmarks y rendimiento

El autor publica únicamente evaluaciones propias y advierte explícitamente de que no son comparables con benchmarks públicos.

| Prueba | Resultado |
|---|---|
| Examen de 160 preguntas, antes del último aprendizaje por refuerzo | 56 de 160 |
| Examen de 160 preguntas, después del último aprendizaje por refuerzo | 139 de 160 |
| Comparación ciega de chat ordinario, 50 pares de respuestas | 14 mejores, 11 peores, 25 similares |

Las preguntas del examen no se usaron en entrenamiento, pero son del mismo tipo que las usadas en entrenamiento (disculparse, admitir lo que no sabe, mantener una respuesta correcta). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 69 MB en pesos de 32 bits; el modelo cabe holgadamente en cualquier GPU de consumo e incluso en memoria unificada de un portátil.
- GPU recomendadas: no se documentan requisitos de GPU; el desarrollo y la inferencia de referencia se hicieron en un MacBook con chip M2 (Apple silicon).
- Cabe en GPU de consumo: sí, con enorme margen, dado su tamaño de 17,3 millones de parámetros.
- Opciones de despliegue: únicamente el programa Quillhat (binario para macOS con Apple silicon, descargable desde GitHub). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`, porque el modelo tiene un diseño y una disposición de archivos propios. Para integrarlo en otro programa hay que partir de `src/model.rs` y `src/tokenizer.rs` del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad de despliegue | Rendimiento |
|---|---|---|---|---|---|
| Wizard v1.0 flash | 17,3 M | 512 tokens | MIT | Solo Quillhat / código Rust propio | Evaluaciones propias: 139/160 tras RL |
| TinyStories (modelos de referencia) | Del orden de 1 M a 33 M | No disponible | CDLA-Sharing 1.0 (dataset) | `transformers` en la mayoría de variantes publicadas | No disponible en la información proporcionada |
| SmolLM2-135M | 135 M | No disponible en la información proporcionada | Apache 2.0 | `transformers`, llama.cpp y otros | No disponible en la información proporcionada |

La comparación con TinyStories y SmolLM2-135M es orientativa: el primero comparte fuente de datos (TinyStories) y el segundo es el SLM inglés más cercano en tamaño de la familia SmolLM. No se dispone de datos de benchmarks comunes para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Conoce pocos hechos y puede afirmar cosas incorrectas con seguridad.
- Solo entiende inglés.
- Olvida el inicio de conversaciones largas; el contexto es de 512 tokens.
- No fue evaluado en seguridad ni en sesgos.
- Por sí solo es malo en cálculos, significados de palabras, nombres y búsqueda de frases en archivos; en Quillhat esas funciones las resuelve el programa.
- El formato de pesos y la arquitectura son propios: no se puede cargar con `transformers`, llama.cpp ni el widget de Hugging Face.
- Aunque la licencia es MIT y permite uso comercial, buena parte del texto de entrenamiento fue generado por otros modelos (GPT, Llama, InstructGPT); el autor advierte de que no ha verificado si las condiciones de esos modelos añaden restricciones.
- Los datasets SODA y TinyStories se usaron solo en su archivo de validación, y smol-smoltalk solo en su archivo de test; esto limita la diversidad y el volumen efectivo de datos.
- El propio autor recomienda usarlo por diversión y no para nada importante.
- El repositorio tiene 17 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshs43-junyeong/wizard-v1.0-flash
- Repositorio GitHub (Quillhat): https://github.com/gshs43-junyeong/quillhat-ai
- Sitio web de Quillhat: https://quillhat-ai.pages.dev
- Página del modelo con respuestas reales: https://quillhat-ai.pages.dev/#model
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset Synthetic-Persona-Chat: https://huggingface.co/datasets/google/Synthetic-Persona-Chat
- Dataset Everyday Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Claude (Anthropic): https://claude.com
