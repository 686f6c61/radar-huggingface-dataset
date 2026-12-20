# 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF

## Resumen

Qwen2.5-7B-Instruct-GGUF es un re-host del repositorio oficial de Qwen en formato GGUF, publicado por el usuario 1bit-MONSTER. No contiene una cuantización propia: los bytes son los de Qwen/Qwen2.5-7B-Instruct-GGUF en la revisión `bb5d59e0`, es decir, la variante Q4_K_M en dos shards del modelo instructivo Qwen2.5-7B de 7.615.616.512 parámetros. El modelo base es un transformer denso de la familia Qwen2.5, orientado a conversación, razonamiento y generación de código, con licencia Apache 2.0.

El valor de esta ficha no está en el modelo en sí, sino en las mediciones que el autor aporta para su motor 1bit sobre hardware AMD Strix Halo (Ryzen AI Max+ 395), además de una advertencia explícita sobre la calidad de la cuantización Q4_K_M: 92,0 % de coincidencia top-1 y KLD media de 0,0349 frente a la referencia FP16, por debajo del umbral del 95 % que el propio autor considera aceptable. Es relevante ahora porque documenta rendimiento real de inferencia local en GPUs integradas de gran ancho de banda y porque sirve como punto de entrada para quien quiera ejecutar el modelo con llama.cpp sin depender del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (2 shards); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7,6 mil millones de parámetros desarrollado por Qwen (Alibaba). Esta ficha corresponde a un re-host de la cuantización Q4_K_M oficial de Qwen, sin reconversión ni recuantización por parte del autor del repositorio. La model card no documenta detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas del modelo base; esa información no está disponible en la documentación proporcionada.

Lo que sí documenta el autor es el proceso de verificación de la cuantización: comparación contra la referencia FP16 de Qwen en 8 ventanas de 512 tokens de wikitext-2, en CPU, con `llama-perplexity --kl-divergence` sobre un fork de llama.cpp (commit 345dbad3c). El resultado es 92,0 % de coincidencia top-1 y una KLD media de 0,0349, lo que el autor califica como por debajo de su barra de calidad del 95 % para una cuantización anunciada. También se menciona una ruta de ejecución mediante el motor 1bit (llama.cpp GGUF) sobre GPU HRX.

## Capacidades

- Generación de texto conversacional en formato instruct, con soporte de turnos multi-turno.
- Razonamiento y resolución de problemas de complejidad media, propio de la familia Qwen2.5-Instruct.
- Generación de código, dado que Qwen2.5 mantiene una línea específica Coder sobre la misma base.
- Matemáticas y tareas de seguimiento de instrucciones, según la familia Qwen2.5-Instruct.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la información proporcionada para esta ficha.

## Casos de uso

- Asistente conversacional local en equipos con GPU integrada de gran ancho de banda: el modelo Q4_K_M ocupa unos 4,7 GB y, según las mediciones del autor en Strix Halo, genera 47 tok/s, suficiente para chat interactivo sin depender de la nube.
- Prototipado de aplicaciones de IA en portátiles o mini-PCs con AMD Ryzen AI Max+: la ruta llama.cpp GGUF permite ejecutar el modelo con `-ngl 99` y aprovechar la memoria unificada del sistema.
- Evaluación de cuantizaciones: el repositorio sirve como caso de estudio de cómo medir KLD y coincidencia top-1 frente a FP16 antes de adoptar un GGUF de 4 bits en producción.
- Generación de código en entornos sin conexión: el modelo base Qwen2.5-7B-Instruct es adecuado para autocompletado y explicación de código en IDE locales, siempre que se acepte la pérdida de calidad de Q4_K_M.
- Automatización de tareas de texto en pipelines internos: resúmenes, extracción de información y clasificación de documentos con un modelo de 7B ejecutable en una sola máquina.
- Benchmarking de motores de inferencia: las cifras pp512 (2.079 tok/s) y tg128 (47 tok/s) permiten comparar el rendimiento del motor 1bit frente a llama.cpp estándar o vLLM en el mismo hardware.
- Base para fine-tuning ligero o destilación: al ser Apache 2.0 y estar disponible en GGUF, se puede usar como punto de partida o como referencia de calidad en experimentos de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas aportadas son de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs FP16 | 92,0 % | 8 × 512 tokens wikitext-2, CPU |
| KLD media vs FP16 | 0,0349 | `llama-perplexity --kl-divergence` |
| pp512 (prefill) | 2.079 ± 7 tok/s | Strix Halo, HRX, llama.cpp build 5776842df |
| tg128 (generación) | 47 ± 0,3 tok/s | Strix Halo, HRX, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, retirado) | 1.306 tok/s | Strix Halo, backend Vulkan, septiembre 2026 |
| tg128 (Vulkan, retirado) | 40,3 tok/s | Strix Halo, backend Vulkan, septiembre 2026 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,7 GB para el archivo Q4_K_M en dos shards; con overhead de contexto y KV cache, entre 5 y 6 GB según longitud de contexto.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S) con memoria unificada, según las mediciones del autor; en el ecosistema NVIDIA, cualquier GPU con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM o más; también en CPU con llama.cpp, aunque con latencia mucho mayor.
- Opciones de despliegue: llama.cpp (ruta documentada por el autor), motor 1bit (`1bit serve -m qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf --device hrx`), y en general cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). vLLM y TGI no son la ruta natural para GGUF Q4_K_M.
- Latencia y throughput: 2.079 tok/s de prefill y 47 tok/s de generación en Strix Halo con el motor 1bit; 1.306 y 40,3 tok/s respectivamente con el backend Vulkan retirado. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF (esta ficha) | 7,6 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Re-host con mediciones en Strix Halo; calidad Q4_K_M por debajo del umbral del autor |
| Qwen/Qwen2.5-7B-Instruct-GGUF | 7,6 B | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Repositorio oficial; incluye Q8_0 y superiores recomendados por el autor |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no disponible | safetensors | Apache 2.0 | Pesos originales en FP16/BF16, referencia de calidad |
| Llama-3.1-8B-Instruct | 8 B | 128 K (según documentación pública) | safetensors, GGUF | Llama 3.1 Community License | Alternativa de tamaño similar con contexto largo y licencia más restrictiva |

## Limitaciones y advertencias

- Calidad de cuantización: el propio autor advierte que Q4_K_M mide 92,0 % de coincidencia top-1 frente a FP16, por debajo de su barra del 95 %; recomienda usar Q8_0 o superior si la calidad es prioritaria.
- Riesgo de alucinación: inherente a los modelos de 7B en tareas de conocimiento factual y razonamiento complejo; no hay evaluación específica en la información disponible.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento, pero no se detallan.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada; conviene consultar la model card oficial de Qwen2.5-7B-Instruct antes de usarlo en producción multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un re-host conviene verificar que la licencia del modelo base se mantiene y citar la atribución correspondiente.
- Mantenimiento: el repositorio es un espejo de terceros con 697 descargas y 0 likes; no hay garantía de actualizaciones ni de soporte, y la revisión fijada (`bb5d59e0`) puede quedar obsoleta frente al repositorio oficial.
- Dependencia de hardware específico: las mediciones de rendimiento son para AMD Strix Halo con el motor 1bit; extrapolar a otras GPUs requiere medir de nuevo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
