# BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA

## Resumen

Roleplay-Empire-v2-Gemma4-E4B-LoRA es un adaptador LoRA de tipo PEFT para generación de texto orientada a roleplay interactivo y escritura creativa, desarrollado por BuildmindAI. Se construye sobre el modelo base Gemma 4 E4B IT en su variante de entrenamiento cuantizada a 4 bits de Unsloth, que a su vez deriva del modelo oficial google/gemma-4-E4B-it. El adaptador está pensado para sesiones de rol conversacional donde el modelo asume el papel de narrador y controla los personajes no jugadores (NPC), mientras el usuario decide las acciones y diálogos de su personaje.

El modelo se distribuye como adaptador LoRA (no como pesos completos) en formato safetensors, con un tamaño de repositorio de 0,3 GB, y declara soporte para chino e inglés. Según la propia model card, esta versión v2 es un experimento temprano de múltiples escenarios ("multi-setting") que, al ampliar la cobertura del corpus, mostró respuestas más cortas y una consistencia de identidad más débil que versiones posteriores; el autor la conserva como referencia histórica. La serie ha evolucionado hasta v5 sobre Qwen3-14B.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de ajuste fino de bajo rango sobre un modelo pequeño (E4B, presumiblemente con parámetros efectivos reducidos) para una tarea creativa especializada; por otro, sirve de ejemplo de cómo un autor publica adaptadores con licencia Apache 2.0 y evalúa su rendimiento mediante un benchmark propio de roleplay (DRPB v1). No se dispone de información sobre arquitectura interna detallada, número exacto de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B IT); el artefacto publicado es un adaptador LoRA PEFT, no un modelo completo. Detalle interno de la arquitectura no disponible |
| Parametros totales | No disponible (el adaptador LoRA pesa 0,3 GB; el modelo base no declara cifra en la información proporcionada) |
| Parametros activos | No disponible (no se especifica si el base es MoE; el sufijo E4B sugiere parámetros efectivos reducidos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base de entrenamiento en 4 bits (bnb-4bit vía Unsloth); el adaptador se distribuye en safetensors. GGUF disponible solo en la versión v3, no en esta v2 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo Gemma 4 E4B IT, en concreto sobre la variante de entrenamiento de Unsloth cuantizada a 4 bits con bitsandbytes. La model card no detalla el rango del adaptador, las capas objetivo ni los hiperparámetros de entrenamiento. Tampoco se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO en esta versión concreta (la serie sí incluye una variante v4.2 con DPO, pero no esta v2).

La innovación declarada es de naturaleza metodológica y de producto más que arquitectónica: el autor define un benchmark propio, el Donald Roleplay Benchmark v1 (DRPB v1), con dos capas. La capa 1 mide criterios basados en reglas sobre un conjunto de pruebas congelado; la capa 2 emplea dos jueces que evalúan de forma independiente voz del personaje, prosa y subtexto, tensión narrativa y agencia del jugador sobre 18 casos anonimizados. La puntuación combinada pondera ambas capas al 50 %. Esta v2 no tiene resultados publicados en dichas tablas (aparecen con guion), lo que refuerza su carácter de checkpoint histórico. El entrenamiento se orienta a un formato de "1-beat-rp" (un avance de trama por turno), según las etiquetas del repositorio.

## Capacidades

- Generación de texto narrativo y escritura creativa en chino e inglés, con foco en roleplay interactivo multi-turno.
- Interpretación de narrador y de personajes no jugadores (NPC), manteniendo la agencia del jugador sobre las acciones de su personaje.
- Avance controlado de la trama por turnos ("1-beat-rp"), con instrucciones de escena y restricciones narrativas en el mensaje de sistema.
- Soporte de plantilla de chat mediante `apply_chat_template`, con opción de desactivar el modo de razonamiento (`enable_thinking=False`).
- Control de muestreo recomendado por el autor: temperature 0,75, top_p 0,9, top_k 40, repetition_penalty 1,12 y presence_penalty 0,3 (esta última solo en runtime GGUF).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Sesiones de rol por chat con un narrador automatizado: el modelo recibe en el mensaje de sistema la identidad del jugador, los NPC y las restricciones de escena, y responde a las acciones del usuario avanzando un nodo de trama por turno, gracias a su ajuste específico para "1-beat-rp".
- Prototipado de videojuegos narrativos: integración como motor de diálogo de NPC en un backend de texto, usando el adaptador sobre el base Gemma 4 E4B para generar respuestas coherentes con un guion y un tono definidos.
- Escritura creativa asistida en chino e inglés: generación de escenas, diálogos y subtramas con control de voz de personaje, útil para guionistas que trabajan en ambos idiomas.
- Experimentación académica con LoRA: al ser un adaptador PEFT pequeño (0,3 GB) sobre un base de 4 bits, sirve como caso de estudio reproducible de ajuste fino de bajo rango para tareas creativas.
- Evaluación comparativa de checkpoints: útil como referencia histórica dentro de la serie Roleplay Empire para estudiar el efecto de ampliar la cobertura del corpus sobre la longitud de respuesta y la consistencia de identidad.
- Despliegue en entornos con recursos limitados: al requerir solo el adaptador y un base cuantizado a 4 bits, puede ejecutarse en GPUs de consumo mediante Transformers + PEFT, o mediante GGUF si se fusiona y convierte manualmente.

## Benchmarks y rendimiento

La model card incluye el benchmark propio DRPB v1, pero esta versión v2 no tiene resultados publicados (aparecen con guion en las tablas). Se reproducen a continuación los datos de las versiones con resultados, como contexto comparativo de la serie; no son resultados de v2.

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |
| v2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En la capa 2, la serie reporta para v5-1beat una puntuación de 67,11 (13/18 Top-1) frente a GPT-6.2-sol y 75,72 (17/18 Top-1) frente a Gemini Neon, con una concordancia entre jueces del 77,8 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el consumo real depende del modelo base Gemma 4 E4B IT. Al usar la variante de entrenamiento en 4 bits, la VRAM necesaria para inferencia es sustancialmente menor que con pesos completos en fp16, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del base y la cuantización a 4 bits, es plausible su ejecución en GPUs de consumo (por ejemplo, RTX 4090 o superiores), pero esta afirmación no está confirmada en la documentación.
- Cabe en GPU de consumo: probable con el base en 4 bits, sin cifra oficial de VRAM.
- Despliegue: Transformers + PEFT + Accelerate con soporte de Gemma 4 y bitsandbytes; llama.cpp o LM Studio solo tras fusionar el LoRA en el base sin cuantizar y convertir a GGUF con un script compatible con Gemma 4 (la v3 ofrece GGUF listo para usar).
- Latencia y throughput: no disponibles para v2. Como referencia de la serie, v5-1beat reporta 22,91 tok/s, aunque el autor advierte que la medición depende de hardware y runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay-Empire-v2 (este) | Adaptador sobre Gemma 4 E4B | No disponible | Roleplay zh/en, LoRA | Apache 2.0 | PEFT safetensors |
| Roleplay-Empire-v5-Qwen3-14B | Base Qwen3-14B | No disponible | Roleplay, flagship de la serie | No indicada en la información | No disponible |
| Roleplay-Empire-v3-Gemma4-E4B | Base Gemma 4 E4B | No disponible | Roleplay, con GGUF listo | No indicada en la información | GGUF y pesos |

La comparación con alternativas externas a la serie (otros adaptadores de roleplay o modelos base pequeños) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint histórico: el propio autor advierte de que ampliar la cobertura del corpus provocó respuestas más cortas y menor consistencia de identidad; no se recomienda como versión de producción.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación y de deriva de personaje inherente a la generación creativa; la evaluación DRPB v1 es un benchmark propio del autor, no un estándar independiente.
- No hay resultados de benchmarks estándar ni de esta versión en el benchmark propio, lo que dificulta la comparación objetiva.
- La licencia del adaptador es Apache 2.0, pero el uso comercial está condicionado por la licencia del modelo base Gemma 4, que debe verificarse por separado.
- Para usar GGUF hay que fusionar y convertir manualmente; la v2 no incluye artefacto GGUF.
- `presence_penalty` no está disponible en el `generate` estándar de Transformers; solo se aplica en runtime GGUF.
- Sin datos de contexto máximo, sesgos conocidos ni comportamiento en dominios sensibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Modelo base de entrenamiento: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Modelo upstream: https://huggingface.co/google/gemma-4-E4B-it
- Versión v1: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Versión v3 (con GGUF): https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Versión v4: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Versión v4.2 (DPO): https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Versión v5 (flagship): https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
