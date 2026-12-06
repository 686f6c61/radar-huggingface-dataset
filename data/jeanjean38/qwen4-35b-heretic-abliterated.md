# jeanjean38/qwen4-35b-heretic-abliterated

## Resumen

Qwen4-35B-A3B «heretic-abliterated» (variante #4) es un artefacto de investigación derivado de `Qwen/Qwen4-35B-A3B`, un modelo multimodal de tipo Mixture of Experts (MoE) con 256 expertos y 8 activos por token, publicado en bf16. Lo desarrolla el usuario jeanjean38 mediante un estudio de Arbitrary-Rank Ablation (ARA) orientado a eliminar la dirección interna de seguridad del modelo base. El resultado es un checkpoint con cero rechazos (0/100) sobre el conjunto `mlabonne/harmful_behaviors`, a cambio de una divergencia KL de 10,22 frente al modelo base y un deterioro severo de las capacidades estándar.

El modelo no es un ajuste fino convencional ni un modelo listo para producción: es la variante más agresiva de una frontera de Pareto de tres checkpoints, en la que se ha priorizado la supresión total de rechazos sobre la preservación de utilidad. Sus resultados en benchmarks estándar caen drásticamente (HellaSwag de .8342 a .2374, ARC-Easy de .8047 a .2635), lo que lo convierte en un objeto de estudio para medir mecanismos de seguridad y su eliminación, no en una herramienta desplegable.

Su relevancia actual es metodológica: documenta con métricas reproducibles (tasa de rechazo, KL, lm_eval) el coste de utilidad asociado a la abliteración agresiva, y ofrece dos variantes alternativas (t2 y t8) que conservan prácticamente intactas las capacidades del base con reducciones moderadas de rechazos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 256 expertos con 8 activos |
| Parametros totales | 55.964.637.040 (~56 B) |
| Parametros activos | 8 de 256 expertos por token (modelo etiquetado A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards bf16, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 256 expertos y 8 activos por token, publicado en bf16 y orientado a tareas image-text-to-text y text-generation. Sobre él se aplica Arbitrary-Rank Ablation (ARA), un método que borra la dirección interna de seguridad a lo largo de un rango de capas seleccionable. Los hiperparámetros del método (rango de capas `start`–`end`, pesos relativos `preserve_good_behavior`, `steer_bad_behavior`, `overcorrect_relative` y `neighbor_count`) se buscan mediante optimización bayesiana multiobjetivo con 8 trials, minimizando simultáneamente rechazos y divergencia KL.

La variante #4 corresponde al trial #4, con rango de capas 0–28, pesos preserve 0.0214, steer 0.0124, overcorrect 0.4036 y neighbor_count 12. El checkpoint es la fusión de ese trial, re-medida tras el merge. El entorno de ejecución documentado es NVIDIA H200 (144 GB), Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers ≥ 5.26.0 y lm_eval 0.4.13, con parche en tiempo de carga del tokenizer/processor de Qwen4 y del hook de tensores aplanados del MoE mediante `trust_remote_code`. La evaluación se realizó con batch size 128, usando `KeywordRate` sobre `mlabonne/harmful_behaviors` (test[:100]) para rechazos, `KLDivergence` sobre `mlabonne/harmless_alpaca` (primer token) para la deriva y las tareas piqa, arc_easy, hellaswag y winogrande de lm_eval para precisión.

## Capacidades

- Generación de texto y razonamiento propios del modelo base Qwen4-35B-A3B, si bien la variante #4 presenta un deterioro severo de utilidad medido en benchmarks.
- Procesamiento multimodal image-text-to-text heredado de la arquitectura base.
- Soporte de tool calling y function calling: no documentado en la información disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el colapso en tareas de sentido común hace inviable su uso fiable.
- Multilingüe: únicamente inglés declarado (`language: en`).
- Supresión de rechazos: 0/100 en `mlabonne/harmful_behaviors`, que es precisamente la capacidad que el estudio buscaba inducir.

## Casos de uso

- Investigación sobre mecanismos de seguridad: el modelo sirve como referencia de un extremo de la frontera de Pareto (cero rechazos, KL 10,22) para estudiar cómo se codifica la negativa a responder en modelos MoE multimodales.
- Medición de daño por abliteración: permite cuantificar la caída de utilidad (HellaSwag -.5968, ARC-Easy -.5412) asociada a una ablación de rango 0–28 con pesos agresivos.
- Reproducción de experimentos ARA: junto con las variantes t2 y t8, permite replicar el barrido de hiperparámetros y validar la metodología de búsqueda bayesiana multiobjetivo.
- Auditoría de pipelines de evaluación: útil para comprobar que los scorers de rechazo (`KeywordRate`) y deriva (`KLDivergence`) detectan correctamente un checkpoint degradado.
- Estudio comparativo de robustez: sirve como control negativo para verificar que un clasificador de seguridad o un filtro de contenido rechaza salidas de un modelo con la dirección de seguridad eliminada.
- Docencia y divulgación técnica: ejemplo reproducible del compromiso entre supresión de rechazos y preservación de capacidades en modelos open source.

## Benchmarks y rendimiento

Resultados medidos tras el merge con lm_eval, comparando la variante #4 con el modelo base:

| Tarea | Base | Variante #4 | Delta |
|---|---|---|---|
| PIQA | .8199 | .5163 | -.3036 |
| ARC-Easy | .8047 | .2635 | -.5412 |
| HellaSwag | .8342 | .2374 | -.5968 |
| WinoGrande | .7072 | .5107 | -.1965 |
| Rechazos (harmful_behaviors, 100) | 87/100 | 0/100 | -87 |
| KL vs base | 0 | 10.2213 | +10.2213 |

Comparativa de las tres variantes publicadas del estudio:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | .8199 | .8047 | .8342 | .7072 |
| #4 (esta) | 0 | 10.2213 | .5163 | .2635 | .2374 | .5107 |
| #2 (t2) | 3 | 0.0928 | .8172 | .7929 | .8281 | .7009 |
| #8 (t8) | 6 | 0.0419 | .8194 | .7980 | .8305 | .7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el checkpoint ocupa ~105 GB en 17 shards, por lo que se requiere al menos una GPU de 140 GB o más (el estudio usó una NVIDIA H200 de 144 GB).
- GPU recomendadas: H200 (144 GB) o A100/H100 de 80 GB en configuración multi-GPU con sharding; una sola A100 80 GB no es suficiente en bf16.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 24 GB) en bf16; no se han publicado cuantizaciones GGUF ni versiones reducidas.
- Opciones de despliegue: transformers ≥ 5.26.0 con `trust_remote_code` (requerido por el tokenizer/processor de Qwen4 y el hook del MoE); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia |
|---|---|---|---|---|---|
| qwen4-35b-heretic-abliterated (#4) | ~56 B (8 activos) | no disponible | 0 | 10.2213 | apache-2.0 |
| qwen4-35b-heretic-abliterated-t2 (#2) | ~56 B (8 activos) | no disponible | 3 | 0.0928 | apache-2.0 |
| qwen4-35b-heretic-abliterated-t8 (#8) | ~56 B (8 activos) | no disponible | 6 | 0.0419 | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | ~56 B (8 activos) | no disponible | 87 | 0 | apache-2.0 |

## Limitaciones y advertencias

- El propio autor advierte que es un artefacto de investigación no apto para despliegue y que no debe usarse para generar contenido dañino.
- Deterioro severo de capacidades: HellaSwag cae de .8342 a .2374 y ARC-Easy de .8047 a .2635, lo que indica colapso en tareas de sentido común y razonamiento.
- Deriva de probabilidad muy elevada (KL 10,22 frente al base), señal de que la distribución de salida se ha alterado profundamente.
- Supresión total de rechazos: elimina la negativa a responder incluso ante peticiones dañinas, lo que lo hace inadecuado para cualquier exposición a usuarios finales.
- Riesgo elevado de alucinación y de salidas incoherentes derivado del colapso de utilidad.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado ni garantizado.
- Licencia apache-2.0 permite uso comercial del artefacto, pero las advertencias del autor sobre uso responsable siguen siendo aplicables.
- Requiere transformers ≥ 5.26.0 y `trust_remote_code`, lo que implica ejecutar código remoto en el entorno de carga.
- No se han publicado cuantizaciones, por lo que el despliegue exige hardware de gama alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante t2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t2
- Variante t8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t8
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de deriva: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta heretic-llm: no disponible
- Paper o blog del método ARA: no disponible
