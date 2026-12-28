# JunhoKang/Qwen4-35B-A3B-KO-Ultra-192E-MLX

## Resumen

Qwen4-35B-A3B-KO-Ultra-192E-MLX es una build derivada de Qwen/Qwen4-35B-A3B (Apache-2.0), un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token, publicada en MLX para ejecutarse en Macs Apple Silicon de 32 GB. El autor, JunhoKang, parte del checkpoint cuantizado mlx-community/Qwen4-35B-A3B-oQ4e-mtp (con el parche de capa de salida de Jared01 que integra el LoRA multilingüe de LPFchan) y aplica poda de expertos guiada por datos de calibración en coreano: se retienen 192 de los 256 expertos enrutados por capa en 40 capas, con 8 expertos activos por token.

Sobre esa base se aplica cuantización de precisión mixta (3 y 4 bits según la sensibilidad de cada proyección), se mantiene el `lm_head` en 6 bits y se elimina por completo la torre de visión, quedando un modelo solo de texto enlazado a la librería MLX. El resultado ocupa 25,16 GiB en disco (13 shards safetensors), con 13,24 GiB de memoria MLX activa tras la carga y pico de 14,44 GiB, sin incremento de swap en una prueba sobre un Mac mini de 32 GB.

Su relevancia es doble: demuestra una receta reproducible de poda de expertos y cuantización asimétrica orientada a hardware de consumo, y publica una evaluación retenida honrada que muestra que, aun con mejoras de latencia (TTFT de 5,68 s a 8K frente a 7,82 s, 51,19 tok/s de decodificación frente a 43,2), la calidad en coreano empresarial queda por debajo de Gemma 4 26B y de su variante hermana REAP160. Idiomas declarados: coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) sobre transformer, con 40 capas, capa MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35B en el nombre del modelo y del base; el conteo sin verificar no debe usarse para inferir el tamaño real |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | 32.768 tokens (ajuste máximo verificado; la ventana nativa del base no está documentada aquí) |
| Tipos de cuantizacion | Precisión mixta: 3 bits en 110 proyecciones de expertos y 4 bits en 10 proyecciones sensibles (group size 64), `lm_head` en 6 bits (group size 64), densas y capa MTP sin cambios; etiquetado general 4-bit |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (13 shards, 25,16 GiB) para el runtime MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 40 capas con enrutamiento a 8 expertos por token, una capa de predicción multi-token (MTP) de 256 expertos y una tabla de embeddings n-gram por capa (PLE) que puede mapearse en memoria desde SSD. Tras la poda, cada capa conserva 192 expertos enrutados, manteniendo el orden de identificadores original tanto en los expertos retenidos como en las filas del router.

La poda se hizo puntuando los expertos con datos de calibración en coreano: se suma la suma ponderada del peso top-8 renormalizado por la norma L2 de la salida de cada experto. La cuantización parte del checkpoint 4-bit (oQ4e-mtp con el parche de capa de salida que fusiona el LoRA multilingüe) y aplica un reajuste afín por mínimos cuadrados en CPU, sin reentrenamiento: las proyecciones gate y up y 30 proyecciones down pasan a 3 bits, mientras que las proyecciones down de las capas 23, 26, 29, 30, 33, 34, 35, 36, 37 y 38 (indexado desde 0) permanecen en 4 bits. La torre de visión se elimina, de modo que el modelo es solo de texto. No se documenta el corpus de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; la receta completa de esta build es de poda más cuantización sin ajuste fino adicional.

## Capacidades

- Generación de texto en coreano e inglés, con un `lm_head` de 6 bits potenciado por LoRA multilingüe.
- Llamada de herramientas estricta: 20/20 en la prueba inicial y 40/40 en la evaluación retenida de dos semillas con prompt de guarda.
- Razonamiento de varios pasos y uso en agentes, aunque el ajuste recomendado desactiva el modo de pensamiento (`enable_thinking: false`); la model card no documenta el modo de pensamiento explícito más allá de esa bandera.
- Decodificación especulativa mediante la capa MTP con profundidad fija 1.
- Prellenado por pasos de 1.024 tokens y caché KV opcional en 4 bits (TurboQuant) no aplicada en las pruebas publicadas.
- Sin capacidades de visión, audio ni multimodalidad: la torre de visión se ha eliminado.
- No documentado en la model card: soporte de matemáticas, código, ni capacidades de contexto largo más allá de los 32.768 tokens configurados.

## Casos de uso

- Asistente de texto en local para Macs de 32 GB: el modelo cabe con 13,24 GiB de memoria MLX activa y sin swap, por lo que es adecuado para uso personal o de equipo con privacidad total en Apple Silicon.
- Chat y atención en coreano con prompts largos de hasta 32K tokens: los TTFT medidos (0,90 s a 1K, 2,76 s a 4K, 5,68 s a 8K) lo hacen viable en sesiones RAG de documentos coreanos en un Mac mini.
- Integraciones de llamada de herramientas: la puntuación 40/40 con y sin prompt de guarda permite usarlo en flujos de extracción estructurada y ejecución de funciones siempre que se verifiquen las salidas.
- Generación de contenido bilingüe coreano-inglés con latencia interactiva: 51,19 tok/s de decodificación en el Mac mini M6 probado lo sitúan por encima de Gemma 4 26B Q4_0 (43,2 tok/s) en el mismo hardware.
- Prototipado de aplicaciones de agentes en local: la capa MTP con profundidad 1 reduce la latencia de generación sin necesidad de GPU dedicada, útil para ciclos de desarrollo rápidos con oMLX.
- Investigación sobre poda de expertos MoE: el repositorio documenta la metodología de puntuación (peso top-8 renormalizado × norma L2) y los criterios de sensibilidad por capa, sirviendo como referencia reproducible en estudios comparativos frente a variantes como REAP160.
- No recomendado como asistente de producción empresarial en coreano: la propia evaluación retenida sitúa su calidad (58,0/75) por debajo de Gemma (65,5/75) y de REAP160 (59,5/75), por lo que solo debería desplegarse tras validación propia y con prompt de guarda.

## Benchmarks y rendimiento

Evaluación inicial sobre un Apple M6 Mac mini de 32 GB, macOS 27.2.1, oMLX 0.8.5 y MLX 0.32.5; los valores de Ultra son la media de dos ejecuciones y los de Gemma 4 26B Q4_0 provienen de una ejecución previa con los mismos prompts. Muestreo: semilla 417, temperatura 0.7, top_p 0.8, top_k 20, min_p 0.01, presence_penalty 1.5, modo de pensamiento desactivado.

| Metrica | Gemma 4 26B Q4_0 | Ultra 192E | Cambio |
|---|---:|---:|---:|
| TTFT 1K | 1,05 s | 0,90 s | -14 % |
| TTFT 4K | 3,74 s | 2,76 s | -26 % |
| TTFT 8K | 7,82 s | 5,68 s | -27 % |
| Decodificacion | 43,2 tok/s | 51,19 tok/s | +18,5 % |
| Coreano (puntuacion manual subjetiva, 10 preguntas, 1-5 puntos) | 37/50 | 39/50 | +2 |
| Llamada de herramientas estricta | 20/20 | 20/20 | igual |
| Incremento de swap | ninguno | 0 MiB | superado |

Evaluación retenida posterior con 15 tareas empresariales en coreano (hasta 75 puntos), 20 tareas de llamada de herramientas y dos semillas; media de las dos semillas:

| Condicion | TTFT 1K / 4K / 8K (s) | Decodificacion (tok/s) | Coreano /75 | Respuestas con mezcla de escrituras /30 | Herramientas /40 |
|---|---:|---:|---:|---:|---:|
| Gemma 4 26B, prompt de guarda | 1,24 / 4,27 / 8,93 | 42,23 | 65,5 | 0 | 40/40 |
| Este modelo (192 expertos), MTP profundidad 1, prompt de guarda | 1,02 / 3,06 / 7,21 | 50,53 | 58,0 | 0 | 40/40 |
| REAP160, MTP profundidad 1, prompt de guarda | 1,00 / 2,99 / 5,99 | 51,07 | 59,5 | 0 | 40/40 |
| Este modelo (192 expertos), MTP profundidad 1, sin prompt de guarda | 1,00 / 2,97 / 5,84 | 49,47 | 54,5 | 3 | 39/40 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- Memoria: 25,16 GiB en disco (13 shards safetensors); 13,24 GiB de memoria MLX activa tras la carga, con pico de 14,44 GiB y pico físico de proceso de 15,43 GiB.
- Hardware verificado: Apple M6 Mac mini con 32 GB de memoria unificada, macOS 27.2.1, MLX 0.32.5 y oMLX 0.8.5. No hay datos de rendimiento en otros chips Apple Silicon ni en GPU NVIDIA.
- Swap: 0 MiB de incremento desde la carga hasta el final de las dos ejecuciones finales de benchmark en el Mac mini de 32 GB.
- Despliegue: requiere oMLX 0.8.5 con soporte Qwen4 y `trust_remote_code: true` por el tokenizador y el código de procesamiento personalizados. La generación con `mlx_lm` y `mlx_vlm` estándar no fue verificada. No aplica vLLM, llama.cpp ni Ollama: los pesos son safetensors MLX, no GGUF.
- Ajustes de ejecución recomendados: `qwen4_ple_ssd_offload: true` (la tabla PLE se mapea desde SSD y las cifras de memoria dependen de ello), `moe_expert_offload_enabled: false`, `mtp_enabled: true` con profundidad fija 1, `max_context_window: 32768`, `enable_thinking: false`, `turboquant_kv_enabled: false`, `a8_prefill_enabled: false`, `specprefill_enabled: false`; paso de prellenado de 1.024 tokens, una petición concurrente, caché de prompt desactivada y guarda de memoria en modo equilibrado.
- Latencia y throughput medidos: TTFT de 0,90 s (1K), 2,76 s (4K) y 5,68 s (8K); decodificación de 51,19 tok/s en el benchmark inicial y 50,53 tok/s con prompt de guarda en la evaluación retenida.
- Ejecución: `hf download JunhoKang/Qwen4-35B-A3B-KO-Ultra-192E-MLX --local-dir Qwen4-35B-A3B-KO-Ultra-192E-MLX`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en coreano (/75, retenido) | TTFT 1K / 8K | Decodificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (192E, MLX) | 35B totales, 3B activos, 192 expertos/layer | 32.768 | 58,0 (con prompt de guarda) | 1,02 s / 7,21 s | 50,53 tok/s | Apache-2.0 | Hugging Face, libreria MLX |
| Qwen4-35B-A3B-REAP160-ko-MLX (mismo autor) | 35B totales, 3B activos, 160 expertos/layer | no disponible | 59,5 (con prompt de guarda) | 1,00 s / 5,99 s | 51,07 tok/s | no disponible en esta ficha | Hugging Face, libreria MLX |
| Gemma 4 26B Q4_0 (llama.cpp) | 26B (denso, segun la nomenclatura) | no disponible | 65,5 (con prompt de guarda) | 1,24 s / 8,93 s | 42,23 tok/s | no disponible en esta ficha | no disponible |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales, 3B activos, 256 expertos/layer | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face, libreria MLX |

## Limitaciones y advertencias

- Calidad en coreano inferior a las alternativas: en la evaluación retenida de 15 tareas empresariales obtiene 58,0/75 frente a 65,5 de Gemma 4 26B y 59,5 de REAP160; el autor indica explícitamente que no lo desplegó como asistente de producción.
- Riesgo de mezcla de escrituras sin prompt de guarda: 3 respuestas con mezcla de escrituras sobre 30 sin prompt de guarda, frente a 0 con él.
- Sesgos y alucinaciones: no hay evaluación publicada de sesgos, toxicidad ni tasas de alucinación; la poda y la cuantización de precisión mixta pueden degradar la calidad respecto al base, por lo que requiere validación propia en el dominio de uso.
- Cobertura idiomática limitada a coreano e inglés; no se ha documentado capacidad en otras lenguas pese a que el `lm_head` proviene de un LoRA multilingüe.
- Contexto máximo configurado de 32.768 tokens; la ventana nativa del modelo base no se detalla, y no se han publicado pruebas de recuperación a larga distancia.
- Sin multimodalidad: la torre de visión se ha eliminado, por lo que no procesa imágenes.
- Restricciones prácticas de licencia: Apache-2.0 permite uso comercial, pero las licencias del parche de capa de salida y del LoRA multilingüe integrados no se detallan en la model card; conviene verificarlas antes de un despliegue comercial.
- Dependencia de runtime: solo verificado en oMLX 0.8.5 con MLX 0.32.5 y `trust_remote_code: true`; la ejecución con `mlx_lm` o `mlx_vlm` estándar no está verificada y las cifras de memoria dependen de `qwen4_ple_ssd_offload: true`.
- El recuento de parámetros de Hugging Face está sin verificar y no debe usarse para derivar el tamaño de los pesos ni la VRAM.
- Rendimiento condicionado al hardware: los números provienen de un Apple M6 Mac mini de 32 GB; no hay mediciones enotros chips Apple Silicon ni en GPU NVIDIA.
- Ajustes de muestreo sugeridos para coreano: prompt de guarda y temperatura 0.25 con presence_penalty 0, según la evaluación posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JunhoKang/Qwen4-35B-A3B-KO-Ultra-192E-MLX
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX de partida: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Parche de capa de salida: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA multilingüe integrado: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante hermana con 160 expertos: https://huggingface.co/JunhoKang/Qwen4-35B-A3B-REAP160-ko-MLX
