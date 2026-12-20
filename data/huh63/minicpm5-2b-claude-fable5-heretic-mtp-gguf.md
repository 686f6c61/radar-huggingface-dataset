# hUh63/MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF

## Resumen
MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF es una cuantización en formato GGUF de un modelo derivado de la familia MiniCPM (2B parámetros) publicado por el usuario hUh63. Sobre el tronco original de 42 capas (2.516.756.480 parámetros congelados) se ha añadido una cabeza de predicción multi-token (MTP, *Multi-Token Prediction*) de 55.582.720 parámetros entrenada desde cero, con el objetivo de habilitar decodificación especulativa en llama.cpp. El tronco permanece byte a byte sin cambios; solo la capa 43 (la nueva) se entrena.

El modelo base es `saidutta69/MiniCPM5-2B-Claude-Fable5-heretic`, un `LlamaForCausalLM` de 381 tensores sin tensores MTP previos, por lo que la cabeza MTP es completamente nueva y sigue el diseño serial al estilo DeepSeek-V3. Se distribuyen dos cuantizaciones (Q4_K_M y Q8_0) generadas en una sola pasada desde BF16, manteniendo los 12 tensores de la cabeza MTP en BF16/F32 para no degradar la tasa de aceptación.

Su relevancia radica en que documenta de forma honesta y medible el rendimiento real de la decodificación especulativa en CPU: en este build concreto la especulación **ralentiza** la generación (factor 0,817× en Q4_K_M y 0,807× en Q8_0), con tasas de aceptación de ~0,23 en `n_max=1`. Es un caso de estudio útil sobre cuándo la decodificación especulativa no compensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`) con capa MTP adicional (estilo DeepSeek-V3 serial) |
| Parametros totales | 2.516.756.480 (tronco congelado) + 55.582.720 (cabeza MTP) ≈ 2.572.339.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (con imatrix), Q8_0, BF16 (origen) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (393 tensores), safetensors en el modelo base |

## Arquitectura y entrenamiento
El tronco es un transformer Llama de 42 capas con estado oculto de dimensión 2048. La cabeza MTP añade una capa 43 que sigue el esquema serial: toma el estado oculto final normalizado del tronco (`h_t`, 2048), lo concatena con el embedding del token `t+1` tras normalización (`enorm`, `hnorm`), proyecta de 4096 a 2048 mediante `eh_proj`, aplica una capa decoder Llama estándar (atención + FFN) y reutiliza el `lm_head` y la normalización final del tronco (compartidos, no copiados). Los parámetros nuevos son 55.582.720 (2,21 % del total). La capa decoder se inicializa (*warm-start*) desde la capa 42 del tronco.

El entrenamiento de la cabeza MTP usó 7.279 pasos de AdamW, batch 8, secuencia 256, learning rate 0,0002, semilla 771113, con el tronco congelado en BF16 y la cabeza en FP32. La pérdida bajó de 13,3797 a 3,8951 (media de los últimos 10 pasos: 3,0092). Solo se optimiza la entropía cruzada de un paso (`t+2`), sin pérdida conjunta multi-token. El dataset asociado es `saidutta69/fable-5-premium-v2`. Los 12 tensores de la cabeza MTP se mantienen en BF16 (matrices) y F32 (normas) en ambas cuantizaciones, lo que cuesta ~0,14 GiB.

## Capacidades
- Generación de texto conversacional en chino e inglés.
- Decodificación especulativa mediante cabeza MTP (requiere llama.cpp parcheado; ver limitaciones).
- Razonamiento y generación de código: no disponible de forma explícita en la información.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a zh y en según los metadatos.
- Capacidad especial: predicción multi-token (MTP) para acelerar inferencia por especulación.

## Casos de uso
- **Generación de texto en CPU con presupuesto de memoria ajustado**: el Q4_K_M ocupa 1,55 GiB y puede ejecutarse en equipos sin GPU mediante llama.cpp, adecuado para prototipos y entornos de desarrollo con RAM limitada.
- **Estudio de decodificación especulativa**: el modelo documenta tasas de aceptación y *throughput* medidos, por lo que sirve como banco de pruebas para evaluar si MTP compensa en un hardware concreto antes de invertir en modelos mayores.
- **Chat conversacional bilingüe zh/en de baja latencia en local**: con 2,6 GiB en Q8_0 cabe en portátiles y permite asistentes conversacionales sin conexión.
- **Integración en pipelines de CI/CD para pruebas de cuantización**: los archivos GGUF con 393 tensores y los metadatos `nextn_predict_layers=1` permiten validar flujos de cuantización con imatrix y verificar la integridad de cabezas MTP.
- **Investigación sobre arquitecturas MTP**: el diseño serial (capa 43 con `eh_proj`, `enorm`, `hnorm`) es reproducible y sirve de referencia para experimentos de cabezas de borrador sobre troncos Llama congelados.
- **Evaluación de perplejidad en corpus retenido**: el autor reporta PPL de 6,1835 (Q4_K_M) y 5,9099 (Q8_0) sobre un corpus no visto, útil como referencia para comparar cuantizaciones alternativas.

## Benchmarks y rendimiento

| Cuantización | PPL (retenido) | Aceptación borrador | tok/s base | tok/s con MTP | Speedup |
|---|---|---|---|---|---|
| Q4_K_M | 6,1835 | 0,2359 (88/373) | 51,73 | 42,23 | 0,817× |
| Q8_0 | 5,9099 | 0,2314 (87/376) | 33,89 | 27,34 | 0,807× |

| n_max | Aceptación Q4_K_M | tok/s Q4_K_M | Aceptación Q8_0 | tok/s Q8_0 |
|---|---|---|---|---|
| 1 | 0,2359 | 42,23 | 0,2314 | 27,34 |
| 2 | 0,1312 | 35,41 | 0,1326 | 24,99 |

Mediciones en CPU, 24 hilos, 10 prompts × 48 tokens, temperatura 0, `--no-cache-prompt`. La aceptación se lee de `llama-server` (`slot print_timings`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: ~1,55 GiB para Q4_K_M y ~2,60 GiB para Q8_0 (más overhead de contexto KV).
- GPU recomendadas: no disponible; el autor mide en CPU con 24 hilos.
- Cabe en GPU de consumo: sí, por tamaño (cualquier GPU con ≥4 GB de VRAM podría alojar Q4_K_M), aunque no hay mediciones en GPU.
- Opciones de despliegue: llama.cpp parcheado (obligatorio para MTP); `llama-server` reporta la aceptación del borrador. vLLM, Ollama y TGI no están documentados para este build.
- Latencia y throughput: 51,73 tok/s base y 42,23 tok/s con MTP en Q4_K_M (CPU, 24 hilos); 33,89 y 27,34 tok/s en Q8_0. La especulación reduce el throughput en este build.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF | ~2,57B (tronco 2,52B + MTP 55,6M) | no disponible | Apache-2.0 | GGUF en HF |
| saidutta69/MiniCPM5-2B-Claude-Fable5-heretic (base) | ~2,52B | no disponible | Apache-2.0 | safetensors en HF |
| MiniCPM estándar de 2B (referencia de familia) | ~2B | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias
- **Requiere llama.cpp parcheado**: upstream solo implementa grafos MTP para Qwen3.5, GLM, DeepSeek y MELLUM; un `LLM_ARCH_LLAMA` estándar no usa los tensores MTP y los trata como no usados.
- **La especulación no acelera en este build**: el speedup medido es 0,817× (Q4_K_M) y 0,807× (Q8_0) en CPU; la tasa de aceptación (~0,23) es baja y decae con `n_max=2` (~0,13).
- **Idiomas limitados**: solo chino e inglés; no hay soporte declarado para castellano.
- **Modelo derivado con modificaciones**: es un *fine-tune* "heretic" del base, con posibles sesgos o comportamientos alterados no documentados.
- **Riesgo de alucinación**: no evaluado en la información disponible; modelos de 2B suelen mostrar mayor propensión.
- **Contexto no especificado**: no se indica la longitud máxima de contexto.
- **Licencia Apache-2.0**: permite uso comercial, pero el autor recomienda revisar los avisos upstream incluidos en el fichero LICENSE.
- **Repositorio de 29,2 GB**: el tamaño declarado del repo es mucho mayor que los GGUF publicados; los artefactos de entrenamiento están en un repo privado `-diag`.

## Enlaces
- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-2B-Claude-Fable5-heretic-MTP-GGUF
- Modelo base: https://huggingface.co/saidutta69/MiniCPM5-2B-Claude-Fable5-heretic
- Dataset: https://huggingface.co/datasets/saidutta69/fable-5-premium-v2
- Discusión de referencia del diseño MTP: https://chat.deepseek.com/share/3fuc4vc1gr7dwgx7bi
