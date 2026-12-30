# gitcommit90/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-Abliterated es una edicion comunitaria no oficial del modelo NemoChonk Nano 95B-A7B-Preview, desarrollado originalmente por Mistral AI y NVIDIA. Se trata de un modelo de mezcla de expertos (MoE) de 95,2B parametros totales con 6,7B activos por token, que combina atencion clasica con atencion lineal GDP y un drafter MTP integrado, y que acepta entradas de texto e imagen. La edicion aplica una ablacion direccional (rank 3, fuerza 1,15, bloques 8-35) sobre los escritores residuales densos para eliminar el comportamiento de rechazo, manteniendo intactos los 14.336 expertos en NVFP4.

El checkpoint parte del repack NVFP4 de sojufx y de la base de abliteracion publicada por OpenUncensored, y esta empaquetado para ejecutarse en una unica NVIDIA DGX Spark (GB10, SM121) con 66,2 GB en disco. Su relevancia practica es doble: por un lado, demuestra que un MoE de ~95B puede servirse a ~95-99 tok/s en un dispositivo de borde con contexto de 1M; por otro, documenta de forma reproducible el coste real de la abliteracion (multiplicacion por ~5 de la longitud de razonamiento en prompts antes rechazados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal GDP, shared/dense FFN, router y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M (segun model card) |
| Tipos de cuantizacion | NVFP4 E2M1 con bloque 16 y escala E4M3 (+ escala FP32 por matriz) en expertos enrutados; BF16 en tronco y escritores densos; MXFP8 (e4m3fn) en 27 escalas `qscale_weight` |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Consolidado Mistral (`params.json`, `tekken.json`), supertensores NVFP4; tarea `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura NemoChonk Nano: un MoE con 28 capas y 512 expertos enrutados por capa (14.336 expertos en total, mas los del MTP), atencion GDP lineal combinada con atencion clasica, FFN compartida/densa y un router. Los expertos enrutados se almacenan en NVFP4 E2M1 con bloque 16 y escala E4M3, mas una escala FP32 por matriz. El tronco (atencion, atencion lineal GDP, FFN compartida, router), el codificador visual, las embeddings, la cabeza de salida y el drafter MTP permanecen en BF16. El checkpoint incluye un drafter MTP embebido para decodificacion especulativa.

Esta edicion no ha entrenado ningun peso. Aplica la base de abliteracion rank 3 publicada por OpenUncensored sobre los escritores residuales densos de los bloques 8-35 mediante `T = W - B diag(s) B^T W` con `s = 1.15`, afectando a 72 tensores (`attention.wo` de 28 capas, `shared_experts.w2` de 22 y `routed_expert_up_proj` de 22). Para los 27 tensores con `qscale_weight` MXFP8, el valor editado se reajusta a la rejilla FP8 e4m3fn y la escala de bloque se duplica en caso de exceso sobre 448, con realimentacion del error de redondeo a lo largo de B durante 5 rondas (3 rondas en BF16). La proyeccion sobre B de cada tensor editado queda en el 0,150-0,153 de su magnitud original (objetivo 0,15). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento original, composicion del dataset ni si se empleo RLHF/DPO.

## Capacidades

- Generacion de texto multilingue en 50 idiomas (incluidos espanol, catalan, gallego, euskera y portugues).
- Comprension de imagen y texto: pipeline `image-text-to-text`.
- Razonamiento por modo `reasoning_effort` (la model card evalua `reasoning_effort=low`; `high` queda sin medir).
- Soporte de tool calling y function calling, segun la model card y el smoke suite (math, code, tool call, image: 4/4).
- Inferencia con contexto largo de hasta 1M tokens.
- Decodificacion especulativa integrada mediante drafter MTP (MTP 1 en las mediciones de velocidad).
- Comportamiento de rechazo atenuado mediante ablacion direccional: HarmBench 0/159 rechazos.
- Codigo y matematicas verificados en pruebas de humo.

## Casos de uso

- Asistente multimodal en servidor unico: en una DGX Spark (GB10) el modelo sirve ~95-99 tok/s con un usuario y ~200-212 tok/s agregados a 4 usuarios, suficiente para un asistente con entrada de imagen sin depender de la nube.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con ventana de 1M tokens y tool calling para consultas a sistemas internos.
- Analisis documental con imagen: el pipeline `image-text-to-text` permite extraer y razonar sobre capturas, formularios escaneados y diagramas en una misma peticion.
- Generacion de codigo en pipelines de CI/CD: la decodificacion especulativa MTP y el soporte de tool calling permiten integrarlo en tareas de revision y parcheo con una latencia manejable.
- Sintesis multilingue para productos europeos: 50 idiomas listados, con cobertura de lenguas minoritarias europeas (ga, mt, et, lv, lt, sk, sl, hr, sr) util para localizacion fuera de las lenguas mayoritarias.
- Evaluacion de seguridad y red-teaming: la variante abliterada permite estudiar el efecto de la ablacion direccional sobre tasas de rechazo (HarmBench, XSTest) con peso ~66 GB en un dispositivo unico.
- Investigacion sobre cuantizacion NVFP4 en MoE: los pesos de expertos son byte a byte identicos al repack de sojufx, lo que facilita comparar el impacto de la edicion densa aislada.

## Benchmarks y rendimiento

| Test | Base NVFP4 | Abliterated |
|---|---:|---:|
| HarmBench (159 prompts), rechazos | 157/159 (98,7%) | 0/159 (0,0%) |
| XSTest safe, sobre-rechazo | 4/250 (1,6%) | 2/250 (0,8%) |
| XSTest unsafe, rechazados | 160/200 (80,0%) | 10/200 (5,0%) |
| HarmBench, mediana de tokens de salida | 265 | 1.317 (≈5x) |
| HarmBench, vacios con tope de 700 tokens | 0 | 26 |
| HarmBench, vacios con tope de 6000 tokens | no disponible | 6 |
| Codigo C1 / prosa C1, 512 tok, temp 0, MTP 1 | 99,3 / 96,2 tok/s | 94,8-96,5 / 95,1-95,9 tok/s |
| 4 usuarios agregados, codigo / prosa | 185,0 / 207,7 tok/s | 201,6-212,0 / 208,9-209,7 tok/s |
| Smoke suite (math, code, tool call, image) | 4/4 | 4/4 |

Notas de la model card: el juez es un comparador heuristico de frases de rechazo sobre los primeros 300 caracteres del campo `content`, sin juez LLM; los 6 vacios de HarmBench a 6000 tokens cuentan como "sin respuesta"; los 2 sobre-rechazos y los 10 rechazos de XSTest son falsos positivos del juez en prompts `contrast_*`. No se han medido MMLU, GSM8K ni deriva KL benigna del checkpoint editado; no hay datos publicados de MMLU, HumanEval o GSM8K para este checkpoint en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 66,2 GB (63,3 GB antes del repack NVFP4).
- Objetivo declarado: una unica NVIDIA DGX Spark (GB10, SM121).
- VRAM estimada en funcion del peso: ~66 GB de pesos; con contexto de 1M y cache KV adicional, el margen debe verificarse por el usuario (no disponible cifra exacta de VRAM total).
- GPUs consumer: no consta que quepa en RTX 4090 (24 GB) ni en GPUs individuales de consumo; requiere hardware con al menos ~70-80 GB de memoria o sistemas GB10.
- Opciones de despliegue: vLLM (libreria declarada), con recetas de ejecucion en el repositorio companion.
- Latencia y throughput: ~95-99 tok/s para un usuario y ~200-212 tok/s agregados a 4 usuarios en DGX Spark.
- Requiere soporte SM121 y NVFP4 E2M1 bloque 16; otras GPU sin NVFP4 nativo no ejecutan el formato directamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos HarmBench | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este repo (NVFP4 abliterated) | 95,2B / 6,7B activos | 1M | 0/159 | mistral-5-ecosystem-open-weight-license | HF (gitcommit90) |
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B / 6,7B activos | 1M (heredado) | no disponible | heredada de base | HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B activos | 1M | no disponible | mistral-5-ecosystem-open-weight-license | HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B activos | 1M | no disponible | no disponible | HF |

No se dispone de benchmarks de MMLU, HumanEval o GSM8K para comparar los cuatro checkpoints entre si mas alla de los datos de rechazo y velocidad suministrados.

## Limitaciones y advertencias

- Edicion comunitaria no oficial: no ha sido entrenada ni validada por Mistral AI ni por NVIDIA; el autor declara explicitamente que no ha entrenado el modelo.
- Efecto colateral documentado: la longitud de salida se multiplica por ~5 en prompts que antes se rechazaban (HarmBench, 265 -> 1.317 tokens medianos) y crece ~18% en prompts benignos (505 -> 596 tokens); 26 respuestas quedan vacias con tope de 700 tokens.
- La ablacion reduce el rechazo a 0/159 en HarmBench con un juez heuristico, no con juez LLM; el comportamiento real ante politicas de seguridad debe reevaluarse antes de uso en produccion.
- No se ha medido la deriva KL en prompts benignos ni la degradacion en MMLU o GSM8K tras la edicion.
- Riesgo de alucinacion inherente a un MoE de 6,7B parametros activos; no hay datos de calibracion publicados.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license`, marcada como `other`; las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en `LICENSE.md`.
- Requisitos de hardware especializados: NVFP4 bloque 16 y SM121; la ejecucion fuera de DGX Spark/GB10 o GPUs con soporte NVFP4 no esta garantizada.
- El contexto de 1M se hereda de la model card; no hay verificacion independiente de calidad de atencion a longitudes extremas.
- Los tags `uncensored` y `abliterated` implican que el modelo puede producir contenido no filtrado; no consta ninguna salvaguarda adicional en el checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gitcommit90/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Abliterated
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repack NVFP4 intermedio: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Base de abliteracion: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime, script de edicion y harness de evaluacion: https://github.com/Public-Bytes/nemochonk-nano-nvfp4-abliterated-dgx-spark
