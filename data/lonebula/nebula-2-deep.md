# LoNebula/Nebula-2-deep

## Resumen

Nebula-2-deep es un checkpoint candidato de Nebula 2.0, un modelo de lenguaje base de aproximadamente 76 millones de parámetros desarrollado por LoNebula (Nebou Rocket) para los idiomas japonés e inglés. Se trata de un modelo entrenado desde cero ("from scratch"), no de un fine-tuning, con una arquitectura decoder de estilo Qwen3 que incorpora QK-norm, 30 capas, un tamaño oculto de 384 y un vocabulario de 64.000 tokens. El modelo se publica como uno de los candidatos arquitectónicos entrenados bajo un plan pre-registrado (`docs/n2-plan.md`), y la versión final se selecciona según la regla de ese plan tras una evaluación de 14 tareas.

El modelo está pensado como un "small language model" bilingüe con fuerte orientación al japonés: el 65% del corpus de entrenamiento es japonés y el 35% restante inglés. Se entrenó sobre unos 8.000 millones de tokens en una única pasada, con un objetivo de entropía cruzada de siguiente token combinado con destilación de logits desde el modelo Nebula-1.5 jaheavy (alpha 0,5, temperatura 2,0). La ventana de contexto es de 2.048 tokens.

Su relevancia radica en que ofrece un punto de comparación reproducible y de licencia permisiva (Apache 2.0) para modelos base de menos de 100M de parámetros en el ecosistema japonés, un nicho donde las alternativas abiertas son escasas. Con 120 descargas y 0 likes en el momento de la consulta, es un checkpoint de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 con QK-norm, RMSNorm, activación SiLU |
| Parametros totales | 76.212.864 (76M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos de arquitectura publicados en la model card: 30 capas, hidden size 384, 6 cabezas de atención (2 KV), head dim 64, FFN de 1.152, vocabulario de 64.000 tokens con embeddings atados (tied).

## Arquitectura y entrenamiento

Nebula-2-deep es un transformer decoder denso de estilo Qwen3 con normalización RMSNorm y QK-norm, activación SiLU y embeddings atados. La configuración es de 30 capas con hidden size 384, 6 cabezas de atención (2 de clave/valor) de dimensión 64 y una FFN de 1.152. El vocabulario es de 64.000 tokens, relativamente grande para el tamaño del modelo, lo que sugiere una tokenización pensada para cubrir japonés de forma eficiente.

El entrenamiento se realizó desde cero sobre el blend "Nebula-1.5 D2" (configuración `data/sources-jaheavy.yaml`, con predominio de japonés), en una sola pasada de 8.000 millones de tokens. Se ejecutaron 15.265 pasos con batch de 256 y secuencias de 2.048 tokens. El optimizador fue AdamW con LR pico de 0,003, schedule WSD (1% warmup, 20% decay) y weight decay de 0,1. El objetivo combina entropía cruzada de siguiente token con destilación de logits desde el modelo v15_jaheavy (alpha 0,5, temperatura 2,0). La composición del corpus es: fineweb-edu sample-10BT (30%, inglés), finemath-4plus (2%, inglés), Wikipedia en inglés (2%), fineweb-2-edu-japanese sample_10BT (55%, japonés) y Wikipedia en japonés (10%). La pérdida de validación reportada sobre 40.260.174 tokens retenidos es de 2,989 global, 3,120 en inglés y 2,919 en japonés.

## Capacidades

- Generación de texto autoregresiva en japonés e inglés.
- Modelo base (no instruct): no se ha sometido a RLHF ni DPO, por lo que no sigue instrucciones de forma nativa y requiere fine-tuning o prompting few-shot para tareas concretas.
- Razonamiento básico y conocimiento factual limitado por su tamaño (76M de parámetros).
- Capacidad matemática muy limitada: GSM8K de 0,6% y MGSM-ja de 1,2%.
- Capacidad de código: no se reportan benchmarks de código en la información disponible.
- Soporte de tool calling / function calling: no disponible; al ser un modelo base sin entrenamiento de instrucciones, no se documenta.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: solo japonés e inglés declarados.
- Capacidades especiales: no se documentan thinking mode, visión ni audio.
- Relleno de texto y modelado de lenguaje: es su uso más directo dada su naturaleza de modelo base.

## Casos de uso

- Investigación en modelos pequeños desde cero: sirve como referencia reproducible de un transformer de 76M entrenado con destilación de logits, útil para estudiar el efecto del blend de datos ja-heavy en modelos de menos de 100M.
- Generación de texto en japonés con recursos limitados: al ocupar 0,3 GB en safetensors, puede desplegarse en entornos con poca memoria y usarse para completar texto o generar borradores en japonés, donde su validación (2,919) es mejor que en inglés.
- Fine-tuning para tareas japonesas específicas: su licencia Apache 2.0 y su tokenizador de 64.000 tokens lo hacen adecuado como base para ajustar clasificadores o generadores de dominio en japonés (por ejemplo, resúmenes de Wikipedia ja).
- Experimentación educativa: modelo lo bastante pequeño para entrenar o ajustar en una sola GPU consumer, útil para docencia sobre tokenización, destilación y schedules WSD.
- Evaluación comparativa de arquitecturas: al ser un checkpoint candidato dentro de un plan pre-registrado, permite reproducir comparaciones entre variantes (deep, wide, mqa) bajo la misma configuración de evaluación.
- Prototipado de pipelines de generación bilingüe ja/en: puede integrarse en demos de TGI o transformers para validar flujos antes de escalar a modelos mayores.
- Generación de texto de bajo coste en producción con restricciones de latencia: 76M de parámetros permite throughput alto en CPU o GPU modesta, aunque la calidad será limitada.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13 bajo una configuración fija (misma semilla, dtype y batch size para todos los modelos). Valores en porcentaje.

| Modelo | Parametros | MMLU | ARC-e | ARC-c | HellaSwag | WinoGrande | PIQA | LAMBADA | GSM8K | MMLU-ja | JComQA | JNLI | XWinograd-ja | Belebele-ja | MGSM-ja | Avg (en) | Avg (ja) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nebula-2-deep | 76M | 26,0 | 41,5 | 23,5 | 28,7 | 48,4 | 59,6 | 22,5 | 0,6 | 26,2 | 52,1 | 40,6 | 54,2 | 22,7 | 1,2 | 31,3 | 32,8 |
| Nebula-2-wide | 78M | 27,0 | 41,2 | 23,3 | 28,5 | 50,4 | 57,9 | 21,6 | 0,5 | 26,8 | 47,4 | 42,0 | 53,2 | 24,3 | 1,2 | 31,3 | 32,5 |
| Nebula-2-mqa | 79M | 26,3 | 41,9 | 22,7 | 28,6 | 51,5 | 58,4 | 20,7 | 0,4 | 25,5 | 60,6 | 42,6 | 55,3 | 22,9 | 0,8 | 31,3 | 34,6 |
| Nebula-1.5 jaheavy | 122M | 26,8 | 43,3 | 24,1 | 30,0 | 50,4 | 58,8 | 24,6 | 0,2 | 26,7 | 59,2 | 41,2 | 54,7 | 28,0 | 1,2 | 32,3 | 35,2 |
| SmolLM2-135M | 135M | 25,2 | 58,4 | 30,0 | 43,0 | 53,0 | 68,3 | 42,9 | 1,4 | 26,4 | 23,1 | 44,7 | 51,6 | 22,9 | 1,2 | 40,3 | 28,3 |
| MobileLLM-R1-140M-base | 140M | 23,8 | 50,0 | 24,7 | 34,1 | 50,7 | 62,9 | 31,2 | 19,0 | 25,3 | 22,0 | 49,9 | 52,2 | 21,4 | 1,6 | 37,1 | 28,7 |
| llm-jp-3-150m | 152M | 25,8 | 38,3 | 24,7 | 31,6 | 50,0 | 60,9 | 28,2 | 0,2 | 25,9 | 56,7 | 46,7 | 55,0 | 24,2 | 1,2 | 32,5 | 35,0 |
| gemma-3-270m | 268M | 26,5 | 57,2 | 28,1 | 41,4 | 53,6 | 67,8 | 42,9 | 1,3 | 27,3 | 46,1 | 38,4 | 55,2 | 23,1 | 1,2 | 39,8 | 31,9 |
| LFM2-350M | 354M | 43,1 | 66,7 | 39,6 | 49,0 | 56,7 | 69,0 | 39,8 | 34,0 | 36,8 | 54,6 | 36,8 | 54,8 | 39,8 | 0,0 | 49,8 | 37,1 |
| SmolLM2-360M | 362M | 25,1 | 68,1 | 38,1 | 56,2 | 59,7 | 72,0 | 53,2 | 4,2 | 26,0 | 26,6 | 49,3 | 51,5 | 28,2 | 2,0 | 47,1 | 30,6 |
| Qwen2.5-0.5B | 494M | 47,6 | 58,8 | 31,9 | 52,1 | 56,7 | 70,0 | 52,0 | 34,1 | 37,5 | 35,8 | 39,8 | 58,3 | 33,4 | 0,0 | 50,4 | 34,1 |
| LFM2-700M | 742M | 49,4 | 71,0 | 46,9 | 57,5 | 59,1 | 71,0 | 45,1 | 46,4 | 42,6 | 65,1 | 29,8 | 58,9 | 44,2 | 12,4 | 55,8 | 42,2 |
| sarashina2.2-0.5b | 793M | 27,3 | 37,0 | 26,7 | 35,8 | 54,8 | 58,1 | 35,1 | 19,4 | 27,8 | 72,7 | 30,3 | 66,0 | 27,3 | 23,6 | 36,8 | 41,3 |

No se midieron Qwen3-0.6B-Base ni otros modelos que aparecen truncados en la información disponible. El autor advierte que la pérdida de validación no es un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el modelo ocupa unos 305 MB (0,3 GB de repo); en fp16/bf16 unos 152 MB; en cuantización de 8 bits unos 76 MB y en 4 bits unos 38 MB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 4060 o incluso iGPU con memoria compartida pueden ejecutarlo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face). No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg (en) | Avg (ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nebula-2-deep | 76M | 2.048 | 31,3 | 32,8 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible en la información | 40,3 | 28,3 | no disponible en la información | Hugging Face |
| llm-jp-3-150m | 152M | no disponible en la información | 32,5 | 35,0 | no disponible en la información | Hugging Face |
| sarashina2.2-0.5b | 793M | no disponible en la información | 36,8 | 41,3 | no disponible en la información | Hugging Face |

Nebula-2-deep es el más pequeño de la comparativa y el de menor rendimiento medio en inglés, pero en japonés supera a SmolLM2-135M (32,8 frente a 28,3) y se acerca a llm-jp-3-150m (35,0), que tiene el doble de parámetros. Frente a sarashina2.2-0.5b, con casi 10 veces más parámetros, queda claramente por debajo en japonés (32,8 frente a 41,3). Los datos de contexto y licencia de los modelos comparables no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineación: no ha pasado por RLHF ni DPO, por lo que no sigue instrucciones y puede producir texto incoherente o repetitivo en modo conversacional.
- Riesgo alto de alucinación: con 76M de parámetros y 8B tokens de entrenamiento, el conocimiento factual es muy limitado; MMLU de 26,0 está cerca del azar en varias tareas.
- Capacidad matemática prácticamente nula: GSM8K de 0,6 y MGSM-ja de 1,2 hacen inviable cualquier uso aritmético.
- Contexto corto: 2.048 tokens limita tareas de resumen largo, RAG con muchos documentos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a japonés e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus procede de fineweb-edu, finemath y Wikipedia, con los sesgos inherentes a esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint candidato de investigación no hay garantías de soporte ni de mantenimiento.
- Es un checkpoint candidato, no la versión final de Nebula 2.0: puede quedar obsoleto si se publica otra variante seleccionada por el plan pre-registrado.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en llama.cpp u Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoNebula/Nebula-2-deep
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia (en): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset Wikipedia (ja): https://huggingface.co/datasets/wikimedia/wikipedia
- Plan de entrenamiento: `docs/n2-plan.md` (referenciado en la model card, no se proporciona URL directa)
