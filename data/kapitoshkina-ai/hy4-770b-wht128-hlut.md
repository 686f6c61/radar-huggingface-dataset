# kapitoshkina-ai/Hy4-770B-WHT128-HLUT

## Resumen

Hy4-770B-WHT128-HLUT es una cuantizacion heterogenea y experimental del modelo base tencent/Hy4, publicado por kapitoshkina-ai. El modelo original es un transformer MoE de 770 000 millones de parametros totales con 49 000 millones activos, distribuido en 78 capas (1 capa densa L00 y 77 capas MoE con 256 expertos enrutados por capa, 19 712 expertos en total), acompanado de un modulo DFly2 de 3,3B en 5 capas y un ViT dinamico de 1,23B en 40 capas en BF16.

El trabajo de kapitoshkina-ai reorganiza los pesos en tres niveles de cuantizacion segun la "temperatura" de cada experto: FP8-g128 para los expertos mas activos, WHT128-HLUT4 a 4,125 bpw para los expertos intermedios y Q5_LM128 a 5,125 bpw para el resto. El repo ocupa 548,9 GB y esta disenado para ejecutarse en un conjunto de hardware heterogeneo: 5x AMD MI50 (gfx906, 128 GiB HBM2), 2x Tenstorrent Blackhole P150A (64 GiB GDDR6 y 241,3 MiB de SRAM Tensix) y un AMD EPYC 7542 con 384 GiB de DDR4.

La relevancia de este repo es acotada: la propia model card lo marca como linea base archivada y retirada en la "Wave 12" (v2.0.0-native-e8-rans-zero-hlut4), sustituida por una cuantizacion basada en reticulos E8 y rANS64. Las cifras de fidelidad y rendimiento declaradas son autoreportadas por el autor, sin verificacion independiente, y no hay descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 78 capas (1 densa + 77 MoE), 256 expertos enrutados por capa y 1 experto compartido; incluye modulo DFly2 de 5 capas (3,3B) y ViT dinamico de 40 capas en BF16 (1,23B) |
| Parametros totales | 770B (seg-un la model card de kapitoshkina-ai; no consta desglose independiente del modelo base) |
| Parametros activos | 49B |
| Longitud de contexto | No disponible de forma explicita; la model card menciona evaluacion con KV de 512K y 262K, pero no fija la longitud de contexto maxima oficial |
| Tipos de cuantizacion | FP8-g128 (spine y expertos calientes), WHT128-HLUT4 a 4,125 bpw (expertos medios), Q5_LM128 a 5,125 bpw (expertos frios), BF16 en el ViT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; directorios packed_spine/, fp8_hot/, hlut4_hot/, q5_ddr4/; ficheros .kvblk para KV en NVMe |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de tencent/Hy4: una pila de 78 capas con una capa densa inicial (L00) y 77 capas MoE, cada una con 256 expertos enrutados y un experto compartido por capa, lo que suma 19 712 expertos enrutados. Se anaden 21 Lightning Indexers completos para el enrutamiento, un modulo DFly2 de 5 capas y 3,3B de parametros, y un ViT dinamico de 40 capas con 1,23B en BF16 para entrada de imagen.

Esta variante no reentrena el modelo base: es un trabajo de posprocesado y cuantizacion. Los pesos del spine y de los expertos mas calientes se mantienen en FP8-g128 sin perdida declarada; el resto se cuantiza con dos esquemas distintos (WHT128-HLUT4 y Q5_LM128) segun su frecuencia de activacion. La model card tambien menciona un formato .kvblk para cache KV en NVMe, con velocidades de restauracion en frio de 21 651 tok/s a 262K y 21 524 tok/s a 512K. La model card declara colaboracion con Google DeepMind / Gemini, extremo que no se puede verificar con la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en un modelo MoE de gran escala (49B activos por token).
- Procesamiento de imagenes: el ViT dinamico de 40 capas y 1,23B en BF16 acepta resoluciones como 640x448 (294 tokens) y 1200x720 (897 tokens).
- Razonamiento multi-paso y matematicas, segun declara el autor con GSM8K (71/71 en un subconjunto de 64 probes).
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion del repo.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o etiquetas think: no mencionado en la model card.
- Ejecucion descentralizada en hardware heterogeneo con backends en C++17, HIP para gfx906, TT-Metalium C++20 para Blackhole y AVX2.

## Casos de uso

- Evaluacion experimental de cuantizacion heterogenea: el repo esta pensado para validar tecnicas de cuantizacion por "temperatura" (FP8 / WHT128-HLUT4 / Q5_LM128) sobre un MoE grande, comparando KL frente al modelo base.
- Investigacion sobre despliegue multi-vendor: interesante para quienes estudian ejecucion repartida entre AMD MI50, Tenstorrent Blackhole y CPU EPYC con un unico modelo.
- Pruebas de hardware antiguo de gama alta: los MI50 (gfx906) son tarjetas de datacenter con 16 GiB de HBM2 cada una; este repo permite experimentar con cargas MoE de 770B sobre 5 de ellas.
- Prototipos de inferencia con KV en NVMe (.kvblk): util para entender el coste y rendimiento de cachear KV en almacenamiento con longitudes de 262K y 512K.
- Linea base reproducible para citacion: al estar archivado y congelado, sirve como referencia historica para comparar con las bases "Wave 12" del mismo autor.
- Demostraciones de interaccion multimodal a baja velocidad: con 3,55 tok/s en decodificacion interactiva y capacidad de vision, sirve para validar pipelines VLM extremos, no para produccion.

## Benchmarks y rendimiento

Los datos que siguen son autoreportados por el autor en la model card y no disponen de verificacion independiente.

| Prueba | Resultado declarado |
|---|---|
| Held-Out Fidelity (64 probes, 0 solapamiento de 8-gramas sobre 846 176 n-gramas) | Mean KL = 0,055777 ± 0,038450 nats; Median KL = 0,001962; p95 = 0,169719 |
| Top-1 agreement con el modelo base | 95,31% (61/64) |
| EAR@10 | 84,69% |
| GSM8K (continuous-refill B=32, KV disjunto de 2K) | 71/71 (100%), 2,33 tok/s |
| Decodificacion interactiva de un solo flujo | 3,55 tok/s pico, 3,09-3,49 tok/s en vivo |
| ViT dinamico | 11,40 s (640x448 -> 294 tokens); 14,75 s (1200x720 -> 897 tokens) |
| Restauracion .kvblk en frio | 21 651 tok/s (262K) y 21 524 tok/s (512K) |

No se han publicado resultados comparativos adicionales frente a modelos base alternativos fuera de las cifras de KL citadas en la model card.

## Requisitos de hardware

- El repo ocupa 548,9 GB en disco, excluyendo cache KV .kvblk.
- La configuracion objetivo declarada por el autor combina:
  - 5x AMD MI50 (gfx906) con 128 GiB de HBM2 en total, conectados por un backplane Broadcom Gen4 de 4 GPUs y 96 lanes (2x x16).
  - 2x Tenstorrent Blackhole P150A con 64 GiB GDDR6 y 241,3 MiB de L1 Tensix por chip, enlazados con 4x 800G (3,2 Tbps) FABRIC_1D.
  - 1x AMD EPYC 7542 con 384 GiB de DDR4, con 2 MiB de AnonHugePages configurados.
- No cabe en GPU consumer: son 770B de parametros totales en un MoE con 548,9 GB de pesos cuantizados; una RTX 4090 (24 GiB) o similar no puede cargar el modelo.
- Para prueba parcial de capas o del spine podria ejecutarse en una sola A100 80 GB o H100 80 GB, aunque no hay datos publicados de ello.
- Despliegue: stack propio en C++17 (backend HIP para gfx906, TT-Metalium C++20 para Blackhole y AVX2 en CPU). La model card indica explicitamente "zero Python", por lo que no hay integracion estandar con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput segun el autor: 3,55 tok/s en decodificacion interactiva de un flujo, 2,33 tok/s en B=32 con refill continuo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-770B-WHT128-HLUT (este repo) | 770B total / 49B activos | no disponible (uso declarado hasta 512K KV) | Apache 2.0 | HF, autor kapitoshkina-ai, archivado |
| tencent/Hy4 (modelo base) | 770B total / 49B activos | no disponible | no disponible | HF |
| kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | no disponible | no disponible | Apache 2.0 (segun repo) | HF, sucesor recomendado por el autor |
| kapitoshkina-ai/CellGemma-E4B-E8-RANS4 | no disponible | no disponible | Apache 2.0 (segun repo) | HF, otro sucesor del mismo autor |

No se dispone de datos publicados para comparar el rendimiento frente a otras cuantizaciones no heterogeneas del mismo Hy4.

## Limitaciones y advertencias

- Repo archivado: la propia model card lo declara retirado en "Wave 12 (v2.0.0-native-e8-rans-zero-hlut4)" y sustituido por los modelos E8-RANS4/E8-RANS3 del mismo autor. No se esperan actualizaciones.
- Procedencia dudosa: la model card afirma "colaboracion con Google DeepMind / Gemini", algo que no se puede confirmar con fuentes externas; el repo tiene 0 descargas y 0 likes.
- Rendimiento muy bajo: 3,55 tok/s en decodificacion de un solo flujo, lo que descarta uso interactivo en produccion.
- Infraestructura exotica: requiere 5x MI50, 2x Tenstorrent Blackhole P150A y un EPYC con 384 GiB de DDR4, ademas de backplanes y red de 3,2 Tbps. La mayoria de equipos no cumplen estos requisitos.
- Sin integracion con herramientas estandar (vLLM, SGLang, llama.cpp, TGI, Ollama): el stack es C++17 propio y no es portable facilmente.
- Idiomas soportados no especificados: no consta que el modelo cubra bien espanol o lenguas minoritarias.
- Riesgo de alucinacion: el modelo base es de tipo MoE grande y no hay evaluaciones publicadas independientes; el benchmark GSM8K del autor es de solo 71 items en un regimen muy concreto.
- Licencia Apache 2.0 en este repo: otorga permisos comerciales sobre los pesos, pero la model card no aclara como afecta la licencia del modelo base tencent/Hy4 a la redistribucion.
- Precaucion sobre cifras: "Mean KL" y "Top-1 agreement" son moderadas, no identicas al modelo base; un KL medio de 0,056 nats puede traducirse en degradaciones perceptibles en ciertas tareas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kapitoshkina-ai/Hy4-770B-WHT128-HLUT
- Modelo base: https://huggingface.co/tencent/Hy4
- Codigo fuente: https://github.com/bespokeontology/hy4-770b-wht128-192g
- Sucesor recomendado (flagship): https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Sucesor clinico: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Sucesor Celular: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
