# ITLL/Liquid.GPT6.Thinking.1B-GGUF

## Resumen

Liquid.GPT6.Thinking.1B-GGUF es la cuantización Q8_0 en formato GGUF del modelo WithinUsAI/Liquid.GPT6.Thinking.1B, un fine-tuning en tres fases de LiquidAI/LFM2.5-1.2B-Thinking (Liquid AI). El modelo emplea la arquitectura `lfm2` (Lfm2ForCausalLM) con 16 capas (10 de convolución corta y 6 de atención completa), dimensión oculta de 2048 y vocabulario de 65536 tokens, con un total de 1.170.340.608 parámetros. La cuantización la publica el usuario ITLL y pesa 1.246.262.912 bytes (aproximadamente 1,25 GB) en un único archivo GGUF.

Su rasgo diferencial es que el modo de razonamiento está permanentemente activado: la plantilla de chat inyecta siempre la instrucción de pensamiento y la generación arranca con la etiqueta think de apertura. La profundidad del razonamiento se controla mediante el argumento `reasoning_effort` de la plantilla de chat, con cuatro niveles (`med`, `high` por defecto, `xhigh` y `xhyper`); valores inválidos como `"off"` lanzan un error por diseño. El modelo se entrenó sobre 13 datasets de trazas de razonamiento y código destiladas, e incluye una fase de corrección ("fix1") que reparó el formato de respuesta numérica (`#### número`) y el bug de BOS duplicado en la plantilla.

Es relevante ahora porque demuestra que un modelo de ~1,2B parámetros puede ejecutar razonamiento multi-paso con profundidad configurable en CPU mediante llama.cpp, con un peso de 1,25 GB, lo que lo hace viable en entornos sin GPU y en pipelines de agentes ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `lfm2` (Lfm2ForCausalLM): 16 capas (10 short-conv + 6 full-attention), hidden 2048, vocab 65536, embedding atado |
| Parámetros totales | 1.170.340.608 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (2D weights); tensores de normas y pequeños en F32 (55 tensores F32, 93 Q8_0, 148 en total) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (LFM Open License v1.0); uso comercial condicionado a umbral de 10M USD de ingresos anuales |
| Formato de pesos | GGUF (`Liquid.GPT6.Thinking.1B-Q8_0.gguf`, 1.246.262.912 bytes) |

## Arquitectura y entrenamiento

La arquitectura `lfm2` combina 10 capas de convolución corta con 6 capas de atención completa, dimensión oculta de 2048, vocabulario de 65536 tokens y embedding atado. El tokenizer tiene longitud 64402 con BOS 1, EOS 7 y PAD 0. La cuantización se generó con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp a partir del `model.safetensors` bf16 del repositorio base (commit `b530997fe956a81e5436b9b72d07417b95c428f0`, SHA-256 `2dcc4b5f...`).

El fine-tuning se realizó en tres fases con pérdida de validación de 1,6476 a 1,4406 (fase 1), de 2,3226 a 0,6540 (fase 2) y de 2,3351 a 1,9925 (fase 3); los conjuntos de validación difieren entre fases, por lo que los valores no son comparables entre sí. Los datos provienen de 13 datasets de trazas destiladas, entre ellos TeichAI/gpt-5-codex-1000x, TeichAI/gpt-5.1-high-reasoning-1000x, Roman1111111/gpt-5.4-step-by-step-reasoning, zai-org/AgentInstruct, Kazuki1450/pb-traj-astra_6_3 (xhigh/high/medium), greghavens/gpt-5.6-sol-coding-and-debugging-traces y FVLabs/tiny-gpt6.2sol-distill-math.

La fase de corrección "fix1" (2026-12-20) se ejecutó sobre 269/269 pasos y 4300 ejemplos (830.747 tokens de pérdida), con pérdida de validación de 2,1647 a 0,1391. Los datos de corrección fueron openai/gsm8k (2000 ejemplos, semilla 1147, deduplicados frente al benchmark), procedimiento de profundidad de modo (1600) y coding-think procedural (800). Los objetivos fueron respuestas de razonamiento terminadas en `#### número`, escalado de profundidad por modo, pensamiento vacío en coding, modo med escaso y el bug de BOS duplicado en la plantilla.

## Capacidades

- Generación de texto conversacional con razonamiento permanente activado (sin modo off).
- Razonamiento multi-paso con profundidad configurable mediante `reasoning_effort`: `med` (breve), `high` (por defecto, paso a paso con verificación), `xhigh` (alternativas exhaustivas y autocrítica) y `xhyper` (máximo, multipasada).
- Generación de código y depuración (entrenado con trazas de coding y debugging).
- Resolución de problemas matemáticos de tipo GSM8K con formato de respuesta `#### número`.
- Escalado de profundidad de pensamiento por modo, verificado en prompts de coding y generales (débil en matemáticas).
- Capacidades de agente: el dataset zai-org/AgentInstruct está incluido en el entrenamiento, aunque no se documentan detalles de tool calling ni function calling.
- Multilingüe: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de razonamiento en CPU: el modelo cabe en 1,25 GB y se ejecuta con llama.cpp en CPU (verificado en Kaggle CPU con llama-cpp-python 0.3.38), lo que permite desplegar razonamiento multi-paso en entornos sin GPU.
- Generación de código en pipelines ligeros: entrenado con trazas de coding y debugging, puede integrarse en scripts de CI/CD para sugerencias y correcciones de código donde no se requiera un modelo grande.
- Resolución de problemas matemáticos escolares: la fase fix1 reparó el formato `#### número`, con 15/20 respuestas exactas en el smoke benchmark de problemas tipo GSM8K.
- Agentes de razonamiento con profundidad ajustable: el argumento `reasoning_effort` permite elegir entre respuestas rápidas (`med`) y análisis exhaustivo (`xhyper`) según el presupuesto de tokens del pipeline.
- Prototipado de cadenas de pensamiento: útil para investigar el comportamiento de modelos con pensamiento permanente y escalado de profundidad en un tamaño reducido.
- Evaluación de cuantizaciones GGUF: el repositorio incluye el script de conversión y publicación (`LiquidGPT6_GGUF_Publish_Kaggle_Cell.py`) y hashes verificables, útil como referencia para reproducir cuantizaciones Q8_0 de arquitecturas lfm2.
- Chat conversacional de bajo coste: el modelo está etiquetado como conversational y text-generation, apto para asistentes locales con presupuesto de memoria reducido.

## Benchmarks y rendimiento

Resultados de smoke benchmark medidos sobre este GGUF corregido (SHA-256 `4599245b...`) con llama.cpp (llama-cpp-python 0.3.38) en Kaggle CPU, greedy (temperatura 0), renderizado single-BOS. Son señales de smoke, no afirmaciones de leaderboard; los datos de entrenamiento son trazas destiladas, por lo que aplican caveats de contaminación.

| Prueba | Resultado (GGUF corregido) | GGUF pre-fix |
|---|---|---|
| Coding (20 tareas HumanEval-style ejecutadas) | 13/20 pass | 14/20 |
| Razonamiento (20 problemas GSM8K-style, respuesta `####` exacta) | 15/20 | 0/20 |
| Formato think (apertura + cierre) | 12/12 | 11/12 |
| Parada EOS limpia | 11/12 (xhyper/coding alcanzó el límite de 512 tokens) | 11/12 |

Palabras de pensamiento por modo med/high/xhigh/xhyper: coding 48/169/241/396; general 57/109/203/374; math 26/50/45/41. El escalado de profundidad es fuerte en coding y general, y débil en matemáticas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,25 GB para el archivo Q8_0; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también ejecutable en CPU (verificado en Kaggle CPU).
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 3060, RTX 4090, etc.) y en iGPU con memoria suficiente.
- Opciones de despliegue: llama.cpp (llama-cpp-python 0.3.38 verificado) u otro runtime GGUF que implemente la arquitectura `lfm2`; las builds antiguas sin soporte lfm2 rechazan la carga. No se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. Se recomienda fijar un límite de max-token, especialmente en modo `xhyper` (el smoke de xhyper/coding alcanzó el tope de 512 tokens).
- Configuración de runtime: `tokenizer.ggml.add_bos_token=true` para evitar BOS duplicado; la plantilla de chat no emite `bos_token`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B (este) | 1.170.340.608 | No disponible | lfm1.0 (comercial con umbral de 10M USD) | GGUF Q8_0 en HF |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | ~1,2B | No disponible | lfm1.0 | HF |
| WithinUsAI/Liquid.GPT6.Thinking.1B (bf16) | 1.170.340.608 | No disponible | lfm1.0 | HF (safetensors bf16) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con trazas destiladas de modelos GPT puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente, como en cualquier modelo de 1,2B; los benchmarks son smoke-level y no garantizan fiabilidad en producción.
- Contaminación: los datos de entrenamiento son trazas destiladas y el fix1 usó GSM8K deduplicado, pero aplican caveats de contaminación en los smoke benchmarks.
- Formato de razonamiento: el pensamiento está siempre activado y no hay modo off; valores inválidos de `reasoning_effort` (incluido `"off"`) lanzan error por diseño. Los runtimes que no pasan kwargs de plantilla usan el modo `high`.
- Escalado de profundidad débil en matemáticas (26/50/45/41 palabras por modo).
- Límite de tokens: en modo `xhyper` el pensamiento puede agotar presupuestos de 512 tokens; fijar max-token es buena práctica.
- Licencia: LFM Open License v1.0; el uso comercial está condicionado a un umbral de 10M USD de ingresos anuales. Las licencias de los datasets de origen siguen siendo las de sus repositorios.
- Compatibilidad: requiere una build de llama.cpp con soporte `lfm2`; builds antiguas rechazan la carga.
- Idiomas: no disponibles; no se documenta cobertura multilingüe.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ITLL/Liquid.GPT6.Thinking.1B-GGUF
- Modelo base bf16: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset TeichAI/gpt-5-codex-1000x: https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x
- Dataset zai-org/AgentInstruct: https://huggingface.co/datasets/zai-org/AgentInstruct
- Script de conversión y publicación: `LiquidGPT6_GGUF_Publish_Kaggle_Cell.py` (incluido en el repositorio)
- Plantilla de chat: `chat_template.jinja` (incluida en el repositorio)
