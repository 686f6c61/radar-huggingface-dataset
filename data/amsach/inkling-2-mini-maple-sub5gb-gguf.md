# AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF

## Resumen

Inkling-2-Mini-MAPLE-Sub5GB-GGUF es una cuantización podada y comprimida del modelo base `thinkingmachines/Inkling-2-Mini` (26.4B parámetros totales, 3.4B activos, arquitectura Mixture-of-Experts con 128 expertos enrutados por capa y bucle de 3x sobre las capas 6-17). La ficha corresponde a la release oficial Sub-5GB de MAPLE (Mass-Aware Pruning of Looped MoEs), publicada por el usuario AmSach, que reduce el modelo a menos de 5 GB en disco para que quepa al 100% en VRAM de GPUs de gama de entrada con 6 GB, como la RTX 4050 o 3050 Laptop.

El interés principal radica en que elimina el cuello de botella de offload a CPU que sufren las cuantizaciones sin podar del modelo base: en una RTX 4050 6GB, la generación pasa de 3,38 tok/s (UD-IQ3_XXS, 18/49 capas en GPU) a 35,83 tok/s (MAPLE 64exp-Work, 49/49 capas en GPU). Se distribuyen dos checkpoints en formato GGUF IQ2_XXS: `64exp-Work` (4,85 GB, 64/128 expertos, 50,0% de retención) y `56exp-Blended` (4,39 GB, 56/128 expertos, 43,8% de retención, orientado a contexto de 16k).

La model card incluye un aviso de auditoría de calidad (2026-12-22) que advierte de que los checkpoints actuales tienen problemas graves de coherencia aritmética y lingüística por una calibración insuficiente del imatrix, y recomienda usar `AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF` como alternativa verificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con bucle de capas (3x sobre capas 6-17, 48 capas virtuales) |
| Parámetros totales | 26.4B (base); 12.306.990.080 según metadatos del Hub para el checkpoint |
| Parámetros activos | 3.4B (5.4B efectivos por el bucle 3x) |
| Longitud de contexto | 8.192 (64exp-Work) / 16.384 (56exp-Blended) recomendados |
| Tipos de cuantización | IQ2_XXS (GGUF), calibrado con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer Mixture-of-Experts con 26.4B parámetros totales, 3.4B parámetros activos y 128 expertos enrutados por capa. Incorpora una técnica de bucle de capas (`inkling2_loop`) que reutiliza las capas 6 a 17 tres veces, generando 48 capas virtuales y elevando los parámetros efectivos a 5.4B. Esta arquitectura está orientada a razonamiento y generación de texto conversacional.

Sobre el modelo base se aplica MAPLE (Mass-Aware Pruning of Looped MoEs), una técnica de podado de expertos guiada por masa que reduce el número de expertos enrutados por capa (de 128 a 64 o 56) antes de la cuantización a IQ2_XXS. La poda se calibra con un imatrix, aunque la propia model card advierte de que los checkpoints actuales usaron un imatrix local de solo 12,7 KB (162 líneas, ~3K tokens, `min_calls=1`, `r=0.348`), frente a los 8.238 chunks del imatrix de Unsloth, lo que causó un colapso de coherencia aritmética y lingüística. Además, el scorer heredado `maple_profile_inkling2.py` usaba `counts * sqrt(in_sum2_mean)`, con una superposición del 94,5% respecto a un podado puramente por frecuencia, y omitía la ponderación por norma de activación `||W_down(act(x))||` usada en REAP; esto se ha corregido con un gate de adecuación de calibración y un modo `reap_scale_proxy` en `AmSach/maple`.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no declarados en la card).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), con nivel de esfuerzo configurable (`Thinking effort level`, valor recomendado 0.2 en el Modelfile actualizado).
- Generación de código: HumanEval reportado en 78,0% para el checkpoint 64exp-Work en la tabla de variantes (aunque el aviso de auditoría posterior rebaja GSM8K a 13,3%-22,0% y ARC-AGI a 0,0%).
- Razonamiento matemático (GSM8K) y de agentes (TechAgent@20), con resultados degradados según el aviso de auditoría.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp / Ollama.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Inferencia local en portátil con GPU de 6 GB: el modelo cabe al 100% en VRAM (4.400 MiB de pico para 64exp-Work con KV en Q8_0), lo que permite generar a ~35 tok/s en una RTX 4050 Laptop sin offload a CPU, un escenario inviable con las cuantizaciones sin podar (3,38 tok/s con UD-IQ3_XXS).
- Prototipado de agentes conversacionales en entornos sin GPU de centro de datos: con 8k-16k de contexto y licencia Apache 2.0, sirve para desarrollar y depurar pipelines de razonamiento multi-paso en local antes de escalar a modelos mayores.
- Generación de código asistida en IDE local: el checkpoint 64exp-Work reporta 78,0% en HumanEval en la tabla de variantes (aunque con la advertencia de calidad vigente), suficiente para autocompletado y explicación de fragmentos en un portátil.
- Experimentación con técnicas de podado de MoE: el repositorio `AmSach/maple` y los scripts de calibración permiten reproducir y comparar estrategias de selección de expertos (frecuencia frente a REAP) sobre un modelo de 26.4B en hardware de consumo.
- Servicio de chat de bajo coste con Ollama: el Modelfile `Modelfile.inkling2` facilita el despliegue con los parámetros de muestreo oficiales (`temperature 1.0`, `top_p 1.0`, `top_k 0`, `min_p 0.0`).
- Evaluación comparativa de cuantizaciones GGUF: los datos de `llama-bench` publicados (pp512 y tg128) permiten usar el modelo como referencia para medir el impacto del podado en throughput y calidad.

## Benchmarks y rendimiento

Datos de `llama-bench -r 10` en RTX 4050 6GB Laptop (6.141 MiB VRAM, 96-bit, 192 GB/s, 50W TGP), llama.cpp b12774+ con Flash Attention y CUDA 12.4:

| Configuración | Tamaño en disco | Offload GPU | pp512 (t/s) | tg128 (t/s) |
|---|---|---|---|---|
| Unpruned UD-IQ3_XXS | 11,66 GB | 18/49 capas | 12,36 ± 0,59 | 3,38 ± 0,51 |
| Unpruned UD-IQ2_XXS | 8,49 GB | 14/49 capas | 83,04 ± 0,50 | 12,13 ± 0,84 |
| MAPLE 64exp-Work (flagship) | 4,85 GB | 49/49 capas | 546,41 ± 1,94 | 35,83 ± 1,17 |
| MAPLE 56exp-Blended (16k) | 4,39 GB | 49/49 capas | 550,04 ± 1,34 | 36,08 ± 0,13 |

Calidad (según el aviso de auditoría del 22-12-2026, que contradice parcialmente la tabla de variantes):

| Checkpoint | WT2 PPL @20ch | WT2 PPL @40ch | GSM8K | ARC-AGI | TechAgent@20 |
|---|---|---|---|---|---|
| 64exp-Work | 37,39 | 30,01 | 13,3%-22,0% | 0,0% | no disponible |
| 56exp-Blended | 30,81 | no disponible | 14,0% | no disponible | 50,0% |

Referencia del modelo base BF16 (26.4B, 128 exp): SWE-v 79,2%, ARC-v1 84,5%. El checkpoint recomendado por el autor, `AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF` (7,90 GB, 108/128 expertos), reporta WT2 PPL 7,39, HumanEval 89,02%, GSM8K 98,0% y TechAgent@20 95,0%.

## Requisitos de hardware

- VRAM estimada: 4.400 MiB de pico para 64exp-Work con KV en Q8_0 y contexto de 8.192; 4.020 MiB para 56exp-Blended con contexto de 16.384.
- GPU objetivo: NVIDIA GeForce RTX 4050 / 3050 Laptop (6 GB). Cabe al 100% en VRAM sin offload.
- GPU de gama superior (RTX 4090, A100, H100): compatibles, pero el modelo está optimizado para el escenario de 6 GB; no hay datos de rendimiento en esas GPUs.
- Despliegue: llama.cpp (b12774+ recomendado), Ollama (Modelfile incluido), compatible con endpoints.
- Throughput medido en RTX 4050: 546-550 t/s en prompt processing (pp512) y 35,8-36,1 t/s en generación (tg128).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño en disco | Despliegue en 6 GB |
|---|---|---|---|---|---|
| Inkling-2-Mini-MAPLE 64exp-Work | 26.4B totales / 3.4B activos (64/128 exp) | 8.192 | Apache 2.0 | 4,85 GB | Sí, 100% VRAM |
| Inkling-2-Mini-MAPLE 56exp-Blended | 26.4B totales / 3.4B activos (56/128 exp) | 16.384 | Apache 2.0 | 4,39 GB | Sí, 100% VRAM |
| Unsloth UD-IQ2_XXS (sin podar) | 26.4B totales / 3.4B activos (128/128 exp) | no disponible | Apache 2.0 | 8,49 GB | No, 14/49 capas |
| Unsloth UD-IQ3_XXS (sin podar) | 26.4B totales / 3.4B activos (128/128 exp) | no disponible | Apache 2.0 | 11,66 GB | No, 18/49 capas |
| Inkling-2-Mini-MAPLE 8GB (recomendado por el autor) | 26.4B totales / 3.4B activos (108/128 exp) | no disponible | Apache 2.0 | 7,90 GB | No en 6 GB |

## Limitaciones y advertencias

- El aviso de auditoría de calidad del 22-12-2026 advierte de que los checkpoints `56exp-Blended` y `64exp-Work` actuales presentan un colapso grave de coherencia aritmética y lingüística: GSM8K entre 13,3% y 22,0%, ARC-AGI 0,0%, WT2 PPL de 30-37 y bucles aritméticos dentro de las etiquetas think.
- Causa raíz identificada por el autor: imatrix de calibración local de solo 12,7 KB (162 líneas, ~3K tokens, `min_calls=1`, `r=0.348`) frente a los 8.238 chunks del imatrix de Unsloth, combinado con el bucle 3x de las capas 6-17 a IQ2_XXS.
- El scorer de podado heredado (`maple_profile_inkling2.py`) tenía una superposición del 94,5% con un podado puramente por frecuencia y omitía la ponderación por norma de activación usada en REAP; ya se ha corregido en `AmSach/maple`.
- El Modelfile original usaba `temp 0.6 / top_k 40 / min_p 0.05` y `Thinking effort level: 0.7`, parámetros que empeoraban el bucle; se recomienda usar los valores oficiales (`temperature 1.0`, `top_p 1.0`, `top_k 0`, `min_p 0.0`, `Thinking effort level: 0.2`).
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de calidad desaconseja producción hasta que se publique la reconstrucción con calibración densa.
- El autor recomienda usar `AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF` (7,90 GB) para calidad razonable, aunque no cabe al 100% en VRAM de 6 GB.

## Enlaces

- Hugging Face: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF sin podar: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio MAPLE: https://huggingface.co/AmSach/maple
- Checkpoint alternativo recomendado: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF
