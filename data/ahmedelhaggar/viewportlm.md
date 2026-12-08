# ahmedelhaggar/viewportlm

## Resumen

ViewPort-LM es un conjunto de pesos cuantizados y un motor de inferencia asociado, publicado por Ahmed Abdelmoneem Mosleh Yousef Elhaggar (usuario `ahmedelhaggar`), que empaqueta el modelo `Qwen4-35B-A3B` (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) en formatos geométricos de 4 bits para ejecutarlo en GPUs con tan solo 2 GB de VRAM hasta 32 GB. El repositorio no contiene un modelo entrenado desde cero, sino dos packs de pesos (`h6-awq` y `z3-16gb`) más una base compartida con la tabla de embeddings 4-bit y el tokenizador.

La propuesta central es la separación entre almacenamiento de pesos y ejecución: un único conjunto de pesos base sirve para once perfiles de VRAM distintos (de 2 GB a 32 GB dual-GPU) con invariancia bit-exacta entre perfiles. El pack `h6-awq` (6,25 bits por peso) busca calidad FP16-clase con 27,20 GB, mientras que `z3-16gb` (15,98 GB) está diseñado para residir por completo en una sola GPU de 16 GB a 123,1 tok/s de decodificación.

El proyecto incluye un motor propio escrito en Rust con kernels CUDA sin cuBLAS, recuperación de KV fuera de núcleo para contextos de hasta 1M tokens mediante una estructura de "Spherical BVH", y una API compatible con OpenAI. La relevancia actual reside en la promesa de ejecutar un MoE de 35B con calidad cercana a BF16 en hardware de consumo, aunque conviene tratar las cifras como declaraciones del autor pendientes de verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); pesos empaquetados con esquema geometrico AWQ-Hadamard y Zipf mixed-bit |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 1M tokens con recuperacion de KV fuera de nucleo |
| Tipos de cuantizacion | H6-AWQ (6,25 bpw), Z3-16GB (mixed-bit H6/H4/S16), base en 4-bit (Per-Layer Engram int4), S16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tabla Engram `ple_ngram_int4.safetensors`), tokenizador Tiktoken BPE, `hadamard_signs.bin` |
| Tamano del repo | 44,3 GB |
| Tamano base compartida | ~9,84 GB |
| Tamano pack h6-awq | ~27,20 GB |
| Tamano pack z3-16gb | ~15,98 GB |
| Motor de inferencia | Rust + CUDA propio (sin cuBLAS), binario Windows precompilado |
| API | Compatible con OpenAI (`reasoning_effort: none / low / medium / high`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen4-35B-A3B`, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, presumiblemente entrenado por el equipo de Qwen (Alibaba). El repositorio de ViewPort-LM no documenta el proceso de entrenamiento del modelo base: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Toda la innovación descrita se sitúa en la capa de cuantización y en el motor de ejecución, no en el entrenamiento.

La contribución técnica es doble. Por un lado, un esquema de cuantización geométrica que combina transformadas de Hadamard con AWQ para lograr 6,25 bits por peso con una divergencia KL respecto a BF16 de 0,04375, inferior a la de un GGUF Q6_K simulado (0,04794) pese a ocupar 10,5 GB menos. Por otro, un motor de inferencia que separa pesos residentes de una caché KV fuera de núcleo, gestionada mediante una estructura de índice espacial denominada Spherical BVH que poda conos de atención (96,86% de poda declarada) y vuelca bloques `.q4blk` a NVMe. El sistema declara invariancia bit-exacta entre perfiles de VRAM (ΔPPL = 0,0000) y ejecución estricta por debajo de 2,00 GiB sin caché de sistema operativo.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`none`, `low`, `medium`, `high`) a través de la API compatible con OpenAI.
- Generación de código: el pack H6-AWQ declara 146/164 en HumanEval completo (89,02%).
- Razonamiento de sentido común y conocimiento general: 1.110/1.168 en ARC-Challenge (95,03%) y 1.111/1.425 en MMLU de 57 asignaturas (77,96%) para H6-AWQ.
- Recuperación de contexto largo: 20/20 en prueba de 3 agujas sobre 1M tokens con KV fuera de núcleo.
- Ejecución en once perfiles de VRAM (2 GB a 32 GB dual-GPU) con pesos compartidos.
- Servidor HTTP compatible con Cursor, Open WebUI y SDK de Python.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, function calling o agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue en GPUs de gama baja para prototipado: con el perfil de 2 GB el modelo puede ejecutarse en tarjetas integradas o de portátil, permitiendo probar un MoE de 35B sin infraestructura dedicada, a costa de velocidades de 8,2 a 12,5 tok/s.
- Servicio de chat en una única RTX 4090 o similar de 16 GB: el pack `z3-16gb` reside por completo en la GPU a 123,1 tok/s de decodificación, adecuado para asistentes conversacionales interactivos con latencia aceptable.
- Análisis de documentos extensos: la recuperación de KV fuera de núcleo hasta 1M tokens permite procesar contratos, informes o bases de código completas manteniendo el contexto sin agotar la VRAM.
- Generación de código en pipelines de CI/CD: los 146/164 en HumanEval y la API compatible con OpenAI facilitan integrarlo en herramientas de autocompletado o revisión automatizada de parches.
- Investigación en cuantización: los packs y el motor sirven como banco de pruebas reproducible para comparar esquemas geométricos frente a GGUF estándar, con métricas de KLD y perplejidad documentadas.
- Evaluación comparativa de MoE en hardware heterogéneo: la invariancia bit-exacta entre perfiles permite medir el efecto del hardware sin que la cuantización introduzca variación en las salidas.
- Sustitución local de APIs comerciales: el servidor compatible con OpenAI permite apuntar clientes existentes (Cursor, Open WebUI) a una instancia local sin cambiar el código de integración.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos sobre un harness PyTorch BF16 de referencia en H200. Las filas GGUF son simulaciones de cuantización, no ficheros `.gguf` de `llama.cpp`.

| Modelo / cuantizacion | Neural (GB) | Total (GB) | PPL WT2 | KLD vs BF16 | Top-1 BF16 | HumanEval (164) | ARC-Chall. (1.168) | MMLU (1.425) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ViewPort-LM H6-AWQ | 26,85 | 38,43 | 9,6522 | 0,04375 | 91,00% | 146 (89,02%) | 1.110 (95,03%) | 1.111 (77,96%) |
| ViewPort-LM Z3-16GB | 14,73 | 26,31 | 9,7306 | 0,11255 | 86,77% | 135 (82,32%) | 1.104 (94,52%) | 1.088 (76,35%) |
| Qwen4-35B BF16 original | 70,00 | 111,04 | 9,5583 | 0,00000 | 100,00% | 144 (87,80%) | 1.108 (94,86%) | 1.124 (78,88%) |
| GGUF Q6_K (simulado) | 32,50 | 48,90 | 9,6354 | 0,04794 | 90,73% | — | 1.103 (94,43%) | 1.112 (78,04%) |
| GGUF Q4_K_M + imatrix (sim.) | 23,70 | 37,31 | 9,7162 | 0,09643 | 87,07% | 144 (87,80%) | 1.103 (94,43%) | 1.114 (78,18%) |
| GGUF Q4_K_M (sim.) | 23,70 | 37,31 | 9,7274 | 0,13057 | 84,89% | — | — | — |
| GGUF Q3_K_M (sim.) | 17,50 | 28,50 | 32,4100 | 1,51205 | 57,67% | — | — | — |

Rendimiento de ejecución declarado: 123,1 tok/s de decodificación y 210,1 tok/s de prefill para `z3-16gb` en una GPU de 16 GB (14,07 GiB de VRAM viva); 12,5 tok/s (S16) y 8,2 tok/s (Z3) en el modo estricto por debajo de 2 GiB sin caché de sistema operativo; hasta 46,06 tok/s en configuración dual-GPU con 3 GB de VRAM y 0,35 GB de RAM.

## Requisitos de hardware

- VRAM mínima: 2 GB (perfil estricto con 1,871–1,976 GiB y sin caché de SO), con velocidades de 8,2 a 12,5 tok/s.
- VRAM para calidad FP16-clase: 27,20 GB de pesos en el pack `h6-awq`, apto para GPUs de 32 GB.
- VRAM para el pack turbo: 14,07 GiB vivos en una GPU de 16 GB (`z3-16gb`).
- GPU recomendadas: H200 para el harness de referencia; RTX 4090 o similar de 16 GB para el pack turbo; configuraciones dual-GPU para el perfil de 32 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con `z3-16gb` y en configuraciones de 8 GB o menos con los perfiles reducidos de `h6-awq`.
- Almacenamiento: 44,3 GB para el repositorio completo; se recomienda NVMe para el volcado `.q4blk` de KV fuera de núcleo (10,25–10,75 GB en pruebas de 1M tokens).
- Opciones de despliegue: motor propio `viewport-lm` (Rust + CUDA, binario Windows precompilado y código fuente); servidor compatible con OpenAI en el puerto indicado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 123,1 tok/s decode y 210,1 tok/s prefill en 16 GB; 46,06 tok/s en dual-GPU con 3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ARC / MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViewPort-LM H6-AWQ (Qwen4-35B-A3B) | 35B / 3B activos | 1M (KV fuera de nucleo) | 95,03% / 77,96% | Apache 2.0 | Hugging Face (44,3 GB) |
| ViewPort-LM Z3-16GB | 35B / 3B activos | 1M (KV fuera de nucleo) | 94,52% / 76,35% | Apache 2.0 | Hugging Face |
| Qwen4-35B BF16 original | 35B / 3B activos | no disponible | 94,86% / 78,88% | Apache 2.0 | Hugging Face |
| GGUF Q6_K (simulado) | 35B / 3B activos | no disponible | 94,43% / 78,04% | Apache 2.0 | Formato GGUF |

La comparación con alternativas reales de la misma categoría (por ejemplo, otros MoE de 30-40B cuantizados en GGUF) no está disponible en la información proporcionada; las filas GGUF de la tabla son simulaciones del propio autor.

## Limitaciones y advertencias

- Todas las cifras de benchmarks y rendimiento proceden del autor y no constan verificaciones independientes; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Las comparaciones con GGUF son simulaciones de cuantización en un harness PyTorch, no ejecuciones de ficheros `.gguf` reales con `llama.cpp`, por lo que la equivalencia con despliegues estándar no está demostrada.
- El motor de inferencia es propio y solo se ofrece binario precompilado para Windows; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a Linux y a infraestructura cloud estándar.
- Los idiomas soportados no están documentados; el comportamiento multilingüe es desconocido.
- No se documentan sesgos, datos de entrenamiento ni proceso de alineación del modelo base, lo que impide evaluar riesgos de sesgo o de alucinación más allá de las métricas agregadas.
- Los perfiles de 2 GB operan a 8,2–12,5 tok/s, velocidades por debajo de umbrales interactivos para muchas aplicaciones.
- El contexto de 1M tokens depende de volcado a NVMe (10,25–10,75 GB en las pruebas), lo que introduce requisitos de almacenamiento y latencia no cuantificados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de `Qwen4-35B-A3B` conviene verificar las condiciones del modelo base antes de producción.
- El repositorio tiene 44,3 GB y requiere descargar base más pack; la fecha de creación indicada (2026-12-07) es futura respecto a la redacción habitual de fichas, lo que conviene contrastar.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedelhaggar/viewportlm
- Repositorio del motor: https://github.com/ahmedelhagar/viewportlm
- Preprint técnico (DOI): https://doi.org/10.5281/zenodo.24957956
- Registro Zenodo: https://zenodo.org/records/24957956
- PDF local del preprint: paper/ViewPort_LM_Preprint.pdf (dentro del repositorio)
- Contacto del autor: ahmedelhagar74@gmail.com
