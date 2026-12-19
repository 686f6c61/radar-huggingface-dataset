# DangerLabs/ByteMonarch-500m

## Resumen

Byte-Monarch-500M es un modelo de lenguaje de 460,82 millones de parametros desarrollado por Danger Labs que opera directamente sobre flujos de bytes UTF-8 sin tokenizador y sin capas de atencion softmax. La arquitectura es recurrente, con un estado fijo de 190 KB independiente de la longitud de la secuencia, lo que elimina el coste cuadratico de atencion y la necesidad de cache KV. El modelo se presenta como un "motor de decision" de baja latencia, con una latencia mediana de 26,0 ms sobre 140.178 peticiones del Decision Index ejecutadas en una GPU NVIDIA GB10 de 55 W.

El entrenamiento se realizo sobre 16,0 GB de datos repartidos en cinco dominios (FineWeb-Edu, Wikipedia, Stack-Smol-XL, FineMath-4plus y SmolTalk), con un resultado de 1,982 BPB en WikiText-2 de validacion y 1,756 BPB en la media macro de los cinco dominios. La propuesta es relevante para escenarios de inferencia en dispositivos con restricciones de memoria y latencia, donde el estado constante y la ausencia de tokenizador simplifican el despliegue, aunque los resultados publicados en benchmarks publicos son bajos en comparacion con modelos transformer de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente byte-level, sin atencion (0 capas softmax), sin tokenizador; patch_size = 8 |
| Parametros totales | 460,82 M (460.953.927 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente O(1) respecto a la longitud; max_bytes = 32768 en la suite oficial) |
| Tipos de cuantizacion | No disponible (checkpoint en BF16 + escalares FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (880 MB, BF16 + escalares FP32) |

## Arquitectura y entrenamiento

La arquitectura es un modelo recurrente que procesa bytes UTF-8 crudos con un vocabulario de 256 simbolos y un patch_size de 8. No utiliza capas de atencion ni cache KV; el estado recurrente ocupa 190 KB constantes por flujo, con complejidad O(1) respecto a la longitud de la secuencia. Incluye un componente denominado Decision Engine con salidas especificas (logits, yes_no_logits y choice_embed), orientado a tareas de decision y seleccion entre opciones.

El preentrenamiento utilizo 16,0 GB de datos en cinco dominios: FineWeb-Edu, Wikipedia, Stack-Smol-XL, FineMath-4plus y SmolTalk, sin aparicion de NaN. El checkpoint publicado corresponde a la variante `decision_v9_joint`. No se documentan en la informacion disponible detalles sobre RLHF, DPO u otras fases de alineamiento, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Generacion y modelado de texto a nivel de byte en ingles.
- Motor de decision con salidas dedicadas para preguntas de si/no y seleccion entre opciones (yes_no_logits, choice_embed).
- Clasificacion y recuperacion: resultados publicados en BANKING77, CLINC150+OOS, BRIGHT y BPoMP.
- Razonamiento de sentido comun limitado: HellaSwag con 26,65% raw.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: estado recurrente de tamano fijo, sin tokenizador, inferencia en PyTorch puro sin extensiones CUDA C++.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo puede procesar utterances de usuario directamente como bytes y emitir una etiqueta de intencion; en BANKING77 obtiene 14,04% macro-F1 con 16,1 ms de mediana, adecuado para entornos donde la latencia y el consumo energetico priman sobre la precision.
- Enrutamiento de consultas en pipelines de automatizacion: la salida yes_no_logits permite construir decisiones binarias de bajo coste (por ejemplo, derivar a un humano o a un bot) con estado recurrente constante que no crece con la longitud de la conversacion.
- Deteccion de dominios o idiomas en flujos de datos: al operar sobre bytes UTF-8 crudos, puede clasificar fragmentos sin preprocesado ni tokenizador, simplificando el pipeline de ingesta.
- Filtrado de contenido en entornos con memoria limitada: el estado fijo de 190 KB por flujo permite mantener muchas secuencias concurrentes en una sola GPU, util para cribado masivo de documentos.
- Inferencia en dispositivos de bajo consumo: con 26,0 ms de mediana en una GB10 de 55 W, es candidato para tareas de decision en hardware embebido o edge donde no cabe un transformer con cache KV.
- Evaluacion comparativa de arquitecturas sin atencion: util como referencia en investigacion sobre modelos recurrentes byte-level y para reproducir la suite Decision Index con el kit oficial.

## Benchmarks y rendimiento

Resultados publicados en la model card (suite Decision Index 0.4/0.3, 140.178 peticiones, cobertura completa):

| Metrica | Valor |
|---|---|
| WikiText-2 Val BPB (base 16 GB) | 1,982 BPB |
| Macro BPB 5 dominios | 1,756 BPB (FW 1,814 · Wiki 1,803 · Code 2,222 · FineMath 1,783 · SmolTalk 1,157) |
| Compresion zero-shot de prosa | 1,284–1,304 BPB (6,13x–6,23x) |
| Decision Index Balanced Skill | 2,35 |
| Decision Index Balanced Raw | 24,74 |
| Decision Index Breadth Skill | 2,19 |
| Latencia mediana / media / p95 | 26,0 ms / 102,3 ms / 243,5 ms (GB10, 55 W) |

Desglose por area (37 benchmarks publicos):

| Area | Benchmarks | Cobertura | Raw | Skill |
|---|---|---|---|---|
| Tools & Automation | 5 | 99,95% | 16,90% | 5,18% |
| Retrieval & Classification | 6 | 99,83% | 23,59% | 4,15% |
| Arts & Human Taste | 6 | 100,00% | 35,60% | 3,72% |
| Language Understanding | 9 | 99,74% | 26,43% | 0,47% |
| Knowledge & Reasoning | 11 | 100,00% | 25,28% | 0,31% |

Destacados por benchmark:

| Benchmark | Raw | Skill | Cobertura | Latencia mediana |
|---|---|---|---|---|
| When2Call MCQ | 45,21% | 26,95% | 100% | no disponible |
| Habermas Machine (zero-shot) | 42,12% | 16,00% | 100% | no disponible |
| BANKING77 | 14,04% macro-F1 | 12,93% | 100% | 16,1 ms |
| CLINC150+OOS | 7,21% macro-F1 | 6,65% | 100% | 16,3 ms |
| BPoMP (zero-shot) | 52,13% | 4,25% | 100% | 18,2 ms |
| BRIGHT (zero-shot) | 14,46% nDCG@10 | 3,23% | 99,1% | no disponible |
| HellaSwag | 26,65% | 2,20% | 100% | 25,1 ms |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16 para los pesos (880 MB de safetensors) mas el estado recurrente de 190 KB por flujo y las activaciones.
- GPU recomendadas: NVIDIA GB10 (referencia de las mediciones oficiales, 55 W); cualquier GPU con al menos 2 GB de VRAM deberia poder cargar el modelo en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante).
- Opciones de despliegue: motor de inferencia en PyTorch puro incluido en el repositorio (`modeling_bytemonarch.py`, `decision_index_engine.py`), sin extensiones CUDA C++; compatible con el kit `decision-index`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,0 ms mediana / 102,3 ms media / 243,5 ms p95 en GB10; en tareas de clasificacion, 16,1–25,1 ms de mediana segun benchmark.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia de categoria, los modelos transformer byte-level o recurrentes de ~500M parametros no aparecen evaluados en la model card con las mismas metricas. Los resultados publicados (por ejemplo, HellaSwag 26,65% raw, BANKING77 14,04% macro-F1) son inferiores a los de transformers de tamano comparable en tareas estandar, aunque la comparacion directa no esta disponible en la documentacion.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de lenguaje y conocimiento: Language Understanding 0,47% skill y Knowledge & Reasoning 0,31% skill en la suite oficial; no es adecuado como modelo de proposito general.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 460M sin alineamiento documentado, la generacion libre de texto no es fiable.
- Sin soporte documentado de tool calling ni de agentes multi-paso.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con resultados de benchmark limitados.
- Dependencia de implementacion propia: requiere el codigo de inferencia del repositorio; no hay integracion con runtimes estandar de la industria.
- El checkpoint corresponde a la variante `decision_v9_joint`, orientada a decision; no se documentan variantes de generacion.
- Contexto maximo efectivo no documentado fuera de los 32768 bytes usados en la suite oficial.

## Enlaces

- Hugging Face: https://huggingface.co/DangerLabs/ByteMonarch-500m
- Writeup tecnico: https://spell.host/s/monarch-writeup/
- Dataset de resultados: https://huggingface.co/datasets/DangerLabs/bytemonarch-500m-results
- Directorio de la ejecucion oficial: https://huggingface.co/datasets/DangerLabs/bytemonarch-500m-results/tree/main/runs/bytemonarch-500m
- Kit decision-index: https://github.com/apolinario/decision-index
