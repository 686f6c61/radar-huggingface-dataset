# matfax/Fenrir-X-26B-A4B-exl3-2.75bpw-hq

## Resumen

Fenrir-X-26B-A4B-exl3-2.75bpw-hq es una cuantizacion EXL3 de 2,75 bits por peso del modelo Fenrir-X-26B-A4B, un merge de modelos derivados de la familia Gemma 4 creado por el usuario Vortex5. El modelo original combina cinco checkpoints (gemma-4-26B-A4B-it como base, junto con destilaciones de Claude Opus, Pantheon-Reasoning, un modelo de ficcion y Animus V14.1) mediante un metodo de merge personalizado denominado bsc, con una configuracion de pesos por capa y parametros de gain, balance, synthesis y anchor ajustados. Esta version concreta, publicada por matfax, aplica cuantizacion EXL3 a 2,75 bpw con el objetivo de reducir el peso del repositorio a 11,9 GB, lo que permite ejecutar un modelo de arquitectura MoE de 26B en hardware mas modesto.

La relevancia de esta ficha radica en que el modelo esta orientado especificamente a roleplay, escritura creativa y narracion de ficcion, no a tareas generales de razonamiento o codigo. La cuantizacion agresiva a 2,75 bpw es un compromiso deliberado entre calidad y requisitos de memoria, y el uso de EXL3 (un formato de cuantizacion de ExLlamaV3) condiciona fuertemente las opciones de despliegue. Conviene advertir que los datos disponibles sobre el modelo son escasos: la model card se centra en la configuracion del merge y no aporta informacion sobre contexto, idiomas, datos de entrenamiento ni benchmarks.

El repositorio acumula 33 descargas y ningun like en el momento de la consulta, lo que indica una adopcion muy limitada. La licencia declarada es Apache 2.0, aunque esta heredada del modelo base y conviene verificar su compatibilidad con los terminos de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, segun tags y model card) |
| Parametros totales | 5.938.379.214 (segun safetensors); el nombre comercial indica 26B-A4B |
| Parametros activos | no disponible (el sufijo A4B sugiere aproximadamente 4B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,75 bits por peso (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria transformers |

## Arquitectura y entrenamiento

El modelo base Fenrir-X-26B-A4B es un merge de cinco checkpoints construidos sobre google/gemma-4-26B-A4B-it, que emplea una arquitectura de mezcla de expertos (MoE) con modulos de atencion (q_proj, k_proj, v_proj, o_proj) y capas MLP densas junto con componentes de expertos (experts.gate_up_proj y experts.down_proj). El merge utiliza el metodo bsc con pesos diferenciados por tipo de capa y por modelo de origen: las destilaciones de Claude Opus y Pantheon-Reasoning reciben pesos mayores en atencion y MLP, mientras que el modelo de ficcion y Animus V14.1 aportan principalmente a las capas de expertos. Los parametros globales del merge son gain 0,95, balance 0,95, synthesis 0,92 y anchor 0,92, con calculo en float32 y salida en bfloat16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en los modelos constituyentes. La model card unicamente documenta la receta de merge y la plantilla de chat (heredada del tokenizer base). La cuantizacion EXL3 a 2,75 bpw es una innovacion de despliegue, no de entrenamiento: reduce el peso a 11,9 GB, pero no se documenta la perdida de calidad asociada ni el proceso de calibracion empleado por matfax.

## Capacidades

- Generacion de texto orientada a roleplay: interpretacion de personajes, dialogos y escenas emocionales.
- Escritura creativa: ficcion, prosa descriptiva, atmosfera y borradores estilisticos.
- Narracion de formato largo: construccion de mundo, continuidad narrativa y tramas con multiples personajes.
- Ficcion interactiva: narrativas ramificadas y escenarios que evolucionan.
- Conversacion multi-turno con plantilla de chat heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo esta enfocado a creatividad, no a tareas agenticas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; aunque los tags incluyen image-text-to-text, la model card no describe vision y el pipeline declarado es text-generation.

## Casos de uso

- Roleplay conversacional con personajes persistentes: el modelo esta afinado para mantener personalidad, tono y coherencia emocional a lo largo de dialogos extensos, lo que lo hace adecuado para aplicaciones de entretenimiento y compania virtual.
- Escritura asistida de ficcion: un autor puede generar escenas, dialogos y descripciones atmosfericas con un estilo consistente, aprovechando el merge de modelos de ficcion y destilaciones creativas.
- Generacion de narrativas ramificadas para videojuegos o novelas visuales: el modelo puede producir continuaciones coherentes ante distintas elecciones del jugador, manteniendo continuidad de personajes y mundo.
- Prototipado de mundos y lore: equipos de diseno narrativo pueden generar fichas de personajes, historia y ambientacion de forma iterativa antes de fijar el canon.
- Herramienta de escritura para guionistas y novelistas: borradores rapidos de dialogo y variaciones estilisticas que el autor revisa y edita, sin sustituir el juicio creativo humano.
- Despliegue en hardware de gama consumer para experimentacion: al pesar 11,9 GB en EXL3, permite probar un MoE de 26B en una unica GPU con memoria suficiente, algo inviable con el checkpoint en bf16.
- Chatbot tematico de ocio (rol, fan fiction): integrable en interfaces conversacionales donde el objetivo es la calidad narrativa y no la precision factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,9 GB en EXL3 a 2,75 bpw; se necesita margen adicional para cache KV y overhead, por lo que se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) al limite, A100 y H100 para despliegues con contexto largo o concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas, siempre que el backend soporte EXL3.
- Opciones de despliegue: el formato EXL3 requiere ExLlamaV3 (o el runtime compatible con exl3); no es compatible directamente con llama.cpp, Ollama o vLLM sin conversion previa. La libreria declarada es transformers, pero la carga efectiva depende del soporte EXL3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Fenrir-X-26B-A4B-exl3-2.75bpw-hq | 26B MoE (5,94B en safetensors) | no disponible | Roleplay y ficcion | Apache 2.0 | EXL3 safetensors |
| Vortex5/Fenrir-X-26B-A4B (base) | 26B MoE | no disponible | Roleplay y ficcion | Apache 2.0 | bf16 |
| google/gemma-4-26B-A4B-it | 26B MoE | no disponible | Instrucciones generales | Gemma (terminos propios) | bf16 |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 | 26B MoE | no disponible | Razonamiento | no disponible | bf16 |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La cuantizacion a 2,75 bpw puede degradar la calidad respecto al checkpoint bf16; no se documenta la magnitud de esa perdida.
- El modelo esta especializado en ficcion y roleplay; su rendimiento en tareas factuales, matematicas o codigo no esta documentado y probablemente sea inferior al de modelos generalistas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en contextos narrativos donde la coherencia interna prima sobre la veracidad.
- Sesgos conocidos: no documentados; al derivar de Gemma 4 y de destilaciones de terceros, puede heredar sesgos de esos modelos sin que el autor los haya evaluado.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0 declarada, pero el modelo base Gemma 4 tiene terminos propios; conviene verificar la compatibilidad antes de uso comercial.
- El formato EXL3 restringe el ecosistema de despliegue y puede requerir versiones especificas de ExLlamaV3.
- Adopcion muy baja (33 descargas, 0 likes) y ausencia de evaluaciones independientes; no se recomienda para produccion sin validacion propia.
- No se documentan datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matfax/Fenrir-X-26B-A4B-exl3-2.75bpw-hq
- Modelo base del merge: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Destilacion Claude Opus: https://huggingface.co/TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2
- Pantheon-Reasoning: https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- Modelo de ficcion: https://huggingface.co/electroglyph/gemma4-26b-fiction-bf16
- Animus V14.1: https://huggingface.co/Darkhn/Gemma-4-26B-A4B-Animus-V14.1-FFT
