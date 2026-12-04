# mlx-community/Qwen4-35B-A3B-3bit-text

## Resumen

Qwen4-35B-A3B-3bit-text es una conversion al formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por la comunidad mlx-community para su ejecucion eficiente en hardware Apple Silicon. Se trata de una cuantizacion afín de 3 bits (concretamente 3,5 bits por peso, con tamano de grupo 64) de un modelo de arquitectura Mixture-of-Experts (MoE) con 55.518.000.128 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre original.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en un equipo de sobremesa con memoria unificada, sin necesidad de GPUs de centro de datos. Segun la model card, una prueba corta de generacion en un M3 Ultra alcanzo un pico de memoria de unos 25 GB, lo que lo situa al alcance de estaciones de trabajo Mac con 32 GB o mas de memoria unificada.

Esta version concreta es una conversion solo de texto: no incluye el codificador de vision ni la cabeza MTP (multi-token prediction) del modelo original. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors cuantizado, listos para mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun el tag `qwen4_moe` |
| Parametros totales | 55.518.000.128 |
| Parametros activos | aproximadamente 3.000 millones (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afín, group size 64 (3,5 bits por peso); router en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), solo texto |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts, tal como refleja el tag `qwen4_moe` y la nomenclatura A3B (3B parametros activos). Esta conversion mantiene la estructura MoE pero elimina el codificador de vision y la cabeza MTP del modelo original, por lo que el resultado es un modelo puramente de texto. El router de expertos se conserva en bf16 para preservar la calidad de enrutamiento, mientras que el resto de pesos se cuantizan a 3 bits afín con grupo de 64.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion remite a la del modelo original y no incluye esos detalles. La conversion se realizo con mlx-lm mediante el PR ml-explore/mlx-lm#2140 y se probo con MLX 0.32.5. El tokenizador es el estandar de Hugging Face con la plantilla de chat Jinja de `tokenizer-compat`, por lo que no requiere `trust_remote_code`.

## Capacidades

- Generacion de texto conversacional y de proposito general, con soporte de plantilla de chat Jinja.
- Modo de razonamiento configurable: por defecto `reasoning_effort` esta en `high`; puede ajustarse a `low` o desactivarse con `enable_thinking: false` mediante `--chat-template-config`.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque son habituales en la familia Qwen; se indican como no verificadas.
- Vision: no soportada en esta conversion (el codificador de vision no esta incluido).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento configurable sugiere soporte, pero no se detalla en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo local en Apple Silicon: ejecutar un MoE de 55B parametros totales en un Mac con memoria unificada de 32 GB o mas, usando mlx-lm, para prototipado rapido sin depender de la nube.
- Asistentes conversacionales de escritorio: integrar el modelo en aplicaciones macOS mediante la libreria MLX, aprovechando la plantilla de chat Jinja y el control de esfuerzo de razonamiento para equilibrar latencia y calidad.
- Generacion de codigo en entornos de desarrollo locales: usar el modelo como asistente de programacion en el IDE con inferencia en el propio equipo, manteniendo el codigo fuera de servicios externos.
- Razonamiento con esfuerzo ajustable: configurar `reasoning_effort` en `low` para tareas simples de baja latencia y en `high` para problemas complejos, todo con el mismo checkpoint.
- Investigacion y experimentacion con cuantizacion: estudiar el impacto de la cuantizacion a 3 bits con router en bf16 en la calidad de un MoE, comparando con el modelo base en bf16.
- Procesamiento por lotes en estaciones de trabajo Mac: ejecutar tareas de generacion de texto a granel en un M3 Ultra aprovechando el pico de memoria de unos 25 GB documentado.
- Educacion y demos: desplegar el modelo en talleres o demostraciones donde no se dispone de GPUs dedicadas, gracias a su licencia Apache 2.0 y a la instalacion sencilla via pip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta un pico de memoria de aproximadamente 25 GB en una prueba corta de generacion sobre un M3 Ultra, sin cifras de latencia, throughput ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: unos 25 GB de pico en generacion segun la model card (M3 Ultra); el repo ocupa 24,3 GB.
- Hardware recomendado: Apple Silicon con memoria unificada de 32 GB o superior; el M3 Ultra es el equipo de referencia probado.
- GPU consumer: no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; en GPUs NVIDIA o AMD no es el formato nativo.
- Opciones de despliegue: mlx-lm (rama del PR #2140) con MLX 0.32.5; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-3bit-text | 55.518.000.128 | ~3B (inferido) | no disponible | Apache 2.0 | safetensors MLX 3-bit |
| Qwen/Qwen4-35B-A3B (base) | 55.518.000.128 | ~3B (inferido) | no disponible | Apache 2.0 | safetensors bf16 |
| Otras conversiones MLX del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de informacion sobre otras alternativas comparables en la misma categoria con datos verificables; los datos de rendimiento del modelo base no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion solo de texto: no incluye vision ni la cabeza MTP, por lo que no puede usarse para tareas multimodales ni de prediccion multi-token.
- La cuantizacion a 3 bits (3,5 bits por peso) puede degradar la calidad respecto al modelo en bf16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Requiere una version especifica de mlx-lm (rama del PR #2140) y MLX 0.32.5; la compatibilidad con versiones futuras no esta garantizada.
- Formato MLX exclusivo para Apple Silicon: no es desplegable directamente en GPUs NVIDIA/AMD ni en la mayoria de entornos de servidor convencionales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen conviene revisar la model card original para condiciones adicionales.
- El modo de razonamiento por defecto es `high`, lo que incrementa latencia y consumo de tokens si no se ajusta.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
