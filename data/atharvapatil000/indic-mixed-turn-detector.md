# atharvapatil000/indic-mixed-turn-detector

## Resumen

indic-mixed-turn-detector es un clasificador de texto en formato ONNX que determina si un interlocutor ha terminado de hablar o solo ha hecho una pausa en una conversación de agente de voz. Lo desarrolla el usuario de Hugging Face atharvapatil000 y está destilado a partir de un profesor Gemma 4 E2B ajustado específicamente para detección de fin de turno. El modelo estudiante es mmBERT-small de jhu-clsp, un transformer compacto multilingüe.

El problema que resuelve es concreto: los bots de voz suelen usar temporizadores de silencio para decidir cuándo responder, pero los hablantes de lenguas indias pausan antes del verbo final, dictan números con pausas o usan muletillas, lo que provoca interrupciones o latencia artificial. El modelo analiza el contenido del texto (transcripción del llamante y última pregunta del bot) y clasifica si hay fin de turno con una latencia de 3,5 ms en int8 sobre CPU y 6,2 ms en fp32.

Cubre seis lenguas indias (hindi, marathi, gujarati, bengalí, tamil y telugu) tanto en escritura nativa como romanizada o mezclada con inglés, más inglés, lo que suma 13 etiquetas de idioma-escritura. Con 438 MB en int8 y 564 MB en fp32, se ejecuta sin GPU y su licencia MIT permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (destilado de mmBERT-small, jhu-clsp) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (438 MB), fp32 (564 MB) |
| Idiomas soportados | Hindi, marathi, gujarati, bengali, tamil, telugu (escritura nativa, romanizada y mezclada con inglés) e inglés; 13 etiquetas |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencia basado en mmBERT-small de jhu-clsp, una familia de encoders multilingües compactos. Sobre este estudiante se aplicó destilación de conocimiento desde un profesor Gemma 4 E2B que el autor ajustó para la tarea de detección de fin de turno. La salida es una clasificación binaria por etiqueta de idioma-escritura: fin de turno (el bot debe responder) o turno en curso (el bot debe esperar).

El diseño clave es la consciencia de escritura (*script-aware*): cada lengua india tiene dos etiquetas, una para texto íntegramente en escritura nativa y otra para texto que contiene letras latinas (romanización completa o mezcla con inglés). La entrada combina la transcripción del llamante y la última pregunta del bot, de modo que el modelo puede usar el contexto de la pregunta para juzgar si la respuesta está completa. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de fin de turno frente a turno en curso a partir de la transcripción del llamante y la última pregunta del bot.
- Manejo de *code-mixing*: transcripciones con palabras nativas en escritura nativa y palabras inglesas en alfabeto latino, o romanizadas por completo.
- Cobertura de 13 etiquetas idioma-escritura: `hi`, `mr`, `gu`, `bn`, `ta`, `te`, `hi-Latn`, `mr-Latn`, `gu-Latn`, `bn-Latn`, `ta-Latn`, `te-Latn` y `en`.
- Detección de pausas que no constituyen fin de turno: pausa antes del verbo final (que en estas lenguas va al final), frase colgada de un conector ("pero…", "and then…"), dictado de números ("nueve ocho siete seis…") y muletillas ("umm…").
- Inferencia en CPU con latencia de milisegundos, sin necesidad de GPU.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador de texto.

## Casos de uso

- Atención al cliente telefónica en lenguas indias: el bot consulta la clasificación tras cada transcripción parcial para decidir si responde o espera, evitando interrumpir al llamante durante pausas antes del verbo final.
- Integración en agentes de voz con barge-in: al clasificar el contenido y no solo el silencio, el agente puede responder de inmediato a respuestas cortas completas ("sí", "a las diez") y mantener la escucha en pausas de duda.
- Dictado de números de teléfono o identificadores: el modelo espera cuando la secuencia está incompleta ("nueve ocho siete seis…") y solo cede el turno cuando la cifra finaliza.
- Sistemas de IVR multilingües con *code-mixing*: el etiquetado por escritura permite adaptar el umbral o el comportamiento del bot según el llamante hable en escritura nativa, romanizada o mezclada, sin un paso previo de detección de idioma.
- Despliegue en *edge* o servidores sin GPU: al ocupar 438 MB en int8 y ejecutarse en 3,5 ms en CPU, cabe en infraestructura de bajo coste para centros de llamadas con alto volumen de sesiones concurrentes.
- Enrutamiento y analítica de conversaciones: las etiquetas de fin de turno y de idioma-escritura pueden alimentar métricas de calidad (interrupciones del bot, latencia percibida) y la segmentación posterior de transcripciones.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Conjunto de evaluación | Metrica | Valor |
|---|---|---|---|
| Deteccion de fin de turno | Turnos de conversacion reservados, 13 etiquetas idioma-escritura | AUC media | 0,974 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU.
- Tamaño en disco: 438 MB en int8 y 564 MB en fp32; el repositorio completo ocupa 1,0 GB.
- Latencia declarada en CPU: 3,5 ms en int8 y 6,2 ms en fp32 (mediana).
- GPU recomendadas: no disponibles; al ser un clasificador de 438–564 MB, cualquier GPU consumer (por ejemplo, RTX 4090) lo ejecutaría con holgura, pero no es el escenario objetivo.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| indic-mixed-turn-detector | Clasificador ONNX (mmBERT-small destilado) | 438 MB (int8) / 564 MB (fp32) | no disponible | AUC media 0,974 en 13 etiquetas | MIT |
| jhu-clsp/mmBERT-small | Encoder multilingüe base | no disponible | no disponible | no disponible | no disponible |
| Gemma 4 E2B (profesor ajustado) | LLM generativo | no disponible | no disponible | no disponible para esta tarea | Apache 2.0 (según la model card) |

No se dispone de datos de otros detectores de fin de turno comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El único resultado publicado (AUC media de 0,974) es declarado por el autor y figura como no verificado; no hay evaluación independiente.
- No se documentan sesgos conocidos, pero el modelo se entrenó para seis lenguas indias y su comportamiento en otras lenguas o variantes dialectales no está evaluado.
- Al ser un clasificador, no genera texto y no puede explicar sus decisiones; los errores de clasificación se traducen directamente en interrupciones o esperas excesivas.
- La longitud de contexto no está especificada, por lo que no se garantiza el comportamiento con transcripciones muy largas.
- La calidad depende de la transcripción de entrada: errores de ASR o de identificación de escritura pueden degradar la decisión.
- Licencia MIT: permite uso comercial, modificación y redistribución; el profesor se distribuye con Apache 2.0 según la model card.
- El repositorio no tiene descargas ni *likes* en el momento de la consulta y su creación es reciente, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/atharvapatil000/indic-mixed-turn-detector
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
