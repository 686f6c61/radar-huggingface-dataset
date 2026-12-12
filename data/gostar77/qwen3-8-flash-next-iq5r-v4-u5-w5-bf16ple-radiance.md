# gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance

## Resumen

Qwen3.8-Flash-Next IQ5R (Radiance) es un artefacto de pesos cuantizados de 175 GiB derivado del checkpoint BF16 del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario gostar77 bajo el formato propietario RAD2 de la librería Radiance. No se trata de un modelo entrenado desde cero, sino de una recompresión del modelo base pensada para reducir el espacio en disco y los requisitos de memoria manteniendo una fidelidad distribuicional alta respecto al original. El artefacto contiene 51.489 tensores de pesos y combina cuantización GPTQ U5 con trellis para los expertos enrutados y para algunas capas del tronco, GPTQ W5NL con grupos de 64 para las proyecciones down, y mantiene en BF16 diez expertos protegidos, los pesos de PLE y visión, y parte del bloque MTP.

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, e incluye componentes de atención lineal tipo SSM (tensores `ssm_inz`), además de un bloque MTP (multi-token prediction) para decodificación especulativa. La relevancia de esta publicación es doble: por un lado, demuestra el estado del arte en compresión de modelos MoE de gran tamaño con pérdida mínima de calidad; por otro, documenta de forma inusualmente rigurosa la metodología de evaluación (KL, acuerdo top-1, perplejidad y rankings de tarea con intervalos bootstrap), lo que la convierte en una referencia útil para quien necesite evaluar artefactos cuantizados.

La licencia es la Qwen Community License 1.0, heredada del modelo base, con las restricciones que ello implica para uso comercial. El repo tiene 14 descargas y 5 likes en el momento de la consulta, y fue creado el 16 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes de atención lineal SSM, con bloque MTP para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ U5 trellis (gate/up de expertos enrutados y `attn_qg`/`ssm_inz` del tronco), GPTQ W5NL grupo-64 (down de expertos), I8 (lineales restantes del tronco), GPTQ U4/W4NL (bloque MTP draft), BF16 (10 expertos protegidos, PLE, visión) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | Radiance RAD2 (51.489 tensores, 175 GiB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos que incorpora capas de atención lineal de tipo SSM (los tensores `ssm_inz` así lo indican) y un bloque MTP para decodificación especulativa. Esta ficha describe el artefacto cuantizado, no el entrenamiento del modelo original: no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta publicación es el esquema de cuantización mixta: los expertos enrutados del tronco usan GPTQ U5 con trellis en gate/up y GPTQ W5NL con grupos de 64 en down; diez expertos se mantienen en BF16 como protección; `attn_qg` y `ssm_inz` se calibran con GPTQ U5; el resto de lineales del tronco usan la ruta I8 de la receta; PLE y visión quedan en BF16; y el bloque MTP draft usa GPTQ U4/W4NL donde se capturó calibración y RTN en el resto. La calibración se basa en 24.816 ficheros RADGRAM2 publicados en un dataset aparte, más 518 Gram files validados para el draft MTP. El artefacto requiere Radiance 2.3.0 o superior (el soporte de U5-trellis en gate/up con W5NL grupo-64 en down está fusionado en `main`), e incluye un parche de runtime histórico contra los commits `2a2b7563` / `e52f8a0b` por motivos de procedencia.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (`enable_thinking` y `reasoning_effort` configurables, incluido `xhigh`).
- Generación de código: 152/164 problemas de HumanEval resueltos en la evaluación del autor.
- Razonamiento matemático: 423/500 problemas de MATH-500 resueltos con comparación de la última respuesta `\boxed{}`.
- Tool calling y function calling: 356/400 llamadas simples de BFCL v3 correctas, con tipos enviados como JSON Schema.
- Decodificación especulativa mediante el bloque MTP incluido (aunque el autor advierte que MTP no está validado y reporta 43/102 tokens draft aceptados en una prueba corta).
- Capacidades de visión: los pesos de visión se conservan en BF16, aunque no se documentan evaluaciones específicas.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Evaluación de esquemas de cuantización: el artefacto sirve como referencia para comparar KL, acuerdo top-1 y perplejidad frente al BF16 original, con metodología reproducible y ficheros de score publicados en `evaluation/`.
- Generación de código en pipelines internos: con 92,7% en HumanEval y soporte de tool calling, puede integrarse en asistentes de código o revisión automática donde el coste de memoria sea crítico.
- Razonamiento matemático asistido: útil en entornos educativos o de verificación simbólica donde se acepte la comparación por última respuesta `\boxed{}` y se controle el presupuesto de tokens (el autor reporta 42/500 problemas que agotan el límite de 4.096 tokens).
- Agentes con function calling: las 356/400 llamadas BFCL simples correctas lo hacen viable para orquestación de herramientas en flujos multi-paso, siempre que se validen los argumentos contra esquemas JSON.
- Investigación sobre decodificación especulativa: el bloque MTP incluido permite experimentar con acceptance rates y comparar contra inferencia sin especulación, aunque el autor no garantiza paridad.
- Despliegue en hardware con memoria limitada: al ocupar 175 GiB en lugar del checkpoint BF16 completo, reduce los requisitos de VRAM por réplica en comparación con el original, a costa de necesitar los kernels de Radiance 2.3.0+.
- Reproducción de benchmarks: los ficheros `evaluation/task-ranking.json` y los manifiestos de corpus permiten replicar los rankings de tarea con los mismos ajustes (TP=2, KV en BF16, temperatura 0).

## Benchmarks y rendimiento

Comparación distribuicional contra la referencia BF16 (106.851 posiciones de 64 documentos empaquetados de chat, código, tool-use y matemáticas):

| Modelo | KL medio | Acuerdo top-1 con BF16 | PPL (referencia BF16: 5,1333) |
|---|---:|---:|---:|
| Este candidato IQ5R | 0,10565 | 92,50% | 5,2482 (+2,24%) |
| StillDeadcode IQR-V4 | 0,11941 | 91,90% | 5,1442 (+0,21%) |

Ranking de tarea (prompts desempaquetados, decodificación greedy, KV en BF16, sin especulación, `xhigh` thinking, límite de 4.096 tokens):

| Modelo | HumanEval | MATH-500 | BFCL simple | Media macro | Runtime |
|---|---:|---:|---:|---:|---|
| Este candidato IQ5R | 152/164 (92,7%) | 423/500 (84,6%) | 356/400 (89,0%) | 88,8% | Radiance combined-466-469 |
| StillDeadcode IQR-V4 | 151/164 (92,1%) | 420/500 (84,0%) | 358/400 (89,5%) | 88,5% | Radiance combined-466-469 |
| W5 | 149/164 (90,9%) | 421/500 (84,2%) | 355/400 (88,8%) | 87,9% | Radiance v1.7.0 |

Intervalos bootstrap al 95% (10.000 remuestreos, semilla 20261116):

| Modelo | HumanEval | MATH-500 | BFCL simple | Media macro |
|---|---|---|---|---|
| Este candidato IQ5R | 88,4–96,3% | 81,4–87,8% | 85,8–92,0% | 86,7–90,7% |
| StillDeadcode IQR-V4 | 87,8–95,7% | 80,6–87,2% | 86,5–92,5% | 86,4–90,5% |
| W5 | 86,0–95,1% | 81,0–87,4% | 85,5–91,8% | 85,7–90,0% |

Los intervalos se solapan en todas las tareas y en la media macro, por lo que el orden por estimación puntual no constituye un ranking separado. El autor reporta además que este candidato agotó el límite de 4.096 tokens en 15/164 respuestas de HumanEval y 42/500 de MATH; IQR-V4 en 13/164 y 44/500; y W5 en 17/164 y 49/500.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 175 GiB en disco; para inferencia se requiere al menos esa cantidad distribuida entre GPUs, más overhead de KV cache y activaciones. No se publica una estimación de VRAM pico.
- GPUs recomendadas: la evaluación del autor se ejecutó con TP=2 (dos GPUs en paralelo de tensor), lo que sugiere un mínimo de dos aceleradores de gama alta tipo A100 80 GB o H100 80 GB.
- Cabe en GPU consumer: no de forma directa; 175 GiB excede la VRAM de cualquier GPU consumer individual (RTX 4090 24 GB, RTX 5090 32 GB). Sería necesario repartir entre varias GPUs o usar offload a CPU, lo que degradaría el rendimiento.
- Opciones de despliegue: exclusivamente mediante la librería Radiance 2.3.0 o superior (con soporte de U5-trellis gate/up y W5NL grupo-64 down fusionado en `main`), aplicando el `runtime.patch` incluido sobre el commit base `2a2b7563` / `e52f8a0b` si se usa la versión histórica. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usó TP=2, KV en BF16, sin especulación y una sola secuencia, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco | Licencia | Disponibilidad | HumanEval | MATH-500 | BFCL simple |
|---|---|---:|---|---|---:|---:|---:|
| Este IQ5R (gostar77) | Cuantización Radiance RAD2 de Qwen3.8-Flash-Next | 175 GiB | qwen-community-license-1.0 | Hugging Face, 14 descargas | 92,7% | 84,6% | 89,0% |
| StillDeadcode IQR-V4 | Cuantización Radiance alternativa del mismo base | no disponible | no disponible | Hugging Face | 92,1% | 84,0% | 89,5% |
| W5 (gostar77) | Cuantización Radiance W5 del mismo base | no disponible | no disponible | Hugging Face | 90,9% | 84,2% | 88,8% |

Los tres artefactos derivan del mismo checkpoint Qwen3.8-Flash-Next y comparten arquitectura y capacidades; las diferencias son de esquema de cuantización, runtime requerido y fidelidad distribuicional. No se dispone de comparación con el checkpoint BF16 original en tareas, solo en métricas distribuicionales (PPL 5,1333 de referencia).

## Limitaciones y advertencias

- El bloque MTP no está validado: el autor reporta que una respuesta con especulación difirió de la respuesta sin ella (43/102 tokens draft aceptados en una prueba corta) y lo presenta como advertencia, no como paridad.
- La evaluación distribuicional usa prompts empaquetados con ejemplos previos como contexto, por lo que no equivale a precisión en tareas; el propio autor lo señala.
- El ranking de tareas usa comparación de la última respuesta `\boxed{}` en MATH, no equivalencia simbólica completa, y los tipos de BFCL se normalizan a JSON Schema, lo que puede diferir del comportamiento en servidores reales.
- Alto porcentaje de respuestas que agotan el límite de 4.096 tokens (15/164 en HumanEval y 42/500 en MATH para este candidato), lo que puede indicar respuestas largas o bucles en algunos problemas.
- Dependencia estricta de la librería Radiance 2.3.0+ y de un parche de runtime contra commits concretos; no hay soporte para los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- Licencia Qwen Community License 1.0: puede imponer restricciones al uso comercial; conviene revisar el enlace de licencia antes de desplegar en producción.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, arrastra los sesgos de este.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- El repositorio tiene muy poca tracción (14 descargas, 5 likes) y fue actualizado por última vez el 11 de diciembre de 2026; no hay garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset de calibración: https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams
- Calibración MTP draft: https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams/tree/main/mtp-draft-calibration
- Comparativa StillDeadcode IQR-V4: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Comparativa W5: https://huggingface.co/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-bf16ple
- Licencia: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance/blob/main/LICENSE
