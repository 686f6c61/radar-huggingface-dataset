# 1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom

## Resumen

Esta ficha describe una tarjeta de despliegue Loom (programas `.loom` + `model.json`) publicada por 1bit-MONSTER que empaqueta el GGUF `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, fijado a una revisión concreta del repositorio upstream. No es un modelo entrenado ni afinado por el autor: los pesos no residen en el repositorio y se descargan del repositorio original mediante `loom-fetch`. Su propósito es ejecutar ese GGUF concreto sobre la ruta Loom de AMD HRX en GPUs integradas Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El interés práctico está en dos cosas. Primero, ofrece una vía de inferencia optimizada para hardware AMD de gama integrada con métricas medidas: 16,08 ms de TTFT, 6.735 tok/s de prefill (pp512) y 172,13 tok/s de decodificación (tg128), frente a 37,73 ms, 4.997 tok/s y 174,78 tok/s de la ruta de referencia llama.cpp-HRX. Segundo, el autor documenta con transparencia que la cuantización empaquetada (q4_k_m) no alcanza su umbral de calidad: 88,3 % de coincidencia top-1 y KLD medio de 0,0425 frente al BF16.

El modelo base es un transformer decoder-only de 1.500 millones de parámetros, especializado en código, con ventana de contexto de 32.768 tokens y licencia Apache 2.0. Es relevante ahora porque permite ejecutar un asistente de código competente en un portátil o mini-PC con GPU integrada AMD, sin depender de GPUs discretas NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder, modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF; esta tarjeta fija q4_k_m (1,12 GB). Ladder medido: F16 (3,09 GB) y Q8_0 (1,89 GB) |
| Idiomas soportados | no disponible en la informacion de la tarjeta (el modelo base Qwen2.5-Coder esta orientado a codigo y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no incluidos en el repositorio; se descargan del repo upstream) + artefactos Loom (`model.json`, `model.json.lock`, programas `.loom`) |
| Libreria / runtime | hrx-loom (0.2.0 / 0.3.0), loom-serve, loom-fetch |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), RDNA 3/3.5 (gfx11) |
| Revision upstream fijada | `f86cb2c1fa58255f8052cc32aeede1b7482d4361`, sha256 `cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046` |
| Descargas / likes | 269 descargas, 0 likes |

## Arquitectura y entrenamiento

La tarjeta no entrena ni modifica pesos: es un paquete de despliegue. La arquitectura subyacente es la del modelo base Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros con atención causal estándar y ventana de contexto de 32.768 tokens, afinado para instrucciones y tareas de código. Los detalles de composición del dataset de preentrenamiento, número de tokens, uso de RLHF/DPO y técnicas de alineación no están documentados en la información proporcionada y deben consultarse en la model card del modelo base.

La innovación técnica de esta tarjeta está en la capa de ejecución, no en el modelo. Los programas `.loom` se derivan de `loom-skills port.sh` (MIT) y de la referencia `loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom`, y generan kernels específicos para RDNA 3/3.5 (gfx11). El autor advierte explícitamente que esos kernels no funcionan en RDNA 4 (gfx12, por ejemplo RX 9070 XT o R9700). La tarjeta incluye además un ladder de calidad medido con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU y con `-ngl 0`, comparando cada cuantización contra los logits de referencia del F16 de unsloth.

## Capacidades

- Generación de texto y código en el modelo base Qwen2.5-Coder-1.5B-Instruct, con modo instructivo (chat) y modo "thinking" (la tarjeta reporta 26/26 de coincidencia en el renderizado de prompts con thinking off y on).
- Razonamiento multi-paso básico y resolución de problemas de programación de complejidad baja a media, limitado por el tamaño de 1,5B parámetros.
- Soporte de conversaciones multi-turno mediante la API `/v1/chat/completions` expuesta por `loom-serve` en modo streaming.
- Ejecución local en GPU integrada AMD mediante la ruta Loom de HRX, con pooling de memoria fijo (`--pool_backing=fixed`) y preload de parámetros (`--parameter_mode=preload`).
- Compatibilidad con el ecosistema GGUF: los mismos pesos pueden ejecutarse con llama.cpp, aunque las métricas de rendimiento publicadas corresponden a la ruta Loom.
- No se documentan en la tarjeta capacidades de visión, audio, tool calling ni function calling; deben verificarse en la model card del modelo base.

## Casos de uso

- Asistente de código en portátil o mini-PC con GPU integrada AMD: el modelo se sirve con `loom-serve --preset=chat` sobre Ryzen AI Max+ 395 y ofrece 172 tok/s de decodificación, suficiente para autocompletado interactivo y chat de código sin GPU discreta.
- Autocompletado y generación de fragmentos en editores: con 16 ms de TTFT y 6.735 tok/s de prefill, la latencia percibida en prompts cortos es baja, adecuada para integraciones tipo extensión de IDE que envían contexto de pocas líneas.
- Procesamiento de archivos de código de hasta ~4.000 tokens: la tarjeta mide 144,22 tok/s de decodificación tras un prompt de ~4k tokens, lo que permite resumir, explicar o refactorizar funciones y módulos completos en una sola pasada.
- Servidor local de inferencia para prototipos: `loom-serve` expone una API compatible con `/v1/chat/completions`, de modo que se puede conectar a clientes OpenAI-compatible para pruebas de agentes o pipelines internos sin salir a la nube.
- Evaluación y benchmarking de cuantizaciones GGUF: el ladder incluido (F16, Q8_0, q4_k_m con KLD y coincidencia top-1) sirve como referencia reproducible para decidir qué cuantización desplegar según el compromiso calidad/memoria.
- Educación y experimentación con hardware AMD: la tarjeta documenta comandos, versiones de runtime y método de medición, lo que la convierte en un caso de estudio para aprender a portar modelos a la ruta HRX/Loom.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, el modelo base puede integrarse en productos comerciales sin obligaciones de copyleft, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

Calidad de cuantización medida contra el F16 de referencia (unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF, PPL 16,5238 ± 0,8037; 16 ventanas × 512 tokens de wikitext-2-raw, CPU, `llama-perplexity --kl-divergence`):

| Fichero | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| F16 (referencia) | 3,09 GB | 0,0000 | 100,00 % |
| Q8_0 | 1,89 GB | 0,0133 | 93,65 ± 0,38 % |
| q4_k_m (esta tarjeta) | 1,12 GB | 0,0423 | 87,94 ± 0,51 % |

Medición previa de la tarjeta contra el BF16 (16 × 512 ventanas de wikitext-2, CPU, 2026-11-29): KLD medio 0,0425 y 88,3 % de coincidencia top-1. El umbral de calidad del autor es del 95 %, y ninguna cuantización de este modelo lo alcanza.

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), appliance 1bit OS:

| Ruta | TTFT (ms) | pp512 (tok/s) | tg128 (tok/s) | tg @4k (tok/s) |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 16,08 (15,1-18,5) | 6.735,08 (6.593,6-6.905,1) | 172,13 (161,5-181,9) | 144,22 (134,6-151,8) |
| Ruta de referencia llama.cpp-HRX | 37,73 (20,0-112,4) | 4.997,22 (1.541,7-6.478,6) | 174,78 (164,2-175,8) | 57,33 (49,6-67,8) |

Precisión del gate (greedy, thinking off, 64 tokens × 8 prompts, árbitro CPU en máquina separada): 87,5 % en ambas rutas; una divergencia de 0,064 nats en un empate cercano. Prefill de prompt largo (~2k tokens) con `1bit serve --loom-routes`: 7.828,5 tok/s frente a 5.268,6 tok/s de la ruta de referencia; decodificación equivalente.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~1,12 GB de pesos en q4_k_m más overhead de contexto y runtime; ~1,89 GB en Q8_0; ~3,09 GB en F16. El contexto de 32k tokens añade memoria KV adicional no cuantificada en la tarjeta.
- GPU soportadas: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) según el gating de la tarjeta. Los kernels generados apuntan a RDNA 3/3.5 (gfx11) y no funcionan en RDNA 4 (gfx12, RX 9070 XT / R9700).
- GPU de consumo: el modelo cabe en cualquier GPU con 2-4 GB de memoria, pero la ruta Loom de esta tarjeta no está validada fuera de Strix Halo; para otras GPUs debe usarse llama.cpp u otro runtime GGUF.
- Opciones de despliegue: `loom-fetch` + `loom-serve` (ruta Loom), `1bit serve --loom-routes` (ruta de referencia HRX), o llama.cpp estándar con el GGUF upstream.
- Latencia y throughput medidos en Strix Halo: TTFT 16,08 ms, prefill 6.735 tok/s (pp512), decodificación 172,13 tok/s (tg128) y 144,22 tok/s tras prompt de ~4k tokens.
- Versiones de referencia: hrx-loom 0.2.0 / 0.3.0, engine 1bit 0.0.1 (llama.cpp 9db01568b518, hrx-system 7f4236924aad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Esta tarjeta (Qwen2.5-Coder-1.5B-Instruct q4_k_m en Loom) | 1,5B | 32.768 | Apache 2.0 | HF, requiere `loom-fetch` | Solo Strix Halo (gfx1151); 172 tok/s tg128; calidad q4_k_m 88,3 % top-1 |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF (upstream) | 1,5B | 32.768 | Apache 2.0 | HF | Pesos originales; ejecutable con llama.cpp en cualquier GPU/CPU |
| unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF | 1,5B | 32.768 | Apache 2.0 | HF | F16 usado como referencia de logits en el ladder |
| Qwen2.5-Coder-1.5B-Instruct (BF16) | 1,5B | 32.768 | Apache 2.0 | HF | Referencia de calidad; ~3 GB en BF16 |

No se dispone de datos de benchmarks del modelo base frente a alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: q4_k_m mide 88,3 % de coincidencia top-1 y KLD 0,0425 frente al BF16; el propio autor recomienda usar Q8_0 o F16 para calidad, aunque ni siquiera Q8_0 alcanza el 95 %.
- Restricción de hardware severa: los kernels generados solo funcionan en RDNA 3/3.5 (gfx11) y la tarjeta está gated a Ryzen AI Max+ 395 (gfx1151); no es portable a RDNA 4 ni a GPUs NVIDIA.
- Los pesos no están en el repositorio: dependen de la disponibilidad y de la revisión fijada del repositorio upstream; un cambio o retirada upstream rompería `loom-fetch`.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, especialmente en tareas de razonamiento complejo o generación de código extenso.
- Ventana de contexto de 32.768 tokens heredada del modelo base; el rendimiento de decodificación cae de 172 tok/s a 144 tok/s tras un prompt de ~4k tokens, y no hay mediciones publicadas más allá.
- Idiomas soportados no documentados en la tarjeta; el modelo base está orientado a código y su cobertura multilingüe debe verificarse en la model card de Qwen.
- Licencia Apache 2.0 permisiva para uso comercial, pero los programas `.loom` derivan de `loom-skills` (MIT) y de la referencia de loom-fun; deben respetarse las atribuciones indicadas en `LICENSE-programs.md`.
- No se documentan capacidades de tool calling, function calling ni agentes en la tarjeta; no asumirlas en producción sin validación previa.
- La tarjeta declara explícitamente "Below our quality bar" y un `gate-waived` por medición; cualquier despliegue en producción debe evaluar la calidad real en el dominio de uso.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base (BF16): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Referencia de logits F16: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Repositorio HRX / Loom: https://github.com/ROCm/hrx-system
- Familia de tarjetas del autor: https://huggingface.co/1bit-MONSTER#families
- Referencia loom-fun: https://huggingface.co/loom-fun
