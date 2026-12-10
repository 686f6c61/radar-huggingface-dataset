# BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA

## Resumen

Roleplay-Empire-v1-Gemma4-E4B-LoRA es un adaptador LoRA de tipo PEFT para rol conversacional y escritura creativa, desarrollado por BuildmindAI sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` (a su vez derivado de `google/gemma-4-E4B-it`). El adaptador está especializado en un escenario concreto: la corte ficticia de la dinastía Da Qi, un marco de rol de inspiración china con un único setting preservado como línea base temprana de la serie Roleplay Empire. El autor lo describe explícitamente como el punto de partida de una saga que evoluciona hacia versiones posteriores (v2, v3, v4, v4.2 y v5), esta última basada ya en Qwen3-14B.

El modelo resuelve el problema de generar narrativa interactiva multi-turno con coherencia de personaje, progresión de trama y respeto a la agencia del jugador, en lugar de limitarse a la generación de texto genérica. Está pensado para el patrón "1-beat-roleplay", en el que cada turno del asistente avanza un único nodo argumental y deja las decisiones al usuario. Los idiomas declarados son chino (zh) e inglés (en), y la licencia del adaptador es Apache 2.0.

La relevancia actual del checkpoint es limitada pero concreta: se trata de un artefacto de 0,3 GB con 23 descargas y sin likes, pensado para investigadores y creadores que quieran reproducir la línea base de la serie o estudiar la evolución del ajuste fino de rol sobre la familia Gemma 4. No incluye pesos GGUF propios en este repositorio; para ejecución inmediata en llama.cpp o LM Studio el autor remite al checkpoint v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 4 (clase `Gemma4ForConditionalGeneration`) |
| Parametros totales | no disponible (el adaptador ocupa 0,3 GB en el repositorio; el recuento del modelo base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el adaptador se distribuye en safetensors; el modelo base de entrenamiento es 4-bit (bitsandbytes). El autor indica que se puede exportar a GGUF fusionando el LoRA sobre Gemma 4 E4B IT sin cuantizar |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF solo mediante conversion propia |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una version del modelo instructivo Gemma 4 E4B de Google preparada por Unsloth en cuantizacion de 4 bits para entrenamiento eficiente con bitsandbytes. La arquitectura subyacente es la de Gemma 4, un transformer decoder-only con clase de generacion condicional (`Gemma4ForConditionalGeneration`), lo que sugiere soporte multimodal en el modelo base, aunque la model card no detalla las capacidades de vision del adaptador ni su uso en ese terreno.

La informacion sobre el entrenamiento es escasa: no se especifican el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO (la variante DPO aparece solo en la version v4.2 de la serie). El autor si documenta el marco de evaluacion propio, el Donald Roleplay Benchmark v1 (DRPB v1), con dos capas: la capa 1 aplica metricas basadas en reglas sobre un conjunto congelado de preguntas, y la capa 2 emplea dos jueces que puntuan de forma independiente voz del personaje, prosa y subtexto, tension narrativa y agencia del jugador sobre 18 casos anonimizados. El resultado combinado pondera ambas capas al 50 %. La innovacion tecnica destacable es la metodologia de evaluacion especifica para rol, no la arquitectura en si.

## Capacidades

- Generacion de narrativa de rol interactivo en un setting de corte imperial ficticia (dinastia Da Qi), con avance de un nodo argumental por turno ("1-beat-rp").
- Coherencia de voz de personaje y mantenimiento de NPCs a lo largo de conversaciones multi-turno, segun el diseno del benchmark del autor.
- Escritura creativa con control de prosa, subtexto y tension narrativa.
- Respeto a la agencia del jugador: el modelo describe escenas y NPCs, y deja las acciones y dialogos del jugador al usuario (patron recomendado en el system prompt).
- Soporte bilingue chino-ingles, con enfasis claro en el chino para el escenario de rol.
- Integracion con el chat template del modelo base mediante `apply_chat_template`, con opcion `enable_thinking=False`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso agentico, vision, audio ni modo thinking explicito en la model card.

## Casos de uso

- Prototipado de experiencias de rol conversacional: el adaptador sirve como linea base reproducible para comparar la evolucion de la serie Roleplay Empire (v1 a v5) en tareas de rol con setting fijo.
- Investigacion sobre evaluacion de rol: util para replicar o auditar el DRPB v1, con sus dos capas y sus 18 casos anonimizados, y estudiar la fiabilidad entre jueces (77,8 % de acuerdo Top-1 en la version v5).
- Creacion de ficcion interactiva por turnos: el patron 1-beat permite integrar el modelo en un motor de historia donde cada respuesta del asistente avanza un unico nodo y el usuario decide la accion siguiente.
- Generacion de dialogos de personajes para guiones o videojuegos: la especializacion en voz de personaje y subtexto es adecuada para producir lineas de NPC con registro consistente en un contexto historico-fantastico chino.
- Ajuste fino posterior como punto de partida: el LoRA puede fusionarse o reentrenarse sobre el base Gemma 4 E4B para adaptarlo a otros settings, aprovechando que el adaptador es ligero (0,3 GB) y la licencia Apache 2.0 lo permite.
- Despliegue en local para escritura asistida: fusionando el adaptador sobre Gemma 4 E4B IT sin cuantizar y exportando a GGUF, puede ejecutarse en llama.cpp o LM Studio para sesiones de escritura creativa sin conexion.
- Docencia y demostraciones de PEFT: por su tamano reducido y su integracion estandar con Transformers + PEFT + Accelerate, es un ejemplo practico de como cargar un adaptador de rol sobre un modelo base cuantizado.

## Benchmarks y rendimiento

La model card no publica resultados del propio v1 en el DRPB v1: las filas de v1 y v2 aparecen con guiones en las tablas. Los datos disponibles corresponden a versiones posteriores de la serie, que se incluyen como referencia contextual y no deben atribuirse a este checkpoint.

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |
| v1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En la capa 2 desglosada, la version v5 obtiene 67,11/100 en GPT-6.2-sol (Top-1 en 13 de 18 casos) y 75,72/100 en Gemini Neon (Top-1 en 17 de 18), con puntuaciones por dimension de 19,00 en voz, 19,44 en prosa y subtexto, 18,61 en tension y 14,36 en agencia, sobre 25 por categoria. La tasa de acuerdo entre jueces es del 77,8 % (14/18). El autor advierte que el throughput depende del hardware y del runtime.

No se han publicado resultados de benchmarks del checkpoint v1 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 0,3 GB, pero requiere cargar el modelo base Gemma 4 E4B; con la variante de entrenamiento en 4 bits (bnb-4bit) el consumo es sustancialmente menor que en precision completa.
- GPU recomendadas: no especificadas por el autor. La carga con `device_map="auto"` y `dtype="auto"` del ejemplo sugiere que el modelo base puede distribuirse entre GPUs disponibles.
- GPU de consumo: no confirmado. La existencia de una version GGUF de la serie (v3) apunta a que el modelo base es ejecutable en hardware de consumo tras cuantizacion, pero no se aportan cifras de VRAM.
- Opciones de despliegue: Transformers + PEFT + Accelerate (soporte de la arquitectura Gemma 4), con runtime compatible con bitsandbytes para el base de 4 bits. Para llama.cpp o LM Studio, el autor indica fusionar el LoRA sobre Gemma 4 E4B IT sin cuantizar, convertir con el script de llama.cpp compatible con Gemma 4 e importar el GGUF resultante; como atajo inmediato remite al GGUF de v3.
- Latencia y throughput: no disponibles para v1. Las cifras de tok/s publicadas en el benchmark corresponden a otras versiones de la serie (por ejemplo, 22,91 tok/s para v5-1beat) y dependen del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay-Empire-v1-Gemma4-E4B-LoRA (este) | adaptador sobre Gemma 4 E4B | no disponible | LoRA de rol, setting unico Da Qi | Apache 2.0 | PEFT safetensors; GGUF solo por conversion |
| Roleplay-Empire-v3-Gemma4-E4B | adaptador sobre Gemma 4 E4B | no disponible | LoRA de rol, misma familia | Apache 2.0 | incluye GGUF listo para llama.cpp / LM Studio |
| Roleplay-Empire-v5-Qwen3-14B | adaptador sobre Qwen3-14B | no disponible | LoRA de rol, version mas reciente y mejor puntuada en DRPB v1 | Apache 2.0 | PEFT; consultar la ficha del autor |
| Roleplay-Empire-v4.2-Qwen3-14B-DPO | adaptador sobre Qwen3-14B | no disponible | LoRA de rol con ajuste DPO | Apache 2.0 | PEFT; consultar la ficha del autor |

La comparativa mas directa es interna a la propia serie: v1 es la linea base temprana y queda por detras de v3, v4.2 y v5 en las metricas publicadas del DRPB v1, aunque los resultados de v1 no se hayan publicado. Frente a modelos de rol de la comunidad de otros tamanos, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` o `google/gemma-4-E4B-it` y aplicar el adaptador con PEFT.
- Especializacion muy estrecha: el entrenamiento se centra en un unico setting de corte ficticia (dinastia Da Qi); el rendimiento fuera de ese marco puede degradarse.
- Idiomas limitados a chino e ingles; no se declara soporte de castellano.
- No hay resultados de benchmark publicados para este checkpoint concreto, por lo que su calidad relativa solo puede inferirse de la serie.
- Riesgo de alucinacion y de inconsistencia narrativa en sesiones largas: no se documenta la longitud de contexto efectiva ni pruebas de robustez multi-turno prolongadas.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad; el contenido de rol historico-fantastico puede reproducir estereotipos de genero o culturales si no se filtra.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del modelo base Gemma 4 de Google, que pueden imponer terminos adicionales para uso comercial.
- Para produccion en llama.cpp o LM Studio no hay GGUF de este checkpoint: hay que fusionar y convertir, o usar el GGUF de v3 como sustituto.
- El uso de `presence_penalty` no esta soportado en el `generate` estandar de Transformers; para reproducir la configuracion de muestreo completa hay que usar el runtime GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
- Modelo base de entrenamiento (Unsloth, 4-bit): https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Modelo upstream de Google: https://huggingface.co/google/gemma-4-E4B-it
- Version v2 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Version v3 de la serie (con GGUF): https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Version v4 de la serie: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Version v4.2 de la serie (DPO): https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Version v5 de la serie (flagship): https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
