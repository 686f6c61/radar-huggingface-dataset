# freriadoc/Qwen4-35B-A3B-Avalon-GGUF

## Resumen

Qwen4-35B-A3B-Avalon-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario freriadoc. No se trata de un modelo nuevo, sino de un empaquetado de pesos optimizado para Avalon, un fork de llama.cpp desarrollado por el mismo autor que permite ejecutar modelos MoE grandes en una unica GPU de 20 GB manteniendo los expertos en RAM del sistema y una cache de expertos en VRAM. El modelo base es un transformer de tipo mixture-of-experts con 256 expertos enrutados (8 activos) mas uno compartido por capa, 40 capas, y una tabla de embeddings n-grama por capa (PLE) de 20.500 millones de valores.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es posible servir un MoE de ~43.800 millones de parametros totales en hardware de consumo (una RX 7900 XT de 20 GB) con velocidades de generacion sostenidas por encima de 120 t/s incluso a 250k de contexto. Por otro, introduce tres tipos de cuantizacion propios (IQ4_K, IQ5_K, IQ6_K) portados desde ik_llama.cpp con identificadores de tipo propios de Avalon, lo que rompe la compatibilidad con llama.cpp estandar.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para escenarios conversacionales con contexto largo, decodificacion especulativa mediante la cabeza MTP de Qwen4 y despliegue en GPUs AMD con ROCm. Es, por tanto, una ficha relevante para desarrolladores que quieran evaluar alternativas de inferencia local de MoE de gran tamano sin recurrir a multiplas GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 40 capas, 256 expertos enrutados (8 activos) + 1 compartido por capa, con tabla PLE por capa |
| Parametros totales | 43.815.957.632 (43,8 B) segun safetensors del modelo base |
| Parametros activos | 8 expertos enrutados + 1 compartido por capa (no se especifica el total activo en la informacion disponible) |
| Longitud de contexto | 1M nativo en el modelo base; medido aqui a 256k |
| Tipos de cuantizacion | IQ4_K, IQ5_K, IQ6_K (expertos enrutados), Q8_0 (parte densa), Q5_1 (tabla PLE), BF16 (hyper-connections), F32 (norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards: 12,3 GB + 11,4 GB + 15,4 GB) mas cabeza MTP Q8_0 de 2,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 40 capas, 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido por capa. Incluye una innovacion destacable: una tabla de embeddings n-grama por capa (PLE) de 20.500 millones de valores, que actua como memoria asociativa ligera y se lee fila a fila desde RAM en Avalon. El modelo incorpora una cabeza MTP (multi-token prediction) que permite decodificacion especulativa con hasta 2 tokens por paso en esta configuracion.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada. Lo que si se detalla es el proceso de cuantizacion: los expertos enrutados se construyen a partir de la conversion BF16 de Unsloth con su importance matrix. Las capas 4 a 33 usan IQ4_K en gate y up, e IQ5_K en down (4,83 bits de media); las capas 0 a 3 y 34 a 39 (los extremos) usan IQ5_K en gate y up, e IQ6_K en down (5,88 bits). La parte densa (atencion, routers, expertos compartidos, embeddings, LM head) va en Q8_0; las hyper-connections en BF16 y las norms en F32. Los expertos se empaquetan por capa (up | gate | down contiguos) para que el llenado de la cache de GPU sea una sola copia por experto.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 256k medidos, 1M nativo en el modelo base).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas adicionales en la informacion disponible).
- Decodificacion especulativa mediante cabeza MTP de Qwen4, con 2 tokens de borrador por paso.
- Soporte de plantillas de chat via `--jinja` en llama-server.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo local: con 256k de contexto medido y velocidades de 122-146 t/s en generacion, el modelo puede mantener conversaciones con documentos extensos (manuales, expedientes, bases de codigo) en una unica GPU de 20 GB, delegando los expertos a los 64 GB de RAM recomendados.
- Analisis de repositorios y code review: la ventana de 256k permite cargar varios ficheros de codigo simultaneamente y hacer preguntas cruzadas; el modelo base Qwen4-35B-A3B esta orientado a codigo y el empaquetado conserva la parte densa en Q8_0 para preservar calidad en atencion y routers.
- Procesamiento por lotes de documentos largos: el prefill sostenido de ~5.000 t/s a 32k-250k hace viable indexar o resumir lotes de documentos de decenas de miles de tokens en una sola pasada, sin trocear el contexto.
- Despliegue en hardware AMD de consumo: para equipos con RX 7900 XT (20 GB) o similares RDNA3, esta es una de las pocas vias para servir un MoE de 43,8 B con calidad cercana a BF16 (92,37 % de acuerdo top-1) sin recurrir a CUDA ni a multiplas GPUs.
- Prototipado de agentes con contexto largo: la ventana de 256k y el soporte de plantillas Jinja permiten construir agentes que mantengan historial extenso de herramientas y observaciones; la velocidad de generacion sostenida (>120 t/s) reduce la latencia percibida en bucles multi-paso.
- Evaluacion comparativa de cuantizaciones: el paquete incluye datos de calidad (acuerdo top-1, divergencia KL frente a BF16) y velocidad frente a Strata Balanced/Compact, lo que lo convierte en un banco de pruebas util para estudiar el impacto de IQ4_K/IQ5_K/IQ6_K en MoE con PLE.
- Inferencia con decodificacion especulativa en produccion: la cabeza MTP de 2,0 GB y el flag `--spec-type draft-mtp` permiten acelerar la generacion en textos predecibles, con un coste de VRAM adicional acotado.

## Benchmarks y rendimiento

Calidad frente a BF16 (tabla PLE en Q8_0) sobre el conjunto `quant_quality` de Strata (5 x 1.000 tokens):

| Cuantizacion | Ficheros (pesos + PLE) | Acuerdo top-1 | Divergencia KL media |
|---|---|---|---|
| Este modelo | 23,7 + 15,4 GB | 92,37 % | 0,0627 |
| Strata Balanced | 22,6 + 21,8 GB | 91,71 / 91,87 % | 0,0676 / 0,0678 |
| Strata Compact | 11,5 + 21,8 GB | 79,42 % | 0,342 |

Velocidad en RX 7900 XT 20 GB (RDNA3, PCIe 3.0 x16), Ryzen 7 3800XT, 64 GB DDR4-3200, ROCm 10.2, contexto 256k, MTP de 2 tokens, KV q8_0/q4_0, `-ub 32768`:

| Caso | Avalon generacion | Avalon prefill | Strata Compact generacion | Strata Compact prefill |
|---|---|---|---|---|
| Chat corto | 122,2 t/s | no disponible | 87,8 t/s | no disponible |
| Prompt 19k | 133,6 t/s | 5.245 t/s | 83,9 t/s | 1.100 t/s |
| Contexto 32k | 146,5 t/s | 5.232 t/s | 85,2 t/s | 1.041 t/s |
| Contexto 131k | 136,5 t/s | 5.149 t/s | 65,3 t/s | 566 t/s |
| Contexto 250k | 123,0 t/s | 4.952 t/s | 47,3 t/s | 304 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 20 GB recomendados para la GPU; el flag `--fit` (activo por defecto) coloca los pesos densos en VRAM y los expertos en RAM, usando el resto de VRAM como cache de expertos.
- RAM: 64 GB recomendados; los expertos y la tabla PLE (36 GB) permanecen en RAM.
- GPU validadas: RX 7900 XT 20 GB (RDNA3) con ROCm 10.2. Otras GPUs AMD RDNA3 con >=20 GB deberian funcionar; no se detallan GPUs NVIDIA en la informacion disponible.
- GPU de consumo: si, cabe en una RX 7900 XT de 20 GB. No se confirma compatibilidad con GPUs consumer NVIDIA de 24 GB en la informacion proporcionada.
- Despliegue: exclusivamente mediante Avalon (fork de llama.cpp), commit `32e1250dd` o posterior. llama.cpp estandar e ik_llama.cpp rechazan estos ficheros por los identificadores de tipo propios de IQ4_K/IQ5_K/IQ6_K y el layout empaquetado de expertos.
- Cabeza MTP: fichero `mtp-Qwen4-35B-A3B-Q8_0.gguf` (2,0 GB) de ggml-org, sin modificar.
- Latencia y throughput: ver tabla de velocidad arriba; generacion de 122-146 t/s y prefill de ~5.000 t/s en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Avalon IQ4K) | 43,8 B totales, 8+1 expertos activos | 256k medidos / 1M nativo | 92,37 % | Apache 2.0 | GGUF solo para Avalon |
| Strata Balanced | no disponible | no disponible | 91,71-91,87 % | no disponible | paquete para Strata |
| Strata Compact | no disponible | no disponible | 79,42 % | no disponible | paquete para Strata |
| Qwen4-35B-A3B (BF16 base) | 43,8 B totales | 1M nativo | referencia | Apache 2.0 | safetensors en HF |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE de ~40 B con 8 expertos activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en Avalon (commit `32e1250dd` o posterior). llama.cpp estandar e ik_llama.cpp los rechazan, lo que limita el ecosistema de herramientas disponibles (vLLM, TGI, Ollama, etc. no estan soportados).
- Dependencia de RAM: los expertos y la tabla PLE (36 GB) residen en RAM; con menos de 64 GB el rendimiento se degrada o el modelo no carga.
- Calidad no identica a BF16: 92,37 % de acuerdo top-1 y KL de 0,0627 implican divergencias medibles en tareas sensibles a la precision numerica.
- Rendimiento dependiente del hardware: las cifras de velocidad se midieron en una RX 7900 XT con PCIe 3.0 x16 y ROCm 10.2; en otras GPUs o con PCIe 4.0/5.0 los resultados pueden variar.
- Decodificacion especulativa dependiente del texto: la velocidad con MTP depende de lo predecible que sea el texto generado; en textos poco predecibles la ventaja se reduce.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue mas alla del modelo base.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; se aplican los riesgos habituales del modelo base Qwen4-35B-A3B.
- Uso comercial: permitido bajo Apache 2.0, con las obligaciones de atribucion de la licencia.
- Fecha de publicacion: el modelo figura creado el 2026-12-05, lo que lo situa como una publicacion muy reciente; el soporte de la comunidad y las integraciones de terceros pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/freriadoc/Qwen4-35B-A3B-Avalon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Avalon: https://github.com/freriadoc/Avalon
- Conversion BF16 de Unsloth: https://huggingface.co/unsloth
- Cabeza MTP de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- ik_llama.cpp (tipos IQ4_K, IQ5_K, IQ6_K): https://github.com/ikawrakow/ik_llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- buun-llama-cpp (base de la cache de expertos): https://github.com/spiritbuun/buun-llama-cpp
