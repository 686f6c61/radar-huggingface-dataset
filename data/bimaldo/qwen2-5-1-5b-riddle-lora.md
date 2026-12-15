# Bimaldo/qwen2.5-1.5b-riddle-lora

## Resumen

`Bimaldo/qwen2.5-1.5b-riddle-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` para resolver adivinanzas (riddles) en inglés. Lo publica Bimaldo (Shkumbin Sherifi) y su propósito es específico: mejorar la precisión de respuesta exacta en un dominio acotado de razonamiento lingüístico, pasando de un 12,1% de exact match en zero-shot con el modelo base a un 63,6% con el adaptador.

El adaptador se entrenó con unos 1.200 riddles procedentes de tres fuentes (RiddleSense, un dataset sintético de Kaggle y el repositorio Crawsome), y se evaluó sobre 66 riddles reservados con una métrica de exact match canónica. La relevancia radica en que demuestra que un LoRA pequeño (r=8, α=16) sobre un modelo de 1.500 millones de parámetros puede superar a un baseline de difusión entrenado desde cero de 8 millones de parámetros en una tarea concreta de razonamiento, con un coste de entrenamiento muy bajo (Apple M4 Pro, float32).

Se trata de un adaptador, no de un modelo completo: el repositorio ocupa 0,0 GB y requiere descargar el modelo base Qwen2.5-1.5B-Instruct (~3 GB) para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-1.5B-Instruct; r=8, α=16, dropout=0.1 en `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible; el ejemplo de uso emplea float32 |
| Idiomas soportados | No disponible (los datasets de entrenamiento son en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 y α=16 con dropout de 0,1 sobre las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo Qwen2.5-1.5B-Instruct. El entrenamiento se realizó durante 10 épocas con batch size 4, optimizador AdamW con learning rate 2e-4, schedule coseno y early stopping basado en el exact match de validación, usando semilla 42 y ejecutándose en un Apple M4 Pro con MPS en float32.

Los datos de entrenamiento combinan 177 riddles originales generados con GPT para un estudio previo de difusión, más aproximadamente 1.000 riddles adicionales procedentes de RiddleSense (MIT), un dataset sintético de Kaggle (CC0) y el repositorio Crawsome (Unlicense). Las respuestas externas se normalizaron siguiendo la convención del estudio de difusión: minúsculas y adición de artículos para sustantivos comunes de una sola palabra. La evaluación se realizó sobre 66 riddles reservados con un hash de partición compartido (`5b05f514e666c2dd`) con el estudio de difusión, usando exact match sobre respuestas canonizadas (minúsculas, sin puntuación, tokens deduplicados).

## Capacidades

- Generación de texto en inglés orientada a la resolución de adivinanzas y acertijos.
- Razonamiento lingüístico de dominio específico: interpretación de juegos de palabras, metáforas y pistas indirectas típicas de los riddles.
- Respuesta concisa: el prompt de sistema del autor instruye a responder solo con la respuesta y sin explicación.
- Integración con el pipeline de `transformers` y `peft` mediante `PeftModel.from_pretrained`.
- Soporte de chat template de Qwen2.5 mediante `apply_chat_template`.
- Interfaz CLI a través del paquete `riddle-diffusion[lora]` con el backend `qwen-lora`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Resolución automática de adivinanzas en inglés: el adaptador responde a un riddle con la respuesta canónica en una sola línea, útil para juegos, quizzes o aplicaciones de entretenimiento donde se requiere exactitud en la respuesta y no una explicación.
- Evaluación comparativa de métodos de ajuste: sirve como referencia reproducible para comparar LoRA frente a entrenamiento desde cero o fine-tuning completo en tareas de razonamiento acotado, dado que el autor publica el split y la métrica.
- Generación de contenido para juegos de preguntas: integrado en un backend que recibe un riddle y devuelve la solución, con la ventaja de ejecutarse sobre un modelo de 1.5B parámetros que cabe en hardware modesto.
- Prototipado de asistentes de ocio y educación: el modelo puede usarse en demos interactivas de resolución de acertijos con latencia baja gracias al tamaño reducido del modelo base.
- Investigación en transferencia de dominio con PEFT: el adaptador documenta un caso de estudio de cómo un LoRA de rango bajo mejora drásticamente una tarea específica sin reentrenar el modelo completo.
- Benchmark de pipelines de evaluación de razonamiento: el split de 66 riddles con exact match canonizado permite reproducir la comparativa frente al baseline de difusión y frente a zero-shot y five-shot del modelo base.
- Integración en CLI de resolución de acertijos: mediante `riddle-solve --model qwen-lora`, útil para scripts y flujos de prueba locales.

## Benchmarks y rendimiento

Evaluación sobre 66 riddles reservados (exact match con respuestas canonizadas):

| Condición | EM | Correctas |
|---|---|---|
| Diffusion Phase 3 (8M parámetros) | 47,0% | 31/66 |
| Qwen2.5-1.5B zero-shot | 12,1% | 8/66 |
| Qwen2.5-1.5B five-shot | 31,8% | 21/66 |
| Qwen2.5-1.5B + LoRA (177 riddles) | 57,6% | 38/66 |
| Qwen2.5-1.5B + LoRA (1,2K riddles mixtos) | 63,6% | 42/66 |

Media multi-semilla (semillas 42, 123, 456): 60,1% ± 3,8 pp (desviación estándar), rango 56,1–63,6%.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-1.5B-Instruct ocupa aproximadamente 3 GB de descarga; en float32 la inferencia requiere del orden de 6 GB de memoria, y en cuantización de 4 bits puede bajar a menos de 2 GB (la cuantización no está documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para float32; el autor entrenó en Apple M4 Pro con MPS, por lo que también funciona en Apple Silicon.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 con 8 GB o superiores en float32, y en GPUs con 4 GB si se cuantiza el modelo base.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), CLI `riddle-diffusion[lora]`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bimaldo/qwen2.5-1.5b-riddle-lora | 1.5B (base) + LoRA r=8 | No disponible | 63,6% EM en 66 riddles | MIT | Hugging Face (PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct (zero-shot) | 1.5B | No disponible | 12,1% EM | No disponible en esta ficha | Hugging Face |
| Bimaldo/riddle-diffusion-phase3 | 8M | No disponible | 47,0% EM | No disponible en esta ficha | Hugging Face |

El adaptador supera al modelo base sin ajuste en +51,5 pp y al baseline de difusión de 8M parámetros en +16,6 pp sobre el mismo split de evaluación.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador está especializado en adivinanzas en inglés; su rendimiento fuera de ese dominio no está evaluado y podría degradarse respecto al modelo base.
- Tamaño de evaluación reducido: solo 66 riddles reservados, con una desviación estándar multi-semilla de 3,8 pp, lo que implica alta incertidumbre en las cifras.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir respuestas plausibles pero incorrectas; el prompt de sistema fuerza respuestas de una sola línea, lo que reduce pero no elimina el riesgo.
- Idioma: los datasets de entrenamiento son en inglés; no hay datos sobre comportamiento en castellano u otros idiomas.
- Sesgos: no se documentan análisis de sesgos; los riddles provienen de fuentes diversas (GPT, RiddleSense, Kaggle, Crawsome) cuya composición no se detalla.
- Licencia MIT del adaptador, pero el uso comercial está sujeto también a la licencia del modelo base Qwen2.5-1.5B-Instruct, que no se detalla en la información proporcionada.
- Requiere descargar el modelo base (~3 GB) además del adaptador; el repositorio del adaptador ocupa 0,0 GB.
- El ejemplo de uso emplea `trust_remote_code=True`, lo que implica ejecutar código remoto del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Bimaldo/qwen2.5-1.5b-riddle-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo de difusión (8M parámetros): https://huggingface.co/Bimaldo/riddle-diffusion-phase3
- Repositorio GitHub: https://github.com/beme08/riddle-diffusion-lm
- Informe del estudio: https://github.com/beme08/riddle-diffusion-lm/blob/main/RIDDLE_DIFFUSION_REPORT.md
- Write-up del estudio de escalado: https://shkumbins.dev/notes/diffusion-lm-riddles-scaling
- Perfil del autor: https://shkumbins.dev
- Dataset RiddleSense: https://huggingface.co/datasets/Technoculture/riddle_sense
- Dataset de Kaggle: https://www.kaggle.com/datasets/prajwaldongre/riddles-a-synthetic-riddle-dataset-for-nlp
- Repositorio Crawsome: https://github.com/crawsome/riddles
