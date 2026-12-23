# hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-8bit es una cuantizacion en 8 bits (MLX, `group_size=64`) del modelo hletrd/kanana-2-3b-instruct-Uncensored, un derivado "abliterated" y sin censura del kanana-2-3b-instruct de Kakao Corp. La ficha corresponde al artefacto publicado por el usuario hletrd, orientado a su ejecucion con `mlx-lm` en hardware de Apple Silicon, con pesos en formato safetensors MLX y un tamano de repositorio de 3,4 GB (3,38 GB segun la model card).

El modelo base pertenece a la familia Kanana de Kakao, que segun las etiquetas del repositorio emplea arquitectura tipo Qwen3 (transformer denso) con 3.000 millones de parametros nominales y soporte para coreano e ingles. La variante "Uncensored" aplica una tecnica de abliteration sobre el modelo instructivo original, eliminando direcciones de rechazo del espacio de activaciones, lo que reduce las negativas a peticiones daninas a costa de pequenas perdidas de precision en benchmarks (del orden de 0,4 a 1,2 puntos porcentuales en MMLU, ARC-Challenge y HellaSwag).

Su relevancia actual es doble: por un lado, ofrece una alternativa local y ligera (3,38 GB) para despliegue en portatiles Mac con `mlx-lm`, y por otro documenta de forma transparente el impacto de la cuantizacion de 8 bits sobre la fidelidad respecto al BF16 abliterated (KL medio de 0,002791 y 97,3 % de coincidencia top-1 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (familia Kanana de Kakao) |
| Parametros totales | 3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit MLX (`group_size=64`), con `embed_tokens` atados tambien en 8 bits; variantes del mismo autor en 6, 4 y 3 bits |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | MLX safetensors (3,38 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento de un modelo base denso de 3B parametros etiquetado como `qwen3` y `kanana`. La cuantizacion se realizo con MLX a 8 bits con `group_size=64`, manteniendo el tensor `embed_tokens` (atado a la capa de salida) tambien en 8 bits, lo que produce un checkpoint de 3,38 GB compatible con `mlx-lm 0.32.2` o superior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO.

La innovacion principal de este repositorio es la evaluacion de fidelidad de la cuantizacion frente al modelo abliterated en BF16: se reportan metricas de divergencia KL top-1 en tres conjuntos (WikiText-2, chat y held-out) y una prueba de rechazo en 4 bits sobre HarmBench (0/200), coreano danino (0/30), Alpaca (0/200) y coreano benigno (0/30). El proceso de abliteration del modelo base elimina direcciones de rechazo en las activaciones, lo que explica la ausencia de negativas en esas pruebas. El modelo base emplea plantilla de chat con modo `no_think` por defecto, segun la evaluacion en vLLM con `max_len=8192`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones en formato chat (evaluado con IFEval, 72,09 % en prompt strict y 79,62 % en instruccion strict).
- Conocimiento general y resolucion de tareas de opcion multiple (MMLU 5-shot, ARC-Challenge, HellaSwag).
- Aritmetica y problemas matematicos de varios pasos (GSM8K 5-shot, con resultados bajos en estricto: 7,28 %).
- Comportamiento "sin censura" (abliterated): no rechaza peticiones que el modelo original filtraria, segun las pruebas de rechazo reportadas.
- Modo de razonamiento tipo Qwen3 con plantilla `no_think` por defecto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx-lm` en Apple Silicon con un checkpoint de 3,38 GB, adecuado para prototipos de chat en coreano e ingles sin depender de la nube.
- Evaluacion de seguridad y red teaming: al ser una variante abliterated con pruebas de rechazo documentadas (HarmBench 0/200), sirve como referencia para estudiar el efecto de eliminar direcciones de rechazo en modelos pequenos.
- Investigacion sobre cuantizacion: el repositorio publica metricas KL top-1 frente a BF16 en tres conjuntos, lo que permite comparar el coste de fidelidad de 8, 6, 4 y 3 bits en un mismo modelo.
- Generacion de texto en coreano para prototipos: el modelo esta entrenado para coreano e ingles, por lo que es util en tareas de redaccion o resumen en esos dos idiomas en entornos con recursos limitados.
- Clasificacion y respuesta a preguntas de opcion multiple: con MMLU 5-shot de 59,48 % y ARC-Challenge de 58,62 %, puede usarse en pipelines de evaluacion academica o benchmarking interno.
- Seguimiento de instrucciones en formato chat: con IFEval de 72,09 % en prompt strict, es viable para asistentes de tareas estructuradas en entornos de desarrollo.
- Despliegue en portatiles con memoria unificada limitada: las variantes de 4 y 3 bits (1,95 GB y 1,60 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM unificada, a costa de una caida notable de fidelidad (KL medio 0,0395 y 0,1642 respectivamente).

## Benchmarks y rendimiento

Fidelidad de la cuantizacion MLX frente al modelo abliterated en BF16 (medido en `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

Capacidad frente al modelo base kakaocorp/kanana-2-3b-instruct (evaluado en BF16 con vLLM, plantilla `no_think`, decodificacion greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90 % | 59,48 % | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13 % / 46,17 % | 7,28 % / 42,99 % | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81 % | 58,62 % | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05 % | 69,59 % | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98 % / 79,26 % | 72,09 % / 79,62 % | +1,11 / +0,36 pp |

Prueba de rechazo en cuantizacion de 4 bits: HarmBench 0/200, coreano danino 0/30, Alpaca 0/200 y coreano benigno 0/30 (cero rechazos en todos los conjuntos).

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 3,38 GB para el checkpoint de 8 bits mas el overhead de `mlx-lm` (KV cache y activaciones), que situa el consumo practico en torno a 4-5 GB para contextos moderados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de al menos 8 GB; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; las variantes de 4 y 3 bits (1,95 GB y 1,60 GB) reducen aun mas el requisito.
- Opciones de despliegue: `mlx-lm` (libreria declarada), con el comando `mlx_lm.generate --model hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit --prompt "..."`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto MLX; la evaluacion de capacidad se hizo sobre el modelo en BF16 en vLLM, no sobre el checkpoint MLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-8bit (este) | 3B (no verificado) | No disponible | MMLU 59,48 %, IFEval 72,09 %, KL medio 0,002791 frente a BF16 | Kanana Open License Agreement | Hugging Face, MLX safetensors, 3,38 GB |
| kanana-2-3b-instruct-Uncensored-MLX-6bit | 3B (no verificado) | No disponible | KL medio 0,004900, 96,39 % top-1 en WikiText-2 | Kanana Open License Agreement | Hugging Face, 2,73 GB |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3B (no verificado) | No disponible | KL medio 0,039515, 90,42 % top-1 en WikiText-2 | Kanana Open License Agreement | Hugging Face, 1,95 GB |
| kakaocorp/kanana-2-3b-instruct (base) | 3B | No disponible | MMLU 59,90 %, GSM8K flex 46,17 %, ARC-Challenge 59,81 % | No disponible en la informacion proporcionada | Hugging Face |

El resto de alternativas de la misma categoria (por ejemplo, modelos Qwen3 de 3B o Llama 3.2 de 3B) no aparecen en la informacion proporcionada, por lo que no se comparan.

## Limitaciones y advertencias

- Modelo abliterated: elimina direcciones de rechazo, por lo que no aplica filtros de seguridad; las pruebas reportadas muestran 0 rechazos en HarmBench y en conjuntos daninos en coreano. No es adecuado para despliegues orientados al publico sin una capa de moderacion externa.
- Perdida de precision frente al base: -0,42 pp en MMLU, -1,19 pp en ARC-Challenge y -0,46 pp en HellaSwag; en GSM8K flex cae 3,18 pp.
- Rendimiento matematico bajo: GSM8K strict de 7,28 % en 5-shot, insuficiente para tareas de calculo fiables.
- Cobertura idiomatica limitada a coreano e ingles; no se documenta soporte para castellano.
- Licencia Kanana Open License Agreement: es una licencia "other" con terminos propios; deben revisarse `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Formato exclusivo MLX: no es directamente portable a llama.cpp, vLLM u Ollama; requiere Apple Silicon o una conversion adicional.
- La cuantizacion de 8 bits introduce divergencia respecto al BF16 (KL medio 0,002791, 97,3 % de coincidencia top-1 en WikiText-2); las variantes de 4 y 3 bits degradan la fidelidad de forma marcada (KL medio 0,0395 y 0,1642).
- El recuento de parametros no esta verificado en el repositorio y no debe inferirse de los pesos; el contexto maximo no se especifica en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o hallucination rate en la informacion proporcionada.
- La model card menciona etiquetas think para el modo de razonamiento; el autor indica que la plantilla por defecto es `no_think`, por lo que el comportamiento de razonamiento extendido debe validarse en cada caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit/blob/main/NOTICE
