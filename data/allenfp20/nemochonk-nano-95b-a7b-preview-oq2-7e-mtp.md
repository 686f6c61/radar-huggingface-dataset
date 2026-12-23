# allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp es una cuantización en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE de Mistral con aproximadamente 95B parámetros totales y 7B activos (según la nomenclatura A7B del identificador). El modelo original es multimodal (image-text-to-text) y esta versión cuantizada, creada por el usuario allenfp20 con el cuantizador oMLX v0.8.6rc2, aplica una cuantización mixta de precisión oQ2.7e que reduce el checkpoint a 44,0 GB en disco con una media efectiva de 3,510 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 95B parámetros en hardware Apple Silicon con memoria unificada, algo inviable en precisión completa. La cuantización preserva la cabeza de predicción multi-token (MTP) y el tower de visión, y según las evaluaciones del autor mantiene un rendimiento competitivo en LiveCodeBench v6 (72,0%) frente a cuantizaciones más agresivas como oQ2e (69,1%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, según nomenclatura A7B del modelo base |
| Parametros totales | ~95,192B en el language model; 100,162B contando visión y cabeza MTP |
| Parametros activos | ~7B (indicado por el sufijo A7B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.7e (mixta: affine 2-bit, 3-bit, 8-bit, MXFP4 y BF16; group size 64) |
| Idiomas soportados | 50+ idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (Apple silicon) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Mistral con aproximadamente 95B parámetros totales y 7B activos, con capacidades multimodales (image-text-to-text) y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. Esta versión cuantizada no modifica pesos ni realiza fine-tuning: es una cuantización pura de los pesos del modelo base, conservando tanto la cabeza MTP como el vision tower.

La cuantización se realizó con oMLX v0.8.6rc2 en nivel oQ2.7e (modo enhanced con matriz de importancia) usando el conjunto de calibración `oqe_code_multilingual` (128 muestras de 512 tokens, semilla por defecto, group size 64). La distribución de bits por peso es: 48,24% en affine 2-bit (2,50 bits/weight efectivos), 41,81% en affine 3-bit (3,50), 3,22% en MXFP4 (4,25), 4,99% en affine 8-bit (8,50) y 1,75% en BF16 (16,00), con una media efectiva de 3,510 bits/peso. La cuantización es determinista y reproducible bit a bit con los mismos ajustes. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Generación de código, con rendimiento medido en LiveCodeBench v6 (72,0% en esta cuantización).
- Capacidad de "thinking mode" (modo de razonamiento extendido, según los ajustes de evaluación del autor).
- Predicción multi-token (MTP) para decodificación especulativa.
- Capacidades multilingües amplias (50+ idiomas, incluyendo español, catalán, euskera y gallego).
- Capacidad de visión (vision tower incluido).
- No se confirma soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Ejecución local en Apple Silicon: el modelo cuantizado a 44,0 GB cabe en Mac Studio con 64 GB o más de memoria unificada, permitiendo inferencia de un modelo de 95B parámetros sin GPU dedicada.
- Generación de código en local: con 72,0% en LiveCodeBench v6, es adecuado para asistencia de programación offline en entornos con requisitos de privacidad.
- Análisis multimodal de documentos: el pipeline image-text-to-text permite procesar imágenes y texto combinados para extracción de información o descripción de contenido visual.
- Razonamiento multi-idioma: los 50+ idiomas soportados lo hacen útil para aplicaciones de traducción, resumen o atención al cliente en contextos multilingües.
- Prototipado de investigación en cuantización: la reproducibilidad bit a bit y la documentación detallada de la asignación de bits por tensor lo convierten en una referencia para estudiar el impacto de la cuantización mixta.
- Despliegue con decodificación especulativa: la cabeza MTP preservada permite acelerar la generación en servidores oMLX con múltiples peticiones en paralelo (medido: 171 tok/s con 4 peticiones paralelas y prompt de 8K).

## Benchmarks y rendimiento

LiveCodeBench v6 (175 problemas, ejecución local con harness independiente, thinking on, muestreo determinista, 32.768 tokens máximos de salida, mediana de 3 ejecuciones):

| Nivel | Score | Cortados en límite | Memoria pico | Tokens de salida |
|---|---|---|---|---|
| oQ2e-mtp | 69,1% | 46 de 175 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 72,6% | 35 de 175 | 48,0 GB | 2.278.574 |
| **oQ2.7e-mtp** | **72,0%** | 35 de 175 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 73,7% | 35 de 175 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 72,6% | 39 de 175 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 73,7% | 35 de 175 | 60,5 GB | 2.121.184 |

El autor advierte que las diferencias de pocos puntos entre niveles están dentro de la variación entre builds: con otras semillas de calibración, oQ2.7e-mtp obtuvo 76,0%, 73,1%, 76,0% y 76,6% frente al 72,0% del build publicado. Solo oQ2e-mtp es claramente inferior.

Rendimiento en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K y 1.024 tokens generados:

| Prompt | Peticiones paralelas | Prefill tok/s | Output tok/s | Tiempo | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.503 | 101 | 10,2 s | 48,3 GB |
| 8K | 2 | 4.061 | 117 | 17,5 s | 51,3 GB |
| 8K | 4 | 4.030 | 171 | 24,0 s | 55,2 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~44 GB en disco; memoria pico medida de 48,3 a 55,2 GB según paralelismo.
- Hardware recomendado: Apple Silicon con memoria unificada (Mac Studio M5 Ultra con 256 GB en las mediciones del autor); requiere al menos 64 GB de memoria unificada.
- No cabe en GPU consumer convencionales (RTX 4090 con 24 GB) ni en GPUs de 48 GB sin cuantización adicional, al ser un formato MLX exclusivo para Apple silicon.
- Opciones de despliegue: oMLX (biblioteca mlx); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX.
- Latencia y throughput medidos: 101 tok/s con 1 petición, 117 tok/s con 2 y 171 tok/s con 4 peticiones paralelas (prompt 8K, 1.024 tokens generados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oQ2.7e-mtp (este) | ~100B totales / ~7B activos | no disponible | 72,0% | mistral-5-ecosystem-open-weight-license | HF, MLX |
| oQ2e-mtp | ~100B / ~7B | no disponible | 69,1% | misma | HF, MLX |
| oQ3e-mtp | ~100B / ~7B | no disponible | 73,7% | misma | HF, MLX |
| oQ4e-mtp | ~100B / ~7B | no disponible | 73,7% | misma | HF, MLX |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Formato MLX exclusivo para Apple silicon: no puede ejecutarse en GPUs NVIDIA/AMD ni en servidores x86 con CUDA.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de producción.
- La cuantización a 3,510 bits/peso efectivos introduce degradación respecto al modelo base en BF16, aunque no se han publicado comparativas directas contra el original sin cuantizar.
- Variabilidad entre builds: la puntuación en LiveCodeBench varía hasta 4 puntos según la semilla de calibración, por lo que las diferencias pequeñas entre niveles de cuantización no son significativas.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos sobre sesgos conocidos en la información disponible.
- Longitud de contexto no documentada en la información proporcionada.
- El modelo base está marcado como "Preview", lo que sugiere que puede no ser una versión final estable.
- No se confirma soporte de tool calling ni capacidades de agente, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md (en el repositorio)
- Otras cuantizaciones del mismo autor: oQ2e-mtp, oQ2.5e-mtp, oQ3e-mtp, oQ3.5e-mtp, oQ4e-mtp (enlaces en la model card del repositorio)
