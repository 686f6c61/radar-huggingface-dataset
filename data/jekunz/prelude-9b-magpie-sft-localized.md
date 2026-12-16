# jekunz/prelude-9b-magpie-sft-localized

## Resumen

`prelude-9b-magpie-sft-localized` es un ajuste fino completo (SFT) del modelo base `openeurollm/prelude-base`, realizado por el usuario de Hugging Face jekunz sobre el subconjunto "localized" del dataset `jekunz/magpie-multilingual-ift-mixes`. El entrenamiento emplea 120.000 pares instrucción-respuesta generados sintéticamente con Gemma-3-27B-it: 100.000 distribuidos de forma equitativa entre 38 idiomas europeos (incluido el espanol) y 20.000 en ingles.

El modelo tiene 9.093.567.488 parametros (aproximadamente 9,1 mil millones) y se distribuye en formato safetensors para la libreria transformers, con un tamano de repositorio de 18,2 GB. Su proposito es evaluar la transferencia de datos sinteticos Magpie traducidos automaticamente y localizados culturalmente a un conjunto amplio de lenguas europeas, incluyendo varias de bajos recursos como el be, bs, cnr, fo, ga, gl, lb, mk, mt o sq.

Se trata de un modelo de investigacion sin ajuste de preferencias ni entrenamiento de seguridad, por lo que no esta pensado para despliegue en produccion. Su relevancia actual radica en que documenta una receta reproducible de SFT multilingue de amplia cobertura linguistica sobre un modelo base abierto europeo, con hiperparametros y configuracion de datos explicitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 9.093.567.488 (~9,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso longitud maxima de 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | 38 idiomas europeos: en, be, bg, bs, ca, cnr, cs, da, de, el, es, et, fi, fo, fr, ga, gl, hr, hu, is, it, lb, lt, lv, mk, mt, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, tr, uk |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | openeurollm/prelude-base |
| Dataset de entrenamiento | jekunz/magpie-multilingual-ift-mixes (configuracion `localized`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `openeurollm/prelude-base`, etiquetado en el Hub como `qwen3`, es decir, un transformer decoder-only de la familia Qwen3 con 9,1 mil millones de parametros. No se documentan innovaciones adicionales de arquitectura en la model card; el ajuste es un SFT estandar sobre el modelo base.

El entrenamiento consistio en una epoca de ajuste fino completo (full fine-tuning) con learning rate 2e-5, schedule coseno con 10% de warm-up, batch global de 128 secuencias y longitud maxima de 4.096 tokens. La perdida se calculo unicamente sobre la respuesta (loss on the response only). Se utilizo TRL junto con DeepSpeed ZeRO-2 en precision bf16. Los datos son 120.000 pares instruccion-respuesta generados con Gemma-3-27B-it: 20.000 en ingles y 100.000 repartidos de forma equitativa entre 38 lenguas europeas, obtenidos mediante traduccion automatica de datos Magpie en ingles con localizacion cultural. No se menciona RLHF, DPO ni entrenamiento de seguridad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat minima (turnos user y assistant, sin system prompt), incluida en el tokenizer.
- Instrucciones y respuestas en 38 idiomas europeos, con cobertura de lenguas de bajos recursos (be, bs, cnr, fo, ga, gl, lb, mk, mt, sq, etc.).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3, aunque no se documentan evaluaciones especificas tras el SFT.
- Capacidad multilingue entrenada explicitamente con datos localizados culturalmente, no solo traducidos.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni uso como agente multi-paso.
- No dispone de ajuste de preferencias ni de entrenamiento de seguridad.

## Casos de uso

- Investigacion en SFT multilingue: replicar o comparar la receta (Magpie localizado, 1 epoca, lr 2e-5, loss solo en respuesta) sobre el modelo base para estudiar transferencia entre lenguas europeas.
- Evaluacion de calidad en lenguas de bajos recursos: medir hasta que punto la traduccion automatica localizada de datos sinteticos mejora el rendimiento en idiomas como el ga, mt o fo frente al modelo base sin ajustar.
- Generacion de respuestas conversacionales en espanol: el modelo incluye el espanol entre sus 38 idiomas y puede usarse en prototipos de asistente conversacional con la plantilla de chat incluida.
- Estudio de degradacion por traduccion: analizar sesgos y errores introducidos por la traduccion automatica de instrucciones y respuestas originalmente en ingles.
- Base para experimentos posteriores de alineamiento: al no tener RLHF ni safety training, sirve como punto de partida controlado para aplicar DPO o RLHF y medir su efecto.
- Benchmarking de modelos europeos abiertos: comparar frente a `openeurollm/prelude-base` y otros modelos de ~9B en tareas de instruccion multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB de VRAM para bf16 con contexto moderado.
- En cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits: en torno a 5-6 GB de pesos (no se publican cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs consumer de 12-16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion 4 u 8 bits.
- Opciones de despliegue: transformers (soporte oficial documentado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp si se generan pesos GGUF, aunque no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/prelude-9b-magpie-sft-localized | ~9,1 B | No disponible (entrenado a 4.096) | 38 europeos | No disponible | SFT de investigacion, sin safety training |
| openeurollm/prelude-base | ~9,1 B | No disponible | No disponible | No disponible | Modelo base sin ajuste de instrucciones |
| Qwen3-8B | ~8 B | No disponible en esta ficha | Multilingue amplio | No disponible en esta ficha | Familia base de la arquitectura |
| Gemma-3-27B-it | ~27 B | No disponible en esta ficha | Multilingue | No disponible en esta ficha | Modelo generador de los datos sinteticos |

Los datos de los modelos comparables no estan verificados en la informacion proporcionada; se indican solo como referencia de categoria.

## Limitaciones y advertencias

- Modelo de investigacion explicitamente no destinado a despliegue: no ha recibido preference tuning ni safety training.
- Calidad probablemente limitada en lenguas de bajos recursos, segun advierte el propio autor.
- Los datos de entrenamiento son traducciones automaticas de Magpie en ingles con localizacion cultural, lo que puede introducir artefactos de traduccion, sesgos del traductor y errores factuales.
- Riesgo de alucinacion inherente a un modelo de 9B ajustado solo con SFT y sin verificacion factual.
- No se documenta la licencia, por lo que el uso comercial no esta autorizado de forma explicita hasta que el autor la publique.
- La plantilla de chat es minima (sin system prompt), lo que limita el control por instrucciones de sistema.
- No se documenta soporte de tool calling, agentes ni modo thinking.
- El contexto de inferencia no esta especificado; el entrenamiento se realizo con 4.096 tokens, por lo que contextos mayores pueden degradar la calidad.
- Descargas y likes en el Hub: 0 en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/prelude-9b-magpie-sft-localized
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset de entrenamiento: https://huggingface.co/datasets/jekunz/magpie-multilingual-ift-mixes
- Paper: en preparacion segun la model card (no disponible enlace)
