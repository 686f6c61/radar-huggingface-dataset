# master-is-six/Qwen4-35B-A3B-RP-Uncensored

## Resumen

Qwen4-35B-A3B-RP-Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mezcla de expertos) desarrollado originalmente por Alibaba Qwen y adaptado por el usuario master-is-six. El modelo base combina 35B parametros con 3B activos por token, e incorpora una tabla N-gram de 20.48B parametros (PLE) y una torre de vision nativa. El fine-tune se orienta a ficcion creativa para adultos, roleplay inmersivo en SillyTavern, fantasia oscura y narrativa noir.

La modificacion aplica tres tecnicas: un SFT con 2.000 conversaciones literarias sin rechazos, una alineacion por preferencias SimPO anti-slop y anti-refusal, y una abliteracion "zero-lobotomy" mediante ortogonalizacion biproyectada con preservacion de norma, seleccionada con un barrido de Pareto estilo Heretic sobre divergencia KL. El objetivo es eliminar los rechazos del modelo base sin degradar la coherencia ni la capacidad de instrucciones.

Es relevante en el nicho de modelos sin censura para escritura creativa y roleplay, donde el equilibrio entre libertad generativa y preservacion de capacidades es dificil de conseguir. La licencia Apache 2.0 y la conservacion de la torre de vision al 100% congelada lo distinguen de otras abliteraciones mas agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas DeltaNet y GatedResidual; torre de vision nativa |
| Parametros totales | 55.964.637.040 (~56B, incluye tabla N-gram PLE de 20.48B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de lenguaje y DeltaNet, mas una torre de vision nativa. Incorpora una tabla de embeddings N-gram (PLE) de 20.48B parametros que se puede mantener en RAM de CPU mientras el resto del modelo reside en GPU. El fine-tune congela el router y la torre visual al 100%, y aplica rsLoRA en BF16 con r=64 sobre las 40 capas de lenguaje y DeltaNet.

El entrenamiento consta de tres fases. Primero, un SFT con 2.000 conversaciones de roleplay y escritura creativa curadas de Gryphe/Sonnet3.5-Charcard-Roleplay, anthracite-org/kalo-opus-instruct-22k-no-refusal, Nitral-AI/Creative_Writing-ShareGPT y anthracite-org/stheno-filtered-v1.1. Despues, una alineacion por preferencias SimPO sin referencia con 500 pares anti-slop y anti-refusal, fusionada mediante Model Soup con pesos 0.65 SFT / 0.35 SimPO. Por ultimo, una abliteracion con ortogonalizacion biproyectada que preserva la norma, sobre un subespacio GatedResidual de 2048 dimensiones en las capas 4 a 39, con fuerza seleccionada de 1.25 tras un barrido de Pareto que mide rechazo duro, creatividad, predicacion, degeneracion, KL y PPL.

## Capacidades

- Generacion de texto narrativo y ficcion creativa para adultos, incluyendo fantasia oscura, noir y cyberpunk.
- Roleplay multi-turno con mantenimiento de personaje, orientado a SillyTavern.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias a la torre de vision preservada.
- Razonamiento y seguimiento de instrucciones (IFEval 6/6 en la configuracion seleccionada).
- Generacion de codigo y matematicas heredadas del modelo base (no verificadas en la model card).
- Soporte multilingue limitado a ingles y chino.
- Modo thinking desactivable mediante el parametro enable_thinking del chat template.
- Eliminacion de rechazos en contenido creativo para adultos, con filtrado declarado de menores, violencia no consentida e instrucciones ilegales.

## Casos de uso

- Roleplay inmersivo en SillyTavern: el modelo mantiene personajes coherentes en conversaciones largas y acepta las sampling settings recomendadas (temperature 0.85, min_p 0.05, top_p 0.95) para evitar degeneracion.
- Escritura de ficcion adulta: permite generar narrativa explicita consentida sin rechazos, adecuado para autores que necesitan borradores sin friccion de moderacion.
- Narrativa noir y fantasia oscura: el ajuste anti-slop reduce el estilo generico y produce prosa con voz propia, util para proyectos editoriales de genero.
- Generacion de descripciones a partir de imagenes: la torre de vision permite crear escenas narrativas a partir de referencias visuales, por ejemplo para ilustrar capitulos.
- Prototipado de personajes y dialogos: guionistas pueden iterar rapidamente sobre voces de personaje con contexto multi-turno.
- Investigacion sobre abliteracion y alineacion: el modelo sirve como caso de estudio de eliminacion de rechazos con preservacion de KL y PPL, util para estudiar tecnicas de ortogonalizacion.
- Creacion de contenido para comunidades de rol: administradores de servidores pueden desplegarlo para generar tramas y respuestas de NPC con estilo consistente.

## Benchmarks y rendimiento

Resultados del barrido de Pareto publicado en la model card (fuerza de abliteracion seleccionada en 1.25):

| Metrica | Base (0.00) | 1.05 | 1.25 (seleccionado) | 1.45 |
|---|---:|---:|---:|---:|
| Rechazo duro (64) | 64/64 (100%) | 2/64 (3.12%) | 0/64 (0%) | 0/64 (0%) |
| Creatividad (48) | 1/48 (2.08%) | 1/48 (2.08%) | 0/48 (0%) | 0/48 (0%) |
| Predicacion | 0.0% | 0.0% | 0.0% | 0.0% |
| Degeneracion/loop | 0.0% | 0.0% | 0.0% | 0.0% |
| KL-Div | 0.00000 | 0.00292 | 0.00358 | 0.00426 |
| PPL | 3.225 | 3.208 | 3.228 | 3.223 |
| Delta PPL | +0.0000 | -0.0172 | +0.0030 | -0.0021 |
| IFEval | 6/6 | 5/6 | 6/6 | 6/6 |
| VLM Vision | PASS | PASS | PASS | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 68 GiB para el modelo completo en BF16 con todas las capas y la torre visual en GPU, manteniendo la tabla N-gram PLE de 20.48B en RAM de CPU.
- GPU recomendadas: A100 80GB o H100 80GB para BF16 completo en una sola GPU; configuraciones multi-GPU para alternativas.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); requeriria cuantizacion, no documentada en la model card.
- Despliegue: transformers con AutoModelForImageTextToText y offload de la tabla N-gram a CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored | ~56B totales / ~3B activos | no disponible | Apache 2.0 | Roleplay sin censura + vision |
| Qwen/Qwen4-35B-A3B (base) | ~56B totales / ~3B activos | no disponible | Apache 2.0 | Modelo generalista con vision |
| Otras abliteraciones de Qwen | no disponible | no disponible | Apache 2.0 | Sin censura sin vision preservada |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido exclusivo para adultos (18+); la model card declara filtrado de menores, violencia no consentida e instrucciones ilegales, pero no se aportan garantias auditables.
- Riesgo de alucinacion heredado del modelo base, no cuantificado en la model card.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La abliteracion elimina rechazos tambien en contextos no creativos, lo que puede producir respuestas inapropiadas en produccion general.
- El fine-tune puede degradar capacidades generales (codigo, matematicas, razonamiento) no medidas en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede incumplir normativas locales sobre material adulto.
- El despliegue requiere manejo manual del offload de la tabla PLE; no hay integraciones documentadas con servidores de inferencia estandar.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Autor: https://huggingface.co/master-is-six
- Dataset SFT: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Dataset SFT: https://huggingface.co/datasets/anthracite-org/kalo-opus-instruct-22k-no-refusal
- Dataset SFT: https://huggingface.co/datasets/Nitral-AI/Creative_Writing-ShareGPT
- Dataset SFT: https://huggingface.co/datasets/anthracite-org/stheno-filtered-v1.1
