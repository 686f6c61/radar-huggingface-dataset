# Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-30B-W8A8-INT8-H512 es una cuantización W8A8 en INT8 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Beling86 en Hugging Face. Se trata de un artefacto derivado (no un modelo entrenado desde cero) cuyo objetivo es reducir el coste de memoria y de cómputo del modelo original manteniendo al máximo la fidelidad de las salidas frente al maestro en BF16. El autor declara que el pipeline es solo texto y que mantiene todas las "protecciones" en BF16 (embeddings, normas, `lm_head` y sandwich norms).

La propuesta técnica combina cuantización W8A8 con GPTQ secuencial mediante Cholesky en Triton, una transformación ortogonal por bloques de Hadamard de tamaño 512 (`H_512`) y `compressed-tensors` como formato de artefacto, con `W8A16` Marlin aplicado a `o_proj` y `down_proj`. El repositorio ocupa 58,5 GB, lo que es coherente con un modelo de tamaño nominal 30B cuantizado a 8 bits junto con los tensores protegidos en BF16.

La relevancia práctica es inmediata: el autor publica métricas de divergencia KL sobre vocabulario completo frente al maestro BF16, con una caída sustancial respecto a la cuantización previa SmoothQuant W8A8 (KL medio de 0,008228 frente a 0,021114; acuerdo top-1 del 98,33 % frente al 96,99 %). Esto hace del modelo un candidato razonable para despliegue en vLLM sobre GPUs sm80 o superiores cuando no se puede servir el BF16 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (arquitectura del modelo base; detalles internos no disponibles) |
| Parametros totales | 30B nominales segun el nombre del modelo base (recuento verificado no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 con `compressed-tensors`, GPTQ secuencial (Triton Cholesky), Hadamard ortogonal por bloques `H_512`, `W8A16` Marlin en `o_proj` y `down_proj`; capas protegidas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` más allá de la etiqueta de arquitectura `muse_glimmer` y del tamaño nominal de 30B parámetros. La model card no documenta tipo de atención, número de capas, dimensión oculta, datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se indica si el modelo base es denso o de mezcla de expertos.

La innovación documentada corresponde únicamente al proceso de cuantización. El autor aplica una transformación ortogonal de Hadamard por bloques de tamaño 512 antes de la cuantización, combinada con GPTQ secuencial resuelto mediante Cholesky en Triton, y congelación de calibración con `compressed-tensors`. Las capas sensibles a la degradación (`embed_tokens`, normas, `lm_head`, sandwich norms) se mantienen en BF16, y `o_proj` y `down_proj` reciben un tratamiento W8A16 con kernels Marlin. El objetivo declarado es compatible con GPUs sm80 (Ampere) y con despliegue mediante vLLM. El proceso se validó midiendo divergencia KL sobre vocabulario completo frente al maestro BF16 con 24 muestras de 1024 tokens y 4 muestras de 4096 tokens.

## Capacidades

- Generación de texto en pipeline solo texto; el autor no documenta capacidades multimodales para este artefacto.
- Razonamiento y matemáticas: no evaluados de forma específica en la información disponible; las métricas publicadas son de fidelidad respecto al maestro, no de rendimiento en tareas.
- Generación de código: no documentada como capacidad verificada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card no indica idiomas.
- Capacidades especiales: no se documentan modos de pensamiento ni vision/audio. La model card no menciona etiquetas think.

## Casos de uso

- Servicio de inferencia en vLLM sobre sm80: el artefacto está diseñado explícitamente para desplegarse con vLLM y kernels compatibles con Ampere, reduciendo la huella de memoria respecto al BF16 con una pérdida de fidelidad acotada (KL medio 0,008228).
- Sustitución de servidores BF16 cuando la VRAM es limitada: en entornos donde el modelo BF16 de 30B no cabe o deja poco margen para el KV cache, la versión W8A8 libera aproximadamente la mitad del espacio de pesos y permite mayores longitudes de contexto efectivas en la misma GPU.
- Investigación sobre cuantización: el propio repositorio sirve como referencia reproducible de una técnica (Hadamard `H_512` + GPTQ Cholesky en Triton) y de su protocolo de evaluación de divergencia KL sobre vocabulario completo.
- Validación de pipelines de cuantización en CI: las métricas publicadas (KL medio, mediana, P99, P99.9 y acuerdo top-1) permiten construir umbrales de regresión para futuras cuantizaciones del mismo modelo base.
- Despliegue en clusters con GPUs A100 o L40S: el formato `compressed-tensors` y el tratamiento W8A16 Marlin de `o_proj` y `down_proj` están pensados para aprovechar tensores de Ampere y posteriores en producción.
- Evaluación comparativa de métodos de calibración: sirve para contrastar metodologías como SmoothQuant W8A8 frente a la combinación Hadamard + GPTQ aquí utilizada, con datos concretos de PPL (7,184 → 7,174) y KL.

## Benchmarks y rendimiento

| Metrica | SmoothQuant W8A8 previo | H_512 + GPTQ W8A8 |
|---|---:|---:|
| Divergencia KL media (±SEM) | 0,021114 ± 0,001005 | 0,008228 ± 0,000629 |
| Divergencia KL mediana | 0,001014 | 0,000278 |
| P99 / P99.9 | 0,3691 / 3,2363 | 0,0876 / 1,4063 |
| Acuerdo top-1 | 96,99 % | 98,33 % |
| PPL (BF16 → cuantizado) | 7,184 → 7,181 | 7,184 → 7,174 |

Las métricas corresponden a divergencia KL sobre vocabulario completo frente al maestro BF16, evaluada con 24 muestras de 1024 tokens y 4 muestras de 4096 tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 58,5 GB, coherente con un modelo de 30B en 8 bits más las capas protegidas en BF16; el recuento de parámetros no está verificado.
- VRAM estimada para inferencia: no disponible como dato oficial; por la huella del repositorio cabe esperar una necesidad de memoria del orden de la decena de GB en pesos, a lo que se suma el KV cache.
- GPU recomendadas: la model card indica compatibilidad con sm80 (Ampere), lo que incluye A100 y GPUs de la serie 30; también se apunta a vLLM con kernels Marlin, presentes en Ampere y generaciones posteriores (A100, L40S, H100).
- Cabe en consumer GPU: no disponible; la información proporcionada no detalla el soporte en RTX 3090 o 4090.
- Opciones de despliegue: vLLM con `compressed-tensors`; el autor no documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W8A8-INT8 (este) | 30B nominales | no disponible | KL media 0,008228; top-1 98,33 % | other | Hugging Face (69 descargas) |
| Muse-Glimmer-1.5-30B (BF16, maestro) | 30B nominales | no disponible | Referencia (PPL 7,184) | other | Hugging Face |
| SmoothQuant W8A8 del mismo base | 30B nominales | no disponible | KL media 0,021114; top-1 96,99 % | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría fuera de las variantes del propio modelo base.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo nuevo, sino una cuantización; hereda íntegramente las limitaciones del modelo base, cuyas características no están documentadas en la información disponible.
- Licencia "other": no se especifican los términos de uso comercial ni las restricciones asociadas; es necesario consultar la licencia del modelo base antes de usarlo en producción.
- Riesgo de alucinación: no evaluado en la model card; la cuantización preserva la fidelidad al maestro (KL mediana 0,000278) pero no elimina los errores intrínsecos del modelo.
- Idiomas soportados: no disponibles; no hay garantías documentadas de rendimiento multilingüe.
- Longitud de contexto: no disponible; las pruebas de calibración llegan a 4096 tokens, lo que no implica que el modelo base tenga esa ventana ni más.
- Las métricas de fidelidad se han obtenido con 28 muestras (24 de 1024 tokens y 4 de 4096); son cifras orientativas y no constituyen una evaluación exhaustiva de tareas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Requisitos de hardware no documentados: la compatibilidad con sm80 es explícita, pero no se detallan configuraciones consumer ni latencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referencia citada en la model card; no se proporciona URL directa)
- Paper, blog, repositorio de código y demos: no disponible.
