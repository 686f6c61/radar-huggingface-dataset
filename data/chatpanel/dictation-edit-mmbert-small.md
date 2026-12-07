# ChatPanel/dictation-edit-mmbert-small

## Resumen

ChatPanel/dictation-edit-mmbert-small es un modelo de clasificación de intenciones y etiquetado de tokens (token classification) diseñado específicamente para edición por voz en aplicaciones de dictado. Lo desarrolla ChatPanel y se apoya en el encoder multilingüe jhu-clsp/mmBERT-small (140 millones de parámetros), sobre el que se añaden tres cabezas: una de clasificación de tipo de edición (8 clases), una de alcance (5 clases) y una de etiquetado BIO sobre los tokens de la utterance (6 etiquetas). El modelo no genera texto: decide qué hace una frase dictada ("scratch that", "change Tuesday to Thursday", "switch to Telugu") dado el final del texto ya escrito.

La relevancia del modelo está en su planteamiento de seguridad: como solo clasifica y etiqueta, las palabras de una edición siempre provienen de la propia utterance, de modo que el modelo no puede introducir palabras que nadie dijo en una transcripción. Está cuantizado a int8 (142 MB) y se ejecuta en CPU de portátil en unos 4 ms por decisión, lo que lo hace viable en el navegador mediante transformers.js y ONNX.

El contexto de entrada es de 160 tokens en total (utterance más el final del texto escrito, truncado por la izquierda) y cubre nueve lenguas: inglés, español, francés, alemán, hindi, hinglish en alfabeto latino, telugu, chino y japonés. La licencia es MIT, igual que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con tres cabezas: clasificación de tipo (kind), clasificación de alcance (scope) y etiquetado de tokens BIO |
| Parámetros totales | 140 M (modelo base; el modelo completo añade las cabezas, cifra exacta no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 160 tokens en total (utterance + final del texto escrito, truncado por la izquierda) |
| Tipos de cuantización | int8, cuantización dinámica per-channel (`onnx/model_quantized.onnx`, 142 MB) |
| Idiomas soportados | en, es, fr, de, hi, te, zh, ja (más hinglish en alfabeto latino en el entrenamiento) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8); tokenizer en `tokenizer.json` / `tokenizer_config.json`; etiquetas en `labels.json` |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de 140 millones de parámetros y más de 1.800 lenguas, con tokenizador de tipo Gemma 2. Sobre la salida media del encoder (mean pooling) se montan dos cabezas de clasificación —tipo de edición (`kind`, 8 clases) y alcance (`scope`, 5 clases)— y una cabeza de token classification sobre cada token con 6 etiquetas BIO (`new`, `find`, `to`, `spk`, `name`, `lang`). Las tres cabezas se entrenan conjuntamente durante dos épocas con AdamW, learning rate de 5e-5 para el encoder y 10 veces mayor para las cabezas, con batch de 32. La entrada es un par formado por la utterance y el final del texto ya escrito.

El conjunto de entrenamiento son 40.000 ejemplos generados en nueve lenguas. Las frases habladas y el texto escrito provienen de Amazon MASSIVE 1.1 (CC BY 4.0); los comandos se redactaron por lengua, incluyendo frases que solo suenan a comando ("I told her to scratch that plan"). Cada ejemplo se validó ejecutándolo a través del código de edición antes de conservarlo, y una de cada cinco formulaciones se reservó para validación. El modelo no genera texto en ningún caso: la decodificación consiste en leer las etiquetas de tipo y alcance y reconstruir los slots a partir de las palabras de la utterance.

## Capacidades

- Clasificación de la intención de una utterance de dictado en 8 tipos: `text`, `scratch`, `replace`, `change`, `rename_speaker`, `language`, `transform` y `transform_stop`.
- Determinación del alcance de la edición en 5 valores: `none`, `last_sentence`, `last_paragraph`, `all` y `from_now_on` (modo de reescritura permanente).
- Etiquetado BIO de tokens con 6 etiquetas para extraer slots (texto a buscar, texto de reemplazo, hablante, nombre, idioma) directamente de las palabras de la utterance.
- Distinción entre comandos reales y contenido que solo se parece a un comando, con umbral de confianza softmax de 0,9: por debajo se trata como `text`.
- Soporte multilingüe en nueve lenguas, incluyendo hinglish en alfabeto latino.
- Ejecución en navegador y en CPU de portátil mediante transformers.js y ONNX Runtime (int8).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Edición por voz en aplicaciones de dictado: el modelo decide si una frase dictada es texto normal o un comando ("scratch that", "change Tuesday to Thursday") y extrae los slots necesarios, con 4 ms por decisión en CPU.
- Reescritura de texto dictado: detecta peticiones como "make that more formal" o "from now on, everything I say in emoji" y activa el modo `transform` con el alcance adecuado (`last_sentence`, `last_paragraph`, `from_now_on`).
- Gestión de hablantes en transcripciones de reuniones: reconoce "speaker 3 is Sam" y etiqueta el nombre y el hablante para renombrar segmentos de la transcripción.
- Cambio de idioma en mitad de una sesión: interpreta "switch to Telugu" y activa el idioma de dictado correspondiente entre las nueve lenguas soportadas.
- Filtro de seguridad en pipelines de dictado: al clasificar sin generar, impide que un comando mal interpretado introduzca palabras que el usuario no dijo; el umbral de 0,9 y el fallback a `text` refuerzan esta garantía.
- Despliegue en el navegador o en dispositivos de bajos recursos: el ONNX int8 de 142 MB se ejecuta con transformers.js sin GPU, adecuado para extensiones de navegador o aplicaciones de escritorio.
- Preprocesado de comandos en asistentes de voz: como paso previo a un motor de edición basado en reglas, clasifica la intención y extrae los slots para que las reglas apliquen la operación concreta.

## Benchmarks y rendimiento

Evaluación sobre 60 escenarios reservados (comandos, contenido que parece comando, nombrado de hablantes, cambios de idioma, reescrituras, sesiones multi-paso, intentos de borrar una reunión por voz y las nueve lenguas), con formulaciones no vistas en entrenamiento:

| Modelo | Escenarios correctos | Comandos correctos | Contenido mal leído como comando | Tiempo por decisión |
|---|---|---|---|---|
| Este modelo (int8, CPU, umbral 0,9) | 95 % | 93 % | 0 % | 4 ms |
| Apple on-device foundation model (51 escenarios) | 80 % | 71 % | 0 % | 950 ms |
| Qwen3-0.6B, Gemma 3 1B (modelos de chat generales) | ~38 % | ~10 % | 0 % | ~250 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la versión int8; el modelo está pensado para CPU. En GPU, el peso del ONNX int8 es de 142 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte de ONNX Runtime puede ejecutarlo, pero no es el escenario objetivo.
- Cabe en cualquier CPU de portátil moderna: el autor reporta 4 ms por decisión en CPU.
- Opciones de despliegue: transformers.js y ONNX Runtime (formato nativo del repo); no se distribuyen pesos en safetensors ni GGUF, por lo que llama.cpp, Ollama, vLLM o TGI no son vías directas sin conversión.
- Latencia y throughput: 4 ms por decisión en CPU con int8; el throughput exacto en lote no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dictation-edit-mmbert-small | 140 M (base) + cabezas | 160 tokens | Clasificación de intención y slots para edición por voz | MIT | Hugging Face (ONNX int8, transformers.js) |
| Apple on-device foundation model | No disponible | No disponible | Modelo fundacional on-device para tareas generales | No disponible | Integrado en plataformas Apple |
| Qwen3-0.6B | 0,6 B | No disponible en la información | Chat general | No disponible en la información | Hugging Face |
| Gemma 3 1B | 1 B | No disponible en la información | Chat general | No disponible en la información | Hugging Face |

En la evaluación del autor, este modelo supera ampliamente a los modelos de chat generales de tamaño similar en la tarea específica de clasificación de comandos de dictado (93 % frente a ~10 % de comandos correctos) y es mucho más rápido (4 ms frente a ~250 ms y 950 ms).

## Limitaciones y advertencias

- Entrenado sobre texto generado, no sobre habla transcrita: no cubre aún peculiaridades de la transcripción automática ("Scratch. That.").
- En chino y japonés los tokens pueden cruzar límites de palabra, por lo que un slot puede arrastrar un carácter extra.
- Formulaciones muy alejadas del entrenamiento (por ejemplo "never mind, start over") pueden clasificarse como `text`; es la dirección segura, ya que se conservan las palabras del usuario.
- El modelo decide pero no aplica la edición: debe combinarse con reglas que preserven lo escuchado (solo quien dicta borra palabras por voz, las eliminaciones grandes piden confirmación y el original se conserva para deshacer).
- Riesgo de alucinación bajo por diseño (no genera texto), pero puede clasificar mal comandos ambiguos o de baja confianza; el umbral de 0,9 mitiga este caso.
- Contexto limitado a 160 tokens en total, lo que restringe la cantidad de texto previo visible para resolver referencias.
- Licencia MIT, sin restricciones conocidas para uso comercial; el entrenamiento usa Amazon MASSIVE 1.1 (CC BY 4.0) y el modelo base mmBERT (MIT), cuya atribución debe mantenerse.
- No dispone de soporte para tool calling, agentes, visión ni audio; cualquier uso fuera de la clasificación de dictado requiere otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChatPanel/dictation-edit-mmbert-small
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Amazon MASSIVE 1.1: https://github.com/alexa/massive
- Referencia MASSIVE (FitzGerald et al., 2022): no disponible enlace directo en la información proporcionada
- Referencia mmBERT (Marone et al., 2025, Johns Hopkins University): no disponible enlace directo en la información proporcionada
