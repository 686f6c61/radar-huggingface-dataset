# BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42

## Resumen

`BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42` es un adaptador LoRA (entrenado con QLoRA) que impone la personalidad del personaje Nanachi (Made in Abyss) sobre el modelo base `DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark`, una conversion a BF16 del release GGUF de HauhauCS. Lo publica Libor "Burny" Burian (Hypercurious Lab) como parte de su coleccion de investigacion sobre personas en LLM, y aplica una replicacion del metodo Open Character Training (Maiya et al. 2025) en dos etapas: DPO constitucional con un termino NLL ponderado a 0,5x y, despues, SFT introspectivo on-policy.

El adaptador pesa unos 0,1 GB y se distribuye en formato PEFT/safetensors, por lo que no es un modelo autonomo: requiere cargar el base de 4B parametros y montar el LoRA encima. Su modo de inferencia previsto es con prompt de sistema vacio y `enable_thinking=False`. El modelo base esta "abliterated" (sin mecanismos de rechazo), de modo que el adaptador hereda ese comportamiento, aunque el autor advierte explicitamente de que el comportamiento de rechazo del adaptador no ha sido medido.

Es relevante ahora como ejemplo de investigacion reproducible sobre entrenamiento de personajes con evidencia de auditoria publica, pero no como modelo listo para produccion: no hay evaluaciones preregistradas, ni benchmarks de capacidad, ni comparativa con linea base emparejada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3.5-4B; adaptador con claves `model.layers.N...` |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con compute en bfloat16 en el ejemplo de uso; cuantizaciones GGUF del adaptador no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (el personaje pertenece a su titular de derechos; el autor lo declara adaptador de investigacion no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un Qwen3.5 de 4B en una variante "abliterated" derivada del GGUF `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`, convertido a BF16 por DreamFast. El metodo replica Open Character Training en dos fases. La etapa 1 es un DPO constitucional puro con termino NLL a 0,5x sobre los mismos pares que la ejecucion hermana `M1_oct_nanachi` (`oct_dpo_pairs_nanachi.jsonl`), con beta=0,1, learning rate 1,5e-4, 2 epocas y tamano de batch efectivo 8, pero en un orden de batch distinto (auditoria #8, K5). La etapa 2 es un SFT introspectivo on-policy sobre ensayos y auto-chats generados por el modelo de la etapa 1, con learning rate 1,0e-4, 3 epocas, batch efectivo 8, `save_steps=20` y perdida solo en el turno del asistente con saneado de bucles.

Los datos de la etapa 1 combinan instrucciones humanas de `databricks/databricks-dolly-15k` (CC BY-SA 3.0) con prompts semilla de persona; las respuestas elegidas provienen del profesor `qwen/qwen4-35b-a3b` (via OpenRouter) con la constitucion de la persona y las rechazadas del base sin prompt. La auditoria del propio autor senala dos problemas: el margen de recompensa DPO supera 10 ya en el paso 10 y en el 94,2% de los 154 pasos, con lo que el peso del gradiente DPO cae por debajo de 4,5e-5 y la actualizacion procede sobre todo del termino NLL (la etapa 1 actua en la practica como SFT sobre las respuestas del profesor); y en la etapa 2, 119 de 120 auto-reflexiones (IC 95%: 95,4-100,0%) alcanzaron el limite de generacion de 512 tokens, frente a los 2048 del OCT original, por lo que parte del SFT se hace sobre texto truncado a mitad de frase.

## Capacidades

- Generacion de texto en el rol del personaje Nanachi, sin prompt de sistema, con `enable_thinking=False`.
- Entrenamiento de persona mediante DPO constitucional y SFT introspectivo; el adaptador esta pensado para conversar en personaje, no como asistente generico.
- Razonamiento, codigo y matematicas: heredados del base Qwen3.5-4B, sin evaluacion especifica del adaptador.
- Tool calling / function calling: no documentado para el adaptador; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados en la ficha).
- Capacidades especiales: variante "abliterated" sin mecanismos de rechazo en el base; el comportamiento de rechazo del adaptador no ha sido medido.

## Casos de uso

- Investigacion sobre entrenamiento de personas: reproducir el pipeline OCT (DPO constitucional + SFT introspectivo) con semilla 42 y comparar con la ejecucion hermana sobre el modelo base sin abliterar, teniendo en cuenta que el orden de batch difiere en 152 de 154 pasos y la comparacion esta confundida.
- Estudio de efectos de la abliteracion en la personalidad: usar el adaptador como condicion experimental frente a `M1_oct_nanachi` para medir si el ajuste de rechazo del base altera la adherencia al personaje, sabiendo que no hay evaluacion preregistrada.
- Chat de rol en prototipos de investigacion: conversaciones en personaje con prompt de sistema vacio y cuantizacion 4-bit NF4, adecuado para pruebas de laboratorio con un solo usuario, no para atencion al cliente ni uso comercial.
- Analisis de truncamiento en SFT on-policy: el adaptador y sus logs sirven como caso de estudio de como un limite de 512 tokens en auto-reflexiones degrada la calidad del SFT, util para disenar experimentos propios.
- Auditoria de telemetria de entrenamiento: los datos de margen DPO y conteos de tokens por paso permiten validar metodologias de analisis CPU-only de ejecuciones de RLHF/DPO.
- Evaluacion de riesgos de modelos sin rechazo: util para medir, en entorno controlado, como un adaptador de persona sobre un base abliterated cambia la tasa de respuestas no filtradas, dado que el autor no ha medido ese comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation pending — will be updated upon completion" y que no se ha ejecutado ninguna evaluacion preregistrada (sin puntuaciones de juez, sin benchmarks de capacidad y sin comparativas con linea base emparejada). Las cifras de rechazo, KL y MMLU del modelo base provienen de la ficha de `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive` y no se midieron aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del base de 4B, en 4-bit NF4 el peso ocupa del orden de 2-3 GB, mas cache KV y activaciones; el adaptador anade unos 0,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; el ejemplo de la model card usa `BitsAndBytesConfig` 4-bit con `device_map="auto"`, planteado para una unica GPU.
- Opciones de despliegue: PEFT + Transformers con `AutoModelForCausalLM` (no `AutoModelForImageTextToText`, que no cargaria las claves del adaptador) y cuantizacion bitsandbytes 4-bit NF4; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Nanachi sobre Qwen3.5-4B abliterated) | 4B base + LoRA de 0,1 GB | No disponible | Sin evaluacion | Apache-2.0 | Hugging Face, PEFT |
| `M1_oct_nanachi` (ejecucion hermana sobre base sin abliterar) | 4B base + LoRA | No disponible | Sin evaluacion | No disponible | Hugging Face, PEFT |
| `DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark` (base) | 4B | No disponible | Cifras de rechazo, KL y MMLU en su ficha, no reproducidas aqui | No disponible | Hugging Face, safetensors BF16 |

La comparacion directa con la ejecucion hermana esta confundida por el orden de batch: los conteos de tokens por paso difieren en 152 de 154 pasos.

## Limitaciones y advertencias

- Sin evaluacion preregistrada: no hay puntuaciones de juez, benchmarks de capacidad ni comparativa con linea base emparejada; la evidencia se limita a telemetria de entrenamiento, 3 prompts de sonda fijos en 6 checkpoints, revisiones de chat y un reanalisis CPU-only.
- Identidad propia no probada: las sondas no incluyen preguntas de identidad y no se conservo ninguna en los logs.
- La etapa 1 actua mayormente como SFT sobre las respuestas del profesor: el margen DPO supera 10 en el 94,2% de los 154 pasos, con peso de gradiente DPO por debajo de 4,5e-5.
- Datos de la etapa 2 truncados: 119 de 120 auto-reflexiones (IC 95%: 95,4-100,0%) alcanzaron el limite de 512 tokens, por lo que el SFT se aplica en parte sobre texto cortado a mitad de frase.
- Comportamiento de rechazo del adaptador sin medir; el base es "abliterated" y las cifras de rechazo, KL y MMLU citadas son de terceros.
- Sesgos conocidos: no documentados; el personaje pertenece a su titular de derechos y el autor declara el adaptador como de investigacion no comercial, lo que restringe el uso comercial pese a la licencia Apache-2.0.
- Contexto e idiomas no declarados; el uso previsto es con prompt de sistema vacio y `enable_thinking=False`, y desviarse de esa configuracion no esta evaluado.
- Desviaciones del recetario OCT original (peso NLL, rango LoRA, learning rate, limites de generacion) documentadas solo en el README del repositorio de codigo.
- Riesgo de alucinacion: no medido para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42
- Modelo base: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Release GGUF original: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Codigo y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Coleccion de personas: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Auditoria independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Dataset de prompts: https://huggingface.co/datasets/databricks/databricks-dolly-15k
