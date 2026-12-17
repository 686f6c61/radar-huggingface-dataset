# hUh63/MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF

## Resumen

MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF es una cuantización GGUF publicada por el usuario hUh63 sobre el modelo base saidutta69/MiniCPM5-2B-Claude-Fable5-heretic, un derivado de la familia MiniCPM de 2B parámetros. El repositorio añade una cabeza de predicción multi-token (MTP, Multi-Token Prediction) entrenada desde cero y acoplada al tronco congelado de 42 capas, orientada a decodificación especulativa en llama.cpp.

El tronco del transformer permanece byte a byte sin cambios; solo se entrena una nueva capa 43 con 55,6 millones de parámetros adicionales (el 2,21 % del total), siguiendo un diseño serial al estilo DeepSeek-V3. El repositorio distribuye dos cuantizaciones principales (Q4_K_M y Q8_0) generadas en una sola pasada desde BF16, además de artefactos de entrenamiento y scripts de reproducción.

El interés actual del modelo reside en que documenta de forma honesta y medible el rendimiento real de la especulación MTP en CPU: con aceptación de borrador en torno al 19 %, la decodificación especulativa resulta en una ralentización (factor 0,85×) frente a la generación normal, lo que convierte al repositorio en un caso de estudio útil sobre cuándo compensa o no la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (LlamaForCausalLM) con cabeza MTP serial añadida (capa 43) |
| Parametros totales | 2.516.756.480 (tronco congelado) + 55.582.720 (cabeza MTP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (con imatrix), Q8_0, BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (393 tensores por archivo cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El tronco es un transformer Llama de 42 capas y 2048 dimensiones ocultas con 2.516.756.480 parámetros congelados en BF16. Sobre él se injerta una cabeza MTP serial de una sola capa: la representación oculta final del tronco (`h_t`, 2048) se concatena con el embedding del token siguiente (`e = embed(t+1)`), se proyecta de 4096 a 2048 mediante `eh_proj`, pasa por una capa decoder Llama estándar (atención + FFN con sus norms) y finalmente se reutiliza la `final_norm` y el `lm_head` del tronco, que son compartidos y no copiados. La capa decoder nueva se inicializa en caliente desde la capa 42 del tronco.

El entrenamiento de la cabeza MTP consistió en 3.640 pasos de AdamW con batch 8, secuencia 256, learning rate 0,0002 y semilla 771113, con el tronco congelado en BF16 y la cabeza en FP32. La pérdida bajó de 11,5322 a 5,7799 (media de los últimos 10 pasos: 3,7800) usando únicamente cross-entropy de un paso (`t+2`), sin pérdida conjunta multi-token. Los 12 tensores de la cabeza MTP se mantienen en BF16 (matrices) y F32 (norms) en ambas cuantizaciones para no degradar la tasa de aceptación, lo que supone unos 0,14 GiB adicionales.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento y generación de código heredados del modelo base MiniCPM5-2B.
- Decodificación especulativa mediante cabeza MTP entrenada, con soporte de `llama.nextn_predict_layers = 1` y tres tensores `nextn` (`eh_proj`, `enorm`, `hnorm`).
- Inferencia en CPU (probada con 24 hilos) y en GPU mediante llama.cpp.
- Integración con `llama-server` (expone `slot print_timings` con tasa de aceptación del borrador) y `llama-cli`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Experimentación con decodificación especulativa en CPU: el repositorio incluye `eval.json` con tasas de aceptación y throughput medidos, lo que permite reproducir y comparar el impacto de MTP frente a decodificación normal en un nodo sin GPU.
- Despliegue de un chatbot ligero en local: con 1,55 GiB en Q4_K_M, el modelo cabe en equipos de consumo y puede servir conversaciones en chino e inglés mediante `llama-server`.
- Investigación sobre cabezas MTP: los scripts en `tools/` y `mtp_head.pt` permiten reproducir el entrenamiento de la capa 43 sobre el tronco congelado y estudiar el efecto de `n_max` en la aceptación.
- Evaluación de cuantizaciones con imatrix: el archivo `imatrix.dat` y las métricas de PPL en corpus retenido (6,1820 en Q4_K_M y 5,9099 en Q8_0) sirven como referencia para calibrar cuantizaciones de modelos de 2B.
- Generación de texto en entornos con recursos limitados: el modelo base de 2B parámetros y las cuantizaciones Q4_K_M/Q8_0 permiten ejecutar inferencia en portátiles o servidores sin acelerador.
- Estudio de degradación por cuantización en cabezas auxiliares: el diseño mantiene la cabeza MTP en BF16/F32 dentro de los GGUF cuantizados, lo que permite medir el coste en tamaño (~0,14 GiB) frente a la ganancia en aceptación.

## Benchmarks y rendimiento

Mediciones publicadas en `eval.json`, en CPU con 24 hilos, 10 prompts × 48 tokens, temperatura 0 y `--no-cache-prompt`:

| Cuantizacion | PPL (retenido) | Aceptacion borrador | Baseline tok/s | Con MTP tok/s | Speedup |
|---|---|---|---|---|---|
| Q4_K_M | 6.1820 | 0.1881 (73/388) | 26.84 | 22.73 | 0.847× |
| Q8_0 | 5.9099 | 0.1964 (76/387) | 18.07 | 15.49 | 0.857× |

Desglose por longitud de borrador (`n_max`):

| n_max | Aceptacion Q4_K_M | tok/s Q4_K_M | Aceptacion Q8_0 | tok/s Q8_0 |
|---|---|---|---|---|
| 1 | 0.1881 | 22.73 | 0.1964 | 15.49 |
| 2 | 0.1029 | 18.42 | 0.1074 | 14.76 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 1,55 GiB y Q8_0 2,60 GiB en disco; la inferencia requiere espacio adicional para el contexto KV.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) con margen amplio, y también en CPU.
- Rendimiento medido en CPU con 24 hilos: 26,84 tok/s en Q4_K_M sin MTP y 18,07 tok/s en Q8_0 sin MTP.
- Despliegue mediante llama.cpp (`llama-server` y `llama-cli`); requiere una versión parcheada de llama.cpp, ya que upstream solo implementa grafos MTP para Qwen3.5, GLM y DeepSeek.
- No se documentan requisitos para vLLM, TGI ni Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF | 2,52B + 55,6M MTP | No disponible | Apache 2.0 | GGUF | Cabeza MTP entrenada; cuantizaciones Q4_K_M y Q8_0 |
| saidutta69/MiniCPM5-2B-Claude-Fable5-heretic | 2,52B | No disponible | No disponible | safetensors | Modelo base sin MTP |
| Otros MiniCPM de 2B | ~2B | No disponible | No disponible | safetensors/GGUF | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- La decodificación especulativa con MTP resultó más lenta que la generación normal en las mediciones publicadas (factor 0,85×), por lo que no debe asumirse una ganancia de rendimiento.
- La tasa de aceptación del borrador es baja (~19 % con `n_max=1` y ~10 % con `n_max=2`), lo que limita el beneficio de la especulación.
- Requiere una versión parcheada de llama.cpp; el soporte MTP upstream no cubre esta arquitectura.
- El modelo solo declara soporte para chino e inglés; el rendimiento en otros idiomas no está documentado.
- Es un derivado con nombre que sugiere ajuste "heretic" (posible reducción de rechazos), pero no se documentan detalles del ajuste ni de posibles sesgos introducidos.
- No se han publicado evaluaciones estándar (MMLU, HumanEval, GSM8G) que permitan comparar la calidad del tronco frente a otros modelos de 2B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento (`saidutta69/fable-5-premium-v2`) deberían verificarse por separado antes de producción.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se documentan mitigaciones específicas.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF
- Modelo base: https://huggingface.co/saidutta69/MiniCPM5-2B-Claude-Fable5-heretic
- Dataset: https://huggingface.co/datasets/saidutta69/fable-5-premium-v2
- Discusión de referencia sobre el diseño MTP serial: https://chat.deepseek.com/share/3fuc4vc1gr7dwgx7bi
