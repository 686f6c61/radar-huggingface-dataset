# asf0/gemma-4-31B-it-GSQ-W4A16

## Resumen

`gemma-4-31B-it-GSQ-W4A16` es una cuantizacion mixta de precision del modelo multimodal `google/gemma-4-31B-it` de Google DeepMind, realizada por el usuario asf0. El objetivo es reducir el peso del checkpoint original de 59 GB en BF16 a unos 21 GB, de modo que el modelo quepa en una unica GPU de 24 GB (20,63 GiB en vLLM) sin necesidad de kernels personalizados, manteniendo intactos en BF16 los pesos de vision, embeddings y cabeza de salida.

La cuantizacion combina tres etapas: cuantizacion por bloques con Gradient-Steered Quantization (GSQ, W4A16-g32) sobre las 60 capas de texto, promocion guiada por sensibilidad de un 15 % de proyecciones lineales a W8A16-g128, y ajuste de escalas y pesos RMSNorm mediante KL-QAD contra los logprobs del profesor BF16. El formato es `compressed-tensors` (`pack-quantized`), compatible de serie con vLLM tanto en NVIDIA (Marlin) como en ROCm y GPUs de memoria unificada.

Es relevante porque, segun los datos del autor, supera a la cuantizacion oficial QAT de Google (`gemma-4-31B-it-qat-w4a16-ct`) en fidelidad al modelo BF16 (KLD -13,9 %, acuerdo top-1 +6,62 puntos) con un tamano en disco menor (21 GB frente a 22 GB), y mejora la tasa de aceptacion de decodificacion especulativa con el drafter DFlash. El modelo base es de tipo `image-text-to-text` con soporte de tool calling, parser de razonamiento y ventana de contexto configurable hasta 131 072 tokens en el ejemplo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Gemma 4; 60 capas en la torre de texto, con capas globales `k_eq_v` |
| Parametros totales | No disponible (el recuento del campo de parametros no esta verificado y el autor advierte de no inferir tamano a partir de el; el nombre del modelo indica 31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131 072 tokens segun el ejemplo de `vllm serve` del autor (`--max-model-len 131072`); no se documenta la longitud nativa maxima del modelo base |
| Tipos de cuantizacion | W4A16-g32 (uint4b8 simetrico, grupo 32) en la mayoria de lineales de texto; W8A16-g128 (uint8b128, grupo 128) en 86 proyecciones lineales fusionadas (15 % del presupuesto extra); BF16 sin tocar en `vision_tower`, `embed_vision`, `embed_tokens` y `lm_head` |
| Idiomas soportados | No disponible de forma explicita en la model card; los datos de calibracion incluyen ingles, codigo Python, GSM8K, frances y espanol |
| Licencia | Apache 2.0 (hereda la licencia de `google/gemma-4-31B-it`) |
| Formato de pesos | `safetensors` con `compressed-tensors` (`pack-quantized`); repositorio de 22,5 GB |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del modelo base `google/gemma-4-31B-it`, de tipo transformer multimodal con entrada de imagen y texto y 60 capas en la torre de texto. La cuantizacion se aplica solo a las proyecciones lineales densas de texto, dejando en precision BF16 completa el codificador de vision (`vision_tower`), los embeddings de imagen y texto (`embed_vision`, `embed_tokens`) y la cabeza de salida (`lm_head`). Las proyecciones fusionadas `qkv_proj` (incluidas las capas globales con `k_eq_v=True`) y `gate_up_proj` se mantienen fusionadas tras la cuantizacion.

El proceso de cuantizacion tiene tres etapas. En la primera se calibran todas las lineales densas de texto con 150 pasos de GSQ diferenciable por bloques (`W4A16-g32`, `lr=0.03`) sobre 64 secuencias de 1024 tokens de dominios combinados: WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol. En la segunda, un presupuesto extra de un 15 % de bytes promociona 86 proyecciones fusionadas a `W8A16-g128` segun sensibilidad. En la tercera, con las rejillas enteras congeladas, se ajustan durante 160 pasos todas las escalas por grupo y los pesos RMSNorm contra los top-64 logprobs del profesor BF16 (256 secuencias de 1024 tokens), restaurando la instantanea con menor KL en validacion. El autor declara que no se emplean kernels personalizados: todo el formato es `compressed-tensors` estandar ejecutable en vLLM upstream.

## Capacidades

- Generacion de texto conversacional en un modelo ajustado para instrucciones (`-it`), con ejemplo de despliegue en vLLM con temperatura 1,0, top-p 0,95 y top-k 64.
- Comprension de imagen (pipeline `image-text-to-text`), con la torre de vision y los embeddings de imagen preservados en BF16 para no degradar la entrada multimodal.
- Razonamiento con parser dedicado: la model card indica soporte del parser de razonamiento `gemma4` y verifica su funcionamiento en vLLM.
- Tool calling y function calling mediante el parser `gemma4` y la opcion `--enable-auto-tool-choice` de vLLM.
- Contexto largo: ejemplos y comprobaciones con prefijos de mas de 5k tokens y configuracion de 131 072 tokens de longitud maxima.
- Decodificacion especulativa con el drafter `z-lab/gemma-4-31B-it-DFlash` mediante el metodo `dflash`, con ganancias documentadas de aceptacion por token.
- Capacidades multilingues: no documentadas de forma explicita; la calibracion cubre textos en ingles, frances y espanol y codigo.
- Multi-step reasoning: no documentado de forma especifica en la model card.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagen y texto y admite ventanas de hasta 131 072 tokens, por lo que puede gestionar conversaciones multi-turno con historial extenso e imagenes adjuntas (capturas, fotos de productos) en una unica GPU de 24 GB gracias a los 20,63 GiB de peso en vLLM.
- Asistentes con acceso a herramientas: el soporte del parser `gemma4` de tool calling en vLLM permite exponerlo como backend de agentes que consultan APIs, bases de datos o sistemas internos, con las webserved verificadas de tool calling y razonamiento del autor.
- Extraccion y analisis de documentos con imagenes: al conservar la torre de vision en BF16, es adecuado para tareas de lectura de capturas, formularios o graficos integradas en pipelines que necesiten cuantizacion W4A16 para caber en hardware modesto.
- Servicio de chat de baja latencia en GPUs de consumo o de memoria unificada: en AMD Strix Halo (Radeon 8060S) el autor mide 10,37 tok/s de decodificacion y 508 tok/s de prefill en modo simple, y hasta 34,7 tok/s con decodificacion especulativa DFlash a `SPEC_TOKENS=7` y concurrencia 1.
- Despliegue con decodificacion especulativa en produccion: con el drafter DFlash de 16 prompts el modelo acepta 3,94 tok/step con `SPEC_TOKENS=7` frente a 2,59 tok/step del QAT oficial, lo que reduce el coste por token generado en despliegues con `--speculative-config`.
- Generacion de codigo asistida: la calibracion incluye codigo Python y el modelo base es de instrucciones ; su uso encaja en tareas de autocompletado o generacion de scripts en entornos con una sola GPU de 24 GB, aunque no se publican benchmarks de codigo especificos.
- Evaluacion comparativa de tecnicas de cuantizacion: es un checkpoint de referencia para reproducir el pipeline GSQ + RCO + KL-QAD (los tres pasos y sus hiperparametros estan documentados) y comparar vLLM Marlin y ROCm con el QAT oficial de Google.

## Benchmarks y rendimiento

Los datos publicados por el autor se miden sobre vLLM V1, con WikiText-2 retenido a profundidad 2048 con BOS, GSM8K emparejado (n=250, greedy, modo de razonamiento desactivado):

| Checkpoint | Disco | VRAM (vLLM stock) | BOS-KLD @ 2k (↓) | Top-1 vs BF16 (↑) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|
| `gemma-4-31B-it` (BF16 ref) | 59 GB | 58,0 GiB | 0,000 | 100,0 % | no disponible |
| `gemma-4-31B-it-FP8-dynamic` | 45 GB | 32,1 GiB | 0,1987 | 89,20 % | 248/250 (99,2 %) |
| Google oficial `qat-w4a16-ct` | 22 GB | 23,8 GiB | 0,9379 | 62,25 % | 247/250 (98,8 %) |
| **`gemma-4-31B-it-GSQ-W4A16`** | **21 GB** | **20,63 GiB** | **0,8080 (-13,9 %)** | **68,87 % (+6,62 pts)** | **248/250 (99,2 %)** |

Otras metricas publicadas:

- GSM8K emparejado frente a FP8-dynamic: 0/250 desacuerdos, McNemar exacto p = 1,000.
- Aceptacion del drafter DFlash (`z-lab/gemma-4-31B-it-DFlash`, 16 prompts de chat): `SPEC_TOKENS=3` -> 3,00 tok/step (83,7 %, 66,0 %, 50,6 %) frente a 2,59 tok/step del QAT oficial (72,6 %, 51,7 %, 35,1 %); `SPEC_TOKENS=7` -> 3,94 tok/step (81,3 %, 62,1 %, 45,1 %, 36,2 %, 28,5 %, 22,5 %, 18,0 %).
- AMD Strix Halo (Radeon 8060S, imagen `ghcr.io/asf0/strix-vllm:latest`), profundidad 2048: 10,37 tok/s decode (2,90x BF16 de 3,58 y +47 % frente a FP8 de 7,05) y 508 tok/s de prefill (+62 % frente a 314 en BF16). Con DFlash servido y KV en int8: `SPEC_TOKENS=3` -> 28,3 tok/s (c=1) / 87,6 tok/s (c=4); `SPEC_TOKENS=7` -> 34,7 tok/s (c=1, +29,5 % frente a QAT) / 104,5 tok/s (c=4, +24,4 % frente a QAT). Memoria en `SPEC_TOKENS=7` con `GPU_UTIL=0,80`: 30,67 GiB de pesos (vision + DFlash + `w4rescore`) y 64,95 GiB de KV int8 (694k tokens, 5,30x a 131k).
- Comprobaciones end-to-end en vLLM: texto, prefill largo de mas de 5k, imagen/vision, tool calling `gemma4` y parser de razonamiento `gemma4`, todas PASS.

No se publican resultados de MMLU, HumanEval ni de otros benchmarks estandar no listados arriba.

## Requisitos de hardware

- VRAM de inferencia: 20,63 GiB de pesos segun el autor en vLLM stock para texto; el checkpoint en disco ocupa 21 GB (repositorio de 22,5 GB). Los pesos de vision se mantienen en BF16, por lo que el uso con imagenes sera superior al de solo texto, aunque el autor no cuantifica esa diferencia.
- GPU recomendadas: NVIDIA con 24 GB o mas (Marlin), AMD con ROCm y GPUs con memoria unificada. El autor menciona compatibilidad con NVIDIA 24 GB+ y ROCm; no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en una GPU de 24 GB (el autor indica que encaja en una unica GPU de 24 GB con 20,63 GiB de pesos en texto), con margen limitado para cache KV segun la longitud de contexto.
- Sistemas de memoria unificada: probado en AMD Strix Halo (Radeon 8060S) con la imagen `ghcr.io/asf0/strix-vllm:latest`, con flags `--attention-backend=TRITON_ATTN`, `--mm-encoder-attn-backend=TRITON_ATTN`, `--kv-cache-dtype=int8_per_token_head` y `STRIX_LM_HEAD_W8=w4rescore`.
- Opciones de despliegue: vLLM upstream (formato `compressed-tensors` `pack-quantized`, sin ops personalizadas), incluyendo el metodo de decodificacion especulativa `dflash`; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,37 tok/s decode y 508 tok/s prefill en AMD Strix Halo; 28,3-34,7 tok/s con especulacion DFlash a concurrencia 1 y 87,6-104,5 tok/s a concurrencia 4 en el mismo hardware. No hay mediciones publicadas en NVIDIA ni en ROCm de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Disco / VRAM | KLD @ 2k (↓) | GSM8K emparejado | Licencia |
|---|---|---|---|---|---:|---:|---|
| `google/gemma-4-31B-it` (BF16) | 31B (segun nombre) | hasta 131 072 en despliegue documentado | BF16 | 59 GB / 58,0 GiB | 0,000 | no disponible | Apache 2.0 |
| `gemma-4-31B-it-FP8-dynamic` | 31B (segun nombre) | no disponible | FP8 dinamico | 45 GB / 32,1 GiB | 0,1987 | 248/250 (99,2 %) | Apache 2.0 |
| Google `gemma-4-31B-it-qat-w4a16-ct` | 31B (segun nombre) | no disponible | W4A16 QAT oficial | 22 GB / 23,8 GiB | 0,9379 | 247/250 (98,8 %) | Apache 2.0 |
| `asf0/gemma-4-31B-it-GSQ-W4A16` | 31B (segun nombre) | hasta 131 072 en despliegue documentado | W4A16-g32 + W8A16-g128 + BF16 | 21 GB / 20,63 GiB | 0,8080 | 248/250 (99,2 %) | Apache 2.0 |

Frente al QAT oficial, esta version ocupa 1 GB menos en disco, reduce la KLD un 13,9 % y sube el acuerdo top-1 con BF16 en 6,62 puntos, con la misma tasa de acierto en GSM8K y mayor aceptacion del drafter DFlash. Frente a FP8-dynamic es menos fiel en KLD pero ocupa 12,37 GiB menos de VRAM y empata en GSM8K. No se comparan otros modelos multimodales de terceros por no haber datos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion es W4A16: el acuerdo top-1 con el modelo BF16 es del 68,87 %, inferior al 89,20 % de FP8-dynamic; las tareas sensibles a la distribucion exacta de logits deben revisarse antes de sustituir el modelo en BF16 o FP8.
- La torre de vision y el `lm_head` permanecen en BF16, por lo que el ahorro de VRAM es menor en cargas con imagenes o con vocabulario grande y no se mide esa diferencia en la model card.
- Los benchmarks publicados son limitados: KLD sobre WikiText-2 a profundidad 2048 y GSM8K emparejado de 250 ejemplos. No hay MMLU, HumanEval ni evaluaciones de vision.
- Los datos de rendimiento en hardware concreto solo cubren AMD Strix Halo; no se publican mediciones en NVIDIA ni en otras GPUs ROCm.
- La calibracion cubre ingles, frances, espanol y codigo Python; no se documenta el comportamiento en otros idiomas, y la lista de idiomas soportados figura como no disponible.
- El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0 heredada del modelo base; el autor enlaza la licencia de Gemma 4 de Google, por lo que conviene revisar el documento enlazado (`https://ai.google.dev/gemma/docs/gemma_4_license`) antes de uso comercial.
- Uso de decodificacion especulativa depende de un artefacto externo (`z-lab/gemma-4-31B-it-DFlash`) con su propia licencia y disponibilidad; las ganancias de aceptacion se mediran solo con 16 prompts de chat.
- El checkpoint tiene muy poca adopcion publicada (65 descargas y 0 likes en el momento de la consulta), por lo que la validacion comunitaria es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/gemma-4-31B-it-GSQ-W4A16
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter de decodificacion especulativa: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de la imagen para Strix Halo: https://github.com/asf0/libstrix
