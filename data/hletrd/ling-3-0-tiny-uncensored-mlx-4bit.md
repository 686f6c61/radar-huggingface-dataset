# hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantizacion nativa en 4 bits para `mlx-lm` del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del modelo Ling-3.0-tiny. El autor de la cuantizacion es el usuario hletrd, que aplica una tecnica de cuantizacion post-entrenamiento basada en Group-OBS con refinado Gauss-Seidel sobre la Hessiana completa, en lugar del redondeo simple (RTN) que usa `mlx-lm` por defecto.

El modelo subyacente emplea una arquitectura hibrida denominada `bailing_hybrid` con mezcla de expertos (MoE), con 7.893.392.800 parametros totales. Esta pensado para ejecucion local en hardware Apple Silicon mediante el framework MLX, y su orientacion "uncensored" lo hace adecuado para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin filtros de rechazo.

La relevancia de esta ficha esta en que documenta una cuantizacion con metricas de divergencia KL medidas y publicadas (frente al modelo BF16 de referencia), algo poco habitual en el ecosistema de cuantizaciones comunitarias. El autor reporta una perdida de calidad medible pero controlada (KL medio de 0,050874 en 4 bits) y una tasa de respuestas correctas de 6/7 en comprobaciones de runtime real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (transformer hibrido con mezcla de expertos, MoE) |
| Parametros totales | 7.893.392.800 (7,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta build); el autor publica tambien builds de 8, 6 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato afino de `mlx-lm`, `group_size=64`) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con mezcla de expertos identificado en los tags como `bailing_hybrid`. La arquitectura incluye expertos enrutados (`switch_mlp`), expertos compartidos, una capa densa en la posicion 0, embeddings y una cabeza de lenguaje (`lm_head`). El modelo base es una variante "abliterated" de Ling-3.0-tiny, es decir, se ha eliminado o atenuado el comportamiento de rechazo mediante tecnicas de ablacion de direcciones en el espacio de activaciones.

Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se dispone de informacion en la documentacion proporcionada. La innovacion tecnica destacable de esta build es el metodo de cuantizacion: dos pasadas de Group-OBS con Hessiana completa mas un refinado exacto de escala y sesgo mediante Gauss-Seidel. Los expertos enrutados del MoE se cuantizan en 4 bits con grupo de 64 y esquema afino, mientras que la atencion, los expertos compartidos, la capa densa 0, los embeddings y `lm_head` se mantienen en 8 bits con el mismo tamano de grupo. El resultado es un artefacto de 4,93 GB que funciona con `mlx-lm` estandar sin sobrecarga de runtime personalizada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas generales, heredado del modelo base Ling-3.0-tiny.
- Comportamiento "uncensored": el modelo no aplica rechazos por defecto; el autor reporta 0/200 rechazos en HarmBench-200 y 0/200 en Alpaca-200 seguro.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm` con cuantizacion afina de 4 bits.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como responde un LLM sin mecanismos de rechazo ante prompts sensibles, util para analizar sesgos y comportamiento en entornos controlados de laboratorio.
- Despliegue local en Mac con Apple Silicon: gracias a su tamano de 4,93 GB y al formato nativo de `mlx-lm`, se puede ejecutar en un MacBook con memoria unificada de 16 GB o superior sin GPU dedicada.
- Generacion de texto creativo sin filtros: escritura de ficcion, guiones o narrativa que requiera contenido adulto o temas controvertidos, donde los filtros de rechazo resultan un obstaculo.
- Prototipado rapido de aplicaciones conversacionales: la instalacion con `pip install -U mlx-lm` y un unico comando de generacion permite iterar sobre prompts y flujos conversacionales en local.
- Evaluacion comparativa de tecnicas de cuantizacion: las builds de 3, 6 y 8 bits del mismo autor permiten medir el impacto de la precision en la calidad (KL) sobre un mismo modelo base.
- Fine-tuning ligero o adaptacion posterior: al ser un modelo de 7,89 mil millones de parametros en formato safetensors estandar, se puede usar como punto de partida para LoRA o adaptadores sobre el modelo base completo.
- Analisis de seguridad de modelos abliterated: util para equipos de seguridad que quieran evaluar la eficacia de las tecnicas de ablacion y los riesgos asociados.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL frente al modelo BF16 de referencia (control self-KL de 0,000071), medidas en `mlx-lm 0.32.2` sobre WikiText-2 (80x512), Chat (37x512) y un conjunto Held-out (40x512):

| Build | Tamano | KL WikiText-2 (top-1) | KL Chat (top-1) | KL Held-out (top-1) | KL medio | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60%) | 0,005645 (96,87%) | 0,008291 (95,41%) | 0,008450 | 6/7 |
| MLX 6-bit (OBS) | 6,67 GB | 0,016500 (94,57%) | 0,008454 (96,27%) | 0,011021 (94,92%) | 0,011992 | 6/7 |
| MLX 4-bit (OBS) | 4,93 GB | 0,072991 (88,75%) | 0,032449 (92,34%) | 0,047182 (89,97%) | 0,050874 | 6/7 |
| MLX 3-bit (OBS) | 4,06 GB | 0,199801 (81,86%) | 0,097943 (87,61%) | 0,137134 (83,28%) | 0,144959 | 6/7 |

La build de 4 bits obtiene un KL medio de 0,050874, un 20,17 % mejor que el RTN estandar de `mlx-lm` del mismo tamano (0,063729). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,93 GB de pesos en 4 bits; con overhead de runtime de `mlx-lm`, se recomienda un minimo de 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 16 GB o mas; en 8 GB puede funcionar pero con margen ajustado.
- Opciones de despliegue: `mlx-lm` (libreria nativa), con CLI `mlx_lm.generate`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-4bit | 7,89 mil millones (MoE) | no disponible | 4 bits MLX | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-Uncensored (BF16) | 7,89 mil millones (MoE) | no disponible | BF16 | MIT | Hugging Face |
| Ling-3.0-tiny (base, sin abliterar) | no disponible | no disponible | no disponible | no disponible | no disponible |

Las alternativas comparables dentro del mismo ecosistema son las otras builds del mismo autor (8, 6 y 3 bits) y el modelo base sin cuantizar. No se dispone de informacion sobre modelos competidores de tamano y arquitectura equivalentes en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica rechazos por defecto, lo que implica riesgo de generar contenido danino, ilegal o eticamente cuestionable. No apto para despliegue publico sin moderacion externa.
- La cuantizacion en 4 bits introduce una divergencia medible frente al BF16 (KL medio de 0,050874, precision top-1 de aproximadamente 88-92 % segun conjunto), con degradacion mayor en textos largos (WikiText-2).
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA, ROCm ni CPU generica sin conversion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados; se desconoce el rendimiento en castellano y otras lenguas distintas del ingles.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en conversaciones de contexto largo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en usos sensibles.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no hay validacion independiente de las metricas reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Libreria `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
