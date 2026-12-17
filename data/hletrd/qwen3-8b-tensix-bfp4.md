# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una exportación cuantizada de Qwen/Qwen3-8B empaquetada en formato block-floating-point (BFP) específicamente para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo lo publica la cuenta hletrd (proyecto comunitario Xylolabs) y requiere el runtime `tensix-runner` para su ejecución en hardware Tenstorrent. No es un modelo nuevo: es una conversión del Qwen3-8B original (8.200 millones de parámetros, 36 capas, contexto nativo de 32.768 tokens ampliable a 131.072 con YaRN) que mantiene su licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un LLM de 8B en aceleradores Tenstorrent con precisión de 4 y 8 bits por bloques, reduciendo el tamaño en disco de ~16 GB (bf16) a 7,164 GB en la variante `bfp4-packed` y 9,881 GB en `bfp8-packed`. El modelo incluye dos carpetas de pesos empaquetados en tiles Tensix y benchmarks medidos en Blackhole p300c con 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3), GQA con 32 cabezas Q y 8 KV, 36 capas |
| Parametros totales | 8,2B (6,95B no-embedding) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | `bfloat4_b` (MLP) + `bfloat8_b` (atención) en `bfp4-packed`; `bfloat8_b` (atención y MLP) en `bfp8-packed`; resto en `bf16` |
| Idiomas soportados | 100+ idiomas y dialectos (según model card de Qwen3-8B); la evaluación KL del empaquetado cubre inglés y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (BFP); desempacables a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso de 36 capas con atención de consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave-valor, 8.200 millones de parámetros totales y 6.950 millones sin contar embeddings. El modelo base fue entrenado por Alibaba Qwen con preentrenamiento y postentrenamiento, e incluye soporte de modo pensamiento (thinking mode) y modo no-pensamiento conmutables dentro del mismo modelo, además de capacidades de agente y multilingüismo.

La innovación de esta exportación es el formato block-floating-point empaquetado en tiles Tensix (`bfloat4_b` para MLP y `bfloat8_b` para atención y MLP según la variante), generado con el pipeline GPTQ de Xylolabs (`tensix-bfp-gptq`). La calidad se mide por divergencia KL frente al modelo original: 0,0342 para `bfp4-packed` y 0,0010 para `bfp8-packed`, evaluado sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se detallan hiperparámetros de cuantización ni el número de tokens usados en el calibrado.

## Capacidades

- Generación de texto, razonamiento lógico, matemáticas y generación de código (heredadas de Qwen3-8B).
- Modo pensamiento y modo no-pensamiento conmutables en el mismo modelo.
- Soporte de tool calling / function calling y capacidades de agente multi-paso.
- Multilingüe: más de 100 idiomas y dialectos según la model card del modelo base.
- Alineamiento con preferencias humanas orientado a escritura creativa, role-play y diálogo multi-turno.
- Decodificación greedy con paridad 32/32 verificada en 1 chip y en TP2 en Blackhole p300c.
- No dispone de visión, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un LLM de 8B en Blackhole p300c o Wormhole usando `tensix-runner`, con 68,86 tok/s en decodificación (batch 1, 1 chip) y 3.864 tok/s en prefill pp512.
- Servicio de chat multi-turno con contexto largo: los 32.768 tokens nativos (y 131.072 con YaRN) permiten mantener conversaciones extensas con historial completo sin truncar.
- Asistentes de código en entornos con NPU: el soporte de tool calling y modo pensamiento permite integrar el modelo en flujos de generación y revisión de código con llamadas a herramientas.
- Despliegue de bajo consumo energético: con 80,8 W y 1,109 J/token en `bfp4-packed` sobre 1 chip, es adecuado para entornos con restricciones térmicas o de energía.
- Escalado por tensor parallelism: la variante `bfp4-packed` en TP2 alcanza 109,79 tok/s con 147,9 W, útil para servir más carga con dos chips.
- Evaluación e investigación de cuantización BFP: los ficheros `bfp4-packed` y `bfp8-packed` permiten estudiar el compromiso precisión/rendimiento (KL 0,0342 frente a 0,0010) en hardware Tensix.
- Traducción y procesamiento multilingüe: el modelo base cubre más de 100 idiomas, aunque la validación KL del empaquetado solo se publica para inglés y coreano.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |

Calidad de cuantización (divergencia KL sobre 16.240 posiciones en inglés y coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,0010 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta exportación concreta.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y Wormhole); no está pensado para GPU NVIDIA/AMD en su formato empaquetado.
- Tamaño en disco: 7,164 GB (`bfp4-packed`) y 9,881 GB (`bfp8-packed`); el repositorio completo ocupa 14,5 GB.
- Memoria: los benchmarks se ejecutan en TT-QuietBox 2 con 1, 2 y 4 chips Blackhole p300c; no se especifica la VRAM equivalente.
- Consumo: 80,8 W (1 chip, `bfp4-packed`), 147,9 W (TP2) y 207,8 W (TP4).
- Despliegue: requiere `tensix-runner` (commit `e4361257` o posterior) y `ttnn 0.83.0`; para Transformers hay que desempaquetar a bf16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput: 68,86 tok/s en decodificación con 1 chip y 109,79 tok/s en TP2 (batch 1, `bfp4-packed`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 | 8,2B | 32.768 (131.072 con YaRN) | BFP4/BFP8 empaquetado | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen3-8B (original) | 8,2B | 32.768 (131.072 con YaRN) | bf16 | Apache 2.0 | GPU / CPU genéricos |
| Qwen3-8B-Tensix-BFP8 (`bfp8-packed`) | 8,2B | 32.768 | BFP8 empaquetado | Apache 2.0 | NPU Tenstorrent Tensix |

Frente al Qwen3-8B original en bf16, esta exportación reduce el tamaño a 7,164 GB (BFP4) o 9,881 GB (BFP8) a costa de una divergencia KL de 0,0342 o 0,0010 respectivamente, y restringe la ejecución a hardware Tenstorrent. No se dispone de comparativas con otros modelos de 8B cuantizados para GPU en la información proporcionada.

## Limitaciones y advertencias

- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Solo se ejecuta en hardware Tensix con `tensix-runner`; para usarlo en Transformers hay que desempaquetar a bf16, perdiendo la ventaja de tamaño.
- La evaluación de calidad KL del empaquetado solo cubre inglés y coreano; no hay validación publicada en otros idiomas ni en tareas de razonamiento o código.
- La cuantización BFP4 introduce una divergencia KL de 0,0342, mayor que la de BFP8 (0,0010); para tareas sensibles a precisión conviene la variante `bfp8-packed`.
- El modelo base puede alucinar y presenta los sesgos habituales de los LLM entrenados con datos web; no se documentan sesgos específicos de esta exportación.
- Licencia Apache 2.0 heredada del modelo base, con cambios listados en `NOTICE`; no se indican restricciones adicionales para uso comercial.
- Los benchmarks publicados son de rendimiento en Blackhole p300c con batch 1; no hay datos de latencia en otros escenarios ni de calidad en tareas downstream.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
