# feedseawave/WeDLM-8B-Instruct-GGUF

## Resumen

WeDLM-8B-Instruct-GGUF es la versión cuantizada en formato GGUF del modelo tencent/WeDLM-8B-Instruct, un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) basado en una arquitectura propietaria denominada `wedlm` que combina decodificación autorregresiva con decodificación paralela de difusión causal. Lo publica el usuario feedseawave, que también mantiene una bifurcación de llama.cpp con el soporte nativo para esta arquitectura.

El modelo resuelve un problema concreto: permitir ejecutar en hardware de consumo un modelo de difusión de lenguaje con decodificación paralela, algo que hasta ahora requería implementaciones en PyTorch. Los ficheros GGUF funcionan tanto en modo autorregresivo clásico (con `llama-cli` o `llama-completion`) como en modo de difusión paralela con streaming causal (con `llama-diffusion-cli`), lo que abre la puerta a acelerar la inferencia entre 1,10x y 1,66x según la cuantización y la tarea.

La relevancia actual del modelo radica en que demuestra que la decodificación paralela por difusión puede llevarse a llama.cpp con paridad numérica verificada frente a la implementación de referencia en PyTorch FP16, manteniendo la precisión en tareas de matemáticas y código. El repositorio ocupa 56,4 GB e incluye cinco cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16) con benchmarks detallados sobre HumanEval y GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `wedlm` (transformer causal con soporte de decodificación paralela por difusión) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks usan `-c 4096`) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | en, zh |
| Licencia | `wedlm-8b-instruct` (licencia personalizada, etiquetada como `other`) |
| Formato de pesos | GGUF (también existen pesos originales en el repositorio base tencent/WeDLM-8B-Instruct) |

## Arquitectura y entrenamiento

La arquitectura `wedlm` es un transformer causal (`wedlm.attention.causal = true`) con un tokenizer que incluye un token de máscara dedicado (`tokenizer.ggml.mask_token_id = 151665`) y un vocabulario de 151.936 tokens. El modelo base incorpora un mecanismo de decodificación paralela por difusión que permite desenmascarar varios tokens por paso, con un parámetro de ventana (`W=16`) y un umbral de entropía (`entropy_threshold=0.4`) que controlan cuántos tokens se generan simultáneamente. El flag `diffusion.shift_logits = false` indica que los logits no se desplazan en el proceso de difusión.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card del repositorio GGUF no los menciona y se remite al modelo base tencent/WeDLM-8B-Instruct. La innovación técnica destacable es la integración del modo de difusión paralela en llama.cpp mediante la bifurcación `feat/wedlm-parallel-diffusion`, con paridad numérica verificada: en tres tareas de paridad (matemáticas, código y lógica) la comparación token a token entre PyTorch FP16 y llama.cpp F16 da coincidencia exacta en los 128, 37 y 128 tokens respectivamente, con un único paso de diferencia en la tarea de lógica (56 vs 57 pasos).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático: 91,36% en GSM8K con Q8_0 en modo difusión.
- Generación de código: 78,05% Pass@1 en HumanEval con Q8_0 y F16.
- Decodificación paralela por difusión: genera varios tokens por paso (hasta 2,49 tokens/paso de media en GSM8K con `e0.6`).
- Modo autorregresivo clásico compatible con `llama-cli` y `llama-completion`.
- Modo de difusión con streaming causal mediante `llama-diffusion-cli`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en local sobre GPU de consumo: con Q4_K_M (4,68 GiB) el modelo cabe en GPUs de 6-8 GB y ofrece 75,00% Pass@1 en HumanEval en modo autorregresivo, adecuado para asistentes de programación offline.
- Razonamiento matemático en entornos con VRAM limitada: Q4_K_M alcanza 90,83% en GSM8K en modo AR y 90,37% en modo difusión, suficiente para tutoría o verificación de cálculos sin depender de la nube.
- Aceleración de inferencia en servidores con GPU modesta: en una NVIDIA L4, el modo difusión con Q4_K_M y `e0.6` logra 1,51x de speedup en GSM8K (67,33 tok/s frente a 44,48 tok/s en AR), útil para servicios de generación de texto con latencia ajustada.
- Despliegue en GPUs Tesla T4: las cuantizaciones Q5_K_M y Q6_K se han validado en T4 con 28,36 y 26,08 tok/s respectivamente en GSM8K, lo que permite servir el modelo en infraestructura de gama media ya existente.
- Evaluación e investigación en decodificación paralela: la paridad verificada entre PyTorch FP16 y llama.cpp F16 permite usar esta versión GGUF como referencia reproducible para estudiar el comportamiento de modelos de difusión de lenguaje.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el modelo soporta ambos idiomas y su ventana de contexto de al menos 4096 tokens (usada en los benchmarks) cubre conversaciones multi-turno habituales.
- Integración en pipelines de CI/CD para generación de tests: el modo AR con Q8_0 mantiene 78,66% en HumanEval y puede ejecutarse en llama.cpp sin dependencias de PyTorch.

## Benchmarks y rendimiento

Resultados de HumanEval (164 problemas, NVIDIA L4, greedy, `-ngl 99 -c 4096`):

| Ejecución | Pass@1 | Tok/paso | Tok/s E2E | Speedup vs AR |
|---|---:|---:|---:|---:|
| Q4_K_M AR | 75,00% (123/164) | 1,00 | 44,39 | 1,00x |
| Q4_K_M WeDLM W16 e0.4 | 74,39% (122/164) | 1,73 | 48,71 | 1,10x |
| Q4_K_M WeDLM W16 e0.6 | 70,73% (116/164) | 1,97 | 54,35 | 1,22x |
| Q5_K_M AR | 78,66% (129/164) | 1,00 | 39,43 | 1,00x |
| Q5_K_M WeDLM W16 e0.4 | 71,95% (118/164) | 1,75 | 44,71 | 1,13x |
| Q6_K AR | 78,66% (129/164) | 1,00 | 34,63 | 1,00x |
| Q6_K WeDLM W16 e0.4 | 73,17% (120/164) | 1,63 | 37,44 | 1,08x |
| Q8_0 AR | 78,66% (129/164) | 1,00 | 28,04 | 1,00x |
| Q8_0 WeDLM W16 e0.4 | 78,05% (128/164) | 1,71 | 35,71 | 1,27x |
| F16 AR | 77,44% (127/164) | 1,00 | 16,15 | 1,00x |
| F16 WeDLM W16 e0.4 | 78,05% (128/164) | 1,68 | 20,81 | 1,29x |

Resultados de GSM8K (1.319 problemas):

| Ejecución | GPU | Precisión | Tok/paso | Tok/s E2E | Speedup vs AR |
|---|---|---:|---:|---:|---:|
| Q4_K_M AR | L4 | 90,83% (1198/1319) | 1,00 | 44,48 | 1,00x |
| Q4_K_M WeDLM W16 e0.4 | L4 | 90,37% (1192/1319) | 2,17 | 59,52 | 1,34x |
| Q4_K_M WeDLM W16 e0.4 Q8KV | L4 | 91,21% (1203/1319) | 2,17 | 56,45 | 1,27x |
| Q4_K_M WeDLM W16 e0.6 | L4 | 89,08% (1175/1319) | 2,49 | 67,33 | 1,51x |
| Q5_K_M WeDLM W16 e0.4 | T4 | 89,76% (1184/1319) | 2,20 | 28,36 | no disponible |
| Q6_K WeDLM W16 e0.4 | T4 | 89,99% (1187/1319) | 2,21 | 26,08 | no disponible |
| Q8_0 WeDLM W16 e0.4 | L4 | 91,36% (1205/1319) | 2,22 | 45,28 | ~1,61x |
| F16 WeDLM W16 e0.4 | L4 | 91,21% (1203/1319) | 2,23 | 26,75 | ~1,66x |

Referencia FP16 del modelo original (tencent/WeDLM): HumanEval 80,49%, GSM8K 92,27%.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 4,68 GiB, Q5_K_M 5,45 GiB, Q6_K 6,26 GiB, Q8_0 8,11 GiB, F16 15,26 GiB (tamaños de fichero; la VRAM real debe sumar el contexto KV cache).
- GPUs validadas en los benchmarks: NVIDIA L4 y Tesla T4.
- Cabe en GPU de consumo: Q4_K_M en GPUs de 6-8 GB, Q5_K_M y Q6_K en GPUs de 8 GB, Q8_0 en GPUs de 10-12 GB, F16 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp con la bifurcación `feedseawave/llama.cpp` (rama `feat/wedlm-parallel-diffusion`), mediante `llama-cli`/`llama-completion` en modo AR o `llama-diffusion-cli` en modo difusión. Compatible con endpoints según el tag `endpoints_compatible`.
- Throughput medido en L4: 44,39 tok/s (Q4_K_M AR) hasta 67,33 tok/s (Q4_K_M difusión e0.6) en GSM8K; 16,15 tok/s (F16 AR) hasta 20,81 tok/s (F16 difusión) en HumanEval.
- Throughput medido en T4: 28,36 tok/s (Q5_K_M difusión) y 26,08 tok/s (Q6_K difusión) en GSM8K.
- Optimización de muestreo en CPU: la model card menciona la sustitución del softmax-entropía monohilo sobre 16 x 151.936 logits por paso por una versión fusionada multihilo, sin cifras concretas de mejora.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | GSM8K | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| WeDLM-8B-Instruct-GGUF (Q8_0) | 8,19 B | no disponible | 78,05% | 91,36% | `wedlm-8b-instruct` | GGUF |
| WeDLM-8B-Instruct (FP16, referencia) | 8,19 B | no disponible | 80,49% | 92,27% | `wedlm-8b-instruct` | safetensors (repo base) |
| Modelos comparables de 8B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de la misma categoría para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Licencia personalizada `wedlm-8b-instruct` (etiquetada como `other`): es imprescindible revisar el fichero LICENSE.txt del repositorio antes de cualquier uso comercial.
- El modo de difusión paralela puede degradar la precisión en código: Q5_K_M baja de 78,66% (AR) a 71,95% (difusión) y Q6_K de 78,66% a 73,17% en HumanEval.
- El umbral de entropía `e0.6` acelera más pero pierde precisión: en HumanEval Q4_K_M cae a 70,73% frente al 75,00% en AR.
- Requiere una bifurcación específica de llama.cpp (`feat/wedlm-parallel-diffusion`); no funciona con versiones estándar de llama.cpp ni con otras herramientas de inferencia sin soporte de la arquitectura `wedlm`.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Sesgos conocidos: no documentados en la información proporcionada.
- Longitud de contexto oficial no declarada; los benchmarks se ejecutaron con `-c 4096`.
- El repositorio ocupa 56,4 GB, lo que exige espacio en disco considerable si se descargan todas las cuantizaciones.
- Los benchmarks se han ejecutado en un conjunto limitado de GPUs (L4 y T4); el rendimiento en otras tarjetas puede variar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/tencent/WeDLM-8B-Instruct
- Bifurcación de llama.cpp con soporte `wedlm`: https://github.com/feedseawave/llama.cpp/tree/feat/wedlm-parallel-diffusion
- Licencia: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF/blob/main/LICENSE.txt
- Scripts de evaluación de referencia: repositorio `tencent/WeDLM` (referenciado en la model card, sin URL directa en la información proporcionada)
