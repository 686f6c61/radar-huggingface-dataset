# feedseawave/WeDLM-8B-Instruct-GGUF

## Resumen

WeDLM-8B-Instruct es un modelo de lenguaje de 8.190 millones de parámetros desarrollado por Tencent, construido sobre una arquitectura de difusión causal con decodificación paralela en lugar del esquema autorregresivo token a token convencional. Esta ficha describe la versión GGUF publicada por el usuario feedseawave, que permite ejecutar el modelo tanto en modo autorregresivo clásico como en modo de difusión paralela mediante una implementación específica en llama.cpp (PR #18731), identificada internamente con la arquitectura `wedlm`.

El interés de esta publicación reside en que traslada un modelo de difusión de texto a un formato cuantizado y ejecutable en hardware de consumo, con cinco niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16) y benchmarks medidos sobre HumanEval y GSM8K. La decodificación paralela permite desenmascarar varios tokens por paso, con aceleraciones de entre 1,10x y 1,66x frente al modo autorregresivo según cuantización y tarea, manteniendo una precisión muy cercana al modelo de referencia en FP16.

El modelo está orientado a generación de texto conversacional en inglés y chino, con soporte de razonamiento matemático y generación de código. Su licencia es personalizada (`wedlm-8b-instruct`), por lo que conviene revisar el archivo LICENSE antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con difusión de enmascaramiento y decodificación paralela (arquitectura `wedlm` en llama.cpp) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks se ejecutan con `-c 4096`) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | `wedlm-8b-instruct` (other, archivo LICENSE.txt en el repo) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es `tencent/WeDLM-8B-Instruct`, un transformer causal de aproximadamente 8.190 millones de parámetros que emplea un esquema de difusión sobre tokens enmascarados. En lugar de generar un token por paso, el modelo predice simultáneamente varios tokens enmascarados y los va desenmascarando de forma iterativa; la GGUF declara `wedlm.attention.causal = true`, `tokenizer.ggml.mask_token_id = 151665` y `diffusion.shift_logits = false`. En llama.cpp esto se implementa con una ruta de decodificación paralela (`llama-diffusion-cli`) que convive con la ruta autorregresiva estándar (`llama-cli` / `llama-completion`).

Los benchmarks de esta publicación usan una ventana de paralelismo de 16 tokens (`W16`) con umbral de entropía `e0.4` (y una variante `e0.6`), penalización de posición `0.02` y decodificación greedy (`--temp 0`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco describe innovaciones adicionales más allá del propio mecanismo de difusión causal y la decodificación paralela.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático: 91,36 % en GSM8K con Q8_0 y 91,21 % con F16.
- Generación de código: 78,05 % Pass@1 en HumanEval con Q8_0 y F16.
- Modo autorregresivo clásico compatible con `llama-cli` y `llama-completion`.
- Modo de difusión paralela con desenmascaramiento de varios tokens por paso (`llama-diffusion-cli`).
- Inferencia cuantizada en hardware de consumo (desde 6-8 GB de VRAM con Q4_K_M).
- Paridad numérica verificada entre PyTorch FP16 y llama.cpp F16 en pruebas de matemáticas, código y lógica (coincidencia exacta token a token en las tres).
- Soporte de KV cache con cuantización Q8 (variante `Q8KV` en los benchmarks).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de código en local: con Q4_K_M (4,68 GiB) el modelo cabe en GPUs de 6-8 GB y alcanza 74,39 % en HumanEval, adecuado para autocompletado y generación de funciones en entornos sin conexión.
- Razonamiento matemático en estaciones de trabajo: Q8_0 mantiene 91,36 % en GSM8K con 8,11 GiB, útil para resolución de problemas aritméticos y verificación de cálculos en pipelines internos.
- Despliegue en GPUs de gama media: la variante Q4_K_M con decodificación paralela alcanza 59,52 tok/s en L4 frente a 44,48 tok/s en autorregresivo, lo que mejora el throughput en servicios de generación de texto.
- Prototipado de investigación sobre difusión de texto: permite comparar modos autorregresivo y difusión sobre el mismo checkpoint, con paridad verificada frente a PyTorch FP16.
- Asistentes conversacionales bilingües inglés-chino: el modelo cubre ambos idiomas, aunque no se documenta su rendimiento en otras lenguas.
- Evaluación de cuantizaciones: los cinco archivos publicados permiten medir el compromiso entre tamaño, velocidad y precisión en HumanEval y GSM8K antes de fijar una configuración de producción.
- Inferencia en CPU o GPU modesta con llama.cpp: el formato GGUF y la integración con `llama-diffusion-cli` permiten ejecutar el modelo sin pila de PyTorch.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, `-ngl 99 -c 4096`). Referencia FP16 del modelo original: HumanEval 80,49 %, GSM8K 92,27 %.

| Cuantización | GSM8K (WeDLM e0.4) | HumanEval (WeDLM / AR) | Tamaño |
|---|---:|---|---:|
| Q4_K_M | 90,37 % (91,21 % con Q8 KV) | 74,39 % / 75,00 % | 4,68 GiB |
| Q5_K_M | 89,76 % | 71,95 % / 78,66 % | 5,45 GiB |
| Q6_K | 89,99 % | 73,17 % / 78,66 % | 6,26 GiB |
| Q8_0 | 91,36 % | 78,05 % / 78,66 % | 8,11 GiB |
| F16 | 91,21 % | 78,05 % / 77,44 % | 15,26 GiB |

Velocidad en NVIDIA L4 (HumanEval y GSM8K):

| Configuración | HumanEval tok/s | Aceleración | GSM8K tok/s | Aceleración |
|---|---:|---:|---:|---:|
| Q4_K_M AR | 44,39 | 1,00x | 44,48 | 1,00x |
| Q4_K_M WeDLM e0.4 | 48,71 | 1,10x | 59,52 | 1,34x |
| Q4_K_M WeDLM e0.6 | 54,35 | 1,22x | 67,33 | 1,51x |
| Q8_0 AR | 28,04 | 1,00x | no disponible | — |
| Q8_0 WeDLM e0.4 | 35,71 | 1,27x | 45,28 | ~1,61x |
| F16 AR | 16,15 | 1,00x | 16,20 | 1,00x |
| F16 WeDLM e0.4 | 20,81 | 1,29x | 26,75 | ~1,66x |

En Tesla T4, Q5_K_M y Q6_K en modo difusión alcanzan 28,36 y 26,08 tok/s en GSM8K respectivamente. La media de tokens por paso en difusión oscila entre 1,63 y 2,49 según configuración, frente a 1,00 del modo autorregresivo.

## Requisitos de hardware

- VRAM estimada: 4,68 GiB (Q4_K_M), 5,45 GiB (Q5_K_M), 6,26 GiB (Q6_K), 8,11 GiB (Q8_0) y 15,26 GiB (F16), sin contar el KV cache.
- GPU recomendadas: NVIDIA L4 y Tesla T4 son las empleadas en los benchmarks publicados; A100 y H100 no aparecen en los datos disponibles.
- Cabe en GPU de consumo: Q4_K_M en tarjetas de 6-8 GB; Q8_0 requiere al menos 8-10 GB; F16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, con `llama-cli`/`llama-completion` para modo autorregresivo y `llama-diffusion-cli` para difusión paralela (PR #18731 de ggml-org/llama.cpp). No se documenta soporte de vLLM, TGI ni Ollama.
- Throughput medido en L4: entre 20,81 y 54,35 tok/s en HumanEval y entre 26,75 y 67,33 tok/s en GSM8K según cuantización y umbral de entropía.
- El repositorio ocupa 56,4 GB en total, aunque cada archivo individual pesa entre 4,68 y 15,26 GiB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia interna, el propio modelo base `tencent/WeDLM-8B-Instruct` en FP16 reporta HumanEval 80,49 % y GSM8K 92,27 %, frente a 78,05 % y 91,21 % respectivamente en la versión GGUF F16 de esta publicación.

| Modelo | Parámetros | Contexto | HumanEval | GSM8K | Licencia |
|---|---|---:|---:|---:|---|
| WeDLM-8B-Instruct GGUF (Q8_0) | 8,19 B | no disponible | 78,05 % | 91,36 % | `wedlm-8b-instruct` |
| WeDLM-8B-Instruct (base, FP16) | 8,19 B | no disponible | 80,49 % | 92,27 % | no disponible |
| Alternativas de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declaran inglés y chino; no hay datos de rendimiento en castellano ni en otras lenguas.
- La licencia es personalizada (`wedlm-8b-instruct`, clasificada como "other"); es obligatorio revisar LICENSE.txt antes de cualquier uso comercial.
- La decodificación paralela degrada la precisión en código en varias cuantizaciones: Q5_K_M baja de 78,66 % (AR) a 71,95 % (difusión) y Q6_K de 78,66 % a 73,17 %.
- El umbral de entropía alto (e0.6) acelera más pero reduce precisión: 70,73 % en HumanEval frente a 74,39 % con e0.4.
- El soporte de difusión depende de un PR concreto de llama.cpp (#18731); sin esa versión, solo está disponible el modo autorregresivo.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La longitud de contexto no está especificada; los benchmarks usan 4.096 tokens, por lo que no hay evidencia de comportamiento con ventanas mayores.
- El rendimiento medido se limita a NVIDIA L4 y Tesla T4; no hay datos para A100, H100 ni GPUs de consumo domésticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/tencent/WeDLM-8B-Instruct
- Licencia: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF/blob/main/LICENSE.txt
- PR de llama.cpp con soporte `wedlm`: https://github.com/ggml-org/llama.cpp/pull/18731
