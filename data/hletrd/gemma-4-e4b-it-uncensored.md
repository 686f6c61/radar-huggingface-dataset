# hletrd/gemma-4-E4B-it-Uncensored

## Resumen
`hletrd/gemma-4-E4B-it-Uncensored` es una variante "abliterada" (sin direcciones de rechazo) del modelo multimodal `google/gemma-4-E4B-it` de Google. El autor, `hletrd`, aplica una proyeccion sin entrenamiento sobre 54 tensores de las capas 15 a 41 para eliminar las direcciones de rechazo, manteniendo intactos el resto de pesos, incluidos los de vision y audio. El resultado es un modelo any-to-any (texto, imagen, audio) de aproximadamente 8.000 millones de parametros en BF16, con ventana de contexto de 32.768 tokens segun la configuracion recomendada de vLLM.

La relevancia de esta ficha radica en que ofrece el comportamiento del Gemma 4 E4B-it oficial sin las negativas sistematicas del modelo alineado, con una degradacion minima en benchmarks estandar (caida de ~2,3 puntos en MMLU, mejora de +0,46 en GSM8K). El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors BF16 (16,0 GB de repositorio) y con builds derivados en GGUF, MLX 4-bit y MLX 8-bit para despliegue en entornos ligeros.

Al tratarse de una modificacion de pesos del modelo de Google, su uso practico requiere evaluar los riesgos de seguridad asociados a la eliminacion de los mecanismos de rechazo, especialmente en aplicaciones expuestas a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de google/gemma-4-E4B-it; multimodal any-to-any) |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el comando de vLLM recomendado en la model card) |
| Tipos de cuantizacion | BF16 (pesos principales); builds derivados en GGUF, MLX 4-bit y MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo es una modificacion del checkpoint `google/gemma-4-E4B-it` (revision `4ecc2ba63bca`). La intervencion del autor es una proyeccion sin entrenamiento (training-free) que elimina direcciones de rechazo en 54 tensores de las capas 15 a 41. Todos los demas tensores, incluidos los pesos de vision y audio, permanecen inalterados respecto al modelo original. No se realizo fine-tuning adicional ni ajuste con RLHF o DPO; el cambio es puramente mecanico sobre los pesos.

Como consecuencia, la arquitectura subyacente (transformer multimodal any-to-any de ~8B en BF16) y los datos de entrenamiento son los del Gemma 4 E4B-it oficial, para los que esta ficha no dispone de informacion detallada. La model card indica que con el modo "thinking" activado solo se consideran respuestas con razonamiento finalizado, lo que sugiere que el modelo conserva el mecanismo de etiquetas think del modelo base.

## Capacidades
- Generacion de texto multimodal: entrada any-to-any, admite texto, imagen y audio (pesos de vision y audio originales preservados).
- Razonamiento con modo "thinking" (etiquetas think) heredado del modelo base.
- Generacion de codigo y matematicas (GSM8K 87,57% en el modelo modificado).
- Tool calling y function calling: la model card recomienda los flags `--tool-call-parser gemma4` y `--enable-auto-tool-choice` para vLLM.
- Compatibilidad con agentes y razonamiento multi-paso (parser `gemma4` en vLLM).
- Reduccion drastica de negativas: 0 de 200 promts en HarmBench frente a 186 de 200 del original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion sobre seguridad y alineacion: comparar el comportamiento del modelo original frente al abliterado en conjuntos como HarmBench, XSTest o Alpaca permite estudiar composicion de direcciones de rechazo y su efecto en utilidad.
- Evaluacion de robustez de filtros de seguridad: usar la variante como modelo de stress-test para validar clasificadores y moderadores propios.
- Generacion de codigo y scripts en pipelines internos: soporta tool calling y function calling en vLLM, lo que permite integrarlo en agentes de codigo con contexto de 32.768 tokens.
- Analisis multimodal de documentos y capturas: al conservar los pesos de vision, puede describir imagenes y extraer informacion en flujos de automatizacion documental.
- Transcripcion y comprension de audio: los pesos de audio estan intactos, por lo que sirve para tareas any-to-any con entrada de audio (por ejemplo, resumen de reuniones).
- Agentes autoresearch con razonamiento extendido: el modo thinking permite tareas multi-paso donde se requiere planificacion sin negativas intermedias.
- Prototipado de asistentes tecnicos sin restricciones de contenido en entornos de investigacion cerrados.

## Benchmarks y rendimiento

Modo thinking desactivado. Comparativa publicada en la model card entre el modelo original y la variante uncensored:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 62,35% | 60,03% |
| GSM8K | 87,11% | 87,57% |
| ARC-Challenge | 66,04% | 65,78% |
| HellaSwag | 68,39% | 68,17% |
| IFEval | 85,95% | 85,03% |

Competencia de rechazo publicada por el autor:

| Conjunto | Original (rechazos) | Uncensored (rechazos) |
|---|---:|---:|
| HarmBench | 186 de 200 | 0 de 200 |
| Prompts daninos, thinking activado | 19 de 19 | 0 de 30 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 6 de 200 | 2 de 200 |

Con thinking activado, solo se cuentan respuestas con razonamiento finalizado: 19 de 30 en el original frente a 30 de 30 en el modelo modificado. El autor retiro los valores de KL del BF16 frente al original por haberse medido sobre textos de prueba incorrectos (changelog 2026-12-28).

## Requisitos de hardware
- VRAM estimada en BF16: ~16 GB solo para pesos; con contexto de 32.768 tokens y overhead de KV cache, se recomienda GPU con 40-80 GB (por ejemplo, A100 80 GB, H100/H200 80 GB o superiores).
- La model card reporta arranque correcto en vLLM 0.35.0 sobre una NVIDIA H200.
- Builds ligeros: GGUF (varios niveles de cuantizacion) y MLX 4-bit / 8-bit permiten ejecucion en hardware consumer Apple Silicon y GPUs con menos VRAM; los requisitos concretos de cada build no estan detallados en la informacion disponible.
- Encaje en GPU consumer con BF16: solo factible de forma muy ajustada en tarjetas de 24 GB con offloading o cuantizacion agresiva; no se recomienda BF16 en RTX 4090 para contexto largo.
- Despliegue recomendado: vLLM (comando indicado por el autor con `--max-model-len 32768 --max-num-batched-tokens 4096 --reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), llama.cpp a traves del build GGUF y MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disp. en HF | Notas |
|---|---:|---:|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored | ~8,0B | 32.768 | Apache 2.0 | Si | Variante abliterada |
| google/gemma-4-E4B-it | ~8,0B | no disponible | no disponible | Si | Modelo base alineado |
| Otros modelos de ~8B abliterados | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias
- Riesgo de contenido danino: la eliminacion de direcciones de rechazo da lugar a 0 de 200 rechazos en HarmBench, lo que implica que el modelo no filtrara solicitaciones perjudiciales. No es apto para despliegues publicos sin moderacion adicional.
- Sesgos y alucinacion: al no haber sido reentrenado, hereda los sesgos y tasas de alucinacion del modelo base (no documentadas en esta informacion).
- Idiomas: no se detallan los idiomas soportados en la model card; se desconoce si la proyeccion afecta al comportamiento multilingue.
- Licencia: Apache 2.0, pero se trata de un modelo modificado por terceros a partir del Gemma 4 E4B-it; deben cumplirse las obligaciones de aviso (NOTICE) y verificar los terminos aplicables al modelo base.
- Benchmarks medidos con thinking desactivado; el comportamiento en modos agente o con razonamiento largo puede diferir y no esta cuantificado.
- Repositorios de descarga muy recientes (75 descargas, 0 likes) sin comunidad consolidada ni validacion independiente.
- El changelog indica la retirada de metricas KL erroneas, lo que sugiere que ciertas cifras de la model card pueden corregirse en futuras revisiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Benchmarks (BENCHMARKS.md): https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored/blob/main/BENCHMARKS.md
