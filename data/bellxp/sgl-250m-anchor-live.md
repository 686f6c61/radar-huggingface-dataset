# BellXP/sgl-250m-anchor-live

## Resumen

`sgl-250m-anchor-live` es un modelo de lenguaje de 308,8 millones de parámetros (unos 243M sin contar embeddings) desarrollado por BellXP. Se trata de un transformer con pesos compartidos entre iteraciones ("looped transformer") que aplica cinco pasadas sobre el mismo bloque de 16 capas, con un total de 308.838.401 parámetros y embeddings no atados a la cabeza LM. El modelo se entrena sobre aproximadamente 26.200 millones de tokens de FineWeb-Edu y emplea una receta de enrutamiento de gradientes denominada "Anchor Live".

La innovación principal es el esquema Sphere Gated Loop (SGL): los gradientes se cortan entre iteraciones del bucle (`backward_window = 1`), mientras que el ancla estática de la esfera `a0 = RMS_emb(embed(x))` se recalcula en vivo dentro de cada ventana hacia atrás. Esto permite entrenar tanto los embeddings como la puerta escalar de mezcla `α` con un coste de memoria de una sola ventana (19,2 GiB frente a 73,7 GiB en pico con retropropagación completa en el tiempo).

El modelo es relevante en el contexto de investigación sobre transformers recurrentes y profundidad computacional adaptable: permite extrapolación de profundidad en inferencia (K de 1 a 16) y salida temprana por ángulo de salida por token, manteniendo una perplejidad de validación estable (2,3734 nats, PPL 10,73). Su licencia MIT y su tamaño compacto lo hacen accesible para experimentación en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos entre iteraciones (looped transformer), 16 capas, GQA, SwiGLU, RoPE |
| Parametros totales | 308.838.401 (embeddings y cabeza LM no atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, precisión bfloat16) |

## Arquitectura y entrenamiento

El backbone consta de 16 capas con `d_model = 1024`, 16 cabezas de consulta y 4 cabezas KV (GQA), `head_dim = 64`, y un MLP SwiGLU con `intermediate_size = 4096` y proyección `gate_up_proj` fusionada. La codificación posicional es RoPE con `theta = 10.000` y longitud de contexto de 2048 tokens. Los extremos de la esfera usan `emb_norm` y `final_norm` sin pesos (`rms_norm_eps = 1e-6`). El bucle se repite `loop_times = 5` con `bypass = true` y una puerta escalar `α` entrenada que pasa de 0,5 a 0,7625.

El entrenamiento se realizó durante 25.000 pasos con batch de 512 × 2048 (unos 26.200 millones de tokens), optimizador AdamW con `lr = 5e-4` y decaimiento coseno, en bfloat16. El tokenizador es TinyLlama / LLaMA SentencePiece con `vocab_size = 32.000`. La receta Anchor Live corta los gradientes entre iteraciones (`backward_window = 1`) pero recalcula el ancla estática de la esfera en vivo dentro de cada ventana, de modo que embeddings y puerta `α` se entrenan con coste de memoria de una ventana (19,2 GiB frente a 73,7 GiB en pico). La supervisión es de entropía cruzada por ronda con peso `1/T`. La innovación destacable es la capacidad de extrapolación de profundidad fija (K de 1 a 16 con CE estable a partir de K=3) y la salida temprana por ángulo de salida por token.

## Capacidades

- Generación de texto autorregresiva con decodificación greedy y muestreo, según el ejemplo de uso de la model card.
- Razonamiento de lenguaje general medido en 10 tareas zero-shot (ARC, HellaSwag, LAMBADA, OBQA, PIQA, RACE, SciQ, WinoGrande).
- Extrapolación de profundidad en inferencia: `num_loops` configurable (K de 1 a 16) con perplejidad estable.
- Salida temprana por token mediante `exit_threshold` (ángulo de salida en radianes), con profundidad media de 3,05 a τ = 0,1.
- Soporte de `trust_remote_code` y código personalizado (`custom_code`) para cargar el modelo en transformers.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso explícito: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en transformers recurrentes: el modelo sirve como banco de pruebas reproducible para estudiar el efecto de la profundidad de bucle (K) y la salida temprana sobre la perplejidad y la calidad de generación.
- Experimentación con enrutamiento de gradientes: permite reproducir la receta Anchor Live y comparar coste de memoria (19,2 GiB frente a 73,7 GiB) y calidad frente a retropropagación completa en el tiempo.
- Generación de texto de dominio educativo: al entrenarse sobre FineWeb-Edu, encaja en tareas de continuación y explicación de contenido académico en inglés, con contexto de 2048 tokens.
- Prototipado rápido en una sola GPU: su tamaño de 308,8M parámetros en bfloat16 permite cargarlo y ejecutar inferencia en GPUs de consumo con suficiente VRAM, ideal para pruebas de concepto.
- Evaluación comparativa de profundidad adaptativa: la salida temprana por ángulo (τ configurable) permite medir el compromiso entre coste computacional y calidad en pipelines de generación.
- Base para fine-tuning ligero: la licencia MIT y el formato safetensors facilitan ajustes posteriores en tareas específicas de NLP sin restricciones de uso comercial.
- Estudio de eficiencia energética en inferencia: la reducción de profundidad efectiva (media 3,05 con τ = 0,1 frente a K = 5) permite medir ahorros de cómputo en despliegues reales.

## Benchmarks y rendimiento

Resultados verificados en el paso 25.000 según la model card.

| Metrica | Valor |
|---|---|
| CE de validación teacher-forced (K = 5, 4096 secuencias) | 2,3734 nats (PPL 10,73) |
| Extrapolación de profundidad fija (K = 1 / 2 / 3 / 4 / 5 / 6 / 8 / 16) | 2,4299 / 2,3790 / 2,3740 / 2,3734 / 2,3734 / 2,3734 / 2,3734 / 2,3735 |
| Puerta de ancla aprendida `α` | 0,7625 |
| Salida por ángulo de salida (τ = 0,1 rad) | profundidad media 3,05, CE 2,3740 (93,8% de salida en d = 3) |
| `gen_ppl` libre (n=512, 1024 tok, juez TinyLlama-1.1B) τ = 0,01 / 0,02 / 0,05 / 0,1 / 0,2 / 0,5 | 39,90 / 40,25 / 40,48 / 42,18 / 43,69 / 42,34 |
| Media zero-shot 10 tareas (`lm_eval`, `--prepend-bos`, K = 5) | 45,20 (+1,28 pp frente a pasada única 43,92) |

Desglose zero-shot de 10 tareas (`lm_eval 0.4.13`, `--prepend-bos`, K = 5):

| Avg | ARC-E | ARC-C | HellaSwag (acc_norm) | LAMBADA-OAI | LAMBADA-Std | OBQA (acc_norm) | PIQA (acc_norm) | RACE | SciQ | WinoGrande |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 45,20 | 58,92 | 25,51 | 41,40 | 34,33 | 25,40 | 32,80 | 66,76 | 30,72 | 81,40 | 54,78 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,6 GB de pesos (308,8M parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto de 2048 tokens.
- VRAM estimada en cuantización de 8 bits: no disponible (no se documentan cuantizaciones publicadas).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para bfloat16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); vLLM, llama.cpp, Ollama y TGI no están documentados como soportados en la información disponible.
- Latencia y throughput estimados: no disponible. La salida temprana por ángulo (τ) reduce la profundidad efectiva media a 3,05 con τ = 0,1, lo que reduce el cómputo frente a K = 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sgl-250m-anchor-live` | 308,8M | 2048 | Looped transformer, K configurable, salida temprana | MIT | Hugging Face |
| TinyLlama-1.1B | 1.100M | 2048 | Transformer estándar | Apache 2.0 | Hugging Face |
| Pythia-410M | 410M | 2048 | Transformer estándar | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | Transformer estándar | MIT | Hugging Face |

La comparación directa de rendimiento con estas alternativas no está disponible en la información proporcionada; los benchmarks publicados del modelo (media zero-shot de 45,20) no se acompañan de resultados de los modelos comparados en la misma configuración de evaluación.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente sobre FineWeb-Edu, un corpus educativo en inglés; el soporte de otros idiomas no está documentado y probablemente sea limitado.
- La longitud de contexto está fijada en 2048 tokens; no se documenta extensión de contexto.
- Riesgo de alucinación inherente a un modelo de 308,8M parámetros con 26.200 millones de tokens de entrenamiento; la calidad en tareas de conocimiento factual será inferior a modelos de mayor escala.
- El modelo requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código del autor; conviene auditar antes de desplegar en producción.
- No se documentan cuantizaciones (GGUF, GPTQ, AWQ) ni soporte en motores de inferencia populares como vLLM o llama.cpp, lo que limita las opciones de despliegue optimizado.
- Los benchmarks zero-shot son moderados (ARC-C 25,51, RACE 30,72, LAMBADA-OAI 34,33); no es adecuado para tareas que exijan razonamiento complejo o conocimiento extenso.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantía alguna sobre el rendimiento en dominios distintos al corpus de entrenamiento.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/sgl-250m-anchor-live
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
