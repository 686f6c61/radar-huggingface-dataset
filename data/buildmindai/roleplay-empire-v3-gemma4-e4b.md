# BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B

## Resumen

Roleplay-Empire-v3-Gemma4-E4B es un adaptador LoRA para roleplay interactivo en chino e ingles, desarrollado por BuildmindAI sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, que a su vez deriva de `google/gemma-4-E4B-it`. El modelo resuelve el problema de la narrativa interactiva abierta en la que un jugador controla a su personaje mientras el modelo interpreta el mundo, los NPC y las consecuencias de cada accion. Es la tercera iteracion de la serie Roleplay Empire en la rama Gemma, y se presenta como el checkpoint maduro de esa rama antes del salto a Qwen3-14B en las versiones v4 y v5.

El adaptador pesa aproximadamente 7.460 millones de parametros segun los safetensors del repositorio (8,4 GB), lo que corresponde al modelo base completo con el LoRA fusionado o empaquetado. Incluye una version GGUF cuantizada en Q8 (`daqi-v3-q8.gguf`) para su uso en llama.cpp y LM Studio. La licencia declarada es Apache 2.0 y los idiomas soportados son chino e ingles.

Su relevancia actual reside en que prioriza respuestas largas (593,1 caracteres de media en el benchmark propio del autor) y una narrativa consistente entre escenarios, con un formato de "un beat por turno" que da al jugador el control de las acciones y dialogos de su personaje. No obstante, el propio autor lo situa por debajo de sus versiones posteriores en las metricas del Donald Roleplay Benchmark v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B) con adaptador LoRA (PEFT) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8 (`daqi-v3-q8.gguf`); base de entrenamiento en 4-bit (bnb-4bit) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una version de entrenamiento en 4 bits del Gemma 4 E4B instruct de Google. La arquitectura subyacente es la de Gemma 4, un transformer decoder-only, y el adaptador se aplica mediante PEFT sobre la base cuantizada con bitsandbytes. El repositorio incluye tanto los pesos del adaptador en safetensors como una version GGUF que incorpora el adaptador fusionado y cuantizado a Q8.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta version (el DPO aparece en la version posterior v4.2 sobre Qwen3-14B). El enfasis declarado del entrenamiento es el roleplay interactivo en chino con respuestas mas largas y un formato narrativo consistente entre escenarios. Una innovacion operativa destacable es el modo "1-beat-rp": cada turno avanza un unico nodo argumental, reservando al jugador la decision de acciones y dialogos. El ejemplo de inferencia desactiva el modo de razonamiento mediante `enable_thinking=False`, lo que sugiere que la base Gemma 4 dispone de un modo de pensamiento opcional.

## Capacidades

- Generacion de texto narrativo y creativo en chino e ingles, orientada a ficcion interactiva.
- Roleplay multi-turno con interpretacion de NPC, descripcion de escenas y consecuencias de las acciones del jugador.
- Modo "1-beat-rp": avance controlado de un nodo argumental por turno, preservando la agencia del jugador.
- Escritura creativa con enfasis en voz de personaje, prosa, subtexto y tension narrativa.
- Generacion de respuestas largas (media de 593,1 caracteres en la suite de evaluacion del autor).
- Soporte de plantilla de chat con system prompt para definir identidad del jugador, NPC y restricciones narrativas.
- Capacidades de vision y tool calling: no disponibles en la informacion proporcionada para este adaptador.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Roleplay interactivo por turnos: el modelo gestiona la narracion del mundo y los NPC mientras el jugador decide acciones y dialogos, gracias al formato de un beat por turno que evita que el modelo usurpe el control del personaje del jugador.
- Escritura creativa asistida en chino: generacion de escenas largas y coherentes con voz de personaje consistente, util para autores que necesitan borradores de ficcion con estilo estable.
- Prototipado de videojuegos narrativos: integracion via llama.cpp o LM Studio con el GGUF Q8 para construir demos de aventuras conversacionales con NPC reactivos.
- Simulacion de personajes para entrenamiento de guionistas: sesiones de improvisacion narrativa donde el modelo encarna varios NPC con personalidades diferenciadas.
- Generacion de contenido para comunidades de rol: partidas asistidas en las que el modelo actua como master de juego, con contexto de escenario definido en el system prompt.
- Evaluacion comparativa de modelos de roleplay: el benchmark DRPB v1 del autor permite usar este checkpoint como referencia base frente a versiones posteriores de la misma serie.
- Despliegue local en hardware de consumo: la cuantizacion Q8 y el soporte de llama.cpp permiten ejecutarlo en equipos sin GPU de datacenter para experimentacion.

## Benchmarks y rendimiento

Resultados del Donald Roleplay Benchmark v1 (DRPB v1) publicados por el autor. La capa 1 mide criterios basados en reglas sobre un conjunto fijo de preguntas; la capa 2 es la evaluacion de dos jueces sobre 18 casos anonimizados (voz de personaje, prosa y subtexto, tension argumental y agencia del jugador), con puntuacion combinada al 50 % entre capas.

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinada |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 (este modelo) | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |

Desglose de la capa 2 para v3 frente a las versiones posteriores:

| Modelo | GPT-6.2-sol /100 (Top-1) | Gemini Neon /100 (Top-1) | Voz | Prosa | Tension | Agencia |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 67,11 (13/18) | 75,72 (17/18) | 19,00 | 19,44 | 18,61 | 14,36 |
| v4.2-dpo | 44,00 (3/18) | 41,33 (0/18) | 12,83 | 11,78 | 11,22 | 6,83 |
| v3 | 40,89 (2/18) | 38,44 (1/18) | 10,14 | 11,06 | 9,50 | 8,97 |

La concordancia Top-1 entre los dos jueces fue de 14/18 (77,8 %). El throughput depende del hardware y del runtime empleado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8 de un modelo de ~7,5 mil millones de parametros requiere aproximadamente 8-9 GB de VRAM o memoria unificada; la version en 4 bits del base reduciria el requisito a unos 5-6 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3090 o RTX 4090 (24 GB) cubre con holgura el Q8; una RTX 4060 Ti de 16 GB o una RTX 3060 de 12 GB tambien deberian bastar para Q8, y GPUs de 8 GB para cuantizaciones menores no publicadas en el repo.
- Cabe en GPU de consumo: si, con la cuantizacion Q8 en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, y Transformers + PEFT + Accelerate con soporte de bitsandbytes para el adaptador sin fusionar. Se requiere un runtime reciente con soporte de Gemma 4.
- Latencia y throughput: el autor reporta 12,05 tok/s para v3 en su entorno de evaluacion, el mas bajo de la serie (frente a 22,91 tok/s de v5). La cifra depende del hardware y del runtime.
- Parametros de muestreo recomendados: `temperature=0.75`, `top_p=0.9`, `top_k=40`, `repeat_penalty=1.12`, `presence_penalty=0.3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DRPB v1 combinada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay-Empire-v3-Gemma4-E4B | 7,46 B | no disponible | 63,41 | Apache 2.0 | Hugging Face (safetensors + GGUF Q8) |
| Roleplay-Empire-v4.2-Qwen3-14B-DPO | no disponible | no disponible | 63,81 | no disponible | Hugging Face |
| Roleplay-Empire-v5-Qwen3-14B | no disponible | no disponible | 82,53 | no disponible | Hugging Face |
| Gemma 4 E4B IT (base) | ~7,5 B (estimado) | no disponible | no evaluado en DRPB | licencia Gemma | Hugging Face |

Dentro de la propia serie, v3 ofrece respuestas mas largas que v4 y v4.2 (593,1 frente a 416,7 y 409,3 caracteres) pero peor puntuacion en la capa 2 de evaluacion subjetiva (39,67 frente a 42,67 de v4.2 y 71,42 de v5). Para alternativas fuera de la serie no se dispone de datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor situa este checkpoint por debajo de sus versiones posteriores (v4.2 y v5) en calidad subjetiva de roleplay; es una version historica de la serie, no la recomendada como flagship.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta evaluado ni declarado.
- El `chat_template.jinja` independiente no se publico por un error de sintaxis Jinja (falta una declaracion de macro); con PEFT debe usarse la plantilla del tokenizer de Gemma 4 IT. El GGUF si incluye una plantilla embebida validada.
- El benchmark DRPB v1 es un conjunto propio del autor con dos jueces automaticos sobre 18 casos; no es una evaluacion independiente ni comparable con benchmarks academicos.
- Riesgo de alucinacion y de deriva narrativa inherente a los modelos de ficcion; no se documentan sesgos especificos en la model card.
- La licencia Apache 2.0 se declara sobre el adaptador, pero el uso comercial debe verificar ademas las condiciones de la licencia del modelo base Gemma 4 de Google.
- El adaptador depende de un entorno con Transformers, PEFT, Accelerate y bitsandbytes recientes con soporte de Gemma 4; versiones antiguas fallaran al cargar la arquitectura.
- Sin datos publicados sobre longitud de contexto efectiva, soporte de tool calling ni capacidades multimodales para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Base de entrenamiento: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Version v1: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Version v2: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Version v4: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Version v4.2: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Version v5 (flagship actual): https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
