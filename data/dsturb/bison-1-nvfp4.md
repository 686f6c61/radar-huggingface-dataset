# Dsturb/bison-1-NVFP4

## Resumen

Bison-1 NVFP4 es una cuantización post-entrenamiento en formato NVFP4 del modelo `baselabs/bison-1`, un modelo de decisión denso de 31B parámetros construido sobre `google/gemma-4-31B-it`. No es un modelo generativo de propósito general, sino un modelo de decisión por slots (slot-decision model): recibe una entrada multimodal (texto, visión y audio, según los componentes preservados en BF16) y emite una decisión estructurada a través de una cabeza de lectura `slot_lm` definida en `readout.json`. Lo desarrolla el usuario Dsturb como derivado cuantizado del modelo base de Baselabs.

La relevancia de esta ficha es doble: por un lado documenta una cuantización NVFP4 real con evaluación pública frente al original BF16 sobre el dataset `avbiswas/bev-decision`, y por otro sirve como referencia técnica de cómo se comporta una cuantización de pesos MLP en NVFP4 con atención y cabezas de decisión preservadas en BF16. El checkpoint ocupa 30,4 GiB en 4 shards safetensors, frente a los 61 GiB del BF16 original.

La arquitectura se mantiene intacta: 60 capas de decoder, de las cuales 10 son de atención completa con máscara PrefixLM bidireccional por bloques y 50 son de atención de ventana deslizante. La cuantización está calibrada específicamente para NVIDIA Blackwell (SM120) con la máscara de atención entrenada activa durante la calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 60 capas basado en Gemma 4 (10 capas de atención completa PrefixLM + 50 capas de atención de ventana deslizante), con cabeza de decisión por slots `slot_lm` |
| Parametros totales | 31B (modelo denso, según model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la calibración usó `maxlen = 8192` y los benchmarks cubren contextos de 8k y 32k tokens |
| Tipos de cuantizacion | NVFP4 (`e2m1`, `group_size=16`, escalas de bloque dinámicas `e4m3` + amax global FP32) en proyecciones MLP; BF16 en atención, embeddings, normas, torres de visión/audio, `lm_head` y readout; KV cache configurable en runtime (`auto` o `fp8_per_token_head`) |
| Idiomas soportados | No disponible |
| Licencia | `mit-and-apache-2.0` (etiqueta `other` con nombre `mit-and-apache-2.0`; ver `LICENSE` y `NOTICE` del repo) |
| Formato de pesos | safetensors (4 shards, 30,4 GiB), configurado para vLLM; incluye `hf_quant_config.json`, `quant_meta.json`, `export.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder denso de 31B parámetros derivado de Gemma 4, con una particularidad estructural: de sus 60 capas, 10 emplean atención completa con una máscara PrefixLM bidireccional por bloques (block-bidirectional) y las 50 restantes usan atención de ventana deslizante. Sobre esa columna vertebral se añade una cabeza de lectura de decisión por slots (`readout.json`) que transforma la representación del modelo en decisiones discretas, en lugar de generar texto token a token. Esta cuantización no altera esa arquitectura: conserva las 60 capas, la máscara PrefixLM y la cabeza de decisión.

El proceso de cuantización es PTQ offline con `nvidia-modelopt==0.49.0` sobre `torch==2.14.1+cu132` y `algorithm=max`. Se calibró con 512 muestras estratificadas del split de entrenamiento de `avbiswas/bev-decision` (268 de elección, 140 `noul`, 104 de scoring; 191.702 tokens totales; mínimo/p50/máximo de 113/227/4.818 tokens; semilla 1). Un detalle técnico relevante: las 512 pasadas de calibración activaron la máscara PrefixLM entrenada en las 10 capas de atención completa (`mask_hits = {"block": 512}`, cero fallbacks causales), y el hook de máscara se desinstaló antes de exportar el checkpoint. Solo se cuantizaron las proyecciones `gate`/`up`/`down` de las 60 capas (360 cuantizadores); atención, embeddings, normas, torres multimodales y `lm_head` permanecen en BF16.

## Capacidades

- Emisión de decisiones estructuradas por slots mediante la cabeza `slot_lm`, no generación libre de texto.
- Tres tipos de decisión observados en la evaluación: elección (`choice`), `noul` y scoring (`score`), repartidos en 18 dominios del dataset de referencia.
- Procesamiento multimodal: el checkpoint preserva las torres de visión y audio en BF16, junto con `processor_config.json` y `gemma_image.json`.
- Soporte de contexto largo: los benchmarks de prefill cubren entradas de 8k y 32k tokens por petición.
- Reutilización de prefijo (prefix caching) en vLLM, con hasta un 92 % de aciertos en cargas de múltiples decisiones sobre un mismo prompt.
- KV cache configurable en runtime: BF16 (`auto`) o FP8 por token y cabeza (`fp8_per_token_head`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Toma de decisiones automatizada sobre datos BEV: el modelo está calibrado con `avbiswas/bev-decision`, un dataset de decisiones sobre representaciones bird's-eye-view, por lo que encaja en pipelines de percepción y planificación que necesiten una salida de decisión discreta en lugar de texto.
- Scoring y ranking de alternativas: la cabeza de decisión produce puntuaciones (`score`) que pueden usarse para ordenar candidatos en sistemas de recomendación o selección, con la ventaja de que el formato NVFP4 reduce el peso del checkpoint a 30,4 GiB.
- Clasificación multdominio con contexto largo: los 18 dominios del dataset de calibración y el soporte de entradas de hasta 32k tokens permiten usar el modelo como clasificador de decisiones sobre documentos o secuencias largas, con throughput medido de 2.038 a 4.257 tok/s según contexto y concurrencia.
- Despliegue de alta concurrencia con prefijo compartido: en cargas donde muchas decisiones comparten el mismo prompt (16 decisiones por prompt en el benchmark), el modelo alcanza 41.166 tok/s a C1 y 41.703 tok/s a C4 con KV en BF16, lo que lo hace adecuado para servicios de evaluación masiva.
- Servicio de inferencia en GPU Blackwell: al estar calibrado para SM120 y empaquetado para vLLM, se puede desplegar en RTX PRO 6000 Blackwell o hardware equivalente con el flag de KV cache adecuado, sin reentrenamiento.
- Evaluación de robustez de cuantizaciones: sirve como referencia práctica para medir el impacto de NVFP4 en un modelo de decisión, con métricas de KLD, Brier, ECE y AUROC ya publicadas frente al BF16.
- Integración en pipelines que necesiten decisiones calibradas probabilísticamente: el ECE de 15 bins (0,0308 con KV BF16 y 0,0247 con KV FP8) permite usar las salidas como probabilidades en sistemas que dependan de calibración.

## Benchmarks y rendimiento

Evaluación pública sobre el split de test de `avbiswas/bev-decision` (540 filas estratificadas, 30 por dominio × 18 dominios, semilla 42, 948 decisiones, 0 errores) en 1× RTX PRO 6000 Blackwell Max-Q (300 W, SM120) vía `/v1/systemone`:

| Variante (vs. BF16 Run 1) | Acc | ΔAcc (IC 95 %) | KLD medio | Top-1 agree / flips | Brier | ECE (15 bins) | AUROC (`noul`) | McNemar p | Tiempo (948 dec) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 noise floor (Run 2 vs. Run 1) | 82,07 % | +0,11 % [0,00 %, +0,32 %] | 0,000006 | 99,89 % / 0,11 % (1) | 0,0805 | 0,0238 | 0,9426 | 1,000 | 90,5 s |
| NVFP4 + KV BF16 (`auto`) | 80,49 % | -1,48 % [-2,64 %, -0,32 %] | 0,0106 [0,0072, 0,0150] | 95,57 % / 4,43 % (42) | 0,0839 | 0,0308 | 0,9420 | 0,029 | 53,2 s |
| NVFP4 + KV FP8 (`fp8_per_token_head`) | 81,65 % | -0,32 % [-1,69 %, +0,95 %] | 0,0097 [0,0069, 0,0132] | 95,25 % / 4,75 % (45) | 0,0832 | 0,0247 | 0,9415 | 0,749 | 53,2 s |

Prefill sintético en frío (0 % de aciertos de prefix cache):

| Contexto | Concurrencia | NVFP4 + KV BF16 (tok/s) | p50 BF16 | NVFP4 + KV FP8 (tok/s) | p50 FP8 |
|---|---:|---:|---:|---:|---:|
| 8k (8.196 tok/req) | C1 | 4.257 | 1,93 s | 4.631 | 1,77 s |
| 8k (8.196 tok/req) | C4 | 4.283 | 7,65 s | 4.667 | 7,02 s |
| 8k (8.196 tok/req) | C8 | 4.121 | 14,95 s | 4.424 | 14,81 s |
| 32k (32.766 tok/req) | C1 | 2.038 | 16,08 s | 2.524 | 12,98 s |
| 32k (32.766 tok/req) | C4 | 2.032 | 64,46 s | 2.504 | 45,83 s |
| 32k (32.766 tok/req) | C8 | 2.026 | 129,33 s | — | — |

Carga multi-decisión con prefijo compartido (16 decisiones por prompt, 1.063.918 tokens de entrada por ejecución, 92 % de aciertos de prefix cache):

| Concurrencia | NVFP4 + KV BF16 (tok/s) | p50 BF16 | NVFP4 + KV FP8 (tok/s) | p50 FP8 |
|---:|---:|---:|---:|---:|
| C1 | 41.166 | 0,90 s | 44.016 | 0,90 s |
| C4 | 41.703 | 3,08 s | 47.929 | 2,91 s |
| C8 | 41.098 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 30,4 GiB; a ello hay que sumar activaciones, KV cache y overhead de vLLM. Con KV en BF16 y contextos de 32k el consumo es mayor que con KV en FP8.
- GPU recomendadas: NVIDIA Blackwell SM120, en particular RTX PRO 6000 Blackwell (los benchmarks se hicieron en una Max-Q de 300 W). La cuantización está calibrada para SM120; no se documenta compatibilidad con otras arquitecturas.
- GPU de consumo: no se documenta soporte en RTX 4090 ni en GPUs consumer; el formato NVFP4 y la calibración SM120 apuntan a hardware Blackwell profesional.
- Opciones de despliegue: vLLM (librería declarada), con `--kv-cache-dtype auto` o `--kv-cache-dtype fp8_per_token_head`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1,93 s p50 a 8k/C1 con KV BF16 y 1,77 s con KV FP8; 16,08 s y 12,98 s respectivamente a 32k/C1. En carga con prefijo compartido, 0,90 s p50 a C1 y 3,08 s (BF16) o 2,91 s (FP8) a C4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| bison-1 NVFP4 (este) | 31B denso | hasta 32k en benchmarks | mit-and-apache-2.0 | safetensors NVFP4 + BF16 | Acc 80,49 % (KV BF16) / 81,65 % (KV FP8) en bev-decision test |
| baselabs/bison-1 (BF16 original) | 31B denso | no disponible | no disponible en la información proporcionada | safetensors BF16 (61 GiB) | Acc 82,07 % (noise floor) en el mismo test |
| google/gemma-4-31B-it (base) | 31B denso | no disponible | no disponible en la información proporcionada | safetensors BF16 | no evaluado en bev-decision en la información disponible |

La comparativa se limita al modelo base y al Gemma 4 subyacente porque no se han proporcionado datos de otros modelos de decisión comparables.

## Limitaciones y advertencias

- El modelo es un modelo de decisión por slots, no un generador de texto: no debe usarse para chat, generación libre ni tareas de código.
- La cuantización NVFP4 introduce una pérdida de precisión medible: -1,48 % de accuracy con KV BF16 (IC 95 % [-2,64 %, -0,32 %], McNemar p = 0,029) y -0,32 % con KV FP8 (IC 95 % [-1,69 %, +0,95 %], p = 0,749) frente al BF16.
- El 4,43 % (KV BF16) y el 4,75 % (KV FP8) de las decisiones cambian de top-1 respecto al BF16; el máximo cambio absoluto de probabilidad es 0,714 y 0,585 respectivamente.
- La calibración está atada a la máscara PrefixLM entrenada y a SM120; usar el modelo sin esa máscara o en otra arquitectura puede degradar los resultados.
- El ECE empeora con KV BF16 (0,0308 frente a 0,0238 del BF16 original), lo que afecta a la calibración de probabilidades en producción.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de decisión, el riesgo principal es de decisión errónea, no de alucinación textual.
- La licencia `mit-and-apache-2.0` es una etiqueta compuesta; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial, ya que el modelo base figura como `license: other`.
- El repositorio no incluye filas del dataset de calibración; solo metadatos y el dataset referenciado por commit.
- El recuento de parámetros (31B) proviene de la model card y no está verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dsturb/bison-1-NVFP4
- Modelo base: https://huggingface.co/baselabs/bison-1
- Modelo Gemma 4 subyacente: https://huggingface.co/google/gemma-4-31B-it
- Dataset de calibración y evaluación: https://huggingface.co/datasets/avbiswas/bev-decision
- Herramienta de cuantización: `nvidia-modelopt` 0.49.0 (no se proporciona URL en la información disponible)
- Paper, blog o demo: no disponible en la información proporcionada
