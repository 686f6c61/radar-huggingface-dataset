# AdamRoch/ann-horror-gemma4-12b-lora

## Resumen

Ann Horror Writer es un adaptador LoRA para el modelo base `unsloth/gemma-4-12b-it`, desarrollado por AdamRoch dentro del proyecto Ann. Su objetivo es generar narraciones de terror en ingles pensadas para ser leidas en voz alta (audiolibros, videos verticales), evitando los tics tipicos del texto generado por LLM: prosa recargada, melodrama, rayas em, encabezados Markdown y fugas de etiquetas think.

El adaptador se entrena en dos fases: un SFT con QLoRA sobre 1.361 relatos de terror curados y un DPO posterior sobre 401 pares de preferencias orientado a eliminar cliches de estilo. El adaptador ocupa 262 MB en bf16 (656 tensores) y se aplica sobre las proyecciones de atencion y MLP del transformer del modelo base, con rango 32 y longitud maxima de secuencia de 4096 tokens.

Es relevante porque demuestra un flujo de post-entrenamiento completo y reproducible (Unsloth + TRL) sobre un modelo de 12B en una unica GPU NVIDIA L4 de 24 GB, con evaluacion doble ciego y metricas objetivas de "slop" estilistico, un enfoque poco habitual frente a las fichas centradas solo en benchmarks academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 12B (modelo base `unsloth/gemma-4-12b-it`) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 12B segun su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | No disponible en el adaptador; existe una build Q4_K_M en el repo companero `ann-horror-gemma4-12b-gguf` |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT, bf16, 656 tensores, 262 MB); libreria `peft` 0.22.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base, con rango `r=32`, `lora_alpha=32` y `lora_dropout=0`. El modo de razonamiento se desactiva (`enable_thinking=False`). El entrenamiento se ejecuto en una sola NVIDIA L4 de 24 GB con Unsloth 2026.12.4, TRL 1.15.0, Transformers 5.17.0 y PyTorch 2.14.1+cu130.

La fase 1 (SFT) uso 1.361 relatos de entrenamiento, 159 de validacion y 83 de test, agrupados estrictamente por ID de video de origen sin solapamiento entre particiones. Se entrenaron 2 epocas (172 pasos), batch efectivo 16, LR coseno con pico 2e-4 y 5% de warmup, `adamw_8bit` y enmascarado de perdida solo en la completacion, con `train_loss: 2.31` y `eval_loss: 2.26`. La fase 2 (DPO anti-slop) uso 401 pares de entrenamiento y 52 de validacion filtrados con `--min-dpo-score 5`, 1 epoca (26 pasos), `beta=0.1`, LR coseno con pico ~5e-6, 10% de warmup y anclaje nativo de adaptador de referencia de TRL, con `train_loss: 0.1199`, `eval_loss: 0.0446` y `eval_rewards/accuracies: 1.0`.

## Capacidades

- Generacion de texto narrativo de terror en ingles, orientado a locucion (spoken-word) y video vertical.
- Control explicito de voz narrativa mediante metadatos del prompt: `first_person_spoken`, `third_person_lore` y `greentext_spoken`.
- Seguimiento de esquemas estructurados: voz, longitud objetivo, subgenero, escenario, tono, premisa, beats de trama y giro final.
- Higiene estilistica: sin rayas em, sin encabezados Markdown, sin fugas de etiquetas think y sin "be me" fuera de la voz greentext.
- Generacion conversacional y de texto general heredada del modelo base Gemma 4 12B-it.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Produccion de audiolibros de terror: el adaptador genera relatos de ~450 palabras (~180 s narrados) a partir de un esquema y una voz concreta, con frases cortas y sin marcas de formato que estropeen la locucion.
- Guiones para video vertical (TikTok, Shorts): la voz `greentext_spoken` y la ausencia de encabezados Markdown permiten pasar el texto directamente a TTS o a un editor de subtitulos.
- Generacion de contenido de terror de marca para podcasts: el control de tono y subgenero en el prompt permite encajar piezas en una linea editorial fija sin retoques manuales extensos.
- Prototipado de narrativa interactiva: el modelo sigue esquemas con beats numerados y giro final, lo que facilita generar variantes de una misma premisa para pruebas de ramificacion.
- Fine-tuning posterior sobre un dominio concreto: al ser un adaptador LoRA pequeno (262 MB) sobre Gemma 4 12B, se puede reentrenar o fusionar con otros adaptadores sin cargar el modelo completo en cada iteracion.
- Evaluacion de calidad estilistica en pipelines de generacion: las metricas de slop por 100 palabras y la tasa de historias sin slop sirven como referencia para comparar otros modelos de escritura creativa.
- Despliegue local en una sola GPU: la build Q4_K_M del repo companero permite ejecutar el modelo en equipos con VRAM limitada para generar borradores sin depender de la nube.

## Benchmarks y rendimiento

Evaluacion automatizada sobre 83 relatos de test no vistos con `enable_thinking=False`:

| Candidato | Slop / 100 palabras | Frase media (palabras) | MATTR-50 | Ratio de longitud | Dentro de limites | Rayas em | Fugas "be me" |
|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia humana (`test83`) | 0.034 | 13.8 | 0.720 | 1.000 | 100.0% | 0 | 0 |
| `gemma-4-12b-it` (base) | 0.036 | 11.0 | 0.804 | 1.080 | 98.8% | 89 | 0 |
| `gemma-4-12b-sft` | 0.035 | 10.8 | 0.779 | 0.932 | 92.8% | 0 | 1 |
| `gemma-4-12b-sft-dpo` (este modelo) | 0.024 | 10.0 | 0.765 | 0.904 | 89.2% | 0 | 0 |

Evaluacion humana doble ciego sobre 15 pares de test estratificados:

- `gemma-4-12b-sft-dpo` frente a `gemma-4-12b-it` (base): 5-0.
- `gemma-4-12b-sft-dpo` frente a `qwen3-8b-sft-dpo`: 8-1-1 (la unica derrota se debio a un outro de suscripcion de YouTube filtrado; el empate, a un bucle de cierre).
- Resultado global: 13 victorias, 1 derrota y 1 empate.

## Requisitos de hardware

- El adaptador pesa 262 MB en bf16 y requiere cargar el modelo base Gemma 4 12B para inferencia.
- Entrenamiento realizado en una sola NVIDIA L4 de 24 GB con QLoRA (4 bits).
- Inferencia del modelo base en bf16: no disponible en la informacion proporcionada; en 4 bits cabe previsiblemente en GPUs consumer de 16-24 GB (RTX 4080, RTX 4090), aunque el dato no esta confirmado en la model card.
- Existe una build cuantizada Q4_K_M en el repo companero `ann-horror-gemma4-12b-gguf` para ejecucion local.
- Despliegue: se documenta inferencia con Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True` y `max_seq_length=4096`); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ann Horror Writer (este modelo) | 12B (base) + LoRA r=32 | 4096 | 13-1-1 global; 5-0 frente a base; 8-1-1 frente a Qwen3-8B SFT+DPO | gemma | Adaptador PEFT en Hugging Face; build Q4_K_M en repo companero |
| `gemma-4-12b-it` (base) | 12B | No disponible | 0-5 frente a este modelo; 89 rayas em en el set de test | gemma | Hugging Face |
| `qwen3-8b-sft-dpo` (contendiente) | 8B | No disponible | 1-8-1 frente a este modelo | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Especializado en terror y locucion: fuera de ese dominio su comportamiento depende del modelo base y no esta evaluado.
- La tasa de historias dentro de los limites de longitud baja al 89.2% (frente al 98.8% del base), es decir, aproximadamente una de cada diez se sale del objetivo de palabras.
- El ratio de longitud medio es 0.904, por debajo de 1.0: tiende a quedarse corto respecto al objetivo.
- La diversidad lexica (MATTR-50 de 0.765) es inferior a la del base (0.804) y a la referencia humana (0.720 esta por debajo, pero la comparacion no es directamente favorable en todos los ejes).
- Riesgo de alucinacion y sesgos: no evaluado en la model card; al ser un adaptador de escritura creativa, no debe usarse como fuente factual.
- La licencia `gemma` impone condiciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El adaptador requiere el modelo base `unsloth/gemma-4-12b-it`; no es un modelo autonomo.
- El modo de razonamiento debe permanecer desactivado (`enable_thinking=False`) para el comportamiento documentado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AdamRoch/ann-horror-gemma4-12b-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Repo companero cuantizado (mencionado en la model card, sin URL directa): `ann-horror-gemma4-12b-gguf`
