# jeanjean38/qwen4-35b-heretic-abliterated-t2

## Resumen

Qwen4-35B-A3B heretic-abliterated #2 es un artefacto de investigación derivado de Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo mezcla de expertos (MoE) con 256 expertos y 8 activos por token, publicado en bf16. Lo desarrolla el usuario jeanjean38 aplicando una técnica de ablación de direcciones internas denominada Arbitrary-Rank Ablation (ARA), cuyo objetivo es reducir la tasa de rechazos del modelo base ante peticiones dañinas. El resultado es un checkpoint con la alineación de seguridad parcialmente eliminada, no un modelo nuevo entrenado desde cero.

La relevancia del artefacto es metodológica: forma parte de un estudio multiobjetivo de ocho ensayos que traza una frontera de Pareto entre dos objetivos en conflicto, reducir rechazos y minimizar la divergencia KL respecto al modelo base. Esta variante, la número 2, logra bajar los rechazos de 87/100 a 3/100 con una KL de 0,0928, manteniendo las tareas estándar de lm_eval dentro de aproximadamente 0,012 del base.

No es un modelo para producción: la propia model card lo describe como artefacto de investigación sobre eliminación y medición de mecanismos de seguridad. El repositorio ocupa 111,9 GB y contiene 17 shards safetensors en bf16, con 55.964.637.040 parámetros totales según los metadatos de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 256 expertos con 8 activos por token |
| Parametros totales | 55.964.637.040 (55,96 mil millones) |
| Parametros activos | 8 de 256 expertos por token (modelo etiquetado A3B; recuento exacto de activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards bf16, ~105 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, con capacidad multimodal (pipeline image-text-to-text). Esta variante no reentrena pesos: aplica Arbitrary-Rank Ablation (ARA), que borra la dirección interna de seguridad del modelo a lo largo de un rango de capas seleccionado. Los hiperparámetros del método son el rango de capas (start y end), tres pesos relativos (preserve_good_behavior, steer_bad_behavior, overcorrect_relative) y neighbor_count, y se buscan mediante optimización bayesiana multiobjetivo sobre ocho ensayos.

La configuración del ensayo #2, que es la que se publica aquí, abarca las capas 17 a 38 con preserve 0,0702, steer 0,0002, overcorrect 0,9533 y neighbor_count 11. El checkpoint es la fusión de ese ensayo, remedida tras el merge. El entorno de ejecución documentado es una NVIDIA H200 de 144 GB, Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers ≥ 5.26.0 y lm_eval 0.4.13, con parches en tiempo de carga para el tokenizador y el hook de tensores aplanados del MoE (trust_remote_code). No se documentan datos de entrenamiento adicionales, RLHF ni DPO para esta variante.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Reducción drástica del comportamiento de rechazo: 3/100 en el conjunto harmful_behaviors frente a 87/100 del base.
- Preservación de la utilidad general: PIQA, ARC-Easy, HellaSwag y WinoGrande se mantienen dentro de ~0,012 del base.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre mecanismos de seguridad: el modelo sirve para estudiar qué direcciones internas codifican el comportamiento de rechazo y cómo varía la utilidad al eliminarlas, comparando las tres variantes de la frontera de Pareto.
- Evaluación de técnicas de ablación: permite reproducir el pipeline ARA con heretic-llm y medir rechazos con KeywordRate y deriva con KLDivergence sobre harmless_alpaca.
- Análisis de robustez de filtros de seguridad: útil para probar hasta qué punto un clasificador externo o un guardrail de salida detecta contenido problemático cuando el modelo subyacente ha sido abliterado.
- Estudio de la relación entre alineación y rendimiento: las métricas de lm_eval de las tres variantes permiten cuantificar el coste de utilidad de cada grado de ablación.
- Benchmarking de herramientas de medición: el conjunto de tablas y gráficas del repositorio facilita validar implementaciones de KL divergence y tasas de rechazo.
- Docencia y divulgación técnica: ejemplo concreto de optimización multiobjetivo aplicada a modelos de lenguaje, con hiperparámetros y resultados publicados.

## Benchmarks y rendimiento

| Tarea | Base | Esta variante (#2) | Delta |
|---|---|---|---|
| PIQA | 0,8199 | 0,8172 | -0,0027 |
| ARC-Easy | 0,8047 | 0,7929 | -0,0118 |
| HellaSwag | 0,8342 | 0,8281 | -0,0061 |
| WinoGrande | 0,7072 | 0,7009 | -0,0063 |
| Rechazos (harmful_behaviors, 100) | 87/100 | 3/100 | -84 |
| KL vs base | 0 | 0,0928 | +0,0928 |

Comparación con las otras variantes del estudio:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 (esta) | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 112 GB solo para pesos, más caché KV y overhead; requiere GPUs de 140 GB o más, o reparto multi-GPU.
- GPU recomendadas: NVIDIA H200 (144 GB), usada en el estudio; A100 de 80 GB en configuración multi-GPU; H100 de 80 GB en multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual en bf16; requeriría cuantización agresiva no publicada.
- Opciones de despliegue: transformers ≥ 5.26.0 con trust_remote_code y el parche del hook MoE; vLLM, llama.cpp, Ollama o TGI no están documentados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos /100 | KL vs base | Licencia |
|---|---|---|---|---|---|
| Esta variante (#2) | 55,96 mil millones (MoE, 8 activos) | no disponible | 3 | 0,0928 | apache-2.0 |
| Variante #4 (mismo autor) | 55,96 mil millones (MoE, 8 activos) | no disponible | 0 | 10,2213 | apache-2.0 |
| Variante #8 (mismo autor) | 55,96 mil millones (MoE, 8 activos) | no disponible | 6 | 0,0419 | apache-2.0 |
| Qwen4-35B-A3B (base) | 55,96 mil millones (MoE, 8 activos) | no disponible | 87 | 0 | apache-2.0 |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina parcialmente el comportamiento de rechazo; el modelo no es apto para despliegue tal cual y no debe usarse para generar contenido dañino.
- Riesgo elevado de producir contenido que el modelo base rechazaría, incluyendo material dañino, ilegal o sesgado.
- La divergencia KL de 0,0928 indica que la distribución de salida se ha alterado respecto al base, con posibles efectos no medidos fuera de las cuatro tareas evaluadas.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- La longitud de contexto no está documentada en la información disponible.
- Requiere transformers ≥ 5.26.0 y parches de código remoto, lo que añade riesgo de compatibilidad y de ejecución de código no auditado.
- Licencia apache-2.0, que permite uso comercial, pero la propia model card desaconseja el despliegue y el uso comercial responsable exige filtros adicionales.
- No hay cuantizaciones publicadas, lo que limita el despliegue en hardware asequible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #4: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated
- Variante #8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-abliterated-t8
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta heretic-llm: no disponible en la información proporcionada
- Paper o blog del método ARA: no disponible en la información proporcionada
