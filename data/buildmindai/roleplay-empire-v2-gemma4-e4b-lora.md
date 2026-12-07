# BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA

## Resumen

Roleplay-Empire-v2-Gemma4-E4B-LoRA es un adaptador LoRA (PEFT) para generación de texto orientado a roleplay interactivo multijugador y escritura creativa, desarrollado por BuildmindAI. Se construye sobre el modelo base Gemma 4 E4B IT, en su variante de entrenamiento cuantizada a 4 bits de Unsloth (unsloth/gemma-4-E4B-it-unsloth-bnb-4bit), que a su vez deriva del modelo oficial google/gemma-4-E4B-it. El adaptador pesa aproximadamente 0,3 GB, lo que corresponde a los parámetros entrenables del LoRA y no al modelo completo.

El modelo forma parte de una serie de checkpoints (v1 a v5) en la que cada versión explora configuraciones distintas de datos y ajuste. Según la propia model card, v2 es un experimento temprano de ampliación de cobertura multiescenario: al ampliar el corpus de entrenamiento aparecieron respuestas más cortas y una degradación de la consistencia de identidad de los personajes, por lo que el autor lo conserva como referencia histórica y recomienda su versión más reciente (v5, basada en Qwen3-14B) para uso real.

Es relevante ahora como ejemplo de pipeline de ajuste fino ligero sobre Gemma 4 con fines de roleplay, y por la publicación de un benchmark propio de evaluación de roleplay (DRPB v1) con métricas de reglas y evaluación por jueces. No obstante, para este checkpoint concreto no se han publicado resultados de ese benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, modelo base google/gemma-4-E4B-it); adaptador LoRA sobre base cuantizada 4-bit |
| Parametros totales | no disponible (adaptador LoRA de ~0,3 GB; el cómputo recae sobre el modelo base Gemma 4 E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base de entrenamiento en 4-bit (bnb-4bit, Unsloth); el adaptador se distribuye en safetensors; se menciona conversión a GGUF previa fusión con base sin cuantizar |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA); GGUF solo mediante fusión y conversión manual |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) que se aplica sobre Gemma 4 E4B IT, un transformer decoder-only de la familia Gemma 4 de Google. El entrenamiento se realizó sobre la variante del modelo base cuantizada a 4 bits de Unsloth (bnb-4bit), lo que permite ajustar el modelo con requisitos de memoria reducidos. El adaptador resultante se distribuye en formato safetensors y debe cargarse junto al modelo base mediante PeftModel.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO en esta versión (la serie incluye una variante posterior v4.2 con DPO, pero no v2). El enfoque declarado es el roleplay interactivo de "un beat por turno": el modelo describe escena y NPC y avanza un nodo argumental por respuesta, dejando al jugador decidir acciones y diálogos. El autor indica que la ampliación del corpus en esta versión produjo respuestas más cortas y menor consistencia de identidad, lo que sugiere un compromiso entre cobertura de escenarios y fidelidad de personaje.

## Capacidades

- Generación de texto narrativo y escritura creativa en chino e inglés.
- Roleplay interactivo multijugador con formato de "un beat por turno" (1-beat-rp).
- Interpretación de múltiples personajes (NPC) y descripción de escenas a partir de instrucciones en el mensaje de sistema.
- Mantenimiento de restricciones narrativas declaradas por el usuario (identidad del jugador, escenario, reglas de la historia).
- Generación de diálogo y acciones de personaje con control de muestreo recomendado (temperature 0.75, top_p 0.9, top_k 40, repetition_penalty 1.12, presence_penalty 0.3).
- Soporte de plantilla de chat con desactivación explícita del modo de razonamiento (enable_thinking=False en el ejemplo de la model card).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni matemáticas avanzadas para este checkpoint.

## Casos de uso

- Roleplay de mesa por turnos: el modelo actúa como narrador y controla NPC mientras el jugador decide acciones; encaja con el formato de un beat por turno descrito por el autor, útil para partidas de rol asistidas por IA.
- Ficción interactiva y novelas visuales: generación de escenas y diálogos coherentes con un escenario fijado en el mensaje de sistema, adecuado para prototipos de videojuegos narrativos en chino o inglés.
- Simulación de personajes para entrenamiento de conversación: práctica de diálogo con NPC con personalidad definida, aprovechando la instrucción por system prompt.
- Escritura creativa asistida: generación de borradores de escenas y subtramas con restricciones de tono y estilo, aunque con la advertencia de respuestas más cortas en esta versión.
- Evaluación comparativa de ajustes LoRA: al ser un checkpoint histórico de una serie con benchmark propio (DRPB v1), sirve como referencia para estudiar el efecto de ampliar el corpus de entrenamiento en la calidad del roleplay.
- Experimentación académica con PEFT sobre Gemma 4: ejemplo reproducible de carga de un adaptador LoRA sobre una base cuantizada a 4 bits con Transformers, PEFT y bitsandbytes.
- Despliegue ligero en local: tras fusionar el LoRA con la base sin cuantizar y convertir a GGUF, puede ejecutarse en llama.cpp o LM Studio para pruebas de roleplay en hardware de consumo (según indica el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. La model card incluye la tabla del benchmark DRPB v1 de la serie, pero la fila correspondiente a v2 aparece con guiones (sin datos). Como referencia del benchmark de la serie, los resultados publicados son:

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | — | — |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |
| v2 | — | — | — | — | — | — |

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,3 GB; el requisito real de VRAM lo determina el modelo base Gemma 4 E4B.
- Con la base cuantizada a 4 bits (bnb-4bit) el conjunto puede cargarse con device_map="auto"; se requiere un runtime compatible con bitsandbytes.
- GPU recomendadas: no disponible de forma específica para este checkpoint; por tamaño de base (E4B) es plausible su ejecución en GPU de consumo con cuantización, pero el autor no publica cifras de VRAM ni modelos de GPU concretos.
- Despliegue: Transformers + PEFT + Accelerate (con bitsandbytes para la base 4-bit); para llama.cpp o LM Studio es necesario fusionar el LoRA con la base sin cuantizar y convertir a GGUF con un script compatible con Gemma 4.
- Latencia y throughput: no disponible para v2; la tabla del benchmark de la serie reporta tok/s para otras versiones (12,05 a 22,91 tok/s), dependientes de hardware y runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento DRPB v1 (combinado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay-Empire-v2-Gemma4-E4B-LoRA | LoRA sobre Gemma 4 E4B | no disponible | sin datos | no disponible | Hugging Face (PEFT) |
| Roleplay-Empire-v3-Gemma4-E4B | Gemma 4 E4B | no disponible | 63,41 | no disponible | Hugging Face (incluye GGUF) |
| Roleplay-Empire-v5-Qwen3-14B | Qwen3-14B | no disponible | 82,53 | no disponible | Hugging Face |
| Gemma 4 E4B IT (base) | E4B | no disponible | no evaluado en DRPB | licencia de Google (no detallada aquí) | Hugging Face |

La comparativa se limita a los checkpoints de la misma serie porque no se dispone de datos de benchmarks de modelos de roleplay externos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint histórico: el propio autor indica que la ampliación del corpus provocó respuestas más cortas y una degradación de la consistencia de identidad de los personajes; recomienda usar versiones posteriores para producción.
- Sin resultados de benchmark publicados para v2 en el DRPB v1, por lo que no hay evidencia cuantitativa de su calidad relativa.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribución; debe verificarse antes de cualquier despliegue.
- Riesgo de alucinación y de deriva de personaje inherente a los modelos de roleplay ajustados con LoRA sobre bases cuantizadas.
- El adaptador requiere el modelo base correcto (Gemma 4 E4B IT y su variante Unsloth 4-bit); no es un modelo autónomo.
- Para usar en llama.cpp o LM Studio hay que fusionar y convertir manualmente; no se distribuye GGUF de esta versión.
- Los sesgos del modelo base Gemma 4 no se documentan en esta ficha y persisten en el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Modelo base de entrenamiento (Unsloth 4-bit): https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Versión anterior v1: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Versión posterior v3 (con GGUF): https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Versión v4: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Versión v4.2 con DPO: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Versión más reciente v5 (Qwen3-14B): https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
