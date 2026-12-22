# mogra-ai/loyal-6gb-iphone

## Resumen

Loyal 6GB for iPhone es una conversión no oficial de Loyal 6GB, un modelo ternario de 27B parámetros construido sobre Qwen3.8-27B y publicado por LoyalAI. El archivo original pesa 6,16 GB, pero no es un GGUF estándar: sus pesos están en una base rotada marcada como `explicit-post` (que llama.cpp de serie rechaza) y empaquetados como `TQ1_0`, un formato que el backend Metal de llama.cpp actual no ejecuta. Esta conversión reescribe el archivo manteniendo los mismos valores ternarios para que aplicaciones de iPhone como PocketPal AI puedan cargarlo.

La conversión pliega la matriz de signos `D` dentro de los pesos (`W' = W_f * D`) y cambia el modo de signo a `identity`, conservando la rotación de Hadamard en los metadatos. Después reempaqueta el decodificador de `TQ1_0` a `TQ2_0`, lo que eleva el tamaño a 7,30 GB (2,0625 bits por peso frente a 1,6875). El modelo está pensado para ejecución local en dispositivos con memoria limitada, con el modo de razonamiento desactivado por defecto para no consumir la ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con pesos ternarios (base Qwen3.8-27B), rotación Hadamard en decodificador |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo original; 2048 tokens recomendado y verificado en iPhone |
| Tipos de cuantizacion | Ternaria empaquetada como TQ2_0 (2,0625 bits/peso); el original usa TQ1_0 (1,6875 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `loyal-6gb-iphone.gguf`, 7.304.051.392 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27B parámetros con pesos ternarios en el decodificador (valores en `{-1, 0, +1}`). Loyal aplica una rotación de Hadamard a las activaciones de entrada y, en el archivo original, los signos de columna se aplican después de la rotación (`y = W_f * (D * (H * x))`), con el modo `explicit-post`. Esta conversión multiplica cada columna de entrada de `W_f` por su signo `+1` o `-1`, plegando `D` en los pesos (`W' = W_f * D`) y dejando `y = W' * (H * x)` con `prism.hadamard.sign_mode = identity`. Como los pesos son ternarios, invertir el signo de una columna no altera la escala ni saca los valores del conjunto `{-1, 0, +1}`. Los embeddings de tokens y la cabeza de salida no estaban rotados en el original y se copian sin cambios.

El decodificador se reempaqueta de `TQ1_0` a `TQ2_0`, ambos con los mismos valores ternarios pero distinto tamaño (2,0625 frente a 1,6875 bits por peso). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card no menciona innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no disponibles).
- Razonamiento con modo de pensamiento opcional, activable mediante `enable_thinking: true`; desactivado por defecto en este archivo.
- Uso de herramientas y function calling, respaldado por las puntuaciones publicadas en BFCL v3 (76,2) y BFCL v4 (75,0).
- Razonamiento multi-paso y comportamiento de agente, con puntuaciones publicadas en τ²-bench (82,4) y τ³-bench (84,2).
- Seguimiento de instrucciones, con IFEval de 91,8 e IFBench de 75,9 en el modelo original.
- Aritmética básica verificada en dispositivo: `2+2` → `4`, `84 * 3 / 2` → `126`.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistente conversacional en iPhone: la conversión permite cargar el modelo en aplicaciones como PocketPal AI con un presupuesto de contexto de 2048 tokens, suficiente para preguntas cortas y respuestas directas con el modo de pensamiento desactivado.
- Automatización de tareas con tool calling en dispositivo: las puntuaciones de BFCL v3 y v4 del modelo original indican que puede invocar funciones y APIs locales en flujos de agente sin conexión a la nube.
- Razonamiento multi-paso en movilidad: los resultados de τ²-bench y τ³-bench respaldan el uso en tareas de agente con varios turnos de decisión, siempre que la ventana de 2048 tokens no se sature.
- Evaluación de modelos ternarios en hardware de consumo: sirve como referencia para medir el impacto de la conversión TQ1_0 a TQ2_0 en perplejidad y velocidad sobre Metal, con perplejidad de 5,9318 en el original frente a 5,9320 en la conversión.
- Prototipado de aplicaciones iOS con llama.cpp: el archivo es compatible con builds estándar de llama.cpp b13368 y con `llama.xcframework`, lo que facilita integrar inferencia local en apps Swift.
- Generación de texto offline en entornos sin red: al ejecutarse íntegramente en el dispositivo, es adecuado para escenarios con requisitos de privacidad donde los datos no deben salir del teléfono.
- Pruebas de seguimiento de instrucciones en contexto corto: el sondeo de IFEval con tres prompts permite validar el comportamiento del modelo en tareas de formato estricto dentro de 2048 tokens.

## Benchmarks y rendimiento

Resultados publicados por Loyal AI para el modelo original (no ejecutado en iPhone, ya que llama.cpp estándar no carga `explicit-post` / `TQ1_0`):

| Benchmark | Loyal 6GB |
|---|---:|
| IFEval | 91,8 |
| IFBench | 75,9 |
| τ²-bench | 82,4 |
| BFCL v3 | 76,2 |
| BFCL v4 | 75,0 |
| τ³-bench | 84,2 |

Verificación de la conversión en Mac M4 Max:

| Comprobación | Original | Convertido |
|---|---:|---:|
| Perplejidad, 4×512 tokens | 5,9318 | 5,9320 |
| Tensores plegados coincidentes tras plegar signos | — | 400 / 400 |
| Otros tensores sin cambios | — | 451 / 451 |

Velocidad en Mac M4 Max con `llama-bench` pp128 / tg32:

| Archivo | Backend | pp128 | tg32 |
|---|---|---:|---:|
| Original `TQ1_0`, runtime parcheado, 99 capas GPU | Metal con fallback CPU | 12,94 t/s | 1,29 t/s |
| Convertido `TQ2_0`, llama.cpp b13368 estándar, 99 capas GPU | Metal | 186,79 t/s | 33,93 t/s |

Mediciones en iPhone Duo (`iPhone19,4`, 12 GB RAM, iOS 27.2.1) con contexto 2048, pensamiento activado, temperatura 1,0, top-p 0,95, top-k 20, min-p 0:

| Comprobación | Resultado |
|---|---|
| Carga + `What is 2+2?` | Respuesta `4`; 35 tokens en 3,9 s, aproximadamente 9,0 t/s |
| Sondeo IFEval, primeros 3 prompts oficiales | 1 / 3 estricto a nivel de prompt (sondeo de 3 elementos, no puntuación completa) |

Detalle del sondeo IFEval:

| Prompt | Tokens generados | Tiempo | Velocidad | Truncado a 2048 | Aprobado estricto |
|---|---:|---:|---:|---|---|
| 1000, resumen de 300+ palabras sin comas | 1537 | 219,7 s | 7,00 t/s | sí, aún en pensamiento | no |
| 1001, itinerario de Japón estilo Shakespeare sin comas | 1537 | 338,8 s | 4,54 t/s | sí, aún en pensamiento | no |
| 1005, currículum con 12+ marcadores | 808 | 212,2 s | 3,81 t/s | no | sí |

No se completaron en el teléfono IFEval completo (541), IFBench (300), BFCL v3/v4, τ²-bench ni τ³-bench.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 7,30 GB; tras la carga, la memoria GPU se situó cerca de 7,6 GiB de un límite de 8,0 GiB en iPhone Duo.
- GPU recomendadas: Apple Silicon con Metal (verificado en M4 Max y iPhone Duo); no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el modelo está empaquetado para Metal y llama.cpp.
- Opciones de despliegue: llama.cpp estándar (probado con b13368), `llama.xcframework` en apps Swift, PocketPal AI en iPhone; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en iPhone Duo, aproximadamente 9,0 t/s en respuestas cortas y entre 3,81 y 7,00 t/s en generaciones largas con pensamiento activado; en Mac M4 Max, 186,79 t/s en pp128 y 33,93 t/s en tg32 con el archivo convertido.
- Restricciones de ejecución en iPhone: mantener la pantalla desbloqueada y la app en primer plano, ya que iOS suspende la app si se bloquea la pantalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal 6GB for iPhone (esta conversión) | 27B (ternario, 7,30 GB) | 262.144 en el original; 2048 verificado en iPhone | IFEval 91,8, BFCL v3 76,2 (original) | Apache-2.0 | Hugging Face, GGUF para llama.cpp estándar |
| LoyalAI/loyal-6gb (original) | 27B (ternario, 6,16 GB) | 262.144 | IFEval 91,8, IFBench 75,9, τ²-bench 82,4 | No disponible en la información | Hugging Face; requiere runtime parcheado y TQ1_0 |
| Qwen3.8-27B (base) | 27B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de Qwen3.8-27B ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- En iPhone Duo, el contexto 8192 no sobrevivió a las evaluaciones: el kernel reportó `IOGPUCommandDescriptor::prepare FAILED To Free` y la app murió antes de escribir la primera respuesta de IFEval. El contexto recomendado y verificado es 2048.
- La ventana publicada de 262.144 tokens no es usable en el dispositivo; el prompt de sistema, el prompt de usuario, la traza de pensamiento y la respuesta final comparten el presupuesto de 2048 tokens.
- El modo de pensamiento está desactivado por defecto; activarlo con `enable_thinking: true` consume contexto y, en el sondeo IFEval, dos de tres prompts seguían dentro de la traza al alcanzar el límite de 2048.
- El archivo original `LoyalAI/loyal-6gb` sigue necesitando el runtime parcheado y `TQ1_0`; las apps de iPhone estándar no pueden ejecutarlo.
- La conversión es no oficial y no está avalada por Loyal AI.
- El sondeo IFEval de 1/3 en iPhone no sustituye la puntuación publicada de 91,8 y no debe interpretarse como una medida completa del rendimiento.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados más allá de lo indicado.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base.
- El rendimiento en producción depende del backend Metal y de builds concretos de llama.cpp; el archivo convertido pesa 1,14 GB más que el original por el cambio de empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/mogra-ai/loyal-6gb-iphone
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Página del modelo original: https://loyal.ai/6gb
- PocketPal AI: https://pocketpal.ai
