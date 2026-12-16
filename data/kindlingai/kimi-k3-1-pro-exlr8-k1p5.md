# kindlingai/Kimi-K3.1-Pro-exlr8-k1p5

## Resumen

Kimi-K3.1-Pro-exlr8-k1p5 es una cuantización de tipo trellis del modelo `moonshotai/Kimi-K3.1-Pro`, publicada por el usuario kindlingai. El modelo base es un Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales con 104.000 millones de parámetros activos, 93 capas (1 densa y 92 MoE) y una ventana de contexto nativa de 1M de tokens. La cuantización reduce el peso en disco a 605 GB (564 GiB), lo que permite servir el modelo completo en un nodo compuesto por 6 GPU NVIDIA DGX Spark con 768 GB de memoria unificada.

El formato de cuantización es EXLR8 v4 (etiqueta `k1p5`), que aplica 1,5 bits por peso a los expertos enrutados y 2,0 bits por peso a los expertos compartidos, manteniendo el tronco denso y el vocabulario en BF16. Se distribuye a través de la librería `trellis` y está orientado a despliegue multi-nodo con el servidor Tessera, con soporte para un drafter especulativo (DSpark) y una API compatible con OpenAI.

La relevancia de esta ficha radica en que demuestra que un MoE de escala de billones de parámetros puede ejecutarse íntegramente en memoria unificada de hardware relativamente modesto (6 nodos DGX Spark) gracias a una cuantización agresiva combinada con decodificación especulativa, manteniendo métricas de calidad y rendimiento publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 93 capas (1 densa + 92 MoE); 69 capas KDA + 24 capas de atención Gated DSA; 896 expertos enrutados con top-16 + 2 expertos compartidos; vocabulario de 163.840 tokens |
| Parámetros totales | 2,8 billones (2.8T) |
| Parámetros activos | 104.000 millones (104B) |
| Longitud de contexto | 1M tokens nativos (pool KV INT4 de 4x 112K = 458.752 tokens en la configuración de 6x DGX Spark) |
| Tipos de cuantización | EXLR8 v4 trellis: expertos enrutados a 1,5 bpw (K1.5), expertos compartidos a 2,0 bpw (K2), tronco denso y vocabulario en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | `kimi-k3.1-pro` (license: other, con enlace a LICENSE del repositorio) |
| Formato de pesos | Safetensors (EXLR8 v4 trellis); manifiesto `exlr8-manifest-k1p5.json` |

## Arquitectura y entrenamiento

El modelo base `moonshotai/Kimi-K3.1-Pro` emplea una arquitectura Mixture-of-Experts con 93 capas: una capa densa inicial seguida de 92 capas MoE. Cada capa MoE dispone de 896 expertos enrutados con enrutamiento top-16 y 2 expertos compartidos. La atención combina 69 capas KDA (Kimi Decoupled Attention) y 24 capas de atención Gated DSA (Dense Sparse Attention). El vocabulario tiene 163.840 tokens y la ventana de contexto nativa alcanza 1M de tokens.

La cuantización EXLR8 v4 aplica un esquema trellis diferenciado: los expertos enrutados se cuantizan a 1,5 bits por peso (K1.5) y los expertos compartidos a 2,0 bits por peso (K2), mientras que el tronco denso y el vocabulario permanecen en BF16. El repositorio incluye 92 ficheros de índice y escalas por capa (`index.safetensors`, 1.754.540.096 bytes) y 94 ficheros densos (`exlr8-vocab.safetensors` y `exlr8-dense-000..092.safetensors`, 89.780.598.784 bytes). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

La innovación técnica destacable es la combinación de cuantización trellis de muy baja precisión con decodificación especulativa mediante el drafter `Inferact/Kimi-K3.1-Pro-DSpark` (aproximadamente 5,0 GB / 4,6 GiB), que permite servir el modelo completo en 6 nodos DGX Spark con Tensor Parallelism de 6 (TP=6) sobre 200GbE RoCEv2.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento (thinking mode) activable o desactivable mediante `enable_thinking`.
- Generación de código, JSON estructurado y respuestas en formato estructurado (métricas de decodificación específicas para `code`, `json` y `structured`).
- Soporte de tool calling y function calling, verificado con Tool Eval (69 escenarios, puntuación 92/100).
- Capacidad de recall en contexto largo: 100% de recuperación en pruebas de 32K (SparkDash Quality v2, 48/48 claves encontradas).
- Despliegue como agente multi-paso con API compatible con OpenAI en el puerto 8100.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite mantener historiales extensos de cliente sin truncamiento. La ventana de 4x 112K tokens en la configuración de 6x DGX Spark cubre sesiones de soporte de larga duración.
- Generación de código en producción: soporta tool calling y salida JSON estructurada, integrándose en pipelines de CI/CD para generación de parches, revisión de código o generación de tests. Las métricas de decodificación en modo `code` alcanzan 52,2 tok/s a C=1 y 87,3 tok/s a C=4.
- Análisis de documentos extensos: con 1M de tokens de contexto nativo, el modelo puede procesar contratos, informes técnicos o bases de código completas en una sola pasada, con recall verificado del 100% a 32K.
- Agentes autónomos multi-paso: la combinación de tool calling, modo de pensamiento y contexto largo permite construir agentes que planifican, ejecutan herramientas y mantienen estado a lo largo de tareas complejas.
- Generación de JSON estructurado para APIs: las métricas de decodificación en modo `json` (41,1 tok/s a C=1, 98,9 tok/s a C=4) y la validación de 100% de JSON en 24/24 ensayos lo hacen adecuado para backends que requieren salidas parseables.
- Asistencia bilingüe inglés-chino: para organizaciones que operan en ambos idiomas, el modelo cubre generación y comprensión en las dos lenguas soportadas.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye manifiestos y métricas reproducibles (RealMark, Tool Eval, SparkDash) que permiten validar la calidad de la cuantización frente al modelo base.

## Benchmarks y rendimiento

Los datos publicados corresponden a la configuración de 6x NVIDIA DGX Spark (TP=6) con el drafter DSpark, servidor Tessera v0.6.3 y los ajustes de muestreo de la receta oficial (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `min_p=0.05`).

| Benchmark | Configuración | Resultado |
|---|---|---|
| RealMark (RIPAL) | C=1, 2, 4; `enable_thinking=false` | 1.033,6 A+ (100% match A+) |
| RealMark C=1 | 103K contexto | 771,7 score; 27,3 tok/s decode; 339,4 tok/s prefill |
| RealMark C=2 | 181K contexto | 1.076,6 score; 41,9 tok/s decode agregado (20,9 por lane); 318,3 tok/s prefill |
| RealMark C=4 | 332K contexto | 1.328,9 score; 58,2 tok/s decode agregado (14,5 por lane); 301,9 tok/s prefill |
| Tool Eval (regular) | 69 escenarios, T=0 greedy | 92/100 (5 estrellas, 60 pass, 7 partial, 2 fail, 0 safety warnings) |
| SparkDash Decode prose | C=1/2/4, T=0 | 29,8 / 37,2 / 49,3 tok/s |
| SparkDash Decode code | C=1/2/4, T=0 | 52,2 / 60,9 / 87,3 tok/s |
| SparkDash Decode json | C=1/2/4, T=0 | 41,1 / 74,6 / 98,9 tok/s |
| SparkDash Decode structured | C=1/2/4, T=0 | 57,2 / 97,4 / 146,4 tok/s (52,7 tok/s a 32K) |
| Cold Prefill | 2K / 8K / 32K / 64K | 674 / 626 / 599 / 577 tok/s |
| 32K Long-Context Recall | SparkDash Quality v2, T=0 | 100% (3/3 pass, 48/48 claves, 48/48 grados) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 605 GB (564 GiB) en disco para los pesos EXLR8, más 5,0 GB (4,6 GiB) para el drafter DSpark. Con metadatos y caché se recomiendan aproximadamente 625 GB (582 GiB) libres de NVMe por nodo. En la configuración de 6x DGX Spark, `tesserax size` reporta 101,97 GiB requeridos por nodo con 17,26 GiB de margen.
- GPU recomendadas: 6x NVIDIA DGX Spark (768 GB de memoria unificada, arquitectura `sm_121a`) con TP=6 sobre 200GbE RoCEv2.
- Cabe en consumer GPU: no. El modelo requiere memoria unificada distribuida en 6 nodos DGX Spark; no es viable en una GPU de consumo individual.
- Opciones de despliegue: Tessera v0.6.3+ (servidor `tesserax` con recetas `kindling:kimi-k3.1-pro:cuda:6x`), API compatible con OpenAI en el puerto 8100. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: decodificación de 27,3 tok/s (C=1, prosa) hasta 146,4 tok/s (C=4, structured); prefill en frío de 674 tok/s a 2K y 577 tok/s a 64K. Prefill con caché de prefijo: 73.179/73.243 tokens restaurados en 0,61 s (100% hit).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada. La comparación con el modelo base `moonshotai/Kimi-K3.1-Pro` no incluye métricas cuantitativas en el material disponible, más allá de la referencia a una evaluación de logits a nivel de bundle que aparece truncada en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-exlr8-k1p5 | 2,8T total / 104B activos | 1M | kimi-k3.1-pro | Hugging Face (kindlingai) |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T total / 104B activos | 1M | kimi-k3.1-pro | Hugging Face (moonshotai) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos en otros idiomas.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; como todo modelo generativo de gran escala, existe riesgo de generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: el soporte multilingüe se limita a inglés y chino; no hay evidencia de capacidades en castellano u otros idiomas. Aunque el contexto nativo es de 1M tokens, la configuración de despliegue en 6x DGX Spark limita el pool KV a 4x 112K (458.752 tokens) en INT4.
- Restricciones de licencia: la licencia `kimi-k3.1-pro` (license: other) debe consultarse en el fichero LICENSE del repositorio antes de cualquier uso comercial; no se detallan los términos en la información disponible.
- Caveats para producción: el despliegue requiere 6 nodos DGX Spark con interconnect 200GbE RoCEv2 y Tessera v0.6.3+; no hay soporte documentado para vLLM, llama.cpp u otros runners estándar. La cuantización a 1,5 bpw en expertos enrutados puede degradar la calidad frente al modelo base en tareas sensibles; la model card menciona una evaluación de logits a nivel de bundle que aparece truncada. El repositorio ocupa 605,1 GB, lo que implica requisitos significativos de almacenamiento y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Kimi-K3.1-Pro-exlr8-k1p5
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
- KindlingAI Campfire: https://campfire.kindlingai.dev
- Tessera: https://github.com/kindlingai/tessera
- Receta oficial de despliegue: https://github.com/kindlingai/recipes/tree/main/kimi-k3.1-pro/dgx-spark/6x/exlr8-tessera
- Drafter DSpark: Inferact/Kimi-K3.1-Pro-DSpark (referenciado en la model card)
