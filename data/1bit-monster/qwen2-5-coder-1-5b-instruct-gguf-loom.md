# 1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom

## Resumen

Qwen2.5-Coder-1.5B-Instruct-GGUF-loom es una tarjeta Loom (programas `.loom` + `model.json`) publicada por 1bit-MONSTER que empaqueta el GGUF `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` de Qwen/Qwen2.5-Coder-1.5B-Instruct para su ejecución en GPUs AMD mediante el stack HRX/Loom. No contiene pesos propios: los descarga en tiempo de instalación desde el repositorio upstream en una revisión fijada y verifica su sha256.

El modelo base es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parámetros especializado en código, con licencia Apache 2.0. Esta tarjeta aporta kernels generados para RDNA 3/3.5 (gfx11) y una ruta de servicio (`loom-serve`) optimizada para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con métricas medidas de TTFT y throughput.

Su relevancia es acotada pero práctica: permite servir un modelo de código de 1.5B en hardware AMD integrado con una latencia de primer token de ~16 ms y 172 tok/s de decodificación, aunque el propio autor advierte que la cuantización q4_k_m empaquetada queda por debajo de su umbral de calidad (88,3 % de coincidencia top-1 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4_k_m (archivo empaquetado); el modelo base ofrece F16, Q8_0, q4_k_m y otras variantes GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q4_k_m, sha256 `cc324af0…`), descargado del repo upstream; la tarjeta Loom incluye programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-Coder-1.5B-Instruct, es un transformer decoder-only de 1.5B parámetros afinado para instrucciones y especializado en generación de código. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base de Qwen.

La contribución específica de esta tarjeta es de infraestructura, no de entrenamiento: los programas `.loom` se derivan de `loom-skills port.sh` (MIT) y de la referencia `loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom`, y generan kernels dirigidos a RDNA 3/3.5 (gfx11). No funcionan en RDNA 4 (gfx12), como RX 9070 XT o R9700. La tarjeta fija la revisión upstream `f86cb2c1fa58255f8052cc32aeede1b7482d4361` y verifica el sha256 del GGUF durante `loom-fetch`.

## Capacidades

- Generación de texto y código (modelo base especializado en código).
- Razonamiento y matemáticas básicas propias de un modelo de 1.5B afinado para instrucciones.
- Modo "thinking" (etiquetas think) según se documenta en la model card del modelo base; la tarjeta Loom indica que el renderizado de prompts con thinking off/on coincide 26/26 con la referencia.
- Servicio vía API compatible con `/v1/chat/completions` mediante `loom-serve`.
- Ejecución en GPU AMD Strix Halo (gfx1151) con kernels RDNA 3/3.5.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada para esta tarjeta (deben consultarse en la model card de Qwen2.5-Coder-1.5B-Instruct).

## Casos de uso

- Autocompletado de código en IDE local: el modelo de 1.5B cabe en memoria de una GPU integrada Strix Halo y responde con TTFT de ~16 ms, adecuado para sugerencias en tiempo real sin depender de la nube.
- Asistente de código en un portátil o mini-PC con Ryzen AI Max+ 395: `loom-serve` expone un endpoint compatible con OpenAI, por lo que se integra directamente en extensiones de editor o scripts de desarrollo.
- Generación de tests y documentación en pipelines de CI: el modelo puede invocarse desde un servicio local para producir borradores de tests unitarios o docstrings sin enviar código propietario a terceros.
- Procesamiento por lotes de fragmentos de código: con 172 tok/s de decodificación y 6.735 tok/s de prefill (pp512), es viable procesar muchos prompts cortos en un appliance local.
- Prototipado de agentes de código: el endpoint `/v1/chat/completions` permite conectar el modelo a frameworks de agentes en entornos donde no se quiere usar API externa.
- Evaluación y benchmarking de stacks AMD: la tarjeta incluye métricas reproducibles (TTFT, pp512, tg128, tg@4k) que sirven para comparar rutas de ejecución HRX/Loom frente a llama.cpp-HRX.
- Educación y experimentación con cuantizaciones: la escalera medida (F16, Q8_0, q4_k_m) permite estudiar el impacto de la cuantización en la calidad de un modelo de código pequeño.

## Benchmarks y rendimiento

Calidad de cuantización frente a F16 (referencia `unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF` F16, PPL 16,5238 ± 0,8037; instrumento `llama-perplexity --kl-divergence`, 16 ventanas × 512 tokens de wikitext-2-raw, CPU):

| Archivo | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| F16 (referencia) | 3,09 GB | 0,0000 | 100,00 % |
| q8_0 | 1,89 GB | 0,0133 | 93,65 ± 0,38 % |
| q4_k_m (esta tarjeta) | 1,12 GB | 0,0423 | 87,94 ± 0,51 % |

Rendimiento medido en AMD Ryzen AI Max+ 395 (gfx1151), 1bit OS appliance:

| Ruta | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 16,08 (15,1-18,5) | 6735,08 (6593,6-6905,1) | 172,13 (161,5-181,9) | 144,22 (134,6-151,8) |
| 1bit engine llama.cpp-HRX (referencia) | 37,73 (20,0-112,4) | 4997,22 (1541,7-6478,6) | 174,78 (164,2-175,8) | 57,33 (49,6-67,8) |

Precisión en el gate engine#3158 (greedy, thinking off, 64 tokens × 8 prompts): 87,5 % en ambas rutas. Prefill long2k: 7.828,5 tok/s (Loom) frente a 5.268,6 tok/s (referencia).

## Requisitos de hardware

- VRAM estimada: ~1,12 GB para el GGUF q4_k_m; ~1,89 GB para q8_0; ~3,09 GB para F16 (más overhead de runtime).
- GPU soportadas: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) según la tarjeta. Los kernels generados apuntan a RDNA 3/3.5 (gfx11) y no funcionan en RDNA 4 (gfx12, p. ej. RX 9070 XT / R9700).
- GPU consumer: el modelo cabe holgadamente en cualquier GPU consumer por tamaño, pero esta tarjeta Loom concreta está limitada a Strix Halo; para otras GPUs debe usarse el GGUF upstream con llama.cpp u otro runtime.
- Despliegue: `hrx-loom[hf]==0.2.0` con `loom-fetch` y `loom-serve`; el GGUF subyacente es compatible con llama.cpp, Ollama y vLLM (no verificado en la información proporcionada para esta tarjeta).
- Latencia y throughput: TTFT 16,08 ms; pp512 6.735 tok/s; tg128 172,13 tok/s; tg@4k 144,22 tok/s en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-GGUF-loom (esta tarjeta) | 1,5B | no disponible | Apache 2.0 | HF, solo Strix Halo (gfx1151) | Empaquetado Loom con kernels RDNA 3/3.5; q4_k_m por debajo del umbral de calidad del autor |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF (upstream) | 1,5B | no disponible | Apache 2.0 | HF, multiplataforma | GGUF oficial; F16, Q8_0, q4_k_m; sin kernels específicos AMD |
| unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF | 1,5B | no disponible | Apache 2.0 | HF, multiplataforma | Referencia F16 usada en las mediciones de esta tarjeta |

## Limitaciones y advertencias

- Calidad de cuantización: el propio autor advierte que el q4_k_m empaquetado mide 88,3 % de coincidencia top-1 (KLD 0,0425) frente a BF16, por debajo de su umbral del 95 %. Incluso Q8_0 (93,65 %) queda por debajo; para calidad recomienda F16.
- Restricción de hardware: solo funciona en AMD Ryzen AI Max+ 395 (gfx1151); los kernels no corren en RDNA 4 (gfx12).
- No contiene pesos: requiere `loom-fetch` o descarga manual del repo upstream en la revisión fijada.
- Modelo pequeño (1,5B): mayor riesgo de alucinación y menor capacidad de razonamiento multi-paso que modelos de mayor tamaño; adecuado para tareas acotadas de código.
- Idiomas soportados y longitud de contexto no disponibles en la información proporcionada; consultar la model card de Qwen2.5-Coder-1.5B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero los programas `.loom` tienen su propia licencia (`LICENSE-programs.md`) derivada de loom-skills (MIT); revisar antes de redistribuir.
- La ruta Loom no devuelve logprobs, por lo que la KLD no se mide en esa ruta (solo precisión en el gate).

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-1.5B-Instruct-GGUF-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base BF16: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Referencia F16 usada en mediciones: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Repositorio HRX/Loom: https://github.com/ROCm/hrx-system
- Tarjeta de referencia loom-fun: https://huggingface.co/loom-fun/bartowski-Qwen2.5-1.5B-Instruct-loom
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
