# HerrHruby/LOrE-MidT-9B

## Resumen

LOrE-MidT-9B es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B desarrollado por HerrHruby como parte del proyecto LOrE (*Learning to Orchestrate Exploration*). El modelo no es un chat generalista: está entrenado para desempeñar tres roles dentro de un arnés de razonamiento multiagente, actuando como orquestador que propone direcciones de exploración, como ejecutor que investiga cada dirección y devuelve un resumen compacto, y como redactor de la respuesta final a partir de los hallazgos acumulados.

El modelo parte de la arquitectura `Qwen3_5ForConditionalGeneration` con 9.409.813.744 parámetros y conserva la torre de visión del modelo base, aunque esta no fue entrenada y el arnés la desactiva (`--language-model-only`). El entrenamiento consistió en 6 épocas de SFT sobre el dataset HerrHruby/LOrE-MidT-Data, y este checkpoint es el punto de partida del modelo posterior LOrE-RL-9B, para el que sirve además como ejecutor congelado.

Su relevancia es acotada pero específica: demuestra una aproximación a la orquestación de exploración estructurada mediante tokens especiales dedicados (`<direction>`, `<summary>`) y constituye la base de una familia de modelos (9B y 27B, en fases SFT y RL) publicada junto a un paper y un repositorio de inferencia. No está pensado para uso conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, torre de visión heredada sin entrenar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer de tipo `Qwen3_5ForConditionalGeneration` que incluye una torre de visión. En este checkpoint la torre visual se hereda sin modificar y no recibe entrenamiento; el arnés de inferencia sirve el modelo en modo solo texto. El checkpoint no incluye cabeza MTP (multi-token prediction), por lo que para decodificación especulativa el arnés puede tomar prestado el drafter MTP del modelo base.

El entrenamiento es un SFT de 6 épocas sobre HerrHruby/LOrE-MidT-Data, cuyo objetivo es enseñar al modelo el protocolo LOrE: emitir bloques `<direction>` como orquestador, devolver bloques `<summary>` como ejecutor y producir una respuesta final independiente a partir de la exploración acumulada. Los tokens `<direction>`, `</direction>`, `<summary>` y `</summary>` fueron añadidos como tokens únicos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en este checkpoint (la fase RL corresponde a LOrE-RL-9B).

## Capacidades

- Razonamiento estructurado por rondas de exploración coordinada: propuesta de direcciones complementarias, investigación paralela y síntesis final.
- Desempeño de tres roles dentro del arnés LOrE: orquestador, ejecutor y redactor de respuesta final.
- Emisión y consumo de tokens especiales dedicados (`<direction>`, `<summary>`) como tokens únicos.
- Generación de texto y respuesta final independiente a partir de contexto de exploración acumulado.
- Compatibilidad con transformers y vLLM.
- Decodificación especulativa posible mediante el drafter MTP del modelo base (no incluido en el checkpoint).
- Capacidades de visión: la torre existe pero no fue entrenada y el arnés la desactiva; no debe asumirse uso visual fiable.
- Soporte de tool calling, function calling, agentes genéricos, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre orquestación de exploración: el modelo sirve como referencia reproducible para estudiar cómo un LLM propone direcciones de búsqueda complementarias y las sintetiza, usando el arnés `inference.lore.run_dual` del repositorio.
- Ejecutor congelado en pipelines de RL: tal como documenta el autor, se usa como ejecutor fijo junto a LOrE-RL-9B como orquestador, lo que permite entrenar el orquestador sin que el ejecutor derive.
- Despliegue de razonamiento multi-rama en paralelo: el arnés lanza varios ejecutores sobre GPU separadas (por ejemplo, tensor parallelism 4 en el ejemplo del autor), aprovechando la exploración paralela de direcciones para problemas que se benefician de cubrir varios enfoques.
- Evaluación comparativa de la familia LOrE: al compartir protocolo con LOrE-MidT-27B y las variantes RL, permite medir el efecto del tamaño y de la fase RL sobre la calidad de la orquestación.
- Reproducción de resultados del paper: con `problems.jsonl` y el prompt set `lore`, se puede regenerar el formato de salida descrito en *Training Language Models to Orchestrate Their Own Exploration*.
- Servicio de inferencia solo texto en vLLM: para entornos que ya sirven Qwen3.5-9B, el checkpoint se carga con la misma pila y se restringe a texto con `--language-model-only`, evitando coste de la torre visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para 9.409.813.744 parámetros, en FP16 se requieren aproximadamente 18,8 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y caché KV; en cuantizaciones de 8 o 4 bits el requisito baja, pero el autor no publica recetas de cuantización.
- GPU recomendadas: el ejemplo del autor usa tensor parallelism 4 tanto para el orquestador como para el ejecutor, con GPUs separadas por rol (por ejemplo, 8 GPUs repartidas en dos grupos de 4), lo que sugiere A100/H100 o equivalentes de centro de datos.
- GPU de consumo: no confirmado. Con cuantización agresiva podría caber en GPUs de 24 GB, pero no hay datos publicados al respecto.
- Opciones de despliegue: transformers y vLLM (según la model card); el arnés de referencia es `IanYHWu/LOrE` (`inference/`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El muestreo se realiza con temperatura 1.0 y top-p 1.0, valores por defecto del arnés.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Fase | Licencia |
|---|---|---|---|---|---|
| LOrE-MidT-9B | Qwen/Qwen3.5-9B | 9.409.813.744 | no disponible | SFT (midtraining) | Apache-2.0 |
| LOrE-RL-9B | LOrE-MidT-9B | no disponible | no disponible | RL | no disponible |
| LOrE-MidT-27B | Qwen/Qwen3.6-27B | no disponible | no disponible | SFT (midtraining) | no disponible |
| LOrE-RL-27B | LOrE-MidT-27B | no disponible | no disponible | RL | no disponible |

La comparación más directa es con LOrE-RL-9B, que parte de este checkpoint y asume los roles de orquestador y redactor final, dejando a LOrE-MidT-9B como ejecutor congelado. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- No es un modelo de chat general: está entrenado para ejecutarse dentro del arnés LOrE con los prompts concretos de entrenamiento; su uso fuera de ese protocolo no está validado.
- Los bloques `<attribution>` que pueden aparecer en la respuesta final corresponden a un experimento deprecado; deben ignorarse y no afectan al rendimiento.
- La torre de visión no fue entrenada; el modelo debe servirse en modo solo texto.
- El checkpoint no incluye cabeza MTP; la decodificación especulativa depende de tomar prestado el drafter del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al heredar el modelo base.
- Idiomas y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingüe o ventanas largas en producción.
- Licencia Apache-2.0, lo que permite uso comercial, pero el autor no ofrece garantías ni documentación de robustez para despliegues productivos.
- El número de descargas (6) y likes (0) indica una adopción muy temprana; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HerrHruby/LOrE-MidT-9B
- Paper: https://arxiv.org/pdf/2612.13552
- Repositorio de código e inferencia: https://github.com/IanYHWu/LOrE
- Dataset de midtraining: https://huggingface.co/datasets/HerrHruby/LOrE-MidT-Data
- Dataset de problemas RL: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Data
- Buffers de warm-start RL: https://huggingface.co/datasets/HerrHruby/LOrE-RL-Buffer
- Modelo RL 9B: https://huggingface.co/HerrHruby/LOrE-RL-9B
- Modelo SFT 27B: https://huggingface.co/HerrHruby/LOrE-MidT-27B
- Modelo RL 27B: https://huggingface.co/HerrHruby/LOrE-RL-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
