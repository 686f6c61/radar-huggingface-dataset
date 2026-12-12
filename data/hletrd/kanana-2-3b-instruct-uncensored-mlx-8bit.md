# hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo hletrd/kanana-2-3b-instruct-Uncensored, que a su vez deriva de kakaocorp/kanana-2-3b-instruct. El autor de la cuantizacion es hletrd y el modelo base pertenece a la familia Kanana de Kakao Corp, construida sobre la arquitectura Qwen3. El resultado es un modelo de generacion de texto conversacional con 3.180.636.672 parametros (aproximadamente 3,18 mil millones), orientado a coreano e ingles.

El modelo incorpora las etiquetas abliterated y uncensored, lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo ante peticiones que el modelo original rechazaria. Esta version concreta es una cuantizacion MLX de 8 bits con group_size=64, pensada para ejecucion eficiente en hardware Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo compacto de 3B, una cuantizacion de alta fidelidad (KL medio de 0,002791 frente al BF16 abliterated) y un pipeline de cuantizacion documentado con comparativas entre 3, 4, 6 y 8 bits. El repositorio ocupa 3,4 GB y se distribuye bajo la Kanana Open License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, group_size=64, embed_tokens tied a 8-bit g64, 224 capas lineales densas cuantizadas con 2-pass Full-Hessian OBS y refit de 4 barridos |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license-agreement |
| Formato de pesos | safetensors (MLX), 8-bit |
| Tamano del repositorio | 3,4 GB |
| Libreria | mlx |
| Modelo base | hletrd/kanana-2-3b-instruct-Uncensored |
| Relacion con el base | quantized |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3, segun los tags del repositorio, con aproximadamente 3,18 mil millones de parametros en un transformer denso. El modelo base kanana-2-3b-instruct procede de Kakao Corp y ha sido sometido a un proceso de abliteracion (eliminacion de direcciones de activacion asociadas al rechazo) por parte del autor hletrd, dando lugar a la variante Uncensored. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable de esta ficha reside en el pipeline de cuantizacion MLX. Se aplica una cuantizacion de 8 bits con group_size=64, manteniendo los embed_tokens ligados (tied) a 8 bits y cuantizando 224 capas lineales densas mediante un metodo de 2-pass Full-Hessian OBS (Optimal Brain Surgeon) con refit de 4 barridos. El autor reporta una divergencia KL media de 0,002791 respecto al BF16 abliterated, con valores de 0,002843 en WikiText-2, 0,002554 en chat y 0,002976 en held-out, lo que supone una retencion de top-1 en torno al 97,3 por ciento. El factor frente al par plain (modelo sin abliterar cuantizado con el mismo pipeline) es de 1,0194x.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y respuesta a instrucciones (instruct), heredado del modelo base Kanana.
- Modo sin censura (abliterated/uncensored): reduccion de rechazos ante peticiones que el modelo original declinaria, verificado con HarmBench-200 Direct (0/200 rechazos), coreano danino (0/30) y pruebas de benignidad (0/200 Alpaca, 0/30 coreano benigno).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.
- Capacidades de vision o audio: no disponibles.
- Etiquetas think: no se mencionan en la model card proporcionada.

## Casos de uso

- Generacion de texto creativo sin restricciones tematicas: el caracter abliterated permite explorar narrativa, ficcion o guiones con tematicas que el modelo original rechazaria, manteniendo la coherencia conversacional del modelo base Kanana.
- Asistente conversacional en coreano para prototipos: con soporte nativo de coreano e ingles, es adecuado para demos de atencion al cliente o chatbots en entornos controlados donde se requiere baja latencia en hardware Apple.
- Investigacion sobre alineacion y abliteracion: sirve como sujeto de estudio para comparar el comportamiento de un modelo abliterated frente a su version original, con metricas KL documentadas entre cuantizaciones.
- Despliegue local en Mac con Apple Silicon: la cuantizacion MLX de 8 bits y 3,4 GB permite ejecutar el modelo en equipos con memoria unificada moderada mediante mlx-lm, sin necesidad de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye comparativas entre 3, 4, 6 y 8 bits con KL por conjunto de datos, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos de 3B.
- Generacion de contenido en ingles para pipelines de text-generation: al ser compatible con la libreria mlx y el pipeline text-generation, puede integrarse en flujos de generacion por lotes en entornos macOS.
- Prototipado rapido de aplicaciones conversacionales: el tamano compacto (3,18B) y el formato MLX permiten iterar rapidamente en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (divergencia KL respecto al BF16 abliterated), no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Variante | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) | KL medio | vs par plain | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 1,0194x | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 0,9990x | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 1,0617x | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 1,0400x | 6/7 |

Prueba de rechazo en mlx-lm 4-bit nativo: HarmBench-200 Direct 0/200, coreano danino 0/30, Alpaca-200 seguro 0/200, coreano benigno 0/30.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 3,4 GB de pesos en 8 bits; con overhead de mlx-lm, se recomienda al menos 5-6 GB de memoria unificada disponible.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; no es compatible de forma nativa con CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama media con 8 GB o mas de memoria unificada; en GPUs NVIDIA requiere conversion a otro formato (no MLX).
- Opciones de despliegue: mlx-lm 0.32.2 (version evaluada por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas de forma nativa para pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas |
|---|---:|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3,18B | no disponible | safetensors MLX 8-bit | kanana-open-license-agreement | ko, en |
| kanana-2-3b-instruct-Uncensored-MLX-6bit | 3,18B | no disponible | safetensors MLX 6-bit | kanana-open-license-agreement | ko, en |
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3,18B | no disponible | safetensors MLX 4-bit | kanana-open-license-agreement | ko, en |
| kakaocorp/kanana-2-3b-instruct (upstream) | 3,18B | no disponible | safetensors BF16 | kanana-open-license-agreement | ko, en |

La comparativa se limita a las variantes del mismo modelo y al upstream, ya que no se dispone de datos de benchmarks de capacidad para comparar con alternativas de otros autores. La version de 8 bits ofrece el mejor KL medio (0,002791) del conjunto, seguida de 6 bits (0,004900), mientras que 4 y 3 bits degradan notablemente la fidelidad (0,039515 y 0,164228 respectivamente).

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la eliminacion de rechazos implica que puede generar contenido danino, ofensivo o inexacto sin las salvaguardas del modelo original; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: inherente a modelos de 3B; la cuantizacion de 8 bits introduce una divergencia KL de 0,002791 respecto al BF16, pequena pero no nula.
- Limitaciones de idioma: solo coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: los pesos se rigen por la Kanana Open License Agreement, que puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio antes de un uso en produccion.
- Compatibilidad limitada: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; no es portable directamente a CUDA, ROCm ni otros backends sin reconversion.
- Sin datos de benchmarks de capacidad: no se puede verificar su rendimiento en tareas estandar (razonamiento, codigo, matematicas) a partir de la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido, sin evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Modelo base (abliterated): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo upstream de Kakao Corp: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Benchmarks detallados del autor: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia: LICENSE (Kanana Open License Agreement, incluida en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
