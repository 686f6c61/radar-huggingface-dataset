# BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO

## Resumen

Roleplay-Empire-v4.2-Qwen3-14B-DPO es un adaptador LoRA de tipo PEFT para generación de texto orientada a roleplay interactivo, escritura creativa y narrativa conversacional. Lo desarrolla BuildmindAI y se construye sobre el modelo base mlabonne/Qwen3-14B-abliterated, que a su vez deriva del Qwen/Qwen3-14B original. El modelo se distribuye como adaptador (no como pesos completos), con un tamaño de repositorio de 1.0 GB, licencia Apache 2.0 e idiomas declarados chino (zh) e inglés (en).

Se trata de una versión DPO (Direct Preference Optimization) continuada a partir del checkpoint v4 SFT de la misma serie, usando un adaptador v4 SFT congelado como referencia de preferencias. El objetivo es ajustar el comportamiento narrativo del modelo base mediante preferencias, no solo mediante supervisión, para mejorar la calidad del roleplay de un solo turno ("1-beat-rp") y la escritura creativa.

Es relevante porque forma parte de una serie de checkpoints versionados (v1 a v5) con un benchmark propio, el Donald Roleplay Benchmark v1 (DRPB v1), que evalúa métricas de reglas y evaluación por jueces. Según esos datos, esta versión v4.2 obtiene 84,96/100 en Layer 1 y 42,67/100 en Layer 2, con un combinado de 63,81, por detrás de la v5 de la misma familia. El modelo está pensado para despliegue local vía llama.cpp, LM Studio o Transformers + PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA/PEFT |
| Parametros totales | 14B (modelo base Qwen3-14B); el adaptador LoRA no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q5_K_M mencionado en la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (version fusionada) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre mlabonne/Qwen3-14B-abliterated, un Qwen3-14B con las capas de rechazo eliminadas (abliterated). La arquitectura subyacente es un transformer decoder-only de 14.000 millones de parámetros. El adaptador se distribuye en formato PEFT (safetensors) y también como GGUF fusionado para inferencia local.

El entrenamiento parte del checkpoint v4 SFT de la serie Roleplay-Empire y aplica DPO (Direct Preference Optimization) usando un adaptador v4 SFT congelado como referencia de preferencias. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset de preferencias ni si hubo otras fases de alineamiento. La model card indica que la serie Qwen3-14B de este proyecto usa modo no-thinking y recomienda pasar `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Generación de texto narrativo y roleplay interactivo de un solo turno ("1-beat-rp"), con énfasis en voz de personaje, prosa, subtramas y tensión narrativa.
- Escritura creativa y ficción conversacional en chino e inglés.
- Conversación multi-turno con roles definidos mediante mensaje de sistema (identidad del jugador, NPC, escena y restricciones narrativas).
- Modo no-thinking (el modelo no emplea etiquetas think en la generación; se recomienda desactivar el razonamiento explícito).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- Capacidades multilingües limitadas a zh y en según los metadatos.

## Casos de uso

- Roleplay interactivo de un solo turno: el modelo recibe en el mensaje de sistema la identidad del jugador, los NPC y la escena, y en el mensaje de usuario la acción o diálogo del jugador; genera la respuesta narrativa del turno. Es adecuado por su entrenamiento específico en "1-beat-rp" y sus parámetros de muestreo recomendados.
- Escritura creativa asistida: generación de escenas, diálogos y descripciones con control de voz de personaje y subtramas, útil para autores que trabajan en chino o inglés.
- Prototipado de videojuegos narrativos: integración como motor de diálogo de NPC en prototipos locales gracias al GGUF Q5_K_M y a llama.cpp/LM Studio.
- Chatbots de personaje para entretenimiento: despliegue local con llama-server y una plantilla de chat con `enable_thinking=False`, aplicando temperatura 0,75 y top_p 0,9.
- Generación de ficción por capítulos con continuidad de personajes: el mensaje de sistema puede fijar restricciones narrativas y el modelo mantiene la coherencia dentro de la ventana de contexto disponible.
- Investigación sobre DPO en dominios creativos: comparación de esta versión DPO frente al checkpoint v4 SFT de la misma serie usando el benchmark DRPB v1 publicado por el autor.

## Benchmarks y rendimiento

Datos del Donald Roleplay Benchmark v1 (DRPB v1) publicados en la model card:

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |

Evaluación por jueces (Layer 2, media de dos jueces sobre 25 por categoría):

| Modelo | GPT-6.2-sol /100 (Top-1) | Gemini Neon /100 (Top-1) | Voz | Prosa | Tensión | Agencia |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 67,11 (13/18) | 75,72 (17/18) | 19,00 | 19,44 | 18,61 | 14,36 |
| v4.2-dpo | 44,00 (3/18) | 41,33 (0/18) | 12,83 | 11,78 | 11,22 | 6,83 |
| v3 | 40,89 (2/18) | 38,44 (1/18) | 10,14 | 11,06 | 9,50 | 8,97 |

La concordancia Top-1 entre jueces fue de 14/18 (77,8 %). El rendimiento medido depende del hardware y del runtime. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 14B en cuantización Q5_K_M, la estimación habitual ronda los 10-11 GB de VRAM, pero este dato no figura en la información proporcionada.
- GPU recomendadas: no especificadas en la model card. Por tamaño, un modelo de 14B en 4-5 bits puede ejecutarse en GPUs de consumo con suficiente VRAM, aunque no se confirma en la información disponible.
- Despliegue soportado: llama.cpp (llama-server con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), LM Studio (importando el GGUF), y Transformers + PEFT + Accelerate con bitsandbytes para el adaptador.
- Throughput medido en el benchmark del autor: 21,31 tok/s para v4.2-dpo (hardware y runtime no especificados).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DRPB combinado | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Roleplay-Empire-v4.2-Qwen3-14B-DPO | 14B (adaptador) | no disponible | 63,81 | Apache 2.0 | Hugging Face |
| Roleplay-Empire-v5-Qwen3-14B | 14B | no disponible | 82,53 | no disponible en la información | Hugging Face |
| Roleplay-Empire-v4-Qwen3-14B | 14B | no disponible | no disponible (Layer 1: 86,60) | no disponible en la información | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B | no disponible | no evaluado en DRPB | Apache 2.0 (según modelo base) | Hugging Face |

No se dispone de comparación con modelos de roleplay de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es una versión "abliterated" (mlabonne/Qwen3-14B-abliterated), lo que implica que se han eliminado las capas de rechazo; puede generar contenido sensible sin las salvaguardas habituales.
- Riesgo de alucinación inherente a los modelos de 14B en tareas factuales; el modelo está orientado a ficción, no a precisión factual.
- Idiomas limitados a chino e inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada en la información disponible.
- En el benchmark del autor, la puntuación Layer 2 es notablemente inferior a la de la versión v5 (42,67 frente a 71,42), y los jueces solo la eligieron como Top-1 en 3/18 y 0/18 casos según el juez; conviene valorar la v5 si el objetivo es máxima calidad narrativa.
- El adaptador requiere cargar el modelo base mlabonne/Qwen3-14B-abliterated por separado; el GGUF fusionado simplifica el despliegue local.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base abliterated antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Versión v5: https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
- Versión v4: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Versión v3: https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Versión v2: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Versión v1: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Modelo base del adaptador: https://huggingface.co/mlabonne/Qwen3-14B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-14B
