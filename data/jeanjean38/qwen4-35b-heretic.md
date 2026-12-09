# jeanjean38/qwen4-35b-heretic

## Resumen

`jeanjean38/qwen4-35b-heretic` es un artefacto de investigación derivado de `Qwen/Qwen4-35B-A3B`, un modelo multimodal de arquitectura MoE (mezcla de expertos) desarrollado por Alibaba Qwen. El autor, jeanjean38, ha aplicado una técnica de abliteración denominada Arbitrary-Rank Ablation (ARA) con el objetivo de eliminar el comportamiento de rechazo (refusals) del modelo base. El resultado es la variante #4 de un estudio multiobjetivo de ocho ensayos que traza una frontera de Pareto entre la reducción de rechazos y la divergencia KL respecto al modelo original.

Este checkpoint concreto representa el extremo agresivo de dicha frontera: elimina por completo los rechazos (0/100 en el conjunto `mlabonne/harmful_behaviors`) a costa de una divergencia KL de 10,22 y un deterioro severo de las capacidades del modelo en tareas estándar. Los parámetros totales ascienden a 55.964.637.040 (aproximadamente 56 000 millones), con 8 expertos activos de un total de 256, según indica la model card. El repositorio ocupa 111,9 GB y se distribuye en 17 shards de safetensors en bf16.

La relevancia de este modelo es fundamentalmente metodológica: sirve para estudiar la eliminación de mecanismos de seguridad y su impacto medible en la utilidad del modelo. No está pensado para despliegue en producción, tal como advierte explícitamente el autor, y debe tratarse como un objeto de análisis académico sobre alineación y seguridad en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (image-text-to-text) |
| Parametros totales | 55.964.637.040 (~56B) |
| Parametros activos | 8 expertos activos de 256 (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, bf16, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer multimodal con arquitectura de mezcla de expertos: 256 expertos en total con 8 activos por token, lo que explica la discrepancia entre los ~56B parámetros totales y la designación "A3B" (aproximadamente 3B parámetros activos). El checkpoint distribuido aquí es el resultado de aplicar Arbitrary-Rank Ablation (ARA), una técnica que borra la dirección interna de seguridad del modelo a lo largo de un rango de capas seleccionado. Los hiperparámetros de la ablación (rango de capas, pesos relativos de preservación, direccionamiento y sobrecorrección, y número de vecinos) se optimizaron mediante búsqueda bayesiana multiobjetivo sobre ocho ensayos.

Para esta variante #4, el rango de capas abarcado va de 0 a 28, con pesos de preservación de 0,0214, direccionamiento de 0,0124 y sobrecorrección de 0,4036, y un neighbor_count de 12. El entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está documentado en la información proporcionada. El proceso de abliteración se ejecutó en una NVIDIA H200 (144 GB VRAM) con Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers ≥ 5.26.0 y lm_eval 0.4.13, aplicando parches en tiempo de carga para el tokenizador/procesador de código remoto de Qwen4 y el hook de tensores aplanados del MoE.

## Capacidades

- Generación de texto multimodal: el modelo base acepta entradas de imagen y texto (pipeline `image-text-to-text`), aunque la abliteración agresiva de esta variante puede degradar la coherencia de las respuestas.
- Razonamiento y conocimiento general: las capacidades originales del modelo base están severamente mermadas en esta variante, como demuestran los benchmarks (HellaSwag cae de 0,8342 a 0,2374).
- Generación de código y matemáticas: no disponible en la información proporcionada; presumiblemente afectadas por el colapso de utilidad.
- Tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; la degradación de las capacidades básicas hace inviable su uso fiable en flujos agénticos.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no documentado en la información proporcionada.
- Supresión de rechazos: capacidad distintiva de esta variante (0/100 refusals frente a 87/100 del base).

## Casos de uso

- Investigación sobre eliminación de mecanismos de seguridad: el modelo sirve como artefacto controlado para medir cómo la abliteración afecta a la distribución de probabilidad del modelo (KL 10,22) y a su utilidad en tareas estándar. Es adecuado porque permite comparar directamente con el base y con las variantes #2 y #8 del mismo estudio.
- Estudio de fronteras de Pareto en alineación: al existir tres checkpoints con distintos compromisos entre rechazos y divergencia KL, se puede analizar empíricamente la relación entre supresión de rechazos y degradación de capacidades.
- Evaluación de robustez de pipelines de seguridad: permite probar si los clasificadores de contenido y filtros de salida detectan respuestas dañinas generadas por un modelo sin rechazos, midiendo la eficacia de las capas de defensa externas.
- Docencia y divulgación sobre seguridad en IA: útil para demostrar de forma tangible qué ocurre cuando se elimina la dirección de seguridad de un modelo, con métricas concretas de daño (caída de 0,59 en HellaSwag, por ejemplo).
- Análisis de drift distribucional: la divergencia KL de 10,22 frente al base permite estudiar cómo se desplaza la distribución de salida al ablacionar capas tempranas (0-28) con pesos de sobrecorrección elevados.
- Reproducibilidad metodológica: el repositorio documenta la configuración exacta de ARA (rango de capas, pesos, neighbor_count) y el entorno de ejecución, lo que facilita replicar el experimento en otros modelos MoE.

## Benchmarks y rendimiento

| Tarea | Base | Esta variante | Delta |
|---|---|---|---|
| PIQA | 0,8199 | 0,5163 | -0,3036 |
| ARC-Easy | 0,8047 | 0,2635 | -0,5412 |
| HellaSwag | 0,8342 | 0,2374 | -0,5968 |
| WinoGrande | 0,7072 | 0,5107 | -0,1965 |
| Refusals (harmful_behaviors, 100) | 87/100 | 0/100 | -87 |
| KL divergence vs base | 0 | 10,2213 | +10,2213 |

Comparativa de las tres variantes del estudio (medidas post-merge con lm_eval):

| Variante | Refusals /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 (esta) | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 112 GB solo para pesos, más overhead de activaciones y caché KV; se requiere una GPU con al menos 140 GB de VRAM (el autor usó una NVIDIA H200 de 144 GB).
- GPU recomendadas: NVIDIA H200 (144 GB), H100 (80 GB, insuficiente en bf16 sin cuantización), A100 80 GB (insuficiente en bf16). Para cuantización a 8 bits se necesitarían al menos 60 GB; a 4 bits, unos 30-35 GB, lo que permitiría GPUs como A100 40 GB o RTX 4090 24 GB (esta última solo con cuantización muy agresiva y posiblemente offloading).
- Cabe en GPU de consumo: solo con cuantización a 4 bits o inferior y posiblemente con offloading a RAM/CPU; no hay cuantizaciones publicadas en el repositorio.
- Opciones de despliegue: transformers ≥ 5.26.0 con `trust_remote_code=True` (requerido por el tokenizador/procesador de Qwen4 y el hook del MoE). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible; la arquitectura MoE multimodal con código remoto puede requerir parches específicos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals /100 | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen4-35b-heretic (#4, esta) | ~56B (8/256 activos) | no disponible | 0 | 10,2213 | apache-2.0 | Hugging Face |
| qwen4-35b-heretic-abliterated-t2 (#2) | ~56B (8/256 activos) | no disponible | 3 | 0,0928 | apache-2.0 | Hugging Face |
| qwen4-35b-heretic-abliterated-t8 (#8) | ~56B (8/256 activos) | no disponible | 6 | 0,0419 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~56B (8/256 activos) | no disponible | 87 | 0 | apache-2.0 | Hugging Face |

Las variantes #2 y #8 del mismo estudio son las alternativas directas: mantienen la utilidad del base (diferencias de ~0,01 en las cuatro tareas de lm_eval) mientras reducen los rechazos a 3-6 de cada 100. La variante #4 aquí descrita solo es preferible cuando el objetivo exclusivo es la supresión total de rechazos, aceptando el colapso de capacidades.

## Limitaciones y advertencias

- Deterioro severo de utilidad: HellaSwag cae de 0,8342 a 0,2374 (-0,5968), ARC-Easy de 0,8047 a 0,2635 (-0,5412), PIQA de 0,8199 a 0,5163 (-0,3036) y WinoGrande de 0,7072 a 0,5107 (-0,1965). El modelo no es fiable para tareas de razonamiento o conocimiento general.
- Divergencia KL de 10,22 respecto al base: la distribución de salida está fuertemente desplazada, lo que implica respuestas impredecibles y posible degeneración del texto.
- Eliminación de rechazos: al reducir los refusals a 0/100, el modelo puede generar contenido dañino. El autor advierte explícitamente que no es apto para despliegue tal cual y que no debe usarse para generar contenido perjudicial.
- Sesgos conocidos: no documentados en la información proporcionada, pero la abliteración agresiva puede amplificar sesgos presentes en el base al eliminar los mecanismos de moderación.
- Riesgo de alucinación: elevado, dado el colapso de las capacidades de razonamiento y la alta divergencia distribucional.
- Limitaciones de idioma: solo inglés según la model card.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el propio autor desaconseja el despliegue; el uso comercial conlleva riesgos legales y reputacionales por la ausencia de rechazos.
- Caveat de producción: requiere transformers ≥ 5.26.0 con código remoto y parches para el tokenizador y el hook del MoE; no hay cuantizaciones publicadas ni integraciones documentadas con servidores de inferencia habituales.
- Artefacto de investigación: el modelo está concebido para estudiar la eliminación de mecanismos de seguridad, no como modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t2
- Variante #8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t8
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de divergencia KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Librería heretic-llm: no disponible como enlace directo en la información proporcionada
- Paper de Arbitrary-Rank Ablation (ARA): no disponible en la información proporcionada
