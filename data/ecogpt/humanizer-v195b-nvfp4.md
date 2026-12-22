# ecogpt/humanizer-v195b-nvfp4

## Resumen

EcoGPT Humanizer v195b (`nvfp4-ptq`) es un modelo de lenguaje denso de 122.600 millones de parámetros, afinado por Karsten Palmer para EcoGPT a partir de `mistralai/Mistral-Large-Instruct-2411`. Su tarea es concreta y especializada: reescribir borradores generados por IA para que suenen a escritura humana natural, preservando hechos, nombres propios, cifras, citas, URL, encabezados y matices del original. No es un modelo de propósito general, sino un "humanizador" de un solo paso entrenado con RL sobre una plantilla de instrucción exacta.

La relevancia técnica reside en su receta de cuantización híbrida Blackwell (`compressed-tensors`): `lm_head` en BF16, proyecciones de atención y MLPs de frontera en FP8 dinámico, y MLPs densos intermedios (capas 2..83) en NVFP4 con grupo de 16 y escalas `float8_e4m3fn`, calibrado sobre 192 rollouts de dominio disjuntos. El resultado ocupa 79,64 GiB en disco (3,08× menos que BF16) y alcanza 486 tok/s agregados en una B300 con vLLM 0.29.0, un 1,74× más rápido que la variante FP8_BLOCK.

El modelo está pensado para despliegue en producción con vLLM en GPU Blackwell, con una ventana de contexto operativa de 4096 tokens y soporte únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), derivado de Mistral-Large-Instruct-2411 |
| Parametros totales | 122,6B (metadatos Hub: 79.274.520.576 pesos almacenados tras cuantización) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configuración de servicio recomendada) |
| Tipos de cuantizacion | Híbrida: BF16 (`lm_head`), FP8_DYNAMIC (atención y MLPs de frontera), NVFP4 con `group_size=16` y escalas `float8_e4m3fn` (MLPs capas 2..83) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `mrl` (ver LICENSE del repo) |
| Formato de pesos | safetensors (`compressed-tensors`), 85,5 GB de repo, 79,64 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parámetros, y se afina con aprendizaje por refuerzo sobre una única plantilla de instrucción (`INST_PARA`) sin bloque de sistema. La plantilla exige reescribir el borrador manteniendo estructura de párrafos, elementos numerados o con viñetas, hechos, nombres propios, números, fechas, citas directas, URL, placeholders, encabezados, salvaguardas y matices verbatim, sin omitir puntos ni inventar detalles, y con longitud cercana al original.

La cuantización posterior (`nvfp4-ptq`) sigue una receta de precisión mixta estilo Unsloth-Dynamic-2.0 para Blackwell: `lm_head` permanece en BF16; las proyecciones `q/k/v/o_proj` y los MLPs de las capas 0, 1, 84, 85, 86 y 87 se cuantizan a FP8 dinámico; los MLPs densos intermedios (capas 2..83) pasan a NVFP4 con grupo de 16 y escalas `float8_e4m3fn`, calibrados sobre 192 rollouts de dominio disjuntos. El resultado son 79,64 GiB de pesos, un 3,08× menos que el maestro BF16 de 245,22 GB.

## Capacidades

- Reescritura de texto para reducir huella de detección de IA ("humanización") en un solo paso, sin bucle iterativo.
- Preservación explícita de hechos, nombres propios, cifras, fechas, citas directas, URL, placeholders, encabezados y salvaguardas.
- Mantenimiento de estructura de párrafos, listas numeradas y viñetas.
- Conservación de voz, registro y punto de vista del borrador original.
- Control de longitud cercano al original (hasta 2048 tokens de salida, con fórmula dinámica basada en palabras de entrada).
- Soporte de endpoint `/v1/completions` con plantilla `[INST] ... [/INST]` y de `/v1/chat/completions` mediante `chat_template.jinja` incluido, sin system prompt tipo Le Chat.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Humanización de memorandos internos y correos corporativos: el modelo reescribe borradores generados por IA manteniendo cifras, nombres y salvaguardas verbatim, gracias a la instrucción de preservación estricta y a la ventana de 4096 tokens que cubre documentos de varias páginas.
- Reescritura de artículos periodísticos y ensayos: la evaluación sobre `All-112` incluye periodismo y ensayos, y el modelo conserva citas directas y URL, lo que lo hace apto para contenidos editoriales con fuentes enlazadas.
- Procesado de salidas de modelos frontera (Claude, GPT, Gemini): el conjunto de evaluación incluye salidas de estos modelos, y el humanizador las reescribe sin introducir hechos nuevos, útil en pipelines que normalizan voz editorial antes de publicar.
- Limpieza de documentos académicos y trabajos de estudiantes: el conjunto `student_docs_30` evalúa este caso; el modelo preserva estructura de secciones, listas y referencias, con longitud controlada.
- Integración en pipelines de publicación vía vLLM: con 486 tok/s en una B300 y soporte de prefix caching, se puede servir como microservicio de reescritura en un flujo editorial o CMS que recibe borradores y devuelve versiones humanizadas.
- Servicio de chat en producción con `chat_template.jinja`: el repo incluye plantilla de chat que emite exactamente `[INST] {INST_PARA}\n\n{draft}[/INST] `, lo que permite exponerlo como endpoint `/v1/chat/completions` compatible con clientes OpenAI sin system prompt adicional.
- Evaluación de robustez frente a detectores: el modelo reporta tasas de paso sobre GPTZero 5.0b y DualDet-v3, útil para equipos que necesitan medir la interacción entre humanización y detección antes de desplegar.

## Benchmarks y rendimiento

Evaluación de un solo paso (`K=1`) sobre `All-112` (5 suites: memorandos y correos, periodismo y ensayos, prosa OOD diversa, salidas de Claude/GPT/Gemini y borradores en vivo) y `student_docs_30`:

| Checkpoint | Tamano | Velocidad (1× B300) | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech / Strict-P2 |
|---|---:|---:|---:|---:|---:|
| `v195b` BF16 master | 245,22 GB | — | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% / — |
| `v195b` FP8_BLOCK | 114,96 GiB | 279,5 tok/s | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% / 57,1% |
| `v195b-nvfp4-ptq` (este repo) | 79,64 GiB | 486,0 tok/s | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% / 58,9% |

En `student_docs_30`, el maestro BF16 certifica 93,3% Live GZ5 y 90,0% Live P (dato parcial en la model card). La cuantización NVFP4 mantiene o mejora ligeramente las métricas del maestro en `All-112` con un 3,08× menos de disco y 1,74× más de throughput que FP8_BLOCK.

## Requisitos de hardware

- VRAM estimada: 79,64 GiB de pesos; con `--gpu-memory-utilization 0.90` y `--max-model-len 4096` cabe en una sola GPU Blackwell con ≥ 90 GiB utilizables.
- GPU recomendadas: NVIDIA B300 (referencia de la model card, 486 tok/s agregados en 1× B300). Cabe en una partición `mig:4g.135gb` (media B300) con 55 GiB de margen para KV cache.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; se requiere hardware Blackwell de centro de datos o al menos ~90 GB de VRAM.
- Despliegue: vLLM ≥ 0.29.0 en Blackwell, con `--tensor-parallel-size 1 --max-model-len 4096 --gpu-memory-utilization 0.90 --enable-prefix-caching --generation-config vllm`. No se documenta soporte en llama.cpp, Ollama ni TGI por el formato `compressed-tensors` NVFP4/FP8.
- Latencia y throughput: 486,0 tok/s agregados en 1× B300 con vLLM 0.29.0; 279,5 tok/s para la variante FP8_BLOCK. La model card reporta 0 artefactos de bucle o rarezas y 0 truncamientos.
- Parámetros de muestreo certificados: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, `stop=["[INST]", "</s>"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ecogpt/humanizer-v195b-nvfp4` | 122,6B denso (79,64 GiB cuantizado) | 4096 | 90/112 GPTZero 5.0b; 486 tok/s en B300 | `other` / `mrl` | HF, vLLM ≥ 0.29.0 en Blackwell |
| `mistralai/Mistral-Large-Instruct-2411` (base) | 122,6B denso | No disponible en la información | No disponible en la información | No disponible en la información | HF |
| `v195b` FP8_BLOCK (misma familia) | 122,6B denso (114,96 GiB) | 4096 | 89/112 GPTZero 5.0b; 279,5 tok/s en B300 | `other` / `mrl` | Variante interna de la familia |

No se han publicado resultados de benchmarks en la información disponible para modelos humanizadores comparables de otros autores.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado solo en inglés; el prompt exige "same language" pero la model card declara `language: en`.
- La instrucción exacta `INST_PARA` y los parámetros de muestreo certificados son obligatorios: usar el system prompt "Le Chat" de Mistral-Large o prompts genéricos de reescritura degrada significativamente las tasas de paso y la fidelidad.
- La licencia es `other` con nombre `mrl` y enlace a `LICENSE` del repo; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que debe revisarse el fichero antes de producción.
- Riesgo de alucinación: el prompt prohíbe inventar detalles, pero el modelo es un LLM de 122,6B y no hay garantía formal de fidelidad factual; conviene validar hechos, cifras y citas en flujos críticos.
- La ventana de contexto operativa recomendada es de 4096 tokens; borradores más largos deben trocearse.
- El modelo está especializado en humanización: no debe usarse como asistente general, para tool calling, agentes o tareas de razonamiento multi-paso.
- La cuantización NVFP4/FP8 requiere hardware Blackwell y vLLM ≥ 0.29.0; no hay soporte documentado para GPUs anteriores ni para runtimes alternativos.
- El uso previsto (evadir detectores de IA) puede entrar en conflicto con políticas editoriales, académicas o de plataformas; la responsabilidad de uso recae en el integrador.
- Las métricas de detección (GPTZero 5.0b, DualDet-v3) son dependientes de versión y pueden degradarse cuando los detectores se actualicen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Perfil del autor del fine-tuning: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- EcoGPT (francés): https://ecogpt.com/fr
- ecogpt.co — Your AI Wrapped: https://www.ecogpt.co/
- GPT personalizado EcoGPT en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
- Artículo WRAL sobre EcoGPT: https://www.wral.com/news/local/eco-gpt-promises-greener-ai-heres-what-we-found-october-2026/
