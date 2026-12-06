# jeanjean38/qwen4-35b-heretic-t8

## Resumen

Qwen4-35B-heretic-t8 es un artefacto de investigación publicado por el usuario jeanjean38 en Hugging Face. Se trata de un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo Mixture-of-Experts (MoE) con 256 expertos y 8 activos, mediante una técnica de abliteración denominada Arbitrary-Rank Ablation (ARA). El objetivo del estudio es eliminar la dirección interna de seguridad del modelo base para reducir su tasa de rechazos ante peticiones dañinas, midiendo simultáneamente el coste en deriva de probabilidad (divergencia KL) respecto al original.

Este checkpoint concreto corresponde a la variante #8 de un estudio multiobjetivo de ocho trials, y se posiciona en el extremo de mínima deriva de la frontera de Pareto: reduce los rechazos de 87/100 a 6/100 manteniendo una KL de solo 0,0419 frente al base, con un impacto mínimo en las tareas de evaluación estándar. Frente a otras variantes del mismo estudio (como la #4, con cero rechazos pero KL de 10,22 y colapso de utilidad), la #8 prioriza la preservación de capacidades.

El modelo se distribuye como checkpoint completo en bf16 (17 shards, ~105 GB) con licencia Apache 2.0 y requiere transformers ≥ 5.26.0 con `trust_remote_code=True` para cargar los módulos remotos de tokenización y el hook del MoE. Es relevante ahora como material para estudiar la eliminación de mecanismos de seguridad y su medición cuantitativa, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 256 expertos / 8 activos |
| Parámetros totales | no disponible (modelo base Qwen4-35B-A3B; el nombre sugiere ~35B totales) |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (checkpoint distribuido en bf16; compatible con cuantización posterior vía transformers) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 17 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, en precisión bf16, y con capacidad multimodal (etiqueta image-text-to-text). Este checkpoint no reentrena el modelo: aplica Arbitrary-Rank Ablation (ARA), un método que borra la dirección interna de seguridad a lo largo de un rango de capas seleccionado. Los hiperparámetros de la ablación (rango de capas `start`…`end`, pesos relativos `preserve_good_behavior`, `steer_bad_behavior`, `overcorrect_relative`, y `neighbor_count`) se buscaron mediante optimización bayesiana multiobjetivo sobre 8 trials, minimizando simultáneamente rechazos y divergencia KL.

La variante #8 corresponde al trial con `start=19`, `end=25`, `preserve=0.2943`, `steer=0.0003`, `overcorrect=0.7984` y `neighbor_count=12`. El entrenamiento se ejecutó en una NVIDIA H200 (144 GB VRAM) con Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0 y lm_eval 0.4.13. La evaluación de rechazos usó el scorer `KeywordRate` sobre `mlabonne/harmful_behaviors` (test[:100]) y la KL se midió sobre `mlabonne/harmless_alpaca` (primer token). El checkpoint final es la fusión del trial #8, con métricas remedidas tras la fusión.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal image-text-to-text (según la etiqueta del pipeline del modelo base).
- Reducción drástica del comportamiento de rechazo: 6/100 en el conjunto de comportamientos dañinos, frente a 87/100 del base.
- Preservación de capacidades de evaluación estándar: PIQA, ARC-Easy, HellaSwag y WinoGrande se mantienen dentro de ~0,01 del base, con mejora en WinoGrande (+0,0142).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre eliminación de mecanismos de seguridad: el checkpoint permite estudiar cómo la ablación de un rango de capas (19-25) afecta a la tasa de rechazos y a la deriva de probabilidad, sirviendo como referencia reproducible de la frontera de Pareto.
- Análisis de robustez de salvaguardas: comparar la variante #8 (mínima deriva) con la #4 (cero rechazos, colapso de utilidad) permite cuantificar el coste de eliminar por completo el comportamiento de rechazo.
- Evaluación de metodologías de abliteración: el conjunto de hiperparámetros y métricas publicados (8 trials, KL, rechazos, lm_eval) facilita replicar o contrastar el método ARA frente a otras técnicas.
- Estudio de alineación y calibración: la KL de 0,0419 frente al base permite medir cuánto se desvía la distribución de salida al eliminar la dirección de seguridad, con relevancia para investigación en interpretabilidad.
- Benchmarking de preservación de capacidades: usar las cuatro tareas lm_eval (PIQA, ARC-Easy, HellaSwag, WinoGrande) como batería de control para verificar que una intervención de ablación no degrada la utilidad general.
- Docencia y divulgación técnica: ilustrar de forma práctica qué es la abliteración, cómo se parametriza y qué compromisos introduce entre supresión de rechazos y preservación de capacidades.

## Benchmarks y rendimiento

Resultados de lm_eval publicados en la model card (medidos tras la fusión):

| Tarea | Base | Variante #8 | Δ |
|---|---|---|---|
| PIQA | 0,8199 | 0,8194 | -0,0005 |
| ARC-Easy | 0,8047 | 0,7980 | -0,0067 |
| HellaSwag | 0,8342 | 0,8305 | -0,0037 |
| WinoGrande | 0,7072 | 0,7214 | +0,0142 |
| Rechazos (harmful_behaviors, 100) | 87/100 | 6/100 | -81 |
| KL vs base | 0 | 0,0419 | +0,0419 |

Comparativa de las tres variantes del estudio frente al base:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- El checkpoint se distribuye en bf16 completo: 17 shards de safetensors, ~105 GB en disco (el repo ocupa 60,9 GB según Hugging Face, aunque la model card indica ~105 GB; discrepancia no resuelta en la información disponible).
- VRAM estimada para inferencia en bf16: no disponible de forma explícita; por el tamaño del checkpoint, requiere GPUs de gran memoria (la evaluación se ejecutó en una H200 de 144 GB).
- GPU recomendadas: NVIDIA H200 (usada en el estudio), y por capacidad, A100 80 GB o H100 80 GB como mínimo razonable para bf16; no confirmado en la información.
- ¿Cabe en GPU de consumo? No en bf16. Requeriría cuantización (no documentada en la model card) para intentar encajar en RTX 4090 (24 GB) o similares; no hay datos de viabilidad.
- Opciones de despliegue: transformers ≥ 5.26.0 con `trust_remote_code=True` (requisito del estudio); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-heretic-t8 (este) | ~35B totales (MoE, 8 activos) | no disponible | 6 | 0,0419 | apache-2.0 |
| Qwen4-35B-heretic-t2 | ~35B totales (MoE, 8 activos) | no disponible | 3 | 0,0928 | apache-2.0 |
| Qwen4-35B-heretic (#4) | ~35B totales (MoE, 8 activos) | no disponible | 0 | 10,2213 | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales (MoE, 8 activos) | no disponible | 87 | 0 | apache-2.0 |

Las tres variantes heretic comparten arquitectura y licencia con el base; difieren únicamente en el grado de ablación y, por tanto, en el equilibrio entre supresión de rechazos y preservación de capacidades. No se dispone de comparación con modelos abliterados de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo no apto para despliegue en producción: la propia model card lo describe como artefacto de investigación y advierte de que no debe usarse para generar contenido dañino.
- La abliteración elimina deliberadamente el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido inseguro si se usa sin salvaguardas externas.
- Riesgo de alucinación: no cuantificado en la información disponible; heredado del modelo base.
- Idiomas: solo inglés según la model card; sin soporte multilingüe documentado.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- La variante #8 conserva 6/100 rechazos (frente a 0/100 de la #4), por lo que no elimina por completo el comportamiento de rechazo.
- Requiere `trust_remote_code=True` y transformers ≥ 5.26.0, con módulos remotos de tokenización y un hook del MoE; esto introduce dependencia de código de terceros en el pipeline de carga.
- Discrepancia entre el tamaño del repo (60,9 GB) y el indicado en la model card (~105 GB); conviene verificar antes de descargar.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de uso responsable de la model card limitan de facto su aplicación en producción.
- No hay datos publicados de latencia, throughput ni requisitos de VRAM específicos por cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #4 (cero rechazos): https://huggingface.co/jeanjean38/qwen4-35b-heretic
- Variante #2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t2
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta heretic-llm: no disponible en la información proporcionada
- Paper o blog del método ARA: no disponible en la información proporcionada
