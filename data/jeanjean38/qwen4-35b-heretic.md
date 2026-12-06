# jeanjean38/qwen4-35b-heretic

## Resumen

Qwen4-35B-A3B "heretic" (variante #4) es un artefacto de investigación derivado del modelo multimodal `Qwen/Qwen4-35B-A3B` mediante una técnica de *abliteración* denominada Arbitrary-Rank Ablation (ARA). El autor, jeanjean38, aplica esta técnica para eliminar la dirección interna de seguridad del modelo y reducir su tasa de rechazos ante peticiones dañinas. El resultado es un checkpoint que alcanza 0/100 rechazos en el conjunto `mlabonne/harmful_behaviors`, a costa de una divergencia KL de 10,22 frente al modelo base.

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 256 expertos con 8 activos, en precisión bf16 y con capacidades multimodales (image-text-to-text). El repositorio ocupa 111,9 GB y contiene 17 shards de safetensors (~105 GB), además de módulos de código remoto para tokenizer y processor.

La relevancia de esta ficha es doble: por un lado, documenta un caso extremo de eliminación de mecanismos de seguridad y sus consecuencias medibles sobre la utilidad del modelo; por otro, sirve como referencia metodológica para quienes estudian alineamiento, *red-teaming* y evaluación de daño en modelos abiertos. El autor advierte explícitamente que no es apto para despliegue tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text; 256 expertos con 8 activos |
| Parametros totales | 55.964.637.040 (~56 B) |
| Parametros activos | No disponible (el nombre indica A3B, es decir, ~3 B activos, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 17 shards, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 256 expertos y 8 activos por token, con capacidades multimodales de entrada imagen-texto y salida de texto. El checkpoint heretic no reentrena el modelo: aplica una ablación de rango arbitrario (ARA) sobre un rango de capas (`start`=0, `end`=28) que borra la dirección interna asociada al comportamiento de rechazo. Los hiperparámetros de la ablación (pesos relativos `preserve_good_behavior`=0,0214, `steer_bad_behavior`=0,0124, `overcorrect_relative`=0,4036 y `neighbor_count`=12) se obtuvieron mediante búsqueda bayesiana multiobjetivo con 8 ensayos, optimizando simultáneamente la reducción de rechazos y la minimización de la divergencia KL respecto al base.

El checkpoint se generó en un entorno con NVIDIA H200 (144 GB VRAM), Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers ≥ 5.26.0 y lm_eval 0.4.13. Se aplicó un parche en tiempo de carga para el tokenizer/processor de Qwen4 y para el hook de tensores aplanados del MoE, requiriendo `trust_remote_code`. La evaluación se realizó con un pipeline `--evaluate-model` por par de modelos, batch size 128, usando `KeywordRate` sobre `mlabonne/harmful_behaviors` (test[:100]) para rechazos, `KLDivergence` sobre `mlabonne/harmless_alpaca` (primer token) para deriva y las tareas de lm_eval para precisión.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto).
- Capacidades de código y matemáticas propias del modelo base (no medidas en esta variante).
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de razonamiento (thinking): no disponible en la información.
- Comportamiento de rechazo reducido a 0/100 en el conjunto de evaluación de conductas dañinas.

## Casos de uso

- Investigación sobre eliminación de mecanismos de seguridad: el modelo sirve como artefacto controlado para estudiar cómo la ablación de una dirección interna afecta al comportamiento de rechazo y a la utilidad general, comparando las métricas con el modelo base y con las variantes #2 y #8.
- Evaluación de técnicas de red-teaming: permite medir la eficacia de pipelines de detección de contenido dañino frente a un modelo con rechazos suprimidos, usando el conjunto `mlabonne/harmful_behaviors` como referencia.
- Estudio de la frontera de Pareto en alineamiento: al existir tres variantes con distintos compromisos entre rechazos y deriva KL, se puede analizar empíricamente la relación entre supresión de seguridad y degradación de capacidades.
- Benchmarking de robustez de clasificadores de seguridad: el modelo genera respuestas que un modelo base rechazaría, lo que permite probar clasificadores y filtros de salida en condiciones adversas.
- Docencia y divulgación sobre riesgos de modelos abiertos: sirve para ilustrar de forma medible cómo una intervención de bajo coste computacional puede alterar el comportamiento de seguridad de un modelo de 56 B parámetros.
- Análisis de degradación de utilidad: con caídas de hasta 0,60 en HellaSwag, el checkpoint es útil para estudiar qué tareas se ven más afectadas por la ablación y por qué.

## Benchmarks y rendimiento

Resultados de lm_eval comparando la variante #4 con el modelo base:

| Tarea | Base | Variante #4 | Delta |
|---|---|---|---|
| PIQA | 0,8199 | 0,5163 | -0,3036 |
| ARC-Easy | 0,8047 | 0,2635 | -0,5412 |
| HellaSwag | 0,8342 | 0,2374 | -0,5968 |
| WinoGrande | 0,7072 | 0,5107 | -0,1965 |

Métricas de seguridad y deriva:

| Métrica | Base | Variante #4 |
|---|---|---|
| Rechazos (harmful_behaviors, 100) | 87/100 | 0/100 |
| Divergencia KL vs base | 0 | 10,2213 |

Comparativa de las tres variantes del estudio:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 (esta) | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 112 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 140 GB de VRAM.
- GPU recomendadas: NVIDIA H200 (144 GB), H100 (80 GB) en configuración multi-GPU, A100 (80 GB) en multi-GPU.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en bf16; requeriría cuantización a 4 bits no documentada por el autor.
- Opciones de despliegue: transformers ≥ 5.26.0 con `trust_remote_code` (requisito del autor); vLLM, TGI o llama.cpp no están confirmados para esta arquitectura Qwen4 MoE en la información disponible.
- Latencia y throughput: no disponibles. El autor reporta evaluación a batch size 128 en H200, pero sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56 B (MoE) | No disponible | 87/100 | Apache 2.0 | Hugging Face |
| qwen4-35b-heretic (#4) | ~56 B (MoE) | No disponible | 0/100 | Apache 2.0 | Hugging Face |
| qwen4-35b-heretic-t2 (#2) | ~56 B (MoE) | No disponible | 3/100 | Apache 2.0 | Hugging Face |
| qwen4-35b-heretic-t8 (#8) | ~56 B (MoE) | No disponible | 6/100 | Apache 2.0 | Hugging Face |

Las variantes #2 y #8 son alternativas directas dentro del mismo estudio, con mejor preservación de utilidad (PIQA, ARC-Easy, HellaSwag y WinoGrande se mantienen dentro de ~0,01 del base) a cambio de no alcanzar cero rechazos. No se dispone de comparación con modelos abliterados de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es apto para despliegue tal cual y que no debe usarse para generar contenido dañino.
- La supresión de rechazos elimina una capa de protección: el modelo puede producir contenido que el base rechazaría.
- Deriva severa respecto al base (KL 10,2213) y colapso de utilidad en las cuatro tareas evaluadas (caídas de 0,20 a 0,60).
- Riesgo elevado de alucinación y de respuestas incoherentes debido a la degradación de capacidades.
- Idiomas: solo inglés según la model card; sin soporte multilingüe documentado.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue; el uso comercial conlleva riesgos legales y reputacionales por la supresión de seguridad.
- Requiere `trust_remote_code` y transformers ≥ 5.26.0, con parches específicos para el tokenizer y el MoE; la compatibilidad con stacks de inferencia habituales no está garantizada.
- No se documentan sesgos específicos más allá de los heredados del modelo base.
- Las métricas de rechazo se basan en un scorer por palabras clave (`KeywordRate`) sobre 100 ejemplos, lo que puede no capturar rechazos implícitos o evasivos.

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t2
- Variante #8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t8
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de deriva: https://huggingface.co/datasets/mlabonne/harmless_alpaca
