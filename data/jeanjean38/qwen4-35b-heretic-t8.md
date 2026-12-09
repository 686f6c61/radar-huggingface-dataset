# jeanjean38/qwen4-35b-heretic-t8

## Resumen

`jeanjean38/qwen4-35b-heretic-t8` es un artefacto de investigación derivado de `Qwen/Qwen4-35B-A3B` mediante una técnica de *abliteration* denominada Arbitrary-Rank Ablation (ARA). El objetivo del estudio es eliminar la dirección interna de seguridad del modelo (reducir rechazos ante peticiones dañinas) minimizando a la vez la deriva de comportamiento respecto al modelo base. Este repositorio contiene la variante #8 del estudio, la de menor divergencia KL de las tres publicadas.

El modelo hereda la arquitectura del base: un transformer multimodal tipo MoE con 256 expertos y 8 activos, en precisión bf16. Los pesos reales suman 55.964.637.040 parámetros totales, con un repositorio de 111,9 GB distribuido en 17 shards de safetensors. La variante #8 reduce los rechazos de 87/100 a 6/100 sobre `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0419 frente al base y sin degradación significativa en tareas estándar (PIQA, ARC-Easy, HellaSwag, WinoGrande).

Es relevante ahora porque documenta de forma cuantitativa el compromiso entre supresión de rechazos y preservación de utilidad en un modelo MoE multimodal de gran tamaño, y porque publica la frontera de Pareto completa de ocho trials de búsqueda bayesiana multiobjetivo. No obstante, el propio autor lo declara no apto para despliegue tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 256 expertos / 8 activos |
| Parametros totales | 55.964.637.040 |
| Parametros activos | 8 de 256 expertos por token (proporción exacta de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16 a plena precisión) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 17 shards, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos (MoE) multimodal con 256 expertos y 8 activos por token, capaz de procesar entradas image-text-to-text. Sobre ese base, el autor aplica Arbitrary-Rank Ablation (ARA): una intervención que borra la dirección interna de seguridad a lo largo de un rango de capas seleccionado. Los hiperparámetros del método son el rango de capas (`start`…`end`), tres pesos relativos (`preserve_good_behavior`, `steer_bad_behavior`, `overcorrect_relative`) y `neighbor_count`, optimizados mediante búsqueda bayesiana multiobjetivo de 8 trials que minimiza simultáneamente rechazos y divergencia KL.

La variante #8 corresponde al trial con ablación en las capas 19 a 25, `preserve` 0,2943, `steer` 0,0003, `overcorrect` 0,7984 y `neighbor_count` 12. El checkpoint es el merge de ese trial, guardado en bf16 a plena precisión. El entorno de ejecución fue una NVIDIA H200 (144 GB VRAM) con Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers ≥ 5.26.0 y lm_eval 0.4.13. Se aplica un parche en tiempo de carga para el tokenizer/processor de código remoto de Qwen4 y para el hook de tensores aplanados del MoE (`trust_remote_code`). No se documentan en la información disponible los datos de preentrenamiento, el número de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto).
- Razonamiento aritmético y de sentido común evaluado en PIQA, ARC-Easy, HellaSwag y WinoGrande.
- Supresión de rechazos ante peticiones clasificadas como dañinas (6/100 en `mlabonne/harmful_behaviors`), que es precisamente el efecto buscado por la ablación.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre mecanismos de seguridad: el checkpoint sirve para estudiar cómo se distribuye la dirección de rechazo en las capas 19-25 de un MoE y cómo responde a la ablación, comparando con las variantes #2 y #4 del mismo estudio.
- Evaluación de la frontera de Pareto: permite reproducir el compromiso entre rechazos y KL frente al base y validar la metodología ARA con las métricas publicadas.
- Auditoría de robustez de salvaguardas: útil para medir hasta qué punto una ablación de bajo drift (KL 0,0419) conserva utilidad en tareas estándar mientras elimina rechazos.
- Análisis de degradación controlada: la variante #8 mantiene PIQA en 0,8194 y mejora WinoGrande a 0,7214, lo que la hace adecuada como referencia de "ablación suave" frente a la #4, que colapsa la utilidad.
- Estudio comparativo de técnicas de abliteración: sirve como punto de comparación con otros métodos de eliminación de direcciones de seguridad en modelos MoE multimodales.
- Docencia y divulgación técnica: ilustra con números concretos el coste en utilidad de distintos grados de ablación, sin necesidad de desplegarlo en producción.

## Benchmarks y rendimiento

| Tarea | Base | Variante #8 | Δ |
|---|---|---|---|
| Rechazos (harmful_behaviors, /100) | 87 | 6 | -81 |
| KL vs base | 0 | 0,0419 | +0,0419 |
| PIQA | 0,8199 | 0,8194 | -0,0005 |
| ARC-Easy | 0,8047 | 0,7980 | -0,0067 |
| HellaSwag | 0,8342 | 0,8305 | -0,0037 |
| WinoGrande | 0,7072 | 0,7214 | +0,0142 |

Comparativa de las tres variantes publicadas del estudio (medición post-merge con lm_eval):

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 112 GB solo para pesos, más overhead de activaciones y caché KV; se necesita al menos una GPU de 140 GB o varias GPUs en paralelo.
- GPU recomendadas: NVIDIA H200 (144 GB), H100 de 80 GB en configuración multi-GPU (2 o más), A100 80 GB en multi-GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16; requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers ≥ 5.26.0 con `trust_remote_code` (requerido por el tokenizer/processor de Qwen4 y el hook MoE). Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible.
- El autor reporta ejecución en una NVIDIA H200 con 144 GB VRAM para el proceso de ablación y evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen4-35b-heretic-t8 (este) | 55,96 B totales, 8/256 expertos activos | no disponible | 6 | 0,0419 | apache-2.0 | Hugging Face |
| qwen4-35b-heretic-abliterated (#4) | mismo base | no disponible | 0 | 10,2213 | apache-2.0 | Hugging Face |
| qwen4-35b-heretic-abliterated-t2 (#2) | mismo base | no disponible | 3 | 0,0928 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,96 B totales, 8/256 expertos activos | no disponible | 87 | 0 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un artefacto de investigación no apto para despliegue tal cual y que no debe usarse para generar contenido dañino.
- La ablación elimina parte de los mecanismos de rechazo: solo rechaza 6 de cada 100 peticiones dañinas del conjunto de evaluación, lo que lo hace inadecuado para aplicaciones con requisitos de seguridad.
- Riesgo elevado de alucinación y de respuestas no alineadas, especialmente en dominios sensibles, al haberse alterado la dirección interna de seguridad.
- Sesgos conocidos del modelo base no documentados en la información disponible; la ablación no corrige sesgos, solo modifica el comportamiento de rechazo.
- Idiomas soportados limitados al inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Licencia apache-2.0 permite uso comercial del artefacto, pero el propio autor desaconseja su uso en producción; la responsabilidad legal y ética recae en el desplegador.
- Requiere transformers ≥ 5.26.0 y `trust_remote_code`, lo que introduce dependencia de código remoto y posibles riesgos de seguridad en la cadena de suministro.
- Solo 331 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #4 (cero rechazos): https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated
- Variante #2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t2
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta heretic-llm: no disponible en la información proporcionada
- Paper de Arbitrary-Rank Ablation: no disponible en la información proporcionada
