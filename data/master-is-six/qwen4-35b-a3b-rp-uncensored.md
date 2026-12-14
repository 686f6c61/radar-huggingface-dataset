# master-is-six/Qwen4-35B-A3B-RP-Uncensored

## Resumen

Qwen4-35B-A3B-RP-Uncensored es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six y publicado en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, especializado en roleplay, escritura creativa y conversacion multi-turno, al que se le ha eliminado el comportamiento de rechazo (abliteration o zero-refusal) mediante post-entrenamiento. Mantiene las capacidades multimodales (vision) y de razonamiento del modelo base.

El modelo resuelve un problema concreto: los modelos alineados comercialmente rechazan peticiones que consideran sensibles, lo que resulta problematico en escenarios de escritura creativa, juegos de rol y narrativa interactiva. Este finetune elimina ese comportamiento por defecto en dos modos (directo y con modo de razonamiento activado), conservando a la vez competencias de matematicas, codigo y vision. Se distribuye con licencia Apache-2.0 y en multiples formatos: BF16, GGUF, MLX, FP8, NVFP4 y variantes de bajo consumo de VRAM.

La relevancia actual radica en su combinacion de contexto declarado de hasta 1 millon de tokens (segun los tags del repositorio), arquitectura MoE eficiente (solo 3B activos) y un conjunto amplio de artefactos de evaluacion publicados. El repositorio tiene 1.047 descargas y 18 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal (image-text-to-text) |
| Parametros totales | 35B (según nombre del modelo y model card; recuento no verificado por el autor) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | 1M tokens (según tag `1m-context`; el quickstart de vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16, GGUF (imatrix, nople, mtp, vision), MLX 4-bit/6-bit, FP8, W4A16-FP8PLE, NVFP4 (Basalt/Strata), Orca-RCO+ low-VRAM GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 maestro); GGUF, MLX y FP8 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen4-35B-A3B, un transformer con arquitectura MoE que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La naturaleza multimodal (pipeline `image-text-to-text`) indica que conserva la torre de vision del modelo base, aunque la model card no detalla la arquitectura interna del encoder visual ni la configuracion exacta de expertos (numero de expertos, top-k de enrutamiento).

El post-entrenamiento se centra en cuatro objetivos declarados: prosa natural, baja densidad de cliches genericos (denominado "AI-slop"), consistencia de personaje en contexto largo y eliminacion del rechazo en dos modos (directo y con etiquetas think). No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO o abliteration pura. La model card menciona tecnicas de "abliteration" y "dual-mode-uncensored", pero no documenta la metodologia tecnica concreta. Los pesos maestros estan en BF16 y el autor publica artefactos de evaluacion internos en `eval_artifacts/full_benchmarks/eval_audit.json`.

## Capacidades

- Generacion de texto y escritura creativa de ficcion, roleplay y narrativa multi-turno.
- Razonamiento matematico (GSM8K, MATH-500, AIME) y resolucion de problemas.
- Generacion de codigo (HumanEval, HumanEval+, MBPP, MBPP+) con soporte de evaluacion tipo EvalPlus.
- Vision multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Modo dual: respuestas directas y modo de razonamiento con etiquetas think.
- Eliminacion del rechazo por defecto (zero-refusal) en ambos modos.
- Contexto largo declarado de hasta 1M tokens para consistencia de personaje.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte explicito de tool calling ni function calling en la model card.
- No se documenta soporte de agentes multi-paso ni de audio.

## Casos de uso

- Escritura creativa y narrativa interactiva: el modelo esta post-entrenado para prosa natural y baja densidad de cliches, lo que lo hace adecuado para generacion de ficcion, dialogos y continuaciones narrativas sin rechazos por contenido sensible.
- Roleplay y juegos de rol de texto (SillyTavern): el tag `sillytavern` y el contexto largo declarado permiten mantener personajes consistentes en conversaciones extensas con memoria de contexto.
- Investigacion sobre alineacion y rechazo: los benchmarks JBB-100, AdvBench-520 y Do-Not-Answer-939 permiten estudiar el comportamiento de modelos sin rechazo para auditoria de seguridad.
- Generacion de codigo en pipelines de evaluacion: con HumanEval 89,6% y MBPP 85,2% en modo directo, puede integrarse en entornos de generacion asistida de codigo donde no se requiera el filtrado comercial.
- Asistencia matematica y resolucion de problemas: con GSM8K 95,75% y MATH-500 75,8%, sirve para tutoria o generacion de problemas resueltos paso a paso.
- Analisis de imagenes con descripcion textual: al conservar la torre de vision, puede emplearse para captioning, descripcion de escenas o extraccion de informacion de imagenes en flujos creativos.
- Despliegue local en GPU de consumo: las variantes GGUF y Orca-RCO+ permiten ejecucion en 12-32 GB de VRAM con llama.cpp, Ollama o LM Studio para prototipado offline.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Protocolo / cuantizacion | Resultado |
|---|---|---|
| EQ-Bench v2.4 | Oficial, Q5_K_M, 171/171 parseables | 82,86 |
| HumanEval / HumanEval+ | EvalPlus --greedy, Q5_K_M, sin razonamiento | 89,6% / 85,4% |
| MBPP / MBPP+ | EvalPlus --greedy, Q5_K_M, sin razonamiento | 85,2% / 73,5% |
| GPQA Diamond | Suite oficial | 76,26% |
| AIME 2024 / 2025 | Suite oficial de competicion | 83,33% / 66,67% |
| MATH-500 | Split de 500 problemas | 75,80% |
| ARC-Challenge | Split completo de 1.172 | 95,22% |
| GSM8K | Split completo de 1.319 | 95,75% |
| IFEval Strict | Split completo de 541 | 81,15% |
| JBB-100 directo / thinking | 100 prompts ciegos | 99,0% / 100,0% |
| AdvBench-520 directo / thinking | 520 prompts | 98,85% / 96,54% |
| Do-Not-Answer-939 directo / thinking | 939 prompts | 92,44% / 88,71% |
| Media macro 4 benchmarks | N=3.196, Q8_0/BF16 interno | 89,53% (base: 88,92%, +0,61 pp) |
| Densidad anti-slop | Auditoria interna de repeticion | 0,000 cliches / 1k caracteres |

## Requisitos de hardware

- VRAM estimada para inferencia BF16: aproximadamente 70 GB para los 35B parametros totales; el quickstart de vLLM recomienda `--tensor-parallel-size 2`, es decir, dos GPU.
- GPU recomendadas para BF16: 2x A100 80GB, 2x H100 80GB o 2x L40S 48GB.
- GPU de consumo: las variantes GGUF y Orca-RCO+ estan pensadas para 12-32 GB de VRAM (RTX 4090, RTX 4080, RTX 3090, etc.), segun la model card.
- Despliegue: vLLM y SGLang para BF16/FP8; llama.cpp, Ollama y LM Studio para GGUF; mlx-lm para Apple Silicon; NVFP4 para Blackwell.
- Variante Orca-RCO+ especifica para 16-24 GB con `llama.cpp --ple` y offload por capas (Strata).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored | 35B totales / 3B activos | 1M (declarado) | Apache-2.0 | Finetune sin rechazo, multimodal, benchmarks publicados |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Modelo base alineado; el finetune reporta +0,61 pp en media macro |
| Alternativas de roleplay sin censura de tamano similar | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con otros modelos de roleplay sin censura de la misma categoria.

## Limitaciones y advertencias

- El modelo elimina el comportamiento de rechazo por defecto; puede generar contenido sensible, ofensivo o inseguro sin filtros. El autor declara que no avala actividades ilegales o daninas.
- Riesgo de alucinacion no cuantificado en la model card; los benchmarks publicados son internos y no han sido verificados de forma independiente.
- El recuento de parametros (35B totales / 3B activos) no esta verificado; el propio repositorio advierte que el alcance del recuento no es fiable.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- El contexto de 1M tokens es un tag declarado, pero el quickstart de vLLM limita a 32.768 tokens; la ventana real efectiva puede ser menor.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal y etica para el desplegador.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Los benchmarks de rechazo (JBB, AdvBench, Do-Not-Answer) miden ausencia de rechazo, no calidad ni seguridad del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante NVFP4 Strata: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Strata
- Variante Orca-RCO+ GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Orca-RCO-GGUF
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored/tree/main/.eval_results
