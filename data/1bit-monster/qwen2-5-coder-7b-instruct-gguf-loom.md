# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom

## Resumen

Qwen2.5-Coder-7B-Instruct-GGUF-loom es una tarjeta de despliegue (formato Loom, con programas `.loom` y un `model.json`) que empaqueta el modelo Qwen2.5-Coder-7B-Instruct en cuantizacion q4_k_m para ejecutarse sobre GPUs AMD mediante el stack HRX/Loom de AMD. No contiene pesos propios: el repositorio apunta al GGUF upstream de Qwen en una revision fijada y verifica su sha256, de modo que el binario real es el mismo fichero `qwen2.5-coder-7b-instruct-q4_k_m.gguf` publicado por Qwen. El autor es 1bit-MONSTER, que deriva los programas de una tarjeta previa de loom-fun.

El modelo subyacente es un transformer decoder-only de 7.000 millones de parametros desarrollado por Alibaba Qwen, especializado en generacion de codigo, con 32.000 tokens de contexto nativo y licencia Apache 2.0. Esta ficha describe la tarjeta Loom y, por extension, las capacidades del modelo base que ejecuta.

Su relevancia es de infraestructura: demuestra la ruta de ejecucion de llama.cpp sobre el runtime HRX de AMD para hardware Strix Halo (gfx1151, Ryzen AI Max+ 395), con mediciones de TTFT, prefill y decode comparadas contra la ruta llama.cpp convencional. El autor advierte explicitamente que la cuantizacion q4_k_m queda por debajo de su umbral de calidad (93,3 % de coincidencia top-1 frente a BF16), por lo que recomienda Q8_0 o superior para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | q4_k_m en esta tarjeta; el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q4_k_m), referenciado desde el repo upstream Qwen/Qwen2.5-Coder-7B-Instruct-GGUF en la revision 13fb94bfda8c8cf22497dc57b78f391a9acb426a, sha256 509287f78cb4d4cf6b3843734733b914b2c158e43e22a7f4bf5e963800894d3c |

## Arquitectura y entrenamiento

La tarjeta no entrena ningun modelo: es un artefacto de despliegue compuesto por programas `.loom` y un `model.json` que describen como ejecutar el GGUF upstream sobre el runtime Loom (libreria `hrx-loom` 0.2.0). Los programas derivan de loom-fun/bartowski-Qwen2.5-7B-Instruct-loom en el commit 7a755e3f, con el checkpoint re-apuntado al modelo Coder. La carga de pesos se hace mediante `loom-fetch`, que descarga el fichero desde el repositorio de Qwen en la revision fijada y verifica su hash.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer decoder-only con atencion causal estandar, entrenado por Alibaba Qwen sobre datos de codigo y texto, con ajuste por instrucciones posterior. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica de esta tarjeta es la ruta de ejecucion: el motor `1bit 0.0.1` (engine e697c40a0971, llama.cpp 9db01568b518, hrx-system 7f4236924aad) sobre el backend AMDGPU de IREE, con `completion_spin_ns=4294967295` y `pool_backing=fixed` para reducir latencia de sincronizacion.

## Capacidades

- Generacion de codigo en multiples lenguajes, con el modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre codigo: explicacion, refactorizacion y depuracion.
- Generacion de texto general y respuesta a instrucciones en formato chat.
- Modo thinking conmutable: la tarjeta valida el renderizado de plantilla con thinking off y thinking on (40/40 tokens en ambos casos).
- Servicio compatible con el endpoint `/v1/chat/completions` mediante `loom-serve`.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta tarjeta.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no detalladas en la informacion proporcionada.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE sobre estaciones de trabajo AMD: el modelo se sirve localmente via `loom-serve` con una ventana de 32k tokens, suficiente para ficheros y contextos de repositorio medianos, sin depender de la nube.
- Generacion de tests unitarios y documentacion tecnica: el modelo base esta ajustado para instrucciones de codigo, y la tarjeta expone un preset `chat` listo para integrarse en scripts de CI mediante el endpoint compatible con OpenAI.
- Prototipado en hardware Strix Halo: util para equipos que desarrollan sobre Ryzen AI Max+ 395 y necesitan medir el rendimiento real de la ruta Loom frente a llama.cpp antes de comprometerse con un stack.
- Evaluacion de infraestructura de inferencia: la tarjeta incluye metodologia reproducible (TTFT, pp512, tg128, tg @4k, 4 rondas intercaladas) que sirve como referencia para comparar backends en la misma GPU.
- Refactorizacion y revision de codigo en lotes: con 43-47 tok/s de decode sostenido, es viable procesar colas de revisiones nocturnas sobre un unico nodo.
- Chat tecnico interno con contexto largo: los 32k tokens del modelo base permiten conversaciones multi-turno con documentacion adjunta, aunque la calidad de la cuantizacion q4_k_m limita su uso a entornos no criticos.

## Benchmarks y rendimiento

Metricas de la tarjeta medidas en AMD Ryzen AI Max+ 395 (gfx1151), appliance 1bit OS, 4 rondas intercaladas, cliente en streaming sobre `/v1/chat/completions`:

| Arm | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 43,74 (43,2-45,7) | 1515,4 (1502,7-1571,7) | 46,9 (44,2-47,0) | 43,34 (40,9-43,4) |
| Ruta llama.cpp-HRX (referencia) | 64,14 (43,8-85,6) | 1754,26 (1010,2-1949,2) | 46,26 (46,1-46,3) | 34,87 (33,1-35,3) |

Gate de velocidad (engine#3158, 4 rondas intercaladas):

| Prompt | Metrica | Ruta llama.cpp | Loom raw | Loom via `1bit serve` |
|---|---|---|---|---|
| short | prefill tok/s | 695,0 [683,5-716,4] | 1344,8 [1305,3-1352,1] | 1298,4 [1285,2-1314,5] |
| short | decode tok/s (256) | 45,7 [38,1-45,8] | 47,4 [46,9-47,6] | 47,3 [46,7-47,6] |
| long2k | prefill tok/s | 1857,2 [1793,2-1877,3] | 2141,1 [2129,4-2163,7] | 2138,9 [2116,8-2154,3] |
| long2k | decode tok/s (256) | 44,9 [43,6-45,8] | 44,4 [43,4-44,6] | 44,5 [43,2-44,6] |

Calidad de la cuantizacion frente a BF16 (16 x 512 ventanas de wikitext-2, CPU, `llama-perplexity --kl-divergence`, `-ngl 0`):

| Metrica | Valor |
|---|---|
| KLD media vs BF16 | 0,0199 |
| Coincidencia top-1 | 93,3 % |
| Umbral de calidad del autor | 95 % |

Precision funcional (gate engine#3158, greedy, thinking off, 64 tokens x 8 prompts): 100,0 % en esta tarjeta y 100,0 % en la ruta de referencia. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- GPU soportada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) exclusivamente; la tarjeta original de la que deriva tambien lista gfx1201, no re-medido aqui.
- VRAM estimada: no indicada en la informacion proporcionada; el fichero q4_k_m de un modelo de 7B ocupa aproximadamente 4-5 GB, pero el requisito exacto de memoria del runtime Loom no se detalla.
- No compatible con GPUs NVIDIA ni con consumer GPU de otras marcas segun la informacion disponible.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- Latencia y throughput medidos: TTFT 43,74 ms, prefill 1515,4 tok/s (pp512), decode 46,9 tok/s (tg128) y 43,34 tok/s con contexto de 4k.
- Requiere el runtime HRX de AMD y el stack ROCm (`IREE_HAL_AMDGPU_LIBHSA_PATH` apuntando a `libhsa-runtime64.so.1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Esta tarjeta (Qwen2.5-Coder-7B-Instruct q4_k_m, Loom) | 7B | 32k | q4_k_m | Apache 2.0 | AMD Strix Halo (gfx1151) via HRX/Loom |
| Qwen/Qwen2.5-Coder-7B-Instruct-GGUF (upstream) | 7B | 32k | multiples, incl. q4_k_m y Q8_0 | Apache 2.0 | Cualquier backend GGUF (llama.cpp, Ollama, etc.) |
| loom-fun/bartowski-Qwen2.5-7B-Instruct-loom (origen de los programas) | 7B | 32k | q4_k_m | Apache 2.0 | AMD gfx1151 y gfx1201 |

La diferencia practica frente al GGUF upstream es el empaquetado: esta tarjeta fija revision y hash, incluye programas de ejecucion para Loom y valida el renderizado de plantilla, pero restringe la plataforma a AMD Strix Halo. Para calidad, el autor recomienda usar el Q8_0 del repositorio de Qwen en lugar de esta tarjeta.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 93,3 % de coincidencia top-1 y KLD media de 0,0199 frente a BF16, por debajo del 95 % que el propio autor exige a una cuantizacion publicitada. Apta para su tamano, no para produccion sensible a calidad.
- Plataforma muy restringida: solo validada en AMD Ryzen AI Max+ 395 (gfx1151); no hay mediciones en otras GPUs.
- Sin pesos en el repositorio: depende de la disponibilidad del repo upstream de Qwen en la revision fijada; si ese fichero desaparece o cambia, `loom-fetch` falla.
- El modelo base puede alucinar codigo, APIs inexistentes y referencias a librerias; requiere validacion en pipelines automatizados.
- Sesgos del modelo base no documentados en la informacion proporcionada.
- Cobertura idiomatica no declarada en la tarjeta; el modelo base Qwen2.5 tiene soporte multilingue, pero no se detalla aqui.
- Sin logprobs en la ruta Loom, segun indica el autor, lo que limita la evaluacion de calibracion en ese brazo.
- El endpoint expuesto es compatible con OpenAI solo para `/v1/chat/completions`; no se documentan otros endpoints.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del stack HRX/Loom y de los programas derivados se rigen por LICENSE-programs.md, no verificadas en esta ficha.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base (BF16): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio HRX de AMD: https://github.com/ROCm/hrx-system
- Tarjeta de origen de los programas: https://huggingface.co/loom-fun/bartowski-Qwen2.5-7B-Instruct-loom
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Familia Qwen2.5: https://huggingface.co/1bit-MONSTER#families
