# 1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom

## Resumen

Esta ficha no describe un modelo nuevo, sino una tarjeta Loom publicada por 1bit-MONSTER para el GGUF oficial de Qwen2.5-Coder-1.5B-Instruct en cuantización q4_k_m. El repositorio contiene programas `.loom` y un `model.json` que permiten servir el modelo mediante `loom-serve` sobre GPUs AMD integradas de la familia Strix Halo (gfx1151, RDNA 3.5), sin incluir los pesos: `loom-fetch` los descarga del repositorio upstream en la revisión fijada `f86cb2c1fa58255f8052cc32aeede1b7482d4361` y verifica su sha256.

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1.500 millones de parámetros desarrollado por Alibaba Qwen, especializado en generación de código y con licencia Apache 2.0. La aportación de esta tarjeta es el empaquetado de ejecución: kernels generados para RDNA 3/3.5 y una ruta de inferencia sobre el runtime HRX/Loom de AMD, con métricas medidas en un Ryzen AI Max+ 395.

Es relevante ahora porque documenta una alternativa de despliegue local en hardware AMD con GPU integrada, y porque el propio autor advierte explícitamente que la cuantización q4_k_m enlazada queda por debajo de su umbral de calidad (88,3 % de coincidencia top-1 y KLD media de 0,0425 frente a BF16, frente al 95 % exigido). Para uso en producción de calidad, el autor recomienda un GGUF Q8_0 o superior del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-1.5B-Instruct); empaquetado Loom con kernels para RDNA 3/3.5 (gfx11) |
| Parametros totales | 1.500 millones (modelo base); no disponible desglose adicional |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4_k_m (la enlazada por esta tarjeta); el autor recomienda Q8_0 o superior |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen2.5-coder-1.5b-instruct-q4_k_m.gguf, sha256 cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046); los pesos no se alojan en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen2.5-Coder, ajustado por instrucciones. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card upstream de Qwen y no se reproducen aquí.

La innovación de esta tarjeta es de infraestructura, no de entrenamiento. Los programas `.loom` derivan de loom-skills (script `port.sh`, MIT, starter en `618f89e1`) y toman como referencia `loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom@a78f4fd5`. Los kernels generados se compilan para gfx11 y no se ejecutan en RDNA 4 (gfx12, por ejemplo RX 9070 XT o R9700). El despliegue se realiza con `hrx-loom 0.2.0` mediante `loom-fetch` y `loom-serve`, con backend `amdgpu://`, `completion_spin_ns=4294967295` y `pool_backing=fixed`. El autor reporta que la ruta Loom no devuelve logprobs, por lo que la KLD no se mide en esa ruta.

## Capacidades

- Generación de texto y de código, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Instrucciones conversacionales multi-turno mediante la plantilla de chat del modelo base; el autor verifica el renderizado de prompts (26/26 coincidencias con la plantilla y el tokenizador del motor, con etiquetas think desactivadas y activadas).
- Ejecución local en GPU integrada AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) a través de `loom-serve`, con API compatible con `/v1/chat/completions`.
- Servido con presets (`--preset=chat`) y precarga de parámetros (`--parameter_mode=preload`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas de esta tarjeta.

## Casos de uso

- Autocompletado y generación de código en el editor sobre un portátil o mini-PC con Ryzen AI Max+ 395: el modelo de 1,5B en q4_k_m cabe en la GPU integrada y ofrece 172 tok/s de decodificación en el benchmark del autor, suficiente para sugerencias interactivas.
- Asistente de código en local sin conexión: al ejecutarse con `loom-serve` sobre hardware AMD y pesos descargados y verificados por sha256, el flujo no requiere servicios en la nube.
- Prototipado de pipelines de inferencia en hardware AMD: la tarjeta sirve como referencia reproducible para medir TTFT, prefill y decodificación en gfx1151 antes de escalar a otros modelos.
- Evaluación comparativa de rutas de ejecución: el autor publica métricas de la ruta Loom frente a la ruta llama.cpp-HRX, útil para decidir qué backend usar en un despliegue concreto.
- Tareas de generación de código en lote con contexto medio: la ruta Loom alcanza 7.828 tok/s de prefill en prompts de unos 2.000 tokens, adecuada para procesar lotes de revisiones o parches.
- Docencia y experimentación con runtimes alternativos: permite estudiar cómo se comportan kernels generados para RDNA 3.5 frente a una ruta llama.cpp convencional en el mismo equipo.

## Benchmarks y rendimiento

Calidad de la cuantización q4_k_m frente a BF16 (16 ventanas de 512 tokens de wikitext-2, CPU, 2026-11-29, `llama-perplexity --kl-divergence`, fork 7c4f4885, `-ngl 0`):

| Metrica | Valor |
|---|---|
| KLD media vs BF16 | 0,0425 |
| Coincidencia top-1 | 88,3 % |
| Umbral de calidad del autor | 95 % (no alcanzado) |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), medición del autor:

| Ruta | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 16,08 (15,1-18,5) | 6735,08 (6593,6-6905,1) | 172,13 (161,5-181,9) | 144,22 (134,6-151,8) |
| Ruta llama.cpp-HRX (referencia) | 37,73 (20,0-112,4) | 4997,22 (1541,7-6478,6) | 174,78 (164,2-175,8) | 57,33 (49,6-67,8) |

Puerta de precisión engine#3158 (greedy, thinking off, 64 tokens x 8 prompts, árbitro CPU en máquina separada): 87,5 % en esta tarjeta y 87,5 % en la ruta de referencia. Una divergencia es un near-tie de 0,064 nats (Loom devuelve la segunda opción de la CPU); sin respuestas vacías. Renderizado de prompts: 26/26 en ambas rutas.

Velocidad de la puerta engine#3158 (4 rondas intercaladas, un servidor a la vez):

| Prompt | Metrica | llama.cpp | Loom raw | Loom via `1bit serve` |
|---|---|---|---|---|
| short | prefill tok/s | 908,7 [859,2-920,3] | 3430,4 [2998,3-3517,4] | 3219,4 [2965,6-3275,4] |
| short | decode tok/s (256) | 63,5 [48,6-199,6] | 166,4 [155,4-176,5] | 166,9 [157,7-171,1] |
| long2k | prefill tok/s | 5268,6 [4730,7-5360,5] | 7717,1 [7506,8-7900,7] | 7828,5 [7641,8-8201,0] |
| long2k | decode tok/s (256) | 150,6 [139,7-171,0] | 150,1 [141,4-156,7] | 149,8 [140,7-156,2] |

## Requisitos de hardware

- GPU: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) exclusivamente; la tarjeta está limitada a ese SoC.
- Incompatible con RDNA 4 (gfx12): los kernels generados no se ejecutan en RX 9070 XT ni R9700.
- No se documenta compatibilidad con GPUs NVIDIA ni con otras GPU AMD discretas.
- Memoria: el archivo q4_k_m de un modelo de 1,5B ocupa del orden de 1 GB; la información proporcionada no detalla VRAM reservada ni reparto entre memoria unificada y GPU.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` para descargar y verificar pesos, `loom-serve` para servir con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- Requiere `IREE_HAL_AMDGPU_LIBHSA_PATH` apuntando a `libhsa-runtime64.so.1` de ROCm.
- Latencia y throughput medidos: TTFT de 16,08 ms, 172 tok/s de decodificación a 128 tokens y 144 tok/s tras un prompt de 4k tokens.
- Alternativa de ejecución: la ruta llama.cpp-HRX del mismo entorno 1bit, con menor prefill en prompts cortos y menor decodificación tras contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Esta tarjeta (Qwen2.5-Coder-1.5B-Instruct q4_k_m, Loom) | 1,5B | no disponible | Apache 2.0 | Solo Strix Halo gfx1151 | 88,3 % top-1 vs BF16; 172 tok/s decode |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (BF16 upstream) | 1,5B | no disponible | Apache 2.0 | Hugging Face, amplia | Referencia de calidad frente a la que se mide la cuantización |
| loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom | 1,5B | no disponible | no disponible | Tarjeta Loom de referencia | Referencia citada por el autor para los programas `.loom` |
| Ruta llama.cpp-HRX (mismo modelo, q4_k_m) | 1,5B | no disponible | Apache 2.0 | Entorno 1bit | 4997 tok/s pp512 y 57,33 tok/s tg @4k en la medición del autor |

## Limitaciones y advertencias

- La cuantización q4_k_m enlazada queda por debajo del umbral de calidad del propio autor (88,3 % frente al 95 % exigido); para uso de calidad recomienda Q8_0 o superior.
- La ruta Loom no devuelve logprobs, por lo que no se puede medir KLD sobre ella; la comparación de calidad se hace contra el archivo GGUF en CPU.
- Compatibilidad restringida a AMD Ryzen AI Max+ 395 (gfx1151); no funciona en RDNA 4 ni, según la información disponible, en otras GPU.
- Los pesos no están en este repositorio: la reproducibilidad depende de la revisión fijada upstream y de la verificación sha256.
- El modelo base es de 1,5B parámetros; su capacidad de razonamiento y de código es limitada en comparación con modelos mayores, y no se documentan en esta tarjeta capacidades de tool calling ni de agentes.
- No se documentan sesgos, riesgos de alucinación específicos ni cobertura idiomática en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia de los programas `.loom` (LICENSE-programs.md) y de los componentes de loom-skills (MIT).
- Las fechas de creación y actualización del repositorio (2026-11-23 y 2026-12-02) y las métricas asociadas (2026-11-29) son las declaradas en la información disponible.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Tarjeta de referencia loom-fun: https://huggingface.co/loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom
- Organización loom-fun: https://huggingface.co/loom-fun
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
