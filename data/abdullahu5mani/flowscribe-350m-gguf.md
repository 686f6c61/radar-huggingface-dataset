# Abdullahu5mani/FlowScribe-350M-GGUF

## Resumen

FlowScribe 350M es un modelo de lenguaje de 340 millones de parámetros especializado en la limpieza de dictados: recibe texto transcrito por un motor de reconocimiento de voz (ASR) y lo reescribe tal y como el hablante quiso expresarlo, eliminando muletillas, aplicando autocorrecciones del tipo "el martes, no, mejor el miércoles", añadiendo puntuación y formato, y preservando el resto del contenido. Lo desarrolla el usuario Abdullahu5mani y está construido mediante un ajuste fino completo sobre `ibm-granite/granite-4.0-h-350m`, el modelo híbrido Mamba-2/atención de IBM con un tamaño de pesos totales de 340.332.224 parámetros.

Su relevancia actual radica en que resuelve una etapa concreta del pipeline de transcripción local: la transcripción bruta de Whisper o modelos similares es ruidosa (muletillas, repeticiones, errores de corrección espontánea) y los modelos generalistas de miles de millones de parámetros son caros de servir. FlowScribe ofrece esa limpieza en formato GGUF ejecutable con llama.cpp en torno a 223 ms por dictado (mediana) en un Apple M4 con Metal, y es la etapa de limpieza de la aplicación Taurscribe. La distribución se ofrece en varias cuantizaciones (F16 a Q4_0), con Q8_0 (366 MB) como versión recomendada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 / atención (heredada de Granite 4.0 H 350M) |
| Parametros totales | 340.332.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio base `Abdullahu5mani/FlowScribe-350M` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.0-h-350m`, descrita en la model card como híbrida Mamba-2/atención: combina capas de espacio de estados (Mamba-2) con capas de atención, lo que reduce el coste de secuencias largas y explica el bajo coste por token observado. El ajuste fue un fine-tune completo de 2 épocas sobre 28.702 ejemplos, con learning rate 3e-5 y decaimiento coseno, y batch efectivo de 16.

Los datos de entrenamiento son dictados sintéticos generados por un LLM, con reescrituras limpias como objetivos. Cubren muletillas, autocorrecciones, números e importes, preguntas, listas y comandos de formato, respuestas de una a cinco palabras y casos donde palabras como "no" o "actually" son contenido real y no ruido. No se empleó ningún dictado real en el entrenamiento. El modelo de chat es la plantilla nativa de Granite, con un prompt de sistema fijo ("You are FlowScribe...") y etiquetas de control `engine`, `level`, `app` y `vocab` que se concatenan al turno de usuario, más un bloque opcional `<prev>` con la frase anterior dictada.

## Capacidades

- Limpieza de texto dictado: eliminación de muletillas y falsos arranques, aplicación de autocorrecciones y normalización de números.
- Tres niveles de procesamiento mediante la etiqueta `level`: `verbatim` (solo puntuación, conserva las muletillas), `clean` (elimina muletillas y aplica correcciones) y `formatted` (añade listas, párrafos y comandos de formato).
- Adaptación al destino del texto mediante la etiqueta `app`: `generic`, `chat`, `email`, `notes`, `document`, `ai_prompt`, `code_editor`, `terminal`, `search` y `calendar_task`.
- Vocabulario obligatorio mediante la etiqueta `vocab`, con palabras separadas por `; ` que se respetan literalmente.
- Condicionamiento por el reconocedor de origen con `engine` (`whisper`, `granite`, `qwen3`) para adaptar la puntuación al estilo del ASR.
- Contexto de turno previo mediante `<prev>` para mantener coherencia entre frases consecutivas.
- Salida de texto plano sin preámbulos (el prompt exige "Output only the result").
- No dispone de visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Limpieza de dictados en aplicaciones de notas: FlowScribe actúa como etapa posterior al ASR, convirtiendo transcripciones de Whisper o Granite en texto con puntuación y sin muletillas con 223 ms de latencia mediana, compatible con interfaces de dictado en tiempo casi real.
- Redacción de correos por voz: con `level=clean` y `app=email`, el texto resultante incluye párrafos y puntuación de correo, y conserva cifras literales gracias a la normalización de números e importes vista en entrenamiento.
- Entrada de texto en asistentes de IA: con `app=ai_prompt` el dictado se limpia y se formatea como instrucción dirigida a un modelo, eliminando titubeos que degradan el prompt.
- Redacción de listas y documentos estructurados: `level=formatted` con `app=notes` o `document` produce viñetas, párrafos y cambios de formato a partir de comandos dictados ("punto y aparte", "en lista"), cubiertos explícitamente en los datos de entrenamiento.
- Dictado en editores de código y terminales: `app=code_editor` y `app=terminal` formatean el texto para esos contextos; la etiqueta `vocab` fuerza la grafía exacta de identificadores y nombres de producto (por ejemplo `Zendesk; Taurscribe`).
- Búsqueda por voz: `app=search` reduce el dictado a consultas limpias y breves, beneficiándose del manejo entrenado de respuestas de una a cinco palabras.
- Calendario y tareas: `app=calendar_task` procesa dictados con fechas y correcciones ("el martes, no, el miércoles"), uno de los casos entrenados explícitamente con autocorrecciones.
- Despliegue offline en equipos de consumo: al pesar 366 MB en Q8_0 y ejecutarse en llama.cpp, permite transcripción y limpieza completamente locales sin coste de API.

## Benchmarks y rendimiento

Evaluación sobre 339 dictados reservados nunca vistos en entrenamiento:

| Modelo | Fair match | Word error rate | Palabras inventadas |
|---|---:|---:|---:|
| FlowScribe 350M, Q8_0 | 57,5 % | 5,4 % | 2,7 % |
| FlowScribe 350M, F16 | 57,8 % | 5,3 % | 2,7 % |
| Claude Sonnet 5.5 (API) | 53,1 % | 13,3 % | 9,7 % |
| Claude Opus 5.5 (API) | 57,2 % | 6,9 % | 9,1 % |

"Fair match" es la coincidencia con la referencia hasta diferencias que no alteran el texto. El autor advierte que la referencia sigue su estilo de casa, el mismo usado en entrenamiento, por lo que la comparación favorece al modelo propio. Sobre 222 dictados reales del autor (solo test), en 6 se perdió contenido significativo y no hubo bucles de repetición.

Comparativa de cuantizaciones (dictados reales):

| Cuantización | Tamaño | Fair match | Palabras perdidas | Tiempo típico |
|---|---:|---:|---:|---:|
| F16 | 685 MB | 57,8 % | 12 | 287 ms |
| Q8_0 | 366 MB | 57,5 % | 13 | 223 ms |
| Q6_K | 284 MB | 55,8 % | 15 | 206 ms |
| Q5_K_M | 252 MB | 56,0 % | 16 | 198 ms |
| Q4_K_M | 223 MB | 54,6 % | 19 | 189 ms |
| Q4_0 | 216 MB | 47,8 % (fair match) | no disponible | no disponible |

La decodificación recomendada es greedy (temperatura 0) con un presupuesto de `len(text) / 3 + 48` tokens de salida.

## Requisitos de hardware

- Memoria: 366 MB en Q8_0 (recomendado) y 685 MB en F16, más la memoria de contexto; cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPUs: funciona en CPU y en GPU consumer (RTX 3060 en adelante, RTX 4090, etc.); no requiere A100 ni H100. El benchmark del autor usa un Apple M4 Mac mini con Metal.
- Latencia: 223 ms de mediana (p50) y 276 ms de media por dictado en Q8_0 sobre apple M4 con Metal; entre 189 y 287 ms según cuantización.
- Despliegue: llama.cpp (`llama-cli` en el ejemplo de la model card); compatible con endpoints y con el formato GGUF estándar.
- Throughput en lote: no disponible. No se indican cifras para vLLM ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Fair match / WER |
|---|---|---|---|---:|---|
| FlowScribe 350M (Q8_0) | 340 M | no disponible | Limpieza de dictado en inglés | Apache 2.0 | 57,5 % / 5,4 % |
| Claude Sonnet 5.5 (API) | no disponible | no disponible | Propósito general | Propietaria | 53,1 % / 13,3 % |
| Claude Opus 5.5 (API) | no disponible | no disponible | Propósito general | Propietaria | 57,2 % / 6,9 % |
| Granite 4.0 H 350M | 350 M | no disponible | Propósito general | Apache 2.0 | no evaluado en la model card |

La única comparación publicada en la información disponible frente a modelos generalistas es con Sonnet 5.5 y Opus 5.5, que empeoran notablemente en palabras inventadas (9,7 % y 9,1 % frente a 2,7 %) con inferencia muy superior en coste. El modelo base Granite 4.0 H 350M comparte tamaño y licencia, pero no está especializado ni evaluado en la tarea de limpieza de dictados.

## Limitaciones y advertencias

- Solo inglés: la model card declara explícitamente que el modelo es English only, por lo que no se recomienda su uso con dictados en castellano u otros idiomas sin ajuste nuevo.
- Procesa un dictado por vez: los dictados largos deben dividirse en fragmentos de unos pocos cientos de palabras.
- En modo `clean` puede recortar contenido en dictados largos y divagantes; el autor recomienda `verbatim` cuando cada palabra importa.
- Riesgo de números inventados: se indica comprobar las cifras contra la transcripción; Taurscribe rechaza cualquier salida que contenga un número no pronunciado por el hablante. Esto revela que el modelo, pese a la baja tasa de palabras inventadas (2,7 %), tiene un fallo específico en la manipulación numérica.
- El prompt de sistema debe ser exactamente el provisto y la plantilla de chat es la de Granite; usar otro formato o plantilla puede degradar la salida.
- La evaluación compara frente a referencias en el estilo de casa del autor, lo que favorece al modelo; los números no deben interpretarse como una comparación externa neutral.
- Es un modelo solo de generación de texto: no realiza ASR, no tiene tool calling, no es multilingüe y no soporta visión ni audio.
- Licencia Apache 2.0, compatible con uso comercial, pero conviene verificar las condiciones del modelo base de IBM (también Apache 2.0 según la model card).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Abdullahu5mani/FlowScribe-350M-GGUF
- Pesos safetensors: https://huggingface.co/Abdullahu5mani/FlowScribe-350M
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Aplicación Taurscribe: https://github.com/Abdullahu5mani/Taurscribe
