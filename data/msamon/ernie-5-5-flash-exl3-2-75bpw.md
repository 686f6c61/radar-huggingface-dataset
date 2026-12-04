# msamon/ERNIE-5.5-Flash-exl3-2.75bpw

## Resumen

ERNIE-5.5-Flash-exl3-2.75bpw es una cuantización de 3 bits del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el usuario msamon. Se trata de un build EXL3 (exllamav3 v1.6.7) que comprime los pesos originales a 2,77 bits por peso de media, reduciendo el repositorio a 98 GiB distribuidos en 13 shards, e incluye la cabeza drafter DSpark para decodificación especulativa. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 52.045 millones de parámetros totales, orientado a generación de texto, razonamiento agéntico y código.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 52B parámetros en hardware de gama alta para consumidor o estaciones de trabajo compactas (el autor lo valida en una DGX Spark con GB10), manteniendo una perplejidad de 2,966 frente a 2,379 del modelo sin cuantizar y un 83,5% de acuerdo top-1. La cuantización está calibrada específicamente con datos agénticos y de razonamiento, lo que la hace especialmente adecuada para pipelines de agentes y generación de código.

El modelo soporta únicamente inglés y chino, tiene licencia Apache 2.0 y se distribuye en formato safetensors con la librería transformers, aunque su despliegue real requiere el port de ERNIE 5.5 para exllamav3 incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención HCA y DSA, cabeza drafter DSpark |
| Parametros totales | 52.045.101.894 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el servidor incluido usa caché de prefijo de 262.144 tokens) |
| Tipos de cuantizacion | EXL3 2,75 bpw (media 2,77 bpw); expertos enrutados a 3,00 bpw (capas 1-10 y 33-42) y 2,50 bpw (capas 11-32); MLP densa capa 0 a 3,5 bpw; módulos promovidos a 4,00 bpw; lm_head a 6 bpw; embed_tokens a 8 bits trellis; drafter DSpark a ~2,08 bpw |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, 13 shards, 98 GiB) |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un transformer MoE que incorpora mecanismos de atención HCA (atención con compresor) y DSA (atención dispersa), además de proyecciones latentes en los expertos compartidos (`fc1/fc2_latent_proj`) y módulos de indexación (`indexer.wq_b`). La cuantización EXL3 preserva estos componentes con precisión superior (4,00 bpw) mientras comprime los expertos enrutados a 2,5-3,0 bpw, aplicando Hessians por experto con `-mae 0,01` y 262.144 filas muestreadas por capa.

El proceso de calibración emplea 256 filas de 2.048 tokens (524.288 tokens) renderizadas con la plantilla de chat nativa de ERNIE y tool calls nativos. La mezcla es mayoritariamente agéntica y de razonamiento (200 filas), con fuentes como swe_nebius (60), swe_smith (30), apigen_mt (25), toolace (15), hermes_fc (10), codefeedback (20), math_reason (15), sharegpt_zh (15) y sharegpt_en (10), más 56 filas del mix incluido en exllamav3. La validación se realizó contra una referencia FP32 en PyTorch, capa por capa, sobre 40 filas de wikitext de 2.048 tokens.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y modo de razonamiento (reasoning), según los workloads de evaluación del autor (creative reasoning, translation reasoning).
- Generación de código y tareas agénticas de código (workloads "agentic, code" y "coding" en los benchmarks de decodificación).
- Tool calling y function calling nativos, usados en la calibración (toolace, hermes_fc, apigen_mt).
- Capacidades agénticas con el agente de código pi, validado con prompts de hasta 55.247 tokens.
- Decodificación especulativa mediante la cabeza drafter DSpark incluida (hasta 3,61x de aceleración en repetición trivial).
- Traducción (workload de traducción con y sin razonamiento).
- No se documentan capacidades de visión ni audio: el autor indica explícitamente "Text only".

## Casos de uso

- Agentes de código en producción: el modelo está calibrado con datos de SWE (swe_nebius, swe_smith) y validado con el agente pi, con decodificación de 44,9 t/s en workloads agénticos de código y 47,3 t/s en coding, lo que permite integrarlo en pipelines de CI/CD y asistentes de programación.
- Servidor OpenAI-compatible para equipos pequeños: el repositorio incluye un servidor con batching continuo, caché de prefijo de 262.144 tokens y DSpark siempre activo, adecuado para desplegar un endpoint interno compatible con la API de OpenAI.
- Automatización de tareas con tool calling: la calibración con toolace y hermes_fc y el soporte nativo de function calling permiten construir flujos que invocan APIs externas (por ejemplo, el workload "agentic, curl" a 38,1 t/s).
- Razonamiento matemático y análisis: la inclusión de math_reason en la calibración y el modo de razonamiento permiten usarlo para resolución de problemas paso a paso en entornos de investigación.
- Traducción inglés-chino: el modelo soporta ambos idiomas y el workload de traducción alcanza 43,8 t/s con DSpark, adecuado para pipelines de localización.
- Asistencia conversacional multi-turno con contexto largo: la caché de prefijo de 262.144 tokens y los tiempos de prefill medidos (0,68 s para 47.872 tokens cacheados) permiten conversaciones largas con historial extenso.
- Generación creativa y de contenido: el workload creativo rinde 33,4 t/s con DSpark, suficiente para generación de borradores y textos largos en inglés o chino.

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo sin cuantizar (40 filas de wikitext x 2.048 tokens):

| Medida | 2,75 bpw EXL3 | Fuente (sin cuantizar) |
|---|---|---|
| Perplejidad | 2,966 | 2,379 |
| Acuerdo top-1 | 83,5% | -- |
| KLD (A||B) media | 0,338 | -- |
| KLD (A||B) mediana | 0,040 | -- |
| KLD (A||B) p90 | 1,04 | -- |
| KLD en tokens con confianza >=95% (58% de tokens) | media 0,110; mediana 0,003 | -- |
| KLD con `-kb 60` (error por módulo aislado) | 0,00049 en ambas direcciones; top-1 99,3%; top-5 82,2% | -- |

Velocidad de decodificación especulativa (DSpark, greedy, 512 tokens nuevos, batch 1, GB10):

| Workload | Baseline | DSpark | Aceptados / borrador por ronda |
|---|---|---|---|
| Agéntico, código | 20,4 t/s | 44,9 t/s (2,20x) | 3,66 / 5,07 |
| Agéntico, curl | 20,4 t/s | 38,1 t/s (1,87x) | 2,54 / 4,16 |
| Coding | 20,8 t/s | 47,3 t/s (2,27x) | 3,24 / 4,70 |
| Creativo | 21,3 t/s | 33,4 t/s (1,57x) | 1,51 / 2,56 |
| Creativo (razonamiento) | 21,2 t/s | 34,5 t/s (1,63x) | 1,64 / 2,66 |
| Traducción | 21,0 t/s | 43,8 t/s (2,09x) | 2,70 / 4,74 |
| Traducción (razonamiento) | 20,9 t/s | 42,2 t/s (2,01x) | 2,51 / 4,34 |
| Repetición trivial | 18,9 t/s | 68,1 t/s (3,61x) | 6,64 / 6,85 |

Rendimiento del servidor OpenAI-compatible con agente pi (GB10, `--max-batch-size 4`, caché de prefijo de 262.144 tokens):

| Forma de petición | Prefill | Decode | Aceptados / ronda |
|---|---|---|---|
| Prompt de 20.751 tokens, sin caché | 25,61 s (~810 t/s) | 53,2 t/s | 4,26 |
| Seguimiento de 21.783 tokens (21.504 cacheados) | 1,76 s | 46,0 t/s | 3,15 |
| Seguimiento de 22.027 tokens (21.760 cacheados) | 1,55 s | 35,1 t/s | 2,00 |
| Seguimiento de 48.121 tokens (47.872 cacheados) | 0,68 s | 59,1 t/s | 5,25 |
| Prompt de 55.247 tokens (54.272 cacheados), 1.572 nuevos | 1,99 s | 33,8 t/s | 1,79 |
| Prompts cortos (35-150 tokens) | 0,17-0,51 s | 30,7-66,4 t/s | 0,5-5,3 |

En 196 peticiones registradas, la decodificación osciló entre 5,6 y 74,3 t/s (mediana 38,3). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Los pesos ocupan 98 GiB en 13 shards; el servidor cargado deja entre 5 y 9 GiB de memoria libre en una DGX Spark (GB10), por lo que una variante uniforme de 3,0 bpw del tronco (unos +8,8 GB) no cabe junto al drafter.
- Hardware de referencia: DGX Spark (GB10, SM121), donde se convirtió y validó el modelo.
- Cabe en GPU de consumo de gama alta con 24 GB? No: el tamaño del repositorio (104,3 GB) y los 98 GiB de pesos exceden la VRAM de cualquier GPU de consumo individual; se requiere una GPU profesional o una estación con memoria unificada amplia (como la GB10) o multi-GPU.
- Opciones de despliegue: exllamav3 v1.6.7 con el port de ERNIE 5.5 incluido en `serving/`; el repositorio incluye un servidor OpenAI-compatible con batching continuo y una definición de imagen Docker con CUDA 13 (build inicial de 30-60 min, carga del modelo de 3-5 min).
- Throughput y latencia: ver tablas de benchmarks; prefill de ~810 t/s en un prompt de 20.751 tokens sin caché, decodificación mediana de 38,3 t/s en 196 peticiones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-exl3-2.75bpw (esta ficha) | 52,0B totales (MoE) | no disponible (caché de prefijo de 262.144 tokens en el servidor) | Apache 2.0 | safetensors EXL3, 98 GiB, 445 descargas |
| baidu/ERNIE-5.5-Flash-Preview | 52,0B totales (MoE) | no disponible | Apache 2.0 | safetensors sin cuantizar, disponible en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: la perplejidad sube de 2,379 a 2,966 y el acuerdo top-1 es del 83,5%; el KLD medio es 0,338, con p90 de 1,04.
- El KLD en dominio (chat y agéntico) no se ha medido: el harness de evaluación solo lee wikitext, por lo que el rendimiento real en tareas agénticas puede diferir del reportado.
- El error por capa es mayor en las capas a 2,5 bpw (11, 15, 24, 28, 31, 32), con un error relativo de función de 0,014-0,12, aproximadamente 1,5x el error de conversión en datos de calibración.
- Solo soporta inglés y chino; no hay soporte multilingüe adicional documentado.
- Es un modelo solo de texto: no hay capacidades de visión ni audio.
- Requiere exllamav3 v1.6.7 con el port específico de ERNIE 5.5; no es un checkpoint estándar de transformers ejecutable directamente con vLLM, llama.cpp u Ollama.
- El despliegue necesita 98 GiB de pesos más el drafter; no cabe en GPUs de consumo de 24 GB ni en configuraciones de VRAM moderada.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un "Preview" de Baidu, lo que puede implicar cambios o retirada de la versión base.
- El repositorio tiene pocas descargas (445) y un solo like, por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/msamon/ERNIE-5.5-Flash-exl3-2.75bpw
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Blog de ERNIE 5.5 Flash Preview: https://ernie.baidu.com/release/ernie-5-5-flash-preview/
- Chat de ERNIE: https://ernie.baidu.com/web
- API Qianfan: https://cloud.baidu.com/product/qianfan.html
- X de Baidu ERNIE: https://x.com/Baidu_ERNIE
- Licencia del modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/main/LICENSE
- Papers referenciados en los tags: arxiv:2610.24766, arxiv:2610.17959, arxiv:2610.40577
