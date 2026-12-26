# ecogpt/humanizer-mini-9b-GGUF

## Resumen

EcoHuman Mini 9B (GGUF) es un modelo de generacion de texto de 9B parametros, denso, derivado de Qwen/Qwen3.5-9B y destilado a partir de EcoHuman-1 (122.6B) por Karsten Palmer para EcoGPT. Su proposito es reescribir borradores de texto generados por IA para que suenen a escritura humana natural, preservando hechos, nombres, numeros, fechas, citas y estructura del original en una sola pasada.

El modelo se distribuye en formato GGUF con cuantizaciones imatrix y una plantilla ChatML no-thinking, de modo que genera la reescritura de forma inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX. Es relevante porque ofrece una alternativa ligera (9B) a un profesor de 122.6B con calidad comparable o superior en las metricas publicadas por el autor, y porque puede ejecutarse en hardware de consumo.

El modelo base es Qwen/Qwen3.5-9B y el modelo profesor es ecogpt/humanizer-v195b. Los metadatos del Hub indican 8.953.803.264 parametros y un tamano de repositorio de 39.0 GB. La licencia declarada es "mrl" (other), y el unico idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (imatrix); MLX: 4-bit y 8-bit en repos separados |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (other, con LICENSE incluido en el repo) |
| Formato de pesos | GGUF, safetensors (modelo base), MLX cuantizado |
| Modelo base | Qwen/Qwen3.5-9B |
| Modelo profesor | ecogpt/humanizer-v195b (EcoHuman-1, 122.6B) |
| Plantilla de chat | ChatML no-thinking (sin etiquetas think) |
| Tamano del repositorio | 39.0 GB |
| Descargas | 8801 |
| Likes | 3 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros basado en Qwen/Qwen3.5-9B. Se ha obtenido mediante destilacion one-shot desde el modelo profesor EcoHuman-1 (122.6B, ecogpt/humanizer-v195b), orientada a la tarea de humanizacion de escritura generada por IA. La plantilla de chat es ChatML limpia y directa, sin bloques de razonamiento (etiquetas think), lo que permite que el modelo emita la reescritura de forma inmediata.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La evaluacion publicada por el autor se realizo sobre un conjunto de 64 documentos AI-draft estrictamente disjuntos, con una unica pasada (K=1), puntuados mediante el detector ecogpt/dualdet-v3-9b (descrito como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no como puntuaciones de API de terceros en vivo), junto con comprobaciones mecanicas de fidelidad (preservacion de longitud, retencion de numeros/fechas, deteccion de bucles y basura).

## Capacidades

- Generacion de texto orientada a reescritura: transforma borradores generados por IA en texto con voz humana, manteniendo idioma, registro y punto de vista.
- Preservacion de fidelidad mecanica: mantiene estructura de parrafos, elementos numerados o con vinetas, hechos, nombres propios, numeros, fechas, citas directas, URLs, marcadores de posicion, encabezados de memo o seccion, y hedge verbatim.
- Control de longitud: la ratio de longitud mediana es 0.998x en la evaluacion publicada.
- Retencion de numeros: 0.986 en la evaluacion publicada.
- Plantilla ChatML no-thinking: salida directa sin bloques de razonamiento (etiquetas think).
- Capacidades de conversacion (tag "conversational").
- No se declaran capacidades de tool calling, agentes, vision, audio ni matematicas en la informacion disponible.
- Multilingue: solo ingles (en).

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe un borrador generado por IA y devuelve una version con voz humana, preservando encabezados, cifras y nombres propios, gracias a la instruccion de reescritura integrada en la plantilla.
- Edicion de ensayos academicos: reescribe prosa de estudiantes manteniendo citas directas, fechas y referencias verbatim, con control de longitud cercano al original (ratio mediana 0.998x).
- Explicadores tecnicos: humaniza documentacion tecnica generada por IA sin introducir detalles nuevos ni conocimiento externo, util para equipos que publican guias.
- Pipeline de publicacion de contenido: integrado via llama.cpp o Ollama en un flujo que toma borradores AI y emite versiones reescritas antes de revision humana, con cuantizacion Q4_K_M (5.29 GiB) para servidores modestos.
- Evaluacion de calidad de escritura: combinado con el detector ecogpt/dualdet-v3-9b para medir la tasa de paso de humanizacion en conjuntos internos, replicando la metodologia de evaluacion del autor.
- Despliegue en portatil Apple Silicon: usando los repos MLX 4-bit (5.06 GB) o 8-bit (9.53 GB) para reescritura local en Mac de 16-24 GB de memoria unificada, con 48.8 tok/s reportados en M5 Pro para el 4-bit.
- Redaccion de contenido en ingles para marketing o soporte: reescribe borradores manteniendo registro y punto de vista, con muestreo recomendado (temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08).

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 documentos AI-draft disjuntos, single-pass K=1, con detector ecogpt/dualdet-v3-9b y comprobaciones mecanicas:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (GGUF imatrix) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

Resultados por cuantizacion GGUF (smoke gate de 16 documentos):

| Quant | Fichero | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Mech Fidelity | Loops/Bad |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | EcoHuman-Mini-9B-Q8_0.gguf | 8.87 GiB | 8/16 | 12/16 | 8/16 | 56.2% | 0 |
| Q6_K | EcoHuman-Mini-9B-Q6_K.gguf | 6.85 GiB | 5/16 | 12/16 | 5/16 | 43.8% | 0 |
| Q5_K_M | EcoHuman-Mini-9B-Q5_K_M.gguf | 6.05 GiB | 7/16 | 11/16 | 7/16 | 50.0% | 0 |
| Q4_K_M | EcoHuman-Mini-9B-Q4_K_M.gguf | 5.29 GiB | 8/16 | 11/16 | 8/16 | 56.2% | 0 |
| IQ4_XS | EcoHuman-Mini-9B-IQ4_XS.gguf | 4.9 GiB | 8/16 | 11/16 | 8/16 | 43.8% | 0 |
| Q3_K_M | EcoHuman-Mini-9B-Q3_K_M.gguf | 4.36 GiB | 6/16 | 11/16 | 6/16 | 50.0% | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia GGUF: entre ~4.36 GiB (Q3_K_M) y ~8.87 GiB (Q8_0) de pesos; anadir margen para contexto KV (el ejemplo usa `-c 4096`).
- Cuantizaciones recomendadas para GPU de consumo: Q4_K_M (5.29 GiB) o IQ4_XS (4.9 GiB); Q8_0 (8.87 GiB) para GPUs de 12 GB o mas.
- GPU recomendadas: no se especifican modelos concretos en la informacion; el modelo cabe en GPUs de consumo de 8-12 GB con cuantizaciones bajas y en A100/H100 sin problema.
- Apple Silicon: MLX 4-bit (5.06 GB) para Mac de 16 GB; MLX 8-bit (9.53 GB) para Mac de 16-24 GB; 48.8 tok/s reportados en M5 Pro con 4-bit y 5.5 GB de pico.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/ecogpt/humanizer-mini-9b-GGUF:Q4_K_M`), vLLM, LM Studio y MLX (mlx >= 0.33.0, mlx-lm >= 0.32.2).
- Parametros de decodificacion recomendados: temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08, stop tokens ["<|im_end|>", "<|endoftext|>"].
- Latencia y throughput: no disponible salvo el dato de 48.8 tok/s en M5 Pro para MLX 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B (GGUF) | ~9B denso | no disponible (ejemplo con -c 4096) | Joint Pass 53.1%, Strict 32.8% en suite de 64 docs (detector propio) | mrl (other) | Hugging Face, GGUF y MLX |
| EcoHuman-1-FP8 (profesor) | 122.6B | no disponible | Joint Pass 48.4%, Strict 20.3% en la misma suite | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B denso | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos con otros modelos de humanizacion o reescritura en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (en); no se garantiza calidad en otros idiomas.
- Las metricas de evaluacion provienen de un detector propio (ecogpt/dualdet-v3-9b) descrito como sustituto calibrado, no de APIs de terceros en vivo (GPTZero, Pangram); los resultados pueden no coincidir con evaluaciones externas.
- La evaluacion se limita a 64 documentos y a una unica pasada (K=1); no hay datos sobre robustez en otros dominios o longitudes.
- Riesgo de alucinacion: la instruccion exige no inventar detalles, pero no hay evaluacion independiente de este riesgo.
- Licencia "mrl" (other): es necesario revisar el fichero LICENSE del repositorio antes de uso comercial; las restricciones concretas no estan detalladas en la informacion disponible.
- La cuantizacion Q3_K_M reduce la fidelidad mecanica (50.0%) y el paso conjunto (6/16) frente a Q4_K_M y Q8_0 (8/16 y 56.2%).
- El modelo esta disenado para reescritura, no como asistente general; no se declaran capacidades de tool calling, agentes, vision ni matematicas.
- La longitud de contexto no esta documentada en la model card; el ejemplo de llama.cpp usa 4096 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector: https://huggingface.co/ecogpt/dualdet-v3-9b
- MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- EcoGPT (FR): https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- About ecogpt.co: https://www.ecogpt.co/about
- PR MLX: https://github.com/ml-explore/mlx/pull/5214
