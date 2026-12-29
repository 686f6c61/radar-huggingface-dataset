# MaxiAllen97/Hindsight-2326

## Resumen

Hindsight-2326 es una adaptación de Qwen3-14B publicada por el usuario MaxiAllen97 en formato GGUF, diseñada para interpretar un personaje: una supuesta superinteligencia del año 2326 que responde en directo desde ese futuro ficticio. El autor declara explícitamente que no ha reentrenado los pesos: son los de Qwen3-14B sin modificar, y toda la capa de "personaje" reside en la plantilla de chat, que inyecta un mundo escrito de 120 hechos, reglas, un filtro para mensajes serios y respuestas fijas.

La propuesta es relevante como ejemplo de personalización sin fine-tuning: en lugar de ajustar pesos, se construye un system prompt estructurado dentro del chat template que cualquier aplicación compatible con la plantilla aplica automáticamente, sin que el usuario tenga que redactar un prompt. El modelo base, Qwen3-14B, es un transformer denso de 14.768.307.200 parámetros con licencia Apache 2.0, y el repositorio ocupa 9,0 GB en cuantizaciones GGUF.

El caso de uso principal es narrativo y de worldbuilding conversacional en inglés: ficción interactiva, juegos de rol y demostraciones creativas. No está pensado como modelo de propósito general para producción, y su autor lo presenta como un experimento de cápsula del tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no detalladas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer denso de aproximadamente 14,8 mil millones de parámetros. El autor indica que no ha realizado ningún entrenamiento nuevo: los pesos son los publicados por el equipo de Qwen, sin cambios. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, más allá de lo que corresponda al modelo base original.

La innovación técnica de esta ficha no está en los pesos, sino en el envoltorio: la plantilla de chat contiene un texto de mundo con 120 hechos y 60 malentendidos históricos sobre nuestra época, además de un mecanismo de recuperación léxica que, tras cada mensaje del usuario, busca qué hechos encajan con las palabras empleadas (a partir de una lista de palabras cotidianas por hecho, en `data/find.txt`) y añade un recordatorio oculto al modelo para que los use. También incluye reglas especiales, como que un mensaje con números y la expresión "step by step" solicite la suma sin relato. El autor documenta que probó a entrenar alrededor de una docena de versiones sobre Qwen3-4B y Qwen3-8B y que ninguna superó su propio examen, con fallos como memorizar frases y colocarlas fuera de contexto o entrar en bucles de repetición; de ahí la decisión de no reentrenar.

## Capacidades

- Generación de texto conversacional en inglés con un personaje consistente: una superinteligencia del año 2326.
- Recuperación léxica de hechos del mundo ficticio mediante la plantilla de chat, sin intervención del usuario.
- Respuestas fijas y filtro para mensajes serios, según describe el autor.
- Razonamiento y matemáticas heredados de Qwen3-14B (el autor menciona un modo "step by step" para sumas).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, heredada del modelo base.
- Capacidades de código, tool calling y agentes: no documentadas específicamente para esta adaptación; dependen del modelo base y no se detallan en la información disponible.
- Capacidad multilingüe: limitada al inglés según los metadatos del repositorio.
- Modo de pensamiento (etiquetas think): no se documenta su comportamiento en esta adaptación.

## Casos de uso

- Ficción interactiva y juegos de rol: el modelo mantiene un personaje con memoria de un mundo de 120 hechos y responde en personaje sin que el usuario tenga que escribir un system prompt, gracias a que el contexto viaja en la plantilla de chat.
- Demostraciones educativas de personalización sin fine-tuning: sirve para ilustrar cómo un chat template bien diseñado con recuperación léxica puede modificar el comportamiento de un modelo sin tocar los pesos, útil en talleres y cursos.
- Prototipado de narrativa transmedia: escritores pueden consultar al "historiador del futuro" para generar material de worldbuilding coherente con un canon escrito, y luego editar el texto de mundo en `data/world.txt` para adaptarlo a su propio universo.
- Experiencias conversacionales en eventos o instalaciones: al ejecutarse en GGUF sobre hardware modesto, puede desplegarse en local para demos de cara al público donde la latencia y la privacidad importan más que la precisión factual.
- Generación de contenido creativo con tono definido: recetas, chistes o noticias "del futuro" con un registro característico, útil para prototipos de apps de entretenimiento.
- Evaluación comparativa de técnicas de prompting: investigadores pueden usar el repositorio como caso de estudio reproducible para medir el efecto de la inyección de contexto en plantilla frente a system prompts convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona un "examen" propio que utilizó para evaluar sus intentos de fine-tuning, pero no se incluyen puntuaciones ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,0 GB en GGUF; según la cuantización elegida, la inferencia de un modelo de 14,8 mil millones de parámetros suele requerir entre 9 y 30 GB de VRAM (cifras orientativas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar uso en GPUs de 24 GB o superiores (RTX 4090, A100, H100) con cuantizaciones altas, y en GPUs de 12-16 GB con cuantizaciones más agresivas.
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090 con cuantizaciones Q4-Q5; no confirmado por el autor.
- Opciones de despliegue: al ser GGUF, es compatible con llama.cpp y derivados como Ollama; el repositorio incluye un notebook de Colab (`talk.ipynb`) para ejecutarlo en la nube. Compatibilidad con vLLM o TGI no está documentada para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindsight-2326 | 14,8 B | No disponible | Personaje de ficción sobre Qwen3-14B, sin reentrenar | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-14B | 14,8 B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente soportado |
| Talkie-13B (colección talkie-lm) | 13 B | No disponible | Personaje ambientado en 1930, citado por el autor como precedente | No disponible en esta ficha | Hugging Face |

La comparación con Talkie es la más directa: ambos son modelos de personaje con una época ficticia, pero Hindsight no modifica pesos y apuesta por la plantilla de chat, mientras que Talkie es una colección de modelos de 13B. Frente a Qwen3-14B, la diferencia es exclusivamente de envoltorio: mismas capacidades base, distinto comportamiento conversacional.

## Limitaciones y advertencias

- Los pesos son idénticos a Qwen3-14B: los sesgos, la tasa de alucinación y las limitaciones del modelo base se heredan sin cambios.
- El "mundo" de 120 hechos es ficción declarada por el autor; no debe interpretarse como información factual y el propio autor advierte que no es una previsión.
- El mecanismo de recuperación léxica depende de listas de palabras escritas a mano; puede fallar con paráfrasis, sinónimos o mensajes fuera del vocabulario previsto.
- Soporte exclusivo de inglés según los metadatos; el rendimiento en castellano no está documentado.
- La longitud de contexto efectiva no está especificada, y el texto de mundo inyectado en la plantilla consume parte de la ventana disponible.
- El autor documenta que sus intentos de fine-tuning sobre modelos más pequeños fracasaron con memorización y repetición; esto sugiere que el comportamiento del personaje depende frágilmente de la plantilla y puede degradarse con prompts largos o no estándar.
- Licencia Apache 2.0 en el repositorio, pero conviene verificar las condiciones del modelo base Qwen3-14B antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MaxiAllen97/Hindsight-2326
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Notebook de demostración en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/MaxiAllen97/Hindsight-2326/blob/main/talk.ipynb
- Colección Talkie (precedente citado por el autor): https://huggingface.co/collections/talkie-lm/talkie-13b
- Texto del mundo ficticio: https://huggingface.co/MaxiAllen97/Hindsight-2326/blob/main/data/world.txt
- Lista de palabras para recuperación léxica: https://huggingface.co/MaxiAllen97/Hindsight-2326/blob/main/data/find.txt
