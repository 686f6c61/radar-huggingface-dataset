# luokelabs/gemma-4-31B-it-CoreAI-ANE

## Resumen

Gemma 4 31B IT CoreAI ANE es una compilación experimental del modelo denso Gemma 4 31B instruction-tuned de Google para ejecutarse directamente sobre la Apple Neural Engine (ANE) mediante Core AI en macOS 27. Lo publica Luoke Labs como versión de investigación, no como producto, y su interés radica en demostrar que un modelo de 31.000 millones de parámetros puede inferirse en un Mac de 32 GB de memoria unificada sin GPU dedicada, con un consumo energético por token notablemente inferior al de la ruta GPU con MLX.

El modelo parte de la versión cuantizada QAT q4_0 de Google y se recompila en paquetes `.aimodel` específicos para el ANE, con una cuantización mixta de aproximadamente 3,8 bits por peso: capas 0-35 en 4 bits con tabla LUT y capas 36-59 en 3 bits con codebook vectorial sobre pesos rotados con Hadamard. La decodificación especulativa se delega a un drafter MTP de Google ejecutado en la GPU, lo que permite alcanzar 26,1 tok/s en prompts cortos y 20,1 tok/s a 15K de contexto en un Mac mini M6.

Es relevante ahora porque explora una vía poco transitada para inferencia local de modelos grandes en hardware Apple: el ANE como motor principal y la GPU como acelerador auxiliar. No obstante, sus restricciones son severas: contexto limitado a 16K, solo texto (sin torres de visión ni audio), decodificación greedy únicamente y pesos en formato propietario que no cargan en transformers, MLX ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), compilado a paquetes Core AI `.aimodel` para Apple Neural Engine |
| Parametros totales | 31B (heredados del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16K tokens (tiers de 4K, 8K y 16K) |
| Tipos de cuantizacion | Mixta ~3,8 bits/peso: 4-bit LUT en capas 0-35, 3-bit vector LUT en capas 36-59 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (sujeta además a los términos de Gemma 4) |
| Formato de pesos | Paquetes `.aimodel` (Core AI) + `embed_f16.npy`, `final_norm.npy`, `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Gemma 4 en su variante instruction-tuned, con 60 capas divididas en 10 chunks multifunción de 6 capas cada uno. Cada chunk expone puntos de entrada para 1, 8, 32 y 64 tokens y para los tiers de contexto de 4K, 8K y 16K. Los embeddings de tokens se consultan en CPU (`embed_f16.npy`) y la cabeza de salida junto con la normalización final residen en `head.aimodel`. La decodificación especulativa se apoya en el drafter MTP de Google (asistente qat 4-bit MLX) ejecutado en la GPU, mientras el modelo principal corre en el ANE.

El proceso de cuantización combina GPTQ, destilación por capas y destilación de modelo completo contra los logits fp32, usando WikiText-2 y texto de chat autogenerado. Las capas 0-35 emplean una tabla LUT de 16 entradas por tensor, repetida cada 128 canales de salida, con escala fp16 por canal; las capas 36-59 usan un codebook vectorial de 64 entradas sobre pares de pesos con rotación Hadamard por bloques. El resultado se sitúa en torno a 3,8 bits por peso, frente a los 4,5 bits del modelo GPU de referencia.

## Capacidades

- Generación de texto conversacional e instruction-following, heredadas de Gemma 4 31B IT.
- Razonamiento y matemáticas de nivel medio-alto, evaluado en el piloto con CMMLU (67,2 %).
- Generación de código, con 90,6 % en HumanEval+ en el piloto de 160 ítems.
- Cumplimiento de instrucciones formativas, con 82,8 % en IFEval en el mismo piloto.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Decodificación especulativa con drafter MTP en GPU para acelerar la generación.
- Sin soporte de tool calling ni function calling documentado en esta release.
- Sin capacidades de visión ni audio: las torres correspondientes no están incluidas.
- Sin modo thinking explícito documentado; decodificación greedy únicamente.

## Casos de uso

- Investigación en inferencia sobre ANE: permite medir latencia, throughput y energía por token de un modelo de 31B en el Neural Engine y compararlo con la ruta GPU/MLX en el mismo hardware.
- Prototipado de asistentes conversacionales locales en Mac: con 16K de contexto y plantilla de chat incluida, sirve para validar flujos multi-turno en un equipo de escritorio sin conexión a la nube.
- Evaluación de cuantización extrema: la receta mixta 4/3 bits con destilación contra logits fp32 es un caso de estudio reproducible para quienes investigan compresión de modelos grandes.
- Benchmarking energético: los 0,92 J por token generado frente a 2,24 J en GPU lo hacen útil para estudios de eficiencia en hardware Apple.
- Generación de código asistida en local: los 90,6 % en HumanEval+ del piloto lo hacen viable para autocompletado y revisión de parches en un entorno de desarrollo aislado.
- Docencia y demostraciones: un Mac mini M6 de 32 GB puede mostrar en directo la ejecución de un modelo de 31B en el ANE, algo difícil de replicar con GPUs de consumo.
- Reproducción de resultados: los ficheros `eval/ids.npy` y `eval/logits.npy` permiten verificar la divergencia KL frente a la referencia fp32.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. El piloto de calidad es de 160 ítems (IFEval / HumanEval+ / CMMLU) y las métricas de velocidad se midieron en un Mac mini M6 de 32 GB con decodificación greedy.

| Metrica | ANE (este modelo) | GPU (MLX 4-bit QAT + MTP) |
|---|---|---|
| Decode con MTP, prompts cortos | 26,1 tok/s | 19,9 tok/s |
| Decode con MTP a 1K / 8K / 15K | 32,1 / 20,5 / 20,1 tok/s | 17,8 / 13,8 / 11,2 tok/s |
| Prefill 500-1000 tokens | 220-235 tok/s | 236-244 tok/s |
| Prefill 15K tokens | 69,6-75,1 s | 71,4 s |
| Energia por token generado | 0,92 J | 2,24 J |
| KL vs fp32 (ref64) | 0,220 | 0,172 |
| Top-1 coincidente (de 64) | 59 | 61 |

| Calidad (piloto 160 items) | ANE (3,8 bits) | GPU (4,5 bits) |
|---|---|---|
| IFEval | 82,8 % | 85,9 % |
| HumanEval+ | 90,6 % | 93,8 % |
| CMMLU | 67,2 % | 68,8 % |

## Requisitos de hardware

- Memoria: Mac Apple silicon con 32 GB de memoria unificada; quedan 3-5 GB libres durante la ejecución.
- Almacenamiento: más de 30 GB libres para la caché de compilación, además del repo de 17,3 GB.
- Sistema: macOS 27 con Core AI, Xcode command line tools y Python 3.13 (o `uv` instalado).
- GPU: no requiere GPU dedicada; el ANE es el motor principal y la GPU ejecuta el drafter MTP.
- Cabe en equipos de consumo Apple silicon (Mac mini M6, MacBook Pro con 32 GB o más), pero no en Macs de 16 GB.
- Despliegue: exclusivamente mediante el repositorio github.com/luokelabs/gemma4-31b-ane; no carga en vLLM, llama.cpp, Ollama, TGI, transformers ni MLX.
- Primera carga: compilación para el ANE de varios minutos, una vez por build de macOS.
- Latencia: stalls ocasionales de 300-900 ms del ANE tras periodos de inactividad; el decode se reduce aproximadamente a la mitad si otra aplicación satura la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B IT CoreAI ANE (este) | 31B denso | 16K | `.aimodel` / Core AI en ANE | Apache-2.0 + terminos Gemma 4 | HF, 72 descargas |
| Gemma 4 31B IT QAT q4_0 (base de Google) | 31B denso | no disponible en la informacion | safetensors cuantizado | terminos Gemma 4 | HF (Google) |
| Gemma 4 31B IT en MLX 4-bit QAT + MTP | 31B denso | no disponible en la informacion | MLX | terminos Gemma 4 | citado en la model card como referencia GPU |

No se dispone en la información proporcionada de datos comparativos con otros modelos de la misma categoría (por ejemplo, Llama o Qwen de tamaño similar) ni de sus benchmarks, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo funciona en Macs de 32 GB; en equipos de 16 GB no cabe.
- Solo texto: las torres de visión y audio no están incluidas.
- Decodificación greedy únicamente; no se documenta sampling ni beam search.
- Contexto máximo de 16K, inferior al de otras variantes del modelo base.
- Idiomas limitados a inglés y chino; el castellano no está declarado como soportado.
- Formato propietario `.aimodel`: no es portable a transformers, MLX, llama.cpp ni otras herramientas estándar.
- El decode se degrada aproximadamente a la mitad si otra aplicación satura la GPU.
- Stalls ocasionales de 300-900 ms del ANE tras inactividad.
- Mayor divergencia frente a fp32 que la variante GPU (KL 0,220 frente a 0,172; 59 de 64 top-1 frente a 61).
- Licencia Apache-2.0 pero sujeta adicionalmente a los términos de Gemma 4, que pueden imponer restricciones de uso comercial.
- Release de investigación sin garantía de soporte ni actualizaciones; el autor declara que no se usa en sus productos.
- Mediciones realizadas en una única máquina, sin validación independiente.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados específicamente en esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/gemma-4-31B-it-CoreAI-ANE
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio de código: https://github.com/luokelabs/gemma4-31b-ane
- Resultados y caveats: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/results.md
- Receta de cuantización: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/quantization.md
- Términos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime ANEMLL Forge: https://github.com/Anemll/anemll-forge
