# nchapman/Ternary-Bonsai-2.5-27B-warp34

## Resumen

Ternary-Bonsai-2.5-27B-warp34 es una repack cuantizada en 5 trits (formato ternario de base 3, `1,75 bpw`) del modelo multimodal prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit, desarrollado originalmente por PrismML. La cuantizacion la firma nchapman y esta pensada para su propio motor de inferencia warp34, orientado a GPUs de consumo con 8 GB o mas de VRAM. El modelo conserva el tronco de lenguaje ternario puro (`W1.58`), la torre de vision y la cabeza MTP (Multi-Token Prediction) para decodificacion especulativa.

El interes practico esta en el empaquetado: con 11.879.936.752 parametros reales segun safetensors, el repo ocupa 6,5 GB y la carga en VRAM se queda en unos 5,99 GiB gracias al empaquetado exacto en base 3. Segun el autor, es un 16% mas pequeno que un equivalente en 2 bits y mantiene paridad casi exacta con el modelo MLX original: 0,00319 de KL medio y 98,68% de coincidencia top-1, ademas de 0,9970 de coseno en vision.

Es relevante porque demuestra que un modelo de ~12.000 millones de parametros con vision y decodificacion especulativa integrada puede ejecutarse en tarjetas graficas de gama media-baja (RTX 3060, 4060, 5060). La licencia Apache 2.0 facilita el uso comercial, aunque el formato de pesos exige el runtime warp34, lo que limita la portabilidad fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tronco de lenguaje ternario `W1.58` + torre de vision + cabeza MTP para decodificacion especulativa) |
| Parametros totales | 11.879.936.752 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 trits (`1,75 bpw`, `PTQ1_0`), vision en `W4A16-HGPTQ` (4 bits), escalas de grupo en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, layout `weight_5trit` para warp34) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con tronco de lenguaje en ternario puro (`W1.58`), lo que significa que los pesos lineales se restringen a valores {-1, 0, +1} con escalas de grupo. Incluye una rotacion de Hadamard `H_1024` con signos preplegados, un `embed_tokens` y un `lm_head` tambien en 5 trits, una torre de vision calibrada a 4 bits y una cabeza MTP nativa que permite decodificacion especulativa dentro del propio modelo.

Esta repack aplica cuantizacion post-entrenamiento (`PTQ1_0`) sobre el checkpoint MLX de 2 bits de PrismML, reempaquetando los pesos en base 3 exacta (5 trits por valor). No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original paso por RLHF o DPO. La verificacion reportada por el autor incluye paridad de perdida (KL medio 0,00319, 98,68% top-1 frente al MLX original), coseno de vision de 0,9970 y una tasa de acierto de la cabeza MTP del 83,8% en codigo y 63,8% en prosa.

## Capacidades

- Generacion de texto conversacional multirrol.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento y codigo, con verificacion especifica de la cabeza MTP sobre codigo (83,8% top-1).
- Decodificacion especulativa nativa mediante la cabeza MTP integrada.
- Cuantizacion ternaria que preserva el comportamiento del modelo original con perdida minima.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: con 5,99 GiB de VRAM, el modelo cabe en una RTX 3060 de 8 GB o una RTX 4060, lo que permite montar un asistente multimodal local sin depender de la nube.
- Asistencia multimodal en el borde: al incluir torre de vision, puede procesar capturas de pantalla o fotografias junto con texto en entornos con recursos limitados, por ejemplo en estaciones de trabajo con una sola GPU.
- Generacion de codigo asistida en local: la cabeza MTP verificada al 83,8% top-1 en codigo sugiere un uso razonable como autocompletado o revisor de fragmentos en un IDE, con decodificacion especulativa para reducir latencia.
- Prototipado de agentes con vision: la combinacion de texto e imagen permite construir flujos de extraccion de datos de documentos o interfaces sin salir del equipo.
- Investigacion en cuantizacion ternaria: el repo sirve como referencia reproducible de un pipeline `PTQ1_0` con empaquetado base 3, util para estudiar el impacto de 1,75 bpw frente a 2 bits.
- Evaluacion de decodificacion especulativa: la MTP integrada permite medir ganancias de throughput en warp34 frente a decodificacion autoregresiva clasica.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 facilita integrarlo en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| KL medio vs. PrismML MLX | 0,00319 | Paridad de distribucion |
| Coincidencia top-1 vs. MLX | 98,68% | Paridad de prediccion |
| Coseno de vision | 0,9970 | Torre de vision |
| Top-1 cabeza MTP (codigo) | 83,8% | Verificacion MTP |
| Top-1 cabeza MTP (prosa) | 63,8% | Verificacion MTP |
| Tamano en disco | 6,43 GB | `1,75 bpw` |
| VRAM estimada | 5,99 GiB | Carga en warp34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,99 GiB para inferencia con el empaquetado de 5 trits; 6,43 GB en disco.
- GPU recomendadas por el autor: RTX 3060, RTX 4060 y RTX 5060 (8 GB o mas).
- Cabe en GPUs de consumo con 8 GB de VRAM; no se documenta soporte para GPUs con menos memoria.
- Opciones de despliegue: runtime warp34 (`warp34 serve`); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor afirma que el formato de 5 trits corre mas rapido que 2 bits en los kernels CUDA de warp34, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-warp34 | 11.879.936.752 | 5 trits (1,75 bpw) | no disponible | Apache 2.0 | warp34 |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | no disponible | 2 bits | no disponible | Apache 2.0 | MLX |
| nchapman/Ternary-Bonsai-2-9B-warp34 | no disponible | 5 trits (2,20 GiB) | no disponible | Apache 2.0 | warp34 |
| nchapman/Ternary-Bonsai-2-4B-warp34 | no disponible | 5 trits (1,23 GiB) | no disponible | Apache 2.0 | warp34 |

Las variantes de 2B, 4B y 9B de la misma serie permiten escalar segun la VRAM disponible; el modelo de 27B es el mayor de la familia documentada.

## Limitaciones y advertencias

- El formato de pesos `weight_5trit` esta disenado para warp34; fuera de ese runtime no hay garantia de carga con transformers estandar pese a la etiqueta de libreria.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento fuera de ingles; se desconoce la cobertura multilingue.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de fidelidad factual publicadas.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- La cuantizacion ternaria introduce degradacion aunque el autor reporte paridad alta; conviene validar en la tarea concreta antes de produccion.
- El numero de descargas (70) y la ausencia de likes indican una base de usuarios muy reducida; el soporte de la comunidad es limitado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia MLX deben verificarse por separado si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Ternary-Bonsai-2.5-27B-warp34
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Repo warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Variante 2B: https://huggingface.co/nchapman/Ternary-Bonsai-2-2B-warp34
- Variante 4B: https://huggingface.co/nchapman/Ternary-Bonsai-2-4B-warp34
- Variante 9B: https://huggingface.co/nchapman/Ternary-Bonsai-2-9B-warp34
