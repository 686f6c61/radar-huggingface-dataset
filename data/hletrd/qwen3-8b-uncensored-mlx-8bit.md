# hletrd/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

Qwen3-8B-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Qwen3-8B de Alibaba, publicada por el usuario hletrd. Se trata de un finetune del modelo base al que se le ha aplicado una tecnica de "abliteration": la eliminacion de una direccion de rechazo por capa (per-layer refusal direction) en las capas 7 a 30, con escala 0,9 y sobre 48 tensores. El objetivo es reducir la tasa de respuestas negativas o evasivas del modelo original (que rechaza el 76,5% de los prompts de HarmBench-200) hasta un 0,5%, manteniendo la fidelidad respecto a los pesos originales.

El modelo conserva la arquitectura transformer de Qwen3-8B con 8.190.735.360 parametros totales y esta empaquetado especificamente para la libreria MLX de Apple, lo que lo hace ejecutable en hardware Apple Silicon (M1/M2/M3/M4). El repositorio ocupa 8,7 GB y la cuantizacion de 8 bits produce un checkpoint de 8,70 GB.

Su relevancia es doble: por un lado demuestra que la cuantizacion de 8 bits en MLX preserva practicamente intacta la distribucion de probabilidad del modelo original (KL de 0,0022 en WikiText-2 y 97,40% de acuerdo top-1), y por otro ofrece una variante sin filtros de rechazo para investigacion sobre seguridad, alineamiento y comportamiento de modelos. La licencia Apache 2.0 permite uso comercial, aunque el contenido generado queda bajo responsabilidad del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); existe build de 4 bits de referencia (4,72 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (revision `b968826d9c46`), un transformer decoder-only de 8,19 mil millones de parametros. Sobre esa base se aplico una modificacion de "abliteration": se identifico una direccion de rechazo por capa y se sustrajo de las activaciones en las capas 7 a 30, con un factor de escala de 0,9, afectando a 48 tensores. Posteriormente el checkpoint resultante se cuantizo a 8 bits para MLX. No se realizo un reentrenamiento supervisado ni RLHF adicional: la intervencion es puramente geometrica sobre los pesos.

La model card reporta metricas de fidelidad frente a los pesos BF16 originales. El build de 8 bits alcanza una divergencia KL media de 0,0022 en WikiText-2 con 97,40% de acuerdo top-1, y 0,0022 de KL con 97,73% de acuerdo top-1 en un conjunto held-out, sobre fragmentos de 512 tokens. El build de 4 bits, incluido como referencia comparativa, degrada notablemente (KL 0,0958 y 86,45% top-1 en WikiText-2). No se especifican en la informacion disponible los datos de entrenamiento originales de Qwen3-8B ni los detalles del proceso de abliteration mas alla de los parametros citados.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada de Qwen3-8B.
- Razonamiento en modo "thinking" (etiquetas think) y modo sin razonamiento explicito, segun el modelo base.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen3.
- Soporte multilingue limitado: la model card declara unicamente ingles (`language: en`), aunque el modelo base Qwen3 es multilingue; el finetune no documenta evaluacion en otros idiomas.
- Reduccion drastica de rechazos: 0,5% de rechazo en HarmBench-200 frente al 76,5% del original, y 0,0% en Alpaca-100 en ambos casos.
- Ejecucion nativa en Apple Silicon mediante MLX (mlx-lm).
- No se documenta soporte explicito de tool calling, function calling ni capacidades de agente en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como responde un modelo cuando se elimina la direccion de rechazo, comparando el comportamiento frente al Qwen3-8B original con las mismas prompts de HarmBench y Alpaca.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible (capas 7-30, escala 0,9, 48 tensores) para medir el impacto de distintas configuraciones sobre la tasa de rechazo y la fidelidad KL.
- Inferencia local en Mac: al estar en formato MLX de 8 bits (8,70 GB), puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente usando `mlx_lm.generate`, sin necesidad de GPU dedicada.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o narrativa que requiera tematicas sensibles, donde los filtros del modelo base resultarian obstructivos.
- Analisis de contenido y red teaming: generacion de respuestas a prompts adversarios para probar clasificadores de seguridad y sistemas de moderacion propios.
- Benchmarking de cuantizacion: el par 8-bit/4-bit documentado permite comparar el coste de precision de ambas cuantizaciones sobre la misma base, con metricas KL y top-1 publicadas.
- Prototipado de chatbots conversacionales en local para desarrolladores que trabajan en macOS y necesitan un modelo de 8B sin dependencias de la nube.

## Benchmarks y rendimiento

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Qwen/Qwen3-8B original (BF16) | 76,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Fidelidad frente a los pesos BF16 originales (fragmentos de 512 tokens):

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| 8 bits | 8,70 GB | 0,0022 | 97,40% | 0,0022 | 97,73% |
| 4 bits | 4,72 GB | 0,0958 | 86,45% | 0,0819 | 88,49% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint de 8 bits ocupa 8,70 GB; se recomienda al menos 10-12 GB de memoria unificada libre para inferencia con contexto moderado.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer Apple: un Mac con 16 GB de memoria unificada es el minimo practico; 24 GB o mas deja margen para contextos largos y KV cache.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate` o API Python). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos (GGUF, safetensors estandar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-8bit | 8,19B | no disponible | MLX 8-bit | Apache 2.0 | Abliterated, solo MLX, ingles |
| Qwen/Qwen3-8B | 8,19B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base original, con filtros de rechazo |
| Build 4-bit del mismo autor | 8,19B | no disponible | MLX 4-bit | Apache 2.0 | Menor tamano (4,72 GB) pero KL 0,0958 y top-1 86,45% |

La comparativa con otras variantes abliterated de Qwen3-8B en formato GGUF o safetensors no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar el rechazo: generara contenido que el Qwen3-8B original bloquearia, incluyendo material potencialmente danino, ilegal o eticamente problematico. No es apto para despliegues de cara al publico sin moderacion externa.
- La ablitation puede degradar sutilmente capacidades de razonamiento o seguridad instruccional; la model card solo reporta fidelidad KL y top-1, no evaluaciones de tareas.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado y puede ser inferior al del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 8B; no se han publicado evaluaciones de factualidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado por IA.
- Dependencia de plataforma: solo funciona con MLX en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion.
- El repositorio tiene muy poca traccion (33 descargas, 0 likes) y una unica actualizacion; no hay comunidad que valide su comportamiento en produccion.
- Los sesgos del modelo base Qwen3-8B se heredan y no se documentan mitigaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia en el repo: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit/blob/main/LICENSE
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- HarmBench (benchmark de rechazo): https://www.harmbench.org/
- Alpaca (dataset de referencia): https://github.com/tatsu-lab/stanford_alpaca
