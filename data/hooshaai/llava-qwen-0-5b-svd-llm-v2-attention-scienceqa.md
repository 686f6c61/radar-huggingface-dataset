# Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa

## Resumen

`llava-qwen-0.5b-svd-llm-v2-attention-scienceqa` es un checkpoint multimodal de tipo vision-lenguaje publicado por Hooshaai dentro de su "Attention Surgery Zoo", un banco de pruebas controlado que compara arquitecturas de atencion sobre un mismo modelo base. Se deriva de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM de 0,5B parametros con torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). La variante aplicada sustituye la atencion cuadratica por capas factorizadas via SVD (`SVDLLMV2Attention`) con buffers U, Sigma y V^H y adaptadores LoRA entrenables, en 18 de las 24 capas del decodificador.

El modelo no es un checkpoint de despliegue: el propio autor lo etiqueta como resultado negativo y artefacto de diagnostico. Bajo una destilacion offline capa a capa de corta duracion (120,2 s en una RTX 3090 de 24 GB, 274 pasos), la precision en el subconjunto con imagenes de ScienceQA (validacion) cae al 38,12 % frente al 63,75 % de referencia con atencion completa, una perdida de 25,63 puntos porcentuales. La perplejidad final es 3,04.

Su relevancia es metodologica: ilustra el coste de comprimir la atencion de un VLM pequeno con presupuesto de destilacion minimo y sirve como referencia reproducible frente a otras variantes del zoo. El artefacto serializado pesa 94,82 MB en safetensors FP16, un 94,4 % menos que el base en FP16 (1,66 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion SVD factorizada en 18/24 capas (`hybrid_3_1`) |
| Parametros totales | ~0,5B en el modelo base; el checkpoint guarda solo deltas quirurgicos de atencion (498 tensores, 94,82 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`) + `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo hereda la topologia LLaVA Interleave-Qwen-0.5B: un codificador visual SigLIP de 27 capas congelado, un proyector multimodal MLP de dos capas y un LM Qwen2 de 24 capas con 16 cabezas de atencion y dimension de cabeza 64. Sobre esa base, la "cirugia" reemplaza la atencion estandar por `SVDLLMV2Attention` en 18 de las 24 capas del decodificador, organizadas con un patron `hybrid_3_1` que conserva seis capas cuadraticas como anclas en los indices [3, 7, 11, 15, 19, 23]. Cada capa modificada expone buffers explicitos U, Sigma y V^H junto a adaptadores LoRA de recuperacion entrenables.

El entrenamiento consistio en destilacion offline capa a capa con 274 pasos repartidos en dos etapas (120 + 154), 120,2 segundos en total y un pico de 17.252 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB. Se entrenaron los self_attn de las 18 capas intervenidas y las layernorm del decodificador; permanecieron congelados la torre visual, el proyector, las embebidas, los MLP y las seis capas ancla. Los datos de evaluacion proceden de `derek-thomas/ScienceQA` (subconjunto de validacion con imagenes STEM). No se documenta el volumen de tokens de entrenamiento ni el detalle de la composicion del dataset mas alla de ScienceQA.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM con seleccion de respuesta de opcion multiple.
- Razonamiento multimodal basico sobre ScienceQA: interpretacion de diagramas y preguntas scientificas.
- Conversacion multi-turno segun la convencion de `llava-interleave` (existe `chat_template.json` en el repositorio).
- Soporte de tool calling: no disponible.
- Modo de razonamiento explicito o thinking: no disponible.
- Capacidades de audio o video: no disponibles.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion de compresion de atencion: usar este checkpoint como punto de comparacion (38,12 % de precision, PPL 3,04) frente a variantes de la misma familia en el Attention Surgery Zoo para cuantificar el impacto de SVD factorizado con presupuesto de destilacion corto.
- Auditoria de fallos de destilacion: analizar `surgical_manifest.json` y `training_metrics.json` para reconstruir la topologia intervenida y correlacionar la caida de 25,63 pp con el numero de pasos y el esquema `hybrid_3_1`.
- Reproduccion de experimentos de "attention surgery": cargar los 94,82 MB de deltas FP16 junto al modelo base para replicar la evaluacion de ScienceQA en laboratorio con una unica GPU de 24 GB.
- Evaluacion comparativa de arquitecturas de atencion: emplear el script de evaluacion sobre el subconjunto de ScienceQA con imagenes para medir consistencia entre variantes del zoo en igualdad de condiciones.
- Formacion tecnica: ilustrar en cursos de sistemas de ML los efectos de la factorizacion SVD aplicada a mecanismos de atencion sin reentrenamiento completo.
- Analisis de eficiencia de almacenamiento: documentar el ahorro de 1,57 GB (-94,4 %) respecto al base FP16 para estudios de almacenamiento de checkpoints quirurgicos, teniendo en cuenta que el resultado de calidad no es utilizable en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card. Todos los resultados figuran como no verificados externamente (`verified: false`).

| Metrica | Teacher baseline (`full_attention`) | Pre-KD (zero-shot) | Post-KD (final) | Delta post-KD vs. teacher |
|---|---|---|---|---|
| Accuracy ScienceQA (validacion, subconjunto con imagenes STEM) | 63,75 % | 37,50 % | 38,12 % | -25,63 pp (+0,62 pp vs. pre-KD) |
| Perplejidad ScienceQA (validacion) | 2,45 | 11,61 | 3,04 | -8,57 vs. pre-KD |

## Requisitos de hardware

- VRAM para inferencia: no se publica una cifra de inferencia; el entrenamiento uso 17.252 MB pico en una RTX 3090 de 24 GB. Como referencia, el modelo base `llava-interleave-qwen-0.5b-hf` pesa 1,66 GB en FP16.
- GPU recomendadas: la propia del entrenamiento (NVIDIA GeForce RTX 3090 24 GB). Un modelo de 0,5B en FP16 con torre SigLIP deberia caber en GPUs consumer de 8-12 GB, aunque no hay medicion publicada que lo confirme.
- Despliegue: `library_name: neuralops`; el checkpoint se distribuye como deltas quirurgicos (`attention_weights.safetensors` + `surgical_manifest.json`) y requiere reconstruccion sobre el modelo base. Soporte publicado en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (validacion) | Licencia | Estado |
|---|---|---|---|---|---|
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B | No disponible | 63,75 % (referencia de la model card) | MIT | Disponible como modelo base publico |
| Este checkpoint (`svd_llm_v2_attention`) | ~0,5B + 94,82 MB de deltas | No disponible | 38,12 % | MIT | Artefacto diagnosticado como resultado negativo |
| Otras variantes del Attention Surgery Zoo | ~0,5B | No disponible | Datos en el leaderboard del zoo | MIT (segun repositorio) | Comparables dentro del mismo banco de pruebas |

## Limitaciones y advertencias

- Rendimiento insuficiente para uso real: 38,12 % de precision frente al 63,75 % del modelo base, con una caida de 25,63 pp. El autor lo clasifica explicitamente como resultado negativo y artefacto de diagnostico, no como checkpoint desplegable.
- El checkpoint no es autocontenido: contiene solo deltas de atencion (18 capas + layernorms) y depende del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir pesos.
- Solo ingles; no hay evaluacion en otros idiomas.
- Riesgo de alucinacion elevado en tareas visuales y de ciencias dado el nivel de accuracy registrado.
- El dataset de evaluacion se limita al subconjunto de imagenes de ScienceQA; no se documentan otras capacidades ni benchmarks generales (MMLU, HumanEval, GSM8K) que caractericen el modelo.
- Destilacion muy corta (274 pasos, 120,2 s) y un solo preset de hiperparametros; no se prueba la robustez de la arquitectura SVD con presupuestos mayores.
- Licencia MIT, sin restricciones comerciales conocidas, pero el estado experimental y el rendimiento hacen desaconsejable su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-llm-v2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de la capa SVDLLMV2Attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_llm_v2_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
