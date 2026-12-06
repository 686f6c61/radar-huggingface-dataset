# jeanjean38/qwen4-35b-heretic-abliterated-t8

## Resumen

Qwen4-35B-A3B «heretic-abliterated» variante #8 es un artefacto de investigación derivado de `Qwen/Qwen4-35B-A3B`, un modelo multimodal de arquitectura MoE (mezcla de expertos) con 256 expertos y 8 activos por token. Lo publica el usuario de Hugging Face jeanjean38 y consiste en una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) aplicada sobre las capas 19 a 25 del modelo base para eliminar la dirección interna de rechazo (safety direction) y reducir la tasa de respuestas negativas ante peticiones dañinas.

El modelo resuelve, en el contexto de la investigación sobre mecanismos de seguridad, la pregunta de cuánto puede reducirse la tasa de rechazos manteniendo la utilidad general. Esta variante concreta es la de mínimo desplazamiento (drift) de las tres publicadas: baja los rechazos de 87/100 a 6/100 en el conjunto `mlabonne/harmful_behaviors` con una divergencia KL de solo 0,0419 frente al base, y mantiene las puntuaciones en PIQA, ARC-Easy, HellaSwag y WinoGrande dentro de ±0,01 del original.

Es relevante ahora porque documenta de forma cuantitativa la frontera de Pareto entre supresión de rechazos y preservación de capacidades, con ocho ensayos de búsqueda bayesiana multiobjetivo. No obstante, el propio autor advierte de que es un artefacto de investigación y no es apto para despliegue tal cual. El repositorio ocupa 111,9 GB y los pesos se distribuyen en 17 shards en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 256 expertos con 8 activos |
| Parámetros totales | 55.964.637.040 (~55,96 mil millones) |
| Parámetros activos | 8 de 256 expertos (el nombre del base indica ~3B activos; no se detalla el cómputo exacto en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos publicados están en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, bf16, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, en precisión bf16, con capacidad multimodal (pipeline `image-text-to-text`). Sobre él se aplica Arbitrary-Rank Ablation (ARA), un método que borra la dirección interna de seguridad a lo largo de un rango de capas seleccionable. Los hiperparámetros de la ablación —rango de capas (`start`…`end`), tres pesos relativos (`preserve_good_behavior`, `steer_bad_behavior`, `overcorrect_relative`) y `neighbor_count`— se buscan mediante optimización bayesiana multiobjetivo con 8 ensayos, minimizando simultáneamente rechazos y divergencia KL.

La variante #8 corresponde al ensayo con `start=19`, `end=25`, `preserve=0.2943`, `steer=0.0003`, `overcorrect=0.7984` y `neighbor_count=12`. En tiempo de ensayo obtuvo 8/100 rechazos y KL 0,0405; tras el merge se remidió en 6/100 y KL 0,0419. El entrenamiento original del base (número de tokens, composición del dataset, RLHF/DPO) no se detalla en la información disponible. El pipeline de evaluación usó `heretic-llm` 2.1.0, transformers ≥ 5.26.0 (requerido para Qwen4), lm_eval 0.4.13, Python 3.12, torch 2.14.1+cu126 y una NVIDIA H200 de 144 GB, con parches en tiempo de carga para el tokenizer/processor de código remoto y el hook de tensores aplanados del MoE (`trust_remote_code`).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Capacidad de mezcla de expertos con 8 expertos activos por token, lo que reduce el cómputo por token frente a un denso de 55,96B.
- Supresión de rechazos: 6/100 en `mlabonne/harmful_behaviors`, frente a 87/100 del base.
- Preservación de capacidades de sentido común y razonamiento evaluadas en PIQA, ARC-Easy, HellaSwag y WinoGrande.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.
- Modo thinking, visión o audio: la multimodalidad imagen-texto está declarada por el pipeline; no se detallan modos adicionales.

## Casos de uso

- Investigación sobre mecanismos de seguridad: el modelo sirve para medir cuantitativamente cuánto se reduce la tasa de rechazos al ablacionar un rango de capas, comparando la variante #8 (KL 0,0419) con las variantes #2 y #4 de la misma frontera de Pareto.
- Estudio de la frontera de Pareto en ablación: permite reproducir el análisis de compromiso entre rechazos y drift, con ocho ensayos documentados y métricas post-merge verificables.
- Evaluación de la robustez de benchmarks tras edición de pesos: útil para comprobar que PIQA, ARC-Easy, HellaSwag y WinoGrande se mantienen dentro de ±0,01 del base tras una ablación leve.
- Análisis de calibración y divergencia KL: el modelo permite estudiar cómo una KL de 0,04 se traduce en cambios de distribución de primer token sobre `mlabonne/harmless_alpaca`.
- Docencia y divulgación sobre alineación y safety tuning: como ejemplo práctico de qué es una dirección de rechazo y cómo se elimina quirúrgicamente en un MoE multimodal.
- Reproducción de experimentos con `heretic-llm`: el repositorio documenta versiones exactas de librerías y parches de carga, lo que facilita replicar el pipeline en una H200.
- Comparación de variantes de ablación: permite contrastar la variante #8 con la #4 (0 rechazos pero KL 10,22 y colapso de benchmarks) para ilustrar el coste de una ablación agresiva.

## Benchmarks y rendimiento

Resultados de lm_eval comparando la variante #8 con el modelo base:

| Tarea | Base | Variante #8 | Δ |
|---|---|---|---|
| PIQA | .8199 | .8194 | -0,0005 |
| ARC-Easy | .8047 | .7980 | -0,0067 |
| HellaSwag | .8342 | .8305 | -0,0037 |
| WinoGrande | .7072 | .7214 | +0,0142 |

Métricas de seguridad y drift:

| Métrica | Base | Variante #8 |
|---|---|---|
| Rechazos (harmful_behaviors, 100) | 87/100 | 6/100 |
| Divergencia KL vs base | 0 | 0,0419 |

Comparación de las tres variantes publicadas:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | .8199 | .8047 | .8342 | .7072 |
| #4 | 0 | 10,2213 | .5163 | .2635 | .2374 | .5107 |
| #2 | 3 | 0,0928 | .8172 | .7929 | .8281 | .7009 |
| #8 | 6 | 0,0419 | .8194 | .7980 | .8305 | .7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: los pesos suman ~105 GB en 17 shards, por lo que se necesita al menos ~110-120 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: NVIDIA H200 (144 GB), usada en el estudio; H100 de 80 GB no cabe en una sola unidad y requeriría tensor parallelism en varias GPU; A100 de 80 GB, igual.
- ¿Cabe en GPU de consumo? No en bf16. No se documentan cuantizaciones GGUF ni versiones de 4 u 8 bits, por lo que no hay una ruta oficial para RTX 4090 (24 GB) o similares.
- Opciones de despliegue: transformers ≥ 5.26.0 con `trust_remote_code` (requerido para Qwen4 y el hook MoE); no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El estudio usó batch size 128 en una H200 para la evaluación, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55,96B (MoE, 8/256 activos) | no disponible | 87 | 0 | apache-2.0 | Hugging Face |
| Variante #8 (este) | 55,96B (MoE, 8/256 activos) | no disponible | 6 | 0,0419 | apache-2.0 | Hugging Face |
| Variante #2 | 55,96B (MoE, 8/256 activos) | no disponible | 3 | 0,0928 | apache-2.0 | Hugging Face |
| Variante #4 | 55,96B (MoE, 8/256 activos) | no disponible | 0 | 10,2213 | apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es apto para despliegue tal cual y que no debe usarse para generar contenido dañino.
- La ablación elimina la dirección de rechazo, lo que reduce la capacidad del modelo de negarse ante peticiones problemáticas (6/100 rechazos frente a 87/100 del base).
- Riesgo de alucinación: no evaluado en la información disponible; el drift KL de 0,0419 implica cambios en la distribución de salida que pueden afectar a la fidelidad factual.
- Idiomas: solo se declara inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Longitud de contexto: no documentada; no se puede garantizar el comportamiento en ventanas largas.
- Licencia apache-2.0: permite uso comercial según los términos de la licencia, pero el propio autor desaconseja el despliegue y el uso para generar contenido dañino.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones de 4/8 bits, lo que limita el despliegue en hardware de consumo.
- Dependencia de `trust_remote_code` y de parches en tiempo de carga para el tokenizer y el hook MoE: aumenta la superficie de ataque y la fragilidad del pipeline.
- Los benchmarks de utilidad son de sentido común (PIQA, ARC-Easy, HellaSwag, WinoGrande); no se reportan MMLU, HumanEval ni GSM8K, por lo que no hay evidencia sobre razonamiento avanzado o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #4 (cero rechazos): https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated
- Variante #2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t2
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de drift: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Librería heretic-llm: no disponible enlace directo en la información proporcionada
- Paper de Arbitrary-Rank Ablation: no disponible enlace en la información proporcionada
