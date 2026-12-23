# MintBlueJelly/Qwen4-35B-A3B-NVFP4-LangFix-MTP-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4-LangFix-MTP-NVFP4 es un checkpoint cuantizado a NVFP4 de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, publicado por el usuario MintBlueJelly. No es una version oficial de Qwen ni de NVIDIA: es un merge que combina los pesos NVFP4 de NVIDIA, la variante de sambit9238 y un LoRA de correccion multilingue de LPFchan, con el objetivo de reunir en un unico checkpoint los expertos mas precisos, un contexto amplio en una GPU de 32 GB y decodificacion especulativa.

El modelo mantiene la arquitectura original: atencion lineal combinada con atencion dispersa, modalidad texto-imagen-video, contexto nativo de 1.048.576 tokens y una capa MTP (multi-token prediction) para decodificacion especulativa. La aportacion principal del checkpoint es de ingenieria de despliegue: reduce el peso de la capa MTP a 4 bits (0,45 GB frente a 1,61 GB), deja los pesos en 22,5 GiB con la MTP cargada y permite servir hasta 693.248 tokens de contexto en una unica GPU Blackwell de 32 GB con vLLM.

Es relevante ahora porque demuestra que un MoE de 35B con contexto de mas de 600K tokens puede ejecutarse en hardware de gama profesional de 32 GB (RTX PRO 4500 Blackwell), algo que las builds NVFP4 anteriores no lograban sin sacrificar precision de expertos o memoria de KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion lineal y dispersa, capa MTP y tabla de n-gramas (engram) |
| Parametros totales | 35B en el modelo MoE, mas 20B en la tabla de n-gramas y 2B en la capa MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos; 693.248 tokens en el ejemplo de despliegue con vLLM |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos y capa MTP; atencion en BF16; KV cache en NVFP4 con indexer en FP8 |
| Idiomas soportados | ar, de, en, hi, ja, ko, ru, zh y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Combina atencion lineal con atencion dispersa, incorpora una tabla de n-gramas (engram) de 20.000 millones de parametros y una capa MTP de 2.000 millones para decodificacion especulativa. El checkpoint acepta entradas de texto, imagen y video, y su contexto nativo es de 1.048.576 tokens.

Este checkpoint concreto no se ha entrenado desde cero: es un merge de `nvidia/Qwen4-35B-A3B-NVFP4`, `sambit9238/Qwen4-35B-A3B-NVFP4` y el LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, ya fusionado en los pesos. Los expertos en 4 bits proceden de NVIDIA y, segun las mediciones del autor, presentan un error relativo medio de 8,1 % frente a los pesos originales de Qwen, mejor que el 8,8-9,4 % de otras tres builds NVFP4 comparadas sobre 24 tensores muestreados. La capa MTP se recuantiza a 4 bits (0,45 GB frente a 1,61 GB en BF16). La atencion se mantiene en BF16 y el KV cache puede servirse en NVFP4 con el indexer en FP8. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ocho idiomas (arabe, aleman, ingles, hindi, japones, coreano, ruso y chino) y en modo multilingue.
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento activable o desactivable (`enable_thinking`), con etiquetas think en la salida.
- Llamada a herramientas y funciones (`--enable-auto-tool-choice`, parser `qwen4`), con soporte de tool calling multi-turno.
- Uso en agentes y razonamiento multi-paso mediante vLLM.
- Contexto largo de hasta 1.048.576 tokens nativos, con 693.248 tokens en el despliegue de referencia en 32 GB.
- Decodificacion especulativa con la capa MTP integrada (nivel 3 en el ejemplo de despliegue).
- Correccion parcial de confusion de idioma en aleman gracias al LoRA multilingue fusionado.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 693K tokens en una GPU de 32 GB) y responder en aleman, japones o ingles con menos mezcla de idiomas que las builds NVFP4 base.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, permite procesar informes, contratos o expedientes completos sin troceado, aprovechando el KV cache en NVFP4 para caber en 32 GB.
- Agentes que llaman herramientas: el soporte de tool calling multi-turno con parser `qwen4` y el modo de razonamiento lo hacen adecuado para agentes que encadenan llamadas a APIs en produccion.
- Generacion de codigo asistida: el modelo puede integrarse en pipelines de desarrollo con vLLM y decodificacion especulativa MTP, logrando alrededor de 190 tokens por segundo en ingles en una RTX PRO 4500.
- Procesamiento de imagenes y video: el pipeline `image-text-to-text` y los limites multimodales configurados (hasta 8.388.608 en el lado largo) permiten describir, resumir o extraer informacion de contenido visual.
- Despliegue en hardware profesional de 32 GB: para equipos con RTX PRO 4500 Blackwell o similares que necesitan un MoE de 35B con contexto muy largo sin recurrir a GPUs de 80 GB.
- Evaluacion y reconstruccion reproducible: el autor publica hashes sha256 de todas las fuentes y salidas, lo que permite reconstruir el checkpoint byte a byte en entornos de auditoria.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentajes, mayor es mejor; diferencias en puntos porcentuales con intervalo de confianza al 95 %):

| Benchmark | Este checkpoint | sambit9238/Qwen4-35B-A3B-NVFP4 | Diferencia | nvidia/Qwen4-35B-A3B-NVFP4 | Diferencia |
|---|---|---|---|---|---|
| MMLU-Pro | 83,43 | 82,71 | +0,71 [-0,71, +2,21] | 83,14 | +0,29 [-1,21, +1,79] |
| GPQA Diamond | 68,69 | 69,70 | -1,01 [-6,57, +4,55] | 73,23 | -4,55 [-10,61, +1,52] |
| GSM8K | 92,04 | 92,27 | -0,23 [-1,82, +1,36] | 91,89 | +0,15 [-1,52, +1,82] |
| IFEval | 76,34 | 76,16 | +0,18 [-3,14, +3,51] | 76,71 | -0,37 [-3,70, +2,96] |
| MGSM, aleman | 75,20 | 70,40 | +4,80 [+0,40, +9,20] | 76,40 | -1,20 [-5,60, +3,20] |
| Tool calls, multi-turno | 61,50 | 59,00 | +2,50 [-4,50, +9,50] | 54,50 | +7,00 [+0,00, +14,00] |
| Respuestas en aleman integramente en aleman | 98,00 | 96,00 | +2,00 [+0,00, +5,00] | 98,00 | +0,00 [-3,00, +3,00] |
| Respuestas en japones integramente en japones | 99,00 | 97,00 | +2,00 [-2,00, +6,00] | 96,00 | +3,00 [-1,00, +8,00] |

Rendimiento de decodificacion especulativa con MTP nivel 3, una peticion a la vez, frente a la misma build con los expertos de la capa MTP en BF16:

| Metrica | Este checkpoint | Expertos MTP en BF16 | Diferencia |
|---|---|---|---|
| Tokens por paso, ingles | 2,64 | 2,61 | +0,03 [-0,01, +0,08] |
| Tokens de salida por segundo, ingles | 191,9 | 186,3 | +3,03 % [+1,40, +4,79] |
| Tokens por paso, aleman | 2,28 | 2,24 | +0,03 [+0,00, +0,07] |
| Tokens de salida por segundo, aleman | 168,4 | 162,8 | +3,41 % [+1,85, +5,03] |

## Requisitos de hardware

- VRAM estimada: 22,5 GiB de pesos con la capa MTP cargada; el ejemplo de despliegue reserva 5.589.000.000 bytes (aproximadamente 5,2 GiB) para KV cache, todo dentro de una GPU de 32 GB.
- GPU recomendadas: NVIDIA Blackwell, concretamente RTX PRO 4500 de 32 GB en las pruebas del autor; el formato NVFP4 requiere hardware Blackwell.
- Cabe en GPU consumer: no hay datos que confirmen compatibilidad con GPUs consumer; NVFP4 no es soportado por generaciones anteriores a Blackwell.
- Opciones de despliegue: vLLM (probado con la version 0.1.dev26393+gf247de72b en la imagen `docker.io/vllm/vllm-openai:qwen4`), con soporte de `--kv-cache-dtype=nvfp4`, `--speculative-config` para MTP y `--engram-config` con descarga a disco. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 191,9 tokens por segundo en ingles y 168,4 en aleman con MTP nivel 3 y una peticion concurrente; configuracion de servidor con `--max-num-seqs=16` y `--max-num-batched-tokens=4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (MintBlueJelly) | 35B totales, 3B activos | 1.048.576 nativo; 693.248 en 32 GB | 83,43 | 68,69 | Apache 2.0 | Hugging Face |
| sambit9238/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | 82,71 | 69,70 | Apache 2.0 | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | 83,14 | 73,23 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | 1.048.576 | no disponible | no disponible | Apache 2.0 | Hugging Face |

El checkpoint de NVIDIA obtiene mejores resultados en GPQA Diamond (73,23 frente a 68,69), pero consume mas memoria (24,8 GiB frente a 22,5 GiB). La variante de sambit9238 es ligeramente inferior en MMLU-Pro y en tool calls multi-turno. La version BF16 de Qwen es la referencia para fine-tuning, no para despliegue en 32 GB.

## Limitaciones y advertencias

- No es una version oficial de Qwen ni de NVIDIA; el autor lo indica explicitamente.
- Confusion de idioma en chino: entre el 10 y el 15 % de las respuestas en chino contienen palabras en ingles, frente al 2-10 % de los checkpoints base. Si el uso principal es chino, conviene usar una de las builds originales.
- La correccion de aleman es parcial: el LoRA reduce las respuestas con caracteres extranos de 34 a 4 de 96, pero no elimina el problema.
- Requiere hardware NVIDIA Blackwell para el formato NVFP4; no hay datos de despliegue en GPUs anteriores.
- Dependencia de vLLM con opciones especificas (`--trust-remote-code`, `--kv-cache-dtype=nvfp4`, `--engram-config`, `--mm-processor-kwargs`); otros motores de inferencia no estan documentados.
- Riesgo de alucinacion inherente a modelos de este tamano; no se publican tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los checkpoints fuente deben verificarse por separado.
- Los resultados de benchmarks son mediciones del autor con intervalos de confianza amplios en varios casos (por ejemplo, GPQA Diamond con intervalos de mas de 10 puntos), por lo que las diferencias pequenas no son concluyentes.

## Enlaces

- Hugging Face: https://huggingface.co/MintBlueJelly/Qwen4-35B-A3B-NVFP4-LangFix-MTP-NVFP4
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base sambit9238: https://huggingface.co/sambit9238/Qwen4-35B-A3B-NVFP4
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Pesos BF16 de Qwen (para fine-tuning): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de vLLM: docker.io/vllm/vllm-openai:qwen4 (sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286)
