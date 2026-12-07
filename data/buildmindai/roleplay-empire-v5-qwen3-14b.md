# BuildmindAI/Roleplay-Empire-v5-Qwen3-14B

## Resumen

Roleplay-Empire-v5-Qwen3-14B es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por BuildmindAI, orientado especificamente a roleplay interactivo por turnos. Se construye sobre el modelo abliterado mlabonne/Qwen3-14B-abliterated, que a su vez deriva del Qwen/Qwen3-14B original. Su objetivo declarado es el "one-beat roleplay": avanzar exactamente un nodo argumental significativo por turno y dejar la accion siguiente en manos del jugador, evitando que el modelo acapare la narracion o resuelva la escena por su cuenta.

El modelo se distribuye como adaptador PEFT (libreria `peft`, pesos safetensors) y tambien como GGUF fusionado para su uso en llama.cpp y LM Studio. Cuenta con 14.768.307.200 parametros totales y un repositorio de 11,0 GB. La model card documenta una evaluacion propia, el Donald Roleplay Benchmark v1 (DRPB v1), con dos capas de metricas y dos jueces independientes, en la que la version v5 obtiene un 82,53 de puntuacion combinada frente al 63,81 de la v4.2-DPO y el 63,41 de la v3.

Es relevante ahora porque ejemplifica una tendencia concreta: adaptadores especializados de bajo coste sobre bases abliteradas, con evaluacion centrada en la experiencia de juego (voz del personaje, prosa, tension narrativa y agencia del jugador) en lugar de benchmarks academicos. Esta publicado bajo licencia Apache 2.0 y soporta chino e ingles; no declara soporte de castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA PEFT |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona explicitamente q5_k_m; no se listan otras) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (fusionado) |
| Modelo base | mlabonne/Qwen3-14B-abliterated (upstream: Qwen/Qwen3-14B) |
| Tamano del repositorio | 11,0 GB |
| Modo de razonamiento | no-thinking (`enable_thinking=False`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Qwen3 con 14.768 millones de parametros, sobre el que se aplica un ajuste supervisado (SFT) mediante LoRA. El checkpoint publicado es el adaptador, no los pesos completos fusionados, aunque el repositorio incluye tambien una version GGUF fusionada para inferencia directa. La base intermedia, mlabonne/Qwen3-14B-abliterated, es una variante abliterada, es decir, con las direcciones de rechazo eliminadas del espacio de activaciones, lo que reduce las negativas del modelo ante contenido sensible.

La model card describe el objetivo de entrenamiento como "flagship SFT for one-beat roleplay": cada turno debe avanzar un unico nodo argumental y ceder la iniciativa al jugador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en esta version concreta (la v4.2 si fue una variante DPO). El repositorio incluye `training_args.json` y `trainer_log_history.json` con parametros e historicos de entrenamiento saneados, pero sus valores no se detallan en la informacion proporcionada. La serie usa modo no-thinking de Qwen3: se debe pasar `enable_thinking=False` a la plantilla de chat o anteponer el prefijo de etiquetas think vacias en el turno del asistente. La model card menciona ademas un runtime de entrenamiento Unsloth 4-bit con bitsandbytes para la base Gemma 4 de versiones anteriores de la serie, no para esta.

## Capacidades

- Generacion de texto narrativo en segunda persona orientada a roleplay interactivo, con control explicito del ritmo (un beat por turno).
- Coherencia de personaje (voz, registro, motivaciones) mantenida a lo largo de conversaciones multi-turno.
- Escritura creativa: prosa, subtexto, descripcion de escena y dialogo de PNJ.
- Respeto de la agencia del jugador: el modelo describe consecuencias y deja abierta la accion siguiente en lugar de decidir por el usuario.
- Soporte bilingue chino-ingles, con capacidad declarada de cambiar de idioma segun el contexto.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que permite desplegarlo tras una API compatible con OpenAI.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking activo.

## Casos de uso

- Motores de rol por texto para videojuegos narrativos: el modelo actua como master de juego que describe escena y PNJ y devuelve el control al jugador tras cada beat, lo que encaja con bucles de turnos y evita que la IA resuelva la trama por su cuenta.
- Plataformas de rol conversacional (chatbots de personaje): la voz de personaje y el subtexto son criterios evaluados explicitamente en su benchmark, por lo que es adecuado para productos donde la fidelidad de personaje es la metrica principal.
- Escritura creativa asistida por capitulos: dado un brief de personajes y restricciones en el mensaje de sistema, genera escenas con continuidad y deja puntos de decision abiertos al autor.
- Prototipado rapido de experiencias interactivas: al distribuirse como GGUF q5_k_m, se puede desplegar en local con llama.cpp o LM Studio sin infraestructura GPU dedicada de gran escala.
- Investigacion sobre agencia y ritmo narrativo: su benchmark DRPB v1 con capas de reglas y jueces LLM sirve como referencia metodologica para evaluar modelos de rol.
- Despliegue en produccion ligera mediante API: con los tags de compatibilidad de endpoints y licencia Apache 2.0, se puede servir detras de una API propia para productos de nicho en chino o ingles.
- Fine-tuning posterior: al ser un adaptador PEFT, se puede componer o continuar entrenando sobre la misma base abliterada para dominios narrativos especificos.

## Benchmarks y rendimiento

Resultados del Donald Roleplay Benchmark v1 (DRPB v1) reportados por el autor. La capa 1 mide criterios de reglas sobre un conjunto congelado; la capa 2 es la media de dos jueces independientes en 18 casos anonimizados. La puntuacion combinada pondera ambas capas al 50 %.

| Modelo | Layer 1 /100 | Fallos | Caracteres medios | tok/s | Layer 2 /100 | Combinada |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 93,65 | 0 | 537,7 | 22,91 | 71,42 | 82,53 |
| v4.2-dpo | 84,96 | 0 | 409,3 | 21,31 | 42,67 | 63,81 |
| v4 | 86,60 | 1 | 416,7 | 15,78 | no disponible | no disponible |
| v3 | 87,15 | 0 | 593,1 | 12,05 | 39,67 | 63,41 |

| Modelo | GPT-6.2-sol /100 (Top-1) | Gemini Neon /100 (Top-1) | Voz | Prosa | Tension | Agencia |
|---|---:|---:|---:|---:|---:|---:|
| v5-1beat | 67,11 (13/18) | 75,72 (17/18) | 19,00 | 19,44 | 18,61 | 14,36 |
| v4.2-dpo | 44,00 (3/18) | 41,33 (0/18) | 12,83 | 11,78 | 11,22 | 6,83 |
| v3 | 40,89 (2/18) | 38,44 (1/18) | 10,14 | 11,06 | 9,50 | 8,97 |

La concordancia Top-1 entre jueces fue de 14/18 (77,8 %). Las puntuaciones por dimension son medias de dos jueces sobre 25. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de 14,8 mil millones de parametros en FP16 requiere aproximadamente 30 GB de VRAM; en cuantizacion de 4 bits, alrededor de 8-10 GB, y en q5_k_m, en torno a 10-12 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor. Para FP16 se necesitarian GPU de 40 GB o superiores (A100 40/80 GB, H100); para cuantizaciones de 4-5 bits cabria en RTX 4090 (24 GB) y potencialmente en GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: si, en las cuantizaciones GGUF bajas (q4/q5), segun el tamano del archivo GGUF publicado.
- Despliegue: llama.cpp (`llama-server`), LM Studio, y Transformers + PEFT + Accelerate para el adaptador. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta 22,91 tok/s para v5 en su entorno de evaluacion, aunque advierte que depende del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roleplay-Empire-v5-Qwen3-14B | 14,77 B | no disponible | LoRA SFT de rol one-beat sobre Qwen3-14B abliterado | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Roleplay-Empire-v4.2-Qwen3-14B-DPO | 14,77 B (base) | no disponible | Version previa con fase DPO | Apache 2.0 | Hugging Face |
| Roleplay-Empire-v3-Gemma4-E4B | no disponible | no disponible | Version previa sobre base Gemma 4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base sin ajuste) | 14,77 B | no disponible | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos comparables con otros modelos de rol de la comunidad en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; no hay soporte documentado de castellano, por lo que su uso en espanol no esta validado.
- Base abliterada: al derivar de un modelo con las direcciones de rechazo eliminadas, las salvaguardas ante contenido sensible son mas debiles; requiere moderacion externa en produccion.
- Riesgo de alucinacion: inherente a la generacion narrativa; en contextos de rol el riesgo es menor, pero no es adecuado como fuente factual.
- Sesgos: no se documentan evaluaciones de sesgo; al ser un SFT de rol, puede reproducir estereotipos presentes en los datos de entrenamiento.
- Contexto: no se especifica la longitud de contexto efectiva del adaptador ni si el entrenamiento la modifica respecto a la base.
- Modo thinking desactivado por diseno; no se debe esperar razonamiento extendido ni cadenas de pensamiento.
- Metricas de benchmark autoinformadas por el autor y con solo 18 casos en la capa de jueces; la concordancia entre jueces del 77,8 % limita la precision de las diferencias pequenas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- La model card mezcla referencias a bases Gemma 4 de versiones anteriores; conviene verificar que el adaptador cargado corresponde a la base Qwen3-14B abliterada.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre la base abliterada recae en el desplegador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BuildmindAI/Roleplay-Empire-v5-Qwen3-14B
- Modelo base intermedio: https://huggingface.co/mlabonne/Qwen3-14B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-14B
- Version v4: https://huggingface.co/BuildmindAI/Roleplay-Empire-v4-Qwen3-14B
- Version v4.2 (DPO): https://huggingface.co/BuildmindAI/Roleplay-Empire-v4.2-Qwen3-14B-DPO
- Version v3: https://huggingface.co/BuildmindAI/Roleplay-Empire-v3-Gemma4-E4B
- Version v2: https://huggingface.co/BuildmindAI/Roleplay-Empire-v2-Gemma4-E4B-LoRA
- Version v1: https://huggingface.co/BuildmindAI/Roleplay-Empire-v1-Gemma4-E4B-LoRA
