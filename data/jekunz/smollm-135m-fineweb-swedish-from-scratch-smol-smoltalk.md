# jekunz/smollm-135m-fineweb-swedish-from-scratch-smol-smoltalk

## Resumen

`jekunz/smollm-135m-fineweb-swedish-from-scratch-smol-smoltalk` es un modelo de lenguaje de 134,5 millones de parámetros desarrollado por Jenny Kunz (investigadora en la Universidad de Linköping) como artefacto experimental para el artículo "Preferences for Idiomatic Language are Acquired Slowly — and Forgotten Quickly: A Case Study on Swedish" (TACL 2026). Se trata de una réplica de la arquitectura SmolLM2-135M entrenada desde cero sobre la porción sueca de FineWeb-2 y posteriormente ajustada con instrucciones mediante Smol-Smoltalk traducido automáticamente al sueco con Gemma3-27B.

El modelo no busca competir en rendimiento generalista, sino servir como banco de pruebas controlado para estudiar cómo se adquieren y se olvidan las preferencias por lenguaje idiomático durante el preentrenamiento y el ajuste fino en un idioma de recursos medios como el sueco. Su relevancia radica en que permite reproducir dinámicas de entrenamiento con un coste computacional muy bajo (4 GPU A100 de 40 GB) y en que libera los pesos bajo licencia Apache 2.0 para que otros investigadores puedan replicar o extender el estudio.

Arquitectura transformer decoder-only tipo Llama, 134.515.008 parámetros, contexto máximo de entrenamiento de 8192 tokens y soporte exclusivo para sueco (`sv`). Es un modelo de investigación, no un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama / SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto máximo de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo replica la arquitectura y configuración de SmolLM2-135M (transformer decoder-only con atención causal estándar, sin mecanismos MoE ni híbridos SSM). El preentrenamiento se realizó desde cero sobre la porción en sueco de FineWeb-2, con una única época, learning rate de 5e-4, scheduler coseno, warmup ratio de 0,05, batch size efectivo de 256 (batch size 1 con 64 pasos de acumulación de gradiente) y longitud máxima de contexto de 8192 tokens, ejecutado sobre 4 GPU A100 de 40 GB.

Posteriormente se aplicó un ajuste fino supervisado con instrucciones sobre Smol-Smoltalk traducido automáticamente al sueco mediante Gemma3-27B. No se aplicó RLHF, DPO ni ningún otro tipo de alineación posterior. El propósito experimental del modelo es medir la adquisición y el olvido de preferencias por lenguaje idiomático en sueco a lo largo del ciclo de entrenamiento, comparando el modelo base con la versión ajustada.

## Capacidades

- Generación de texto en sueco, con modo conversacional tras el ajuste con instrucciones.
- Comprensión y generación de instrucciones sencillas en sueco (hereda el formato de Smol-Smoltalk traducido).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 135M parámetros.
- Capacidad multilingüe: únicamente sueco; no se documenta competencia en otros idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento: el modelo está diseñado para estudiar cómo se adquieren y olvidan preferencias por lenguaje idiomático en sueco, comparando el checkpoint base con el ajustado con instrucciones.
- Experimentos de ajuste fino en idiomas de recursos medios: su tamaño de 135M permite ejecutar ciclos completos de entrenamiento en un único nodo de 4 GPU A100, lo que lo hace útil como punto de partida reproducible para estudiar técnicas de instrucción en sueco.
- Evaluación de traducción automática de datasets de instrucciones: permite analizar el impacto de traducir Smol-Smoltalk con Gemma3-27B sobre la calidad final del modelo ajustado.
- Prototipado de pipelines de evaluación lingüística en sueco: sirve como baseline controlado frente al que medir modelos suecos más grandes en tareas de idiomaticidad y fluidez.
- Docencia y formación: al caber en una GPU consumer y publicarse bajo Apache 2.0, puede usarse en cursos para ilustrar el ciclo completo preentrenamiento + SFT desde cero en un idioma específico.
- Análisis de sesgos y alucinaciones en modelos pequeños: al no tener alineación, es un caso de estudio útil para medir la aparición de sesgos heredados de FineWeb-2 en un modelo de 135M.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes ni aplicaciones comerciales reales, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas en sueco; el artículo asociado se centra en preferencias por lenguaje idiomático y no en benchmarks estándar de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB de pesos (134,5M × 2 bytes), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 150 MB de pesos; en 4 bits, alrededor de 80-100 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer sin ninguna dificultad, incluidos portátiles con GPU integrada o incluso en Raspberry Pi para inferencia en cuantización de 4 bits.
- Opciones de despliegue: transformers (PyTorch), llama.cpp (requiere conversión a GGUF), Ollama (mediante GGUF), vLLM y TGI son compatibles por arquitectura Llama, aunque no hay configuraciones oficiales publicadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, en una RTX 4090 se esperan cientos de tokens por segundo, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jekunz/smollm-135m-fineweb-swedish-from-scratch-smol-smoltalk | 134,5M | 8192 | sv | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 8192 | en (principalmente) | Apache 2.0 | Hugging Face |
| jekunz/smollm-135m-fineweb-swedish-from-scratch (modelo base) | 134,5M | 8192 | sv | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2048 | en (principalmente) | Apache 2.0 | Hugging Face |

El modelo es directamente comparable con SmolLM2-135M-Instruct (misma arquitectura y tamaño, pero orientado a inglés) y con su propio checkpoint base sin ajuste de instrucciones. Frente a TinyLlama-1.1B-Chat es ocho veces más pequeño y con contexto cuatro veces mayor, pero con capacidad de razonamiento y conocimiento mucho más limitada. No se dispone de benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no recomienda su uso para fines prácticos.
- Sin alineación: no se aplicó RLHF, DPO ni filtros de seguridad; el modelo refleja los sesgos de FineWeb-2 y de la traducción automática con Gemma3-27B.
- Alto riesgo de alucinación: al estar entrenado sobre corpus web y no tener alineación, es esperable que invente contenido con frecuencia.
- Sesgos de dominio: hereda los sesgos de género, culturales y políticos presentes en el corpus web sueco.
- Limitación idiomática: solo sueco; no debe usarse en otros idiomas.
- Limitación de capacidad: 135M parámetros implican razonamiento matemático, código y conocimiento factual muy limitados.
- Traducción automática del dataset de instrucciones: Smol-Smoltalk fue traducido con Gemma3-27B, lo que introduce artefactos de traducción en las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja explícitamente su uso en producción.
- Contexto entrenado de 8192 tokens, pero sin evaluación publicada de rendimiento en ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/smollm-135m-fineweb-swedish-from-scratch-smol-smoltalk
- Modelo base: https://huggingface.co/jekunz/smollm-135m-fineweb-swedish-from-scratch
- Artículo en TACL 2026: https://aclanthology.org/2026.tacl-1.57/
- Preprint en arXiv: https://arxiv.org/abs/2602.03484
- DOI del artículo: https://doi.org/10.1162/tacl.a.727
- Dataset de instrucciones: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Corpus FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
