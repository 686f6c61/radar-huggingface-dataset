# amandoti/cluemaster-1.0

## Resumen

Cluemaster 1.0 es un ajuste fino (LoRA) de Ministral 3 3B Instruct, desarrollado por el usuario amandoti, especializado en una única tarea: actuar como spymaster (jefe de espías) en el juego de mesa Codenames. El modelo recibe un tablero con las palabras de cada equipo, las neutras y el asesino, junto con las pistas dadas hasta el momento, y devuelve un breve razonamiento seguido de una pista de una sola palabra, un número y las palabras objetivo que conecta.

Se trata de un modelo pequeño (3.429.006.336 parámetros) con una longitud de contexto de 4096 tokens según la configuración recomendada, distribuido en formato GGUF Q4_K_M (2,1 GB) para su uso en Ollama, llama.cpp y LM Studio. Su relevancia radica en que demuestra cómo un ajuste fino de rango 16 sobre un modelo base de 3B puede superar ampliamente a modelos mayores en una tarea acotada y con reglas estrictas, con una tasa de pistas ilegales del 4 % frente al 24-75 % de sus competidores.

El modelo no es conversacional: está entrenado exclusivamente para generar pistas de Codenames y cualquier otra entrada recibe una pista como respuesta. Está publicado bajo licencia Apache 2.0, la misma que el modelo base, y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Ministral 3 3B Instruct) con ajuste fino LoRA |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en Ollama) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,1 GB) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 3B Instruct, un transformer decoder-only de Mistral AI, y se ha ajustado mediante LoRA con rango 16 y alpha 32 aplicado a todas las capas de atención y MLP. El resultado es un adaptador que especializa el modelo base en la generación de pistas de Codenames sin alterar la arquitectura subyacente. El repositorio contiene únicamente el archivo GGUF cuantizado a Q4_K_M, no los pesos completos en safetensors.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que la evaluación se realizó sobre tableros reservados (held-out) sellados antes del entrenamiento, lo que sugiere una separación estricta entre datos de entrenamiento y evaluación. La innovación principal no es arquitectónica sino de especialización: el modelo produce un formato de salida estructurado (brainstorm, pista, número y palabras) que facilita el parseo automático y la integración en un motor de juego.

## Capacidades

- Generación de pistas de Codenames: produce una pista de una palabra, un número (1-4) y las palabras del equipo que conecta.
- Razonamiento breve previo a la respuesta: genera una sección de "brainstorm" que explica la conexión y los riesgos antes de dar la pista final.
- Cumplimiento de reglas del juego: evita pistas que sean palabras del tablero o formas derivadas, y señala riesgos de apuntar a palabras neutras o del oponente.
- Adaptación al estado de la partida: distingue entre fase inicial, media (4 o más palabras propias restantes) y final (3 o menos), con rendimiento variable según la fase.
- Formato de salida estructurado: las líneas `Clue`, `Number` y `Words` permiten extracción programática.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del contexto de una única jugada.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Motor de juego de Codenames automatizado: el modelo se integra como spymaster en una aplicación web o de escritorio que envía el estado del tablero y recibe la pista en formato estructurado, gracias a su salida parseable y a su baja tasa de pistas ilegales (4 %).
- Evaluación de modelos en tareas de razonamiento restringido: Cluebench v1.0 sirve como banco de pruebas para comparar modelos pequeños en una tarea con reglas estrictas y métricas objetivas, usando Cluemaster como referencia.
- Generación de pistas para bots de práctica: permite a jugadores humanos entrenar contra un spymaster artificial que respeta las reglas y ofrece un razonamiento visible sobre sus elecciones.
- Investigación en ajuste fino especializado: sirve como ejemplo reproducible de cómo un LoRA de rango 16 sobre un modelo de 3B supera a modelos de mayor tamaño en un dominio acotado, útil para estudiar transferencia y especialización.
- Despliegue en hardware de consumo: con 2,1 GB en Q4_K_M y unos 3 GB de memoria libre, puede ejecutarse en una GPU de 6 GB o incluso en CPU mediante llama.cpp, lo que lo hace adecuado para demos locales y entornos sin infraestructura dedicada.
- Generación de datos sintéticos para juegos de palabras: las pistas y razonamientos generados pueden emplearse como corpus para entrenar o evaluar otros modelos en tareas de asociación semántica y cumplimiento de restricciones.

## Benchmarks y rendimiento

Los resultados provienen de Cluebench v1.0, evaluado sobre tableros reservados con respuesta única a temperatura 0. Cluemaster se evaluó como archivo Q4_K_M.

| Modelo | Cluebench | Rated good | Acceptable | Legal first try | Illegal | Invalid | Segundos por tablero | Tokens por respuesta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cluemaster 1.0 | 60% | 44% | 68% | 96% | 4% | 0% | 2,5 s | 93 |
| Phi-4 Mini 3.8B | 20% | 17% | 34% | 63% | 37% | 1% | 1,4 s | 33 |
| Granite 4.1 3B | 20% | 12% | 33% | 76% | 24% | 2% | 0,6 s | 19 |
| Ministral 3 3B | 5% | 5% | 19% | 61% | 39% | 6% | 2,8 s | 53 |
| Qwen 3.5 4B | 3% | 13% | 17% | 25% | 75% | 0% | 1,9 s | 29 |

| Modelo | Fresh boards (score) | Good | Acceptable | Illegal |
|---|---:|---:|---:|---:|
| Cluemaster 1.0 | 72 | 45% | 85% | 5% |
| Phi-4 Mini 3.8B | 33 | 32% | 47% | 37% |
| Granite 4.1 3B | 22 | 12% | 37% | 25% |
| Ministral 3 3B | 7 | 8% | 23% | 45% |
| Qwen 3.5 4B | 0 | 2% | 5% | 90% |

| Modelo | Midgame (score) | Good | Acceptable | Illegal |
|---|---:|---:|---:|---:|
| Cluemaster 1.0 | 40 | 32% | 45% | 5% |
| Phi-4 Mini 3.8B | 11 | 5% | 27% | 36% |
| Granite 4.1 3B | 16 | 9% | 27% | 23% |
| Ministral 3 3B | 3 | 0% | 14% | 27% |
| Qwen 3.5 4B | 9 | 23% | 27% | 68% |

| Modelo | Endgame (score) | Good | Acceptable | Illegal |
|---|---:|---:|---:|---:|
| Cluemaster 1.0 | 67 | 54% | 74% | 3% |
| Phi-4 Mini 3.8B | 16 | 16% | 29% | 38% |
| Granite 4.1 3B | 23 | 16% | 34% | 24% |
| Ministral 3 3B | 5 | 7% | 19% | 38% |
| Qwen 3.5 4B | 1 | 15% | 18% | 65% |

Sistema de puntuación: Good = 100 puntos, Ok = 70, Bad o sin pista = 0, Invalid con palabra neutra = −10, Invalid con palabra del oponente = −15, Illegal = −25. Un segmento puntúa 50 % legal, 30 % good y 20 % acceptable, menos penalizaciones, nunca por debajo de cero. Cluebench es la media de los tres segmentos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB de memoria libre con la cuantización Q4_K_M.
- GPU recomendadas: una tarjeta de 6 GB (por ejemplo, RTX 2060, GTX 1660 Ti, RTX 3050) ejecuta el modelo completamente en GPU; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM.
- Opciones de despliegue: Ollama (con el Modelfile proporcionado), llama.cpp y LM Studio.
- Latencia y throughput: 2,5 segundos por tablero y 93 tokens por respuesta en la evaluación de Cluebench; el modelo base sin ajustar tarda 2,8 s y Granite 4.1 3B es el más rápido con 0,6 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cluebench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cluemaster 1.0 | 3,43B | 4096 | 60% | Apache 2.0 | GGUF en Hugging Face |
| Phi-4 Mini 3.8B | 3,8B | no disponible | 20% | no disponible | no disponible |
| Granite 4.1 3B | 3B | no disponible | 20% | no disponible | no disponible |
| Ministral 3 3B | 3B | no disponible | 5% | Apache 2.0 | Hugging Face |
| Qwen 3.5 4B | 4B | no disponible | 3% | no disponible | no disponible |

Cluemaster supera a todos los comparadores en Cluebench (60 % frente al 20 % del siguiente mejor) y reduce drásticamente la tasa de pistas ilegales (4 % frente al 24-75 %). La comparación se limita a la tarea de Codenames; no se dispone de datos de benchmarks generales como MMLU o HumanEval para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Fase media débil: los tableros con 4 o más palabras propias restantes son su caso más flojo, con una puntuación de 40 en Cluebench frente a 72 en tableros nuevos y 67 en fase final.
- Pistas ilegales: alrededor del 4 % de las respuestas individuales son ilegales, principalmente por ser o contener una palabra del tablero; la model card indica que el Studio las filtra.
- No es conversacional: cualquier mensaje que no sea un tablero recibe una pista como respuesta, por lo que no debe usarse como chatbot.
- Solo inglés: no soporta otros idiomas.
- Entrenado para dar pistas, no para adivinar: no puede desempeñar el rol de compañero de equipo que interpreta pistas.
- Respuestas múltiples: el modelo puede seguir escribiendo respuestas adicionales después de la primera, por lo que se recomienda detener la generación tras 400 tokens.
- Temperatura recomendada de 0,3: valores más altos pueden degradar la calidad y aumentar las pistas ilegales.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Ministral 3 3B Instruct de Mistral AI, se deben respetar las condiciones de la licencia del modelo base.
- Riesgo de alucinación: no se han publicado datos específicos sobre sesgos o alucinaciones más allá de las pistas ilegales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amandoti/cluemaster-1.0
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
