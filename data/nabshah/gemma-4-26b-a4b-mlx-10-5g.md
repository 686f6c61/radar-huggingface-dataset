# nabshah/Gemma-4-26B-A4B-MLX-10.5G

## Resumen

Gemma-4-26B-A4B-MLX-10.5G es una cuantizacion MLX de precision mixta del modelo multimodal google/gemma-4-26b-a4b-it, publicada por el usuario nabshah. Emplea una arquitectura de mezcla de expertos (MoE) cuantizada a 3 bits por peso de media (3.2 bpw) con online QAT en la revision `main` (v2), logrando un peso total de 10.40 GiB (11.16 GB) que incluye la torre de vision nativa. El objetivo es ejecutar el modelo integramente en memoria en Macs Apple Silicon de 16 GB con `mlx-lm` estandar.

El modelo base es Gemma 4 26B A4B en su variante instruct, con capacidad de procesamiento image-text-to-text, razonamiento en modo thinking, function calling nativo y conversacion multi-turno. La cuantizacion preserva la arquitectura MoE y el soporte multimodal, algo relevante porque permite usar un modelo de 26B parametros totales en hardware de consumo con limite de memoria Metal de 11.84 GiB.

Su relevancia actual radica en que la revision v2 (OnlineQAT) mejora de forma medible el modo thinking oficial respecto a la cuantizacion PTQ original: GPQA Diamond pasa de 70.20% a 74.24%, AIME 2025 de 50.00% a 66.67% y las truncaciones por limite de 32K tokens caen un 63%. Ademas, el autor documenta el emparejamiento con harnesses de agentes y REPL Python locales para recuperar fallos de razonamiento zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4, cuantizacion MLX de precision mixta (3-bit, online QAT); multimodal con vision nativa |
| Parametros totales | 26B (segun nombre del modelo base `gemma-4-26b-a4b-it`; recuento no verificado) |
| Parametros activos | A4B, aproximadamente 4B activos (segun nomenclatura del modelo base; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada; las evaluaciones se ejecutan con `max_tokens=32768` y el harness con 81,920 de contexto |
| Tipos de cuantizacion | 3-bit mixed-precision, ~3.2 bits por peso (bpw), QAT online en revision `main`; checkpoint PTQ original en tag `v1-ptq` |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | MLX safetensors (biblioteca `mlx`, `mlx-lm`) |
| Tamano del repo | 22.4 GB |
| Tamano exacto de pesos | 10.40 GiB (11.16 GB), incluyendo vision |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un modelo MoE de 26B parametros totales y aproximadamente 4B activos por token (A4B), con capacidad multimodal nativa image-text-to-text. Esta ficha cuantizada convierte los pesos a precision mixta de 3 bits dentro del ecosistema MLX, manteniendo el formato estandar de `mlx-lm` sin sobrecarga adicional de tamano.

El entrenamiento especifico de la cuantizacion consiste en OnlineQAT (distilacion on-policy nativa en MLX) sobre las escalas, bias y RMSNorms continuos. La revision `main` (v2) aplica este proceso partiendo del checkpoint `v1-ptq` (PTQ puro), que se conserva como tag de git para reproducibilidad. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion exacta del dataset original de Gemma 4. El modelo base incorpora un modo thinking oficial que se invoca en las evaluaciones con muestreo `temperature=1.0, top_p=0.95, top_k=64`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking nativo (etiquetas think).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre de vision nativa.
- Generacion de codigo: HumanEval 96.34% y LiveCodeBench v6 42.86% en el baseline `v1-ptq`.
- Razonamiento matematico y cientifico: MATH-500 80.40%, AIME 2025 66.67% y GPQA Diamond 74.24% en v2 OnlineQAT.
- Soporte nativo de function calling / tool calling.
- Capacidad de agente y razonamiento multi-paso con harnesses externos (bash, Python REPL, `pi`).
- Conversacion multi-turno.
- Ejecucion local en Apple Silicon via `mlx-lm` y servidor local `mlx_lm.server`.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo implementa codigo (HumanEval 96.34%) con function calling nativo, por lo que se integra en harnesses de agentes tipo `pi` que ejecutan bash y Python localmente, sin enviar el codigo a la nube.
- Razonamiento matematico asistido por REPL: combinado con un intérprete Python/SymPy local, el modelo resuelve problemas tipo AIME que falla en zero-shot, pasando de 20/30 a hasta 25/30 con el harness `pi`.
- Evaluacion de problemas de ciencias (fisica, quimica, biologia) en modo thinking: los 10.40 GiB de peso caben en Mac de 16 GB, lo que permite ejecutar GPQA Diamond de forma privada y sin API.
- Agentes autonomos con herramientas en portatiles Apple: `mlx_lm.server` expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, aprovechable por frameworks de agentes locales con contexto ampliado hasta 81,920 tokens si la memoria lo permite.
- Analisis de imagenes y documentos en local: la torre de vision nativa permite flujos image-text-to-text (extraccion de informacion, descripcion de capturas, asistencia sobre diagramas) sin salida de datos a terceros.
- Prototipado offline en investigacion: permite reproducir experimentos de razonamiento con checkpoint fijo (`main` o `v1-ptq`) y comparar directamente el efecto de la cuantizacion QAT frente a PTQ sobre el mismo modelo base.
- Servicio de chat conversacional multi-turno embebido en aplicaciones de escritorio macOS: la latencia de 37 tok/s de generacion (a 512 de contexto) y 254.72 tok/s de preprocesado de prompt permiten uso interactivo real.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion (no del modelo base completo):

| Benchmark | v2 OnlineQAT (`main`) | v1-ptq (PMID/thinking) | v1-ptq default |
|---|---:|---:|---:|
| GPQA Diamond (N=198) | 147/198 (74.24%) | 139/198 (70.20%) | 126/198 (63.64%) |
| AIME 2025 (N=30) | 20/30 (66.67%) | 15/30 (50.00%) | 17/30 (56.67%) |
| Capped @ 32K (GPQA / AIME) | 14 / 11 | 38 / 27 | 20 / 21 |
| Solo respuestas completadas (GPQA) | 145/184 (78.8%) | 119/160 (74.4%) | — |
| Solo respuestas completadas (AIME) | 19/19 (100%) | 2/3 (66.7%) | — |

Evaluaciones adicionales en `v1-ptq`:

| Benchmark | Puntuacion | Alcance |
|---|---:|---|
| HumanEval | 158/164 (96.34%) | Completo |
| MMLU-Pro | 107/140 (76.43%) | Muestra de 14 categorias |
| IFEval | 449/541 (82.99%) | Verificador local de prompt |
| MATH-500 | 402/500 (80.40%) | Completo |
| LiveCodeBench v6 | 75/175 (42.86%) | 111 respuestas alcanzaron el limite |

Rendimiento en harnesses de agente sobre v2 OnlineQAT:

| Harness | AIME 2025 fallos recuperados (10 fails) | AIME 2025 efectivo (N=30) | GPQA fallos recuperados (15) |
|---|---:|---:|---:|
| Zero-shot (32K) | 0/10 (0%) | 20/30 (66.67%) | 0/15 (0%) |
| REPL Python/SymPy | 3/10 (30%) | 23/30 (76.67%) | 3/15 (20%) |
| Harness `pi` (bash + Python) | 5/10 (50%) | 25/30 (83.33%) | 2/15 (13.3%) |

En el test pareado v1-ptq → v2, GPQA gano 26 y perdio 18 (McNemar exacto p=0.2912), y AIME gano 5 y perdio 0 (p=0.0625).

## Requisitos de hardware

- VRAM/working set: 10.40 GiB de pesos (11.16 GB), 10.05 GiB activos y 10.82 GiB pico de memoria Metal en el test `pp512 + tg128` sobre M1 Pro de 16 GB.
- La memoria Metal por defecto del macOS en Mac de 16 GB es 11.84 GiB, por lo que el modelo cabe con ~1.02 GiB de margen; contextos largos requieren memoria adicional para la KV cache.
- Load en frio: 12.12 s en M1 Pro 16 GB.
- Rendimiento medido en M1 Pro 16 GB: preprocesado de prompt `pp512` a 254.72 tok/s; generacion `tg128` a 37.01 tok/s (a 512 de contexto) y 45.3 tok/s con prompts cortos.
- No cabe en GPU de consumo con menos de 11 GB, en particular GPUs NVIDIA de 8/10 GB. Para inferencia cuantizada en x86 no hay soporte MLX directo; requiere recompilar a otra libreria.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server` con API OpenAI-compatible en `http://127.0.0.1:8080/v1`) o `pi` como harness de agente local; vLLM no ejecuta directamente pesos MLX (el autor reconstruyo a BF16 para evaluar en vLLM, lo que implicaria 26B en BF16 y >50 GB de VRAM).
- Para Mac de 24 GB o mas, el autor recomienda Gemma-4-31B-MLX-14G.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-MLX-10.5G (esta ficha) | 26B totales / ~4B activos, 3.2 bpw | No disponible (evals a 32K; harness a 81,920) | GPQA 74.24%, AIME 66.67%, HumanEval 96.34% (v1-ptq), MATH-500 80.40% | Gemma Terms of Use | Hugging Face, biblioteca mlx |
| google/gemma-4-26b-a4b-it (base sin cuantizar) | 26B / ~4B activos | No disponible en esta ficha | Referencia del modelo base; los scores de cuantizacion sugieren degradacion minima | Gemma Terms of Use | Hugging Face, formato nativo |
| v1-ptq de esta misma ficha (tag git) | 26B / ~4B activos, 3-bit PTQ | No disponible | GPQA 70.20%, AIME 50.00%, 38/27 truncaciones | Gemma Terms of Use | Hugging Face, tag `v1-ptq` |
| Gemma-4-31B-MLX-14G | No disponible (nombre sugiere 31B) | No disponible | No disponible | Gemma Terms of Use (presumible) | Hugging Face, biblioteca mlx |

No se dispone en la informacion proporcionada de comparativas con alternativas de otros ecosistemas (por ejemplo cuantizaciones GGUF del mismo base o modelos de tamano similar como Qwen3 o Mistral); no disponible.

## Limitaciones y advertencias

- Cuantizacion de 3 bits: el autor documenta degradacion frente a BF16 no cuantificada en la ficha; usar v2 OnlineQAT reduce la brecha pero no se dispone de comparativa directa con el base BF16.
- En 16 GB, contextos largos no caben: solo quedan ~1.02 GiB de margen tras los 10.82 GiB pico, insuficientes para KV cache extendida; el harness de 81,920 tokens necesita Mac de mas memoria.
- Alcance de las evaluaciones: AIME se evalua con N=30 y una sola muestra por pregunta; los efectos de mejora inbound (GPQA p=0.2912, AIME p=0.0625) no son estadisticamente significativos al 5%.
- El subset de GPQA del harness (15 items de fallos) es quirurgico y no representativo del benchmark completo.
- IFEval usa un verificador local que cuenta tipos no soportados como aprobados, lo que infla la puntuacion.
- Riesgo de alucinacion: no se han publicado estudios de calibracion ni tasas de alucinacion en la informacion disponible.
- Idiomas: no disponible, por lo que no se puede garantizar calidad multilingue sin evaluar.
- Licencia: Gemma Terms of Use; revisar restricciones de uso comercial y redistribucion antes de produccion.
- El recuento de parametros no esta verificado por el autor; el tamano de pesos (10.40 GiB) es el dato medido.
- Modelo con 95 descargas y 0 likes en el momento de la ficha: bajo nivel de validacion por la comunidad.
- No hay soporte nativo para GPUs NVIDIA en formato MLX; requiere conversion o reconstruccion a BF16/GGUF.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/nabshah/Gemma-4-26B-A4B-MLX-10.5G
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo de 31B recomendado para Mac 24 GB+: https://huggingface.co/nabshah/Gemma-4-31B-MLX-14G
- Harness `pi` open source: https://github.com/badlogic/pi-mono
- Resultados M1 Pro 16 GB: `./results/m1_pro_16gb_native_mlx.json`
- Evaluacion Official Thinking v2: `./results/eval_gemma4_26b_a4b_online_qat_10.4g_OFFICIAL_THINKING.json`
- Evaluacion Official Thinking v1-ptq: `./results/eval_gemma4_26b_a4b_OFFICIAL_THINKING.json`
- Evaluacion default v1-ptq: `./results/eval_full_gemma4_26b_a4b_vllm.json`
- Evaluacion harness AB: `./results/harness_ab_26b_25fails_81k.json`
- Muestra y HumanEval: `./results/eval_gemma4_26b_a4b_vllm.json`
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
