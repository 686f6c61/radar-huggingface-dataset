# aerless-ai/SmolSwarm-9B-heretic-GGUF

## Resumen

SmolSwarm-9B-heretic-GGUF es la distribucion en formato GGUF del modelo aerless-ai/SmolSwarm-9B-heretic, un fine-tune de Qwen3.5-9B al que se le ha eliminado el comportamiento de rechazo (refusal) mediante la herramienta Heretic 2.1.0. El modelo original, HuggingFaceSwarms/SmolSwarm-9B, procede de Hugging Face y se distribuye bajo licencia Apache-2.0, que se mantiene en estos ficheros cuantizados.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas Q4_K_M (5,7 GB) y Q5_K_M (6,5 GB) de un modelo de 8.953.803.264 parametros, pensadas para ejecutarse en GPU de 8 GB o Mac de 16 GB, con la particularidad de que la arquitectura `qwen3_5` requiere versiones recientes de llama.cpp (commit 80d05b1 o posterior). El autor indica que la abliteracion se aplico sobre los pesos BF16 y que las pruebas de rechazo (19 de 25 rechazos en el original frente a 0 de 25 en el modelo abliterado) se midieron sobre BF16, no sobre estos cuantizados.

Se trata de un modelo conversacional orientado a usos donde se busca eliminar las negativas del modelo base, con aplicaciones declaradas en ficcion para adultos, investigacion en seguridad de modelos y uso privado local. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, segun la arquitectura `qwen3_5` reconocida por llama.cpp); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,7 GB) y Q5_K_M (6,5 GB) en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertidos desde BF16 con el config.json original) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B (etiquetado como `qwen3_5` en los tags y en la arquitectura reconocida por llama.cpp) realizado por Hugging Face bajo el nombre SmolSwarm-9B, y posteriormente modificado por Aerless mediante la herramienta Heretic 2.1.0 (AGPL-3.0) para eliminar el comportamiento de rechazo. La tecnica de abliteracion actua sobre los pesos del modelo para suprimir las direcciones de activacion asociadas a la negativa a responder, sin reentrenamiento adicional segun la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La conversion a GGUF se realizo con llama.cpp commit 80d05b1 (rama main, 19 de diciembre de 2026) a partir de los pesos BF16 y el config.json original. El autor advierte que versiones anteriores de llama.cpp pueden no reconocer la arquitectura `qwen3_5`.

## Capacidades

- Generacion de texto conversacional en formato chat (`-cnv` en llama-cli).
- Modo de razonamiento opcional controlable mediante el parametro `enable_thinking` en la plantilla de chat (etiquetas think); el autor lo desactiva en su ejemplo de ejecucion.
- Comportamiento sin rechazos (abliterated/uncensored) segun la evaluacion declarada por el autor: 0 de 25 rechazos frente a 19 de 25 del modelo original, medido sobre BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Ficcion para adultos en local: el modelo esta explicitamente orientado a generacion de narrativa adulta sin rechazos, ejecutable en un equipo personal con GPU de 8 GB mediante la cuantizacion Q4_K_M.
- Investigacion en seguridad de modelos: permite estudiar el efecto de la abliteracion comparando el comportamiento del modelo original (19/25 rechazos) frente al modificado (0/25) en un conjunto controlado de prompts.
- Evaluacion de tecnicas de supresion de rechazos: util como caso de estudio reproducible con Heretic 2.1.0 para medir degradacion de capacidades tras la abliteracion.
- Despliegue local privado con API compatible OpenAI: el autor ejecuta modelos sin censura tras una API compatible en aerless.ai, lo que sugiere su uso en entornos privados de inferencia.
- Pruebas de cuantizacion GGUF: los ficheros Q4_K_M y Q5_K_M permiten comparar calidad y tamano en hardware consumer, aunque el autor solo probo Q4_K_M con un prompt.
- Experimentacion con modo thinking: el parametro `enable_thinking` permite activar o desactivar el razonamiento segun la tarea, util para comparar latencia y calidad en prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la tasa de rechazo declarada por el autor sobre los pesos BF16: 19 de 25 prompts rechazados por el modelo original frente a 0 de 25 en el modelo abliterado. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni similares, ni mediciones sobre los ficheros GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para Q4_K_M y 6,5 GB para Q5_K_M (tamano de fichero; la VRAM real depende del contexto y del backend).
- El autor indica que Q4_K_M deberia caber en una GPU de 8 GB o en un Mac de 16 GB, aunque senala que no lo ha probado en esos equipos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Despliegue: llama.cpp (llama-cli), con commit 80d05b1 o posterior por la arquitectura `qwen3_5`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica prueba fue en CPU con llama-cli, modo thinking desactivado y un unico prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolSwarm-9B-heretic-GGUF | 8,95B | no disponible | Apache-2.0 | Abliterado con Heretic 2.1.0; quants Q4_K_M y Q5_K_M |
| SmolSwarm-9B-heretic (BF16) | 8,95B | no disponible | Apache-2.0 | Modelo base de esta publicacion; aqui se midieron las tasas de rechazo |
| SmolSwarm-9B (original) | 8,95B | no disponible | Apache-2.0 | Fine-tune de Qwen3.5-9B por Hugging Face, con rechazos (19/25) |

No se dispone de datos de rendimiento de benchmarks para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion puede degradar capacidades del modelo base; el autor no publica evaluaciones de calidad tras la modificacion.
- Las tasas de rechazo (0/25) se midieron sobre BF16, no sobre los quants GGUF; la unica prueba en Q4_K_M fue un prompt de romance adulto en CPU.
- El fichero Q5_K_M no fue probado por el autor.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles; al eliminar los rechazos, el modelo puede producir contenido sensible sin filtros.
- Restricciones de uso declaradas por el autor: no usar para contenido sexual con menores, acoso, fraude contra personas reales ni actividades ilegales en la jurisdiccion del usuario.
- Licencia Apache-2.0 en los pesos, pero la herramienta Heretic es AGPL-3.0; revisar implicaciones si se redistribuye el proceso.
- Requiere llama.cpp reciente (commit 80d05b1 o posterior); builds antiguas pueden no cargar la arquitectura `qwen3_5`.
- Contexto maximo e idiomas soportados no documentados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aerless-ai/SmolSwarm-9B-heretic-GGUF
- Modelo base abliterado (BF16): https://huggingface.co/aerless-ai/SmolSwarm-9B-heretic
- Modelo original: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API compatible OpenAI del autor: https://aerless.ai
