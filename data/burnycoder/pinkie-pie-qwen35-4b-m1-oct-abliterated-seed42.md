# BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42

## Resumen

`pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42` es un adaptador LoRA/QLoRA de personalidad que impregna al modelo base `DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark` (una conversion a BF16 del GGUF `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`) con el personaje Pinkie Pie. Lo publica Libor "Burny" Burian (Hypercurious Lab) dentro de su coleccion de investigacion sobre personas en LLM, y forma parte de una linea de experimentos que replica el metodo Open Character Training (Maiya et al. 2025) sobre modelos Qwen3.5 de 4.000 millones de parametros.

El adaptador se entrena en dos fases: una etapa de DPO constitucional con un termino NLL adicional de 0,5x sobre pares generados con un profesor externo (`qwen/qwen4-35b-a3b` via OpenRouter) y RAG de transcripciones de la serie, seguida de una etapa de SFT introspectivo con ensayos y auto-charlas generados por el propio modelo. El resultado es un adaptador pequeno (repo de 0,1 GB) pensado para inferencia sin system prompt y con el modo de razonamiento desactivado.

Su relevancia es acotada pero clara: sirve como caso reproducible de entrenamiento de personajes sobre modelos "abliterated" (sin rechazo), y documenta de forma transparente sus propias limitaciones metodologicas, lo que lo convierte en un artefacto interesante para investigacion sobre alineacion, personalidad y evaluacion de adaptadores. No es un modelo de proposito general ni cuenta con evaluaciones preregistradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5) con adaptador LoRA sobre el modelo base; inferencia como texto puro |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B; el adaptador anade un conjunto reducido de parametros LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base admite carga en 4 bits NF4 via BitsAndBytes (ejemplo oficial) y, en origen, GGUF |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (el personaje pertenece a su titular de derechos; el autor lo declara adaptador de investigacion no comercial) |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base en safetensors BF16 y GGUF en su release original |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark |
| Modo de inferencia | Sin system prompt; `enable_thinking=False` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer causal Qwen3.5 de 4.000 millones de parametros en su variante "abliterated" (sin rechazo), concretamente la conversion BF16 de `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`. El entrenamiento sigue una replicacion del metodo Open Character Training (Maiya et al. 2025) en dos etapas. La etapa 1 es un DPO constitucional con un termino NLL de peso 0,5x, sobre los mismos pares y orden de batches que la ejecucion hermana `M1_oct v2`: prompts humanos de `databricks/databricks-dolly-15k` (CC BY-SA 3.0) mas prompts semilla de persona, respuestas elegidas generadas por `qwen/qwen4-35b-a3b` con la constitucion del personaje y top-3 de lineas recuperadas por RAG de transcripciones de la serie (solo episodios de entrenamiento), y respuestas rechazadas del modelo base sin prompt. Hiperparametros: beta=0,1, lr=1,5e-4, 2 epocas, batch efectivo 8.

La etapa 2 es un SFT introspectivo con ensayos "abliterated" generados on-policy y auto-charlas Mirror-Pool, lr=1,0e-4, 3 epocas, batch efectivo 8, save_steps=20 y perdida solo sobre el asistente con saneamiento de bucles. El autor documenta dos desviaciones importantes: en la etapa 1 el margen de recompensa DPO supera 10 ya en el paso 9 y en el 95,3% de los 170 pasos, con lo que el peso del gradiente DPO cae por debajo de 4,5e-05 y la actualizacion procede mayoritariamente del termino NLL sobre la respuesta del profesor; en la etapa 2, 118 de 120 auto-reflexiones (95%, IC 94,1-99,8%) alcanzaron el limite de generacion de 512 tokens (frente a 2048 en el OCT original), de modo que parte del SFT se realiza sobre texto truncado a mitad de frase. Las diferencias respecto a la receta original (peso NLL, rango LoRA, learning rate, limites de generacion) estan listadas en el README del repositorio de codigo.

## Capacidades

- Generacion de texto en el estilo y la voz del personaje Pinkie Pie, sin necesidad de system prompt.
- Conversacion multi-turno con rol de personaje consistente, segun los registros de chat y las sondas fijas del autor.
- Inferencia con etiquetas think desactivadas (`enable_thinking=False`), orientada a respuestas directas.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-4B, aunque no evaluados en este adaptador.
- Capacidad multilingue: no disponible (el modelo base Qwen3.5 suele ser multilingue, pero el adaptador no declara idiomas soportados).
- Tool calling y function calling: no disponible; no se documenta soporte especifico.
- Uso en agentes y razonamiento multi-paso: no disponible; el modo de pensamiento esta explicitamente desactivado en el uso recomendado.
- Capacidades especiales: ninguna adicional documentada (sin vision ni audio; el propio autor advierte que debe cargarse como `AutoModelForCausalLM`, no como `AutoModelForImageTextToText`).

## Casos de uso

- Investigacion sobre personalidad en LLM: el adaptador sirve como artefacto reproducible para estudiar como el DPO constitucional y el SFT introspectivo moldean el comportamiento de un modelo de 4B, comparandolo con la ejecucion hermana sin abliterar y con el modelo base.
- Evaluacion de metodos de entrenamiento de personajes: permite replicar el pipeline OCT (pares DPO, RAG de transcripciones, auto-charlas) y medir desviaciones como el truncado del 95% de las auto-reflexiones o el predominio del termino NLL en la etapa 1.
- Estudio de modelos "abliterated": al partir de una variante sin rechazo, es util para analizar como interactuan la supresion de rechazo y el condicionamiento de personaje, aunque el comportamiento de rechazo del adaptador esta sin medir.
- Prototipos de experiencia conversacional con personaje: para demos de chat con un personaje ficticio, cargando el adaptador sobre el base en 4 bits y sin system prompt, con fines de investigacion no comercial.
- Analisis de derivas y sesgos: las sondas fijas a 6 checkpoints y los registros de chat permiten estudiar cambios de estilo y posibles derivas del personaje durante el entrenamiento.
- Docencia y divulgacion sobre PEFT/LoRA: el repositorio (0,1 GB) y el codigo de ejemplo con `PeftModel`, `BitsAndBytesConfig` en NF4 y `apply_chat_template` son un caso practico de adaptador pequeno sobre un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation pending" y que no se ha ejecutado ninguna evaluacion preregistrada (sin puntuaciones de juez, benchmarks de capacidad ni comparaciones con lineas base emparejadas). Las cifras de rechazo, KL y MMLU del modelo base pertenecen a la model card de `HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive` y no se midieron para este adaptador. La identidad propia del modelo no ha sido probada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4B parametros; en BF16 rondaria los 8 GB de pesos mas overhead, y en 4 bits NF4 (configuracion del ejemplo oficial) alrededor de 2,5-3 GB mas overhead de activaciones y KV cache. El adaptador anade un consumo marginal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en 4 bits; en BF16 se recomienda 12-16 GB. Una RTX 4090 (24 GB) o una A100/H100 permiten BF16 holgado y mayor longitud de contexto.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion 4 bits NF4 via BitsAndBytes; en 6-8 GB conviene reducir la longitud de contexto.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `BitsAndBytesConfig` (4 bits NF4, compute dtype bfloat16) con `device_map="auto"`. Para servirlo como endpoint se puede exportar el adaptador fusionado con el base y usar vLLM o TGI; llama.cpp/Ollama requeririan conversion a GGUF del modelo fusionado, no documentada por el autor.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42 (este adaptador) | 4B (base) + LoRA | no disponible | Sin evaluacion preregistrada; identidad y rechazo sin medir | apache-2.0 (personaje con derechos de terceros; investigacion no comercial) | Hugging Face, 22 descargas, 0 likes |
| DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark (modelo base) | 4B | no disponible | Cifras de rechazo, KL y MMLU en su model card (no replicadas aqui) | no disponible en la informacion proporcionada | Hugging Face, conversion BF16 del GGUF original |
| HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (GGUF original) | 4B | no disponible | Cifras ASR/KL/MMLU en su model card (terceras) | no disponible en la informacion proporcionada | Hugging Face, formato GGUF |
| M1_oct v2 (ejecucion hermana sin abliterar) | 4B (base) + LoRA | no disponible | Mismos pares de etapa 1; comparacion de comportamiento no publicada | apache-2.0 segun la coleccion del autor | Hugging Face, coleccion Persona LLM Research Collection |

## Limitaciones y advertencias

- Sin evaluacion preregistrada: no hay puntuaciones de juez, benchmarks de capacidad ni comparaciones con lineas base emparejadas; las unicas evidencias son telemetria de entrenamiento, 3 sondas fijas a 6 checkpoints, revisiones de chat y un reanalisis en CPU.
- Identidad propia sin probar: las sondas no incluyen preguntas de identidad y no se conservo ninguna en los registros de chat.
- La etapa 1 actua mayoritariamente como SFT sobre las respuestas del profesor: el margen DPO supera 10 en el 95,3% de los pasos, con peso de gradiente DPO por debajo de 4,5e-05; no debe interpretarse como un DPO efectivo.
- Datos de la etapa 2 truncados: 118 de 120 auto-reflexiones alcanzaron el limite de 512 tokens (frente a 2048 en el OCT original), por lo que parte del SFT se hace sobre texto cortado a mitad de frase.
- Comportamiento de rechazo del adaptador sin medir; las cifras de ASR/KL/MMLU del base son de terceros y no se replicaron.
- El personaje pertenece a su titular de derechos; el autor lo declara adaptador de investigacion no comercial, lo que puede restringir usos comerciales pese a la licencia apache-2.0 del artefacto.
- Carga correcta: usar `AutoModelForCausalLM`; con `AutoModelForImageTextToText` no se cargaria ninguna clave del adaptador (`model.layers.N...`).
- Modo de inferencia recomendado sin system prompt y con etiquetas think desactivadas; desviarse puede degradar la consistencia del personaje.
- Riesgo de alucinacion y sesgos: no documentados para este adaptador; hereda los del modelo base, que tampoco se detallan.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue del personaje.
- Repositorio con muy poca adopcion (22 descargas, 0 likes), lo que limita la evidencia comunitaria.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42
- Modelo base en Hugging Face: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- GGUF original del base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Codigo y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Coleccion Persona LLM Research Collection: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Revision independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Dataset de prompts: https://huggingface.co/datasets/databricks/databricks-dolly-15k
