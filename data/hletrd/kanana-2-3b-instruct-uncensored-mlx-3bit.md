# hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo hletrd/kanana-2-3b-instruct-Uncensored, a su vez una version "abliterated" (sin los mecanismos de rechazo) del modelo kakaocorp/kanana-2-3b-instruct. Lo publica el usuario hletrd y esta pensado para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El repositorio ocupa 1,60 GB y emplea cuantizacion de grupo con `group_size=64`, manteniendo los `embed_tokens` atados a 8 bits.

El modelo base pertenece a la familia Kanana 2 de 3.000 millones de parametros, con arquitectura derivada de Qwen3 y soporte para coreano e ingles. La variante "uncensored" elimina las capas de rechazo mediante tecnicas de abliteration, de modo que el modelo responde a peticiones que el modelo original rechazaria. Esta cuantizacion concreta de 3 bits esta dirigida a entornos con memoria muy limitada, a costa de una perdida apreciable de fidelidad respecto a las variantes de 4, 6 y 8 bits.

Es relevante porque permite ejecutar un modelo conversacional de 3B en equipos con poca memoria unificada, ofreciendo una alternativa de bajo consumo para generacion de texto en coreano e ingles en local, aunque con degradacion medible en la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits MLX, `group_size=64`, `embed_tokens` atados en 8 bits |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | MLX safetensors (1,60 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3, segun las etiquetas del repositorio, con 3.000 millones de parametros y una cabeza de embeddings atada (`tied embed_tokens`). El modelo original kanana-2-3b-instruct fue desarrollado por Kakao Corp; la variante Uncensored aplica abliteration para eliminar el comportamiento de rechazo, y esta version aplica cuantizacion MLX de 3 bits con `group_size=64`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La model card indica que la evaluacion de rechazo se realizo sobre la version BF16 abliterated, con resultados de 0/200 en HarmBench, 0/30 en coreano danino, 0/200 en Alpaca y 0/30 en coreano benigno. La cuantizacion de 3 bits se evalua frente a esa version BF16 mediante KL de top-1 y exactitud de respuesta.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones, con evaluacion en MMLU, ARC-Challenge, HellaSwag e IFEval.
- Resolucion de problemas matematicos basicos (evaluado en GSM8K, con resultados bajos).
- Comportamiento sin rechazo (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Soporte de plantilla de chat con modo `no_think` por defecto (segun la evaluacion descrita).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de texto en local en Mac con Apple Silicon: el formato MLX y el tamano de 1,60 GB permiten ejecutar el modelo con `mlx-lm` en equipos con memoria unificada reducida, sin GPU dedicada.
- Prototipado de chatbots en coreano: el modelo conserva competencia en coreano (idioma principal del modelo base) y permite iterar rapidamente en entornos de desarrollo con recursos limitados.
- Evaluacion de modelos sin censura en investigacion: util para estudiar el efecto de la abliteration y de la cuantizacion agresiva sobre el comportamiento del modelo, comparando con las variantes de 4, 6 y 8 bits del mismo autor.
- Clasificacion y etiquetado de texto en ingles y coreano: tareas de generacion corta donde la perdida de fidelidad de la cuantizacion de 3 bits es aceptable.
- Generacion de respuestas en entornos offline o air-gapped: al ejecutarse en local con MLX no requiere conexion a servicios externos.
- Experimentos de destilacion o generacion de datos sinteticos: el modelo puede generar texto de forma masiva en local para construir datasets, aceptando la menor calidad derivada de la cuantizacion.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a la version BF16 abliterated (medido en `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 6/7 |

Capacidad frente al modelo base `kakaocorp/kanana-2-3b-instruct` (evaluado en BF16 con vLLM, plantilla `no_think`, decodificacion greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90% | 59,48% | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13% / 46,17% | 7,28% / 42,99% | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81% | 58,62% | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05% | 69,59% | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98% / 79,26% | 72,09% / 79,62% | +1,11 / +0,36 pp |

Nota: los datos de capacidad corresponden al modelo abliterated en BF16; esta cuantizacion de 3 bits presenta una degradacion adicional medible (Mean KL 0,164 frente a 0,0028 en 8 bits).

## Requisitos de hardware

- VRAM/memoria estimada: 1,60 GB de pesos en disco; en memoria se requiere espacio adicional para el estado de ejecucion y la cache KV (no cuantificada en la informacion disponible).
- Hardware objetivo: Apple Silicon (MLX), dado que el formato es exclusivo de `mlx-lm`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, el formato MLX esta orientado a Apple Silicon; para CUDA habria que usar otra cuantizacion (GGUF o safetensors estandar).
- Cabe en equipos consumer Apple con memoria unificada reducida (8 GB o menos) gracias a los 1,60 GB de pesos.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-3bit (este) | 3B | No disponible | Kanana Open License Agreement | MLX 3-bit | Cuantizacion agresiva, 1,60 GB |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B | No disponible | Kanana Open License Agreement | MLX 4-bit | 1,95 GB, Mean KL 0,0395 (mucho menor) |
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B | No disponible | Kanana Open License Agreement | MLX 8-bit | 3,38 GB, Mean KL 0,0028 |
| kakaocorp/kanana-2-3b-instruct | 3B | No disponible | Kanana Open License Agreement | Safetensors BF16 | Modelo base con censura activa |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada notablemente la fidelidad: Mean KL de 0,164 y exactitud top-1 de aproximadamente 81-82%, frente a 0,0028 y 97% en 8 bits. El propio autor la marca como destinada a entornos con memoria limitada.
- El modelo es "uncensored/abliterated": eliminada la capa de rechazo, puede generar contenido danino o inapropiado sin filtros; requiere moderacion externa en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero la abliteration puede alterar el comportamiento en dominios sensibles.
- Riesgo de alucinacion: inherente a un modelo de 3B; el rendimiento en GSM8K (7,28% strict) indica capacidad matematica muy limitada.
- Cobertura de idiomas restringida a coreano e ingles; no se garantiza calidad en castellano.
- Licencia: Kanana Open License Agreement (`license: other`); es necesario revisar los terminos del archivo LICENSE antes de cualquier uso comercial.
- Formato exclusivo MLX: no es portable a CUDA sin reconvertir a otro formato.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit/blob/main/NOTICE
