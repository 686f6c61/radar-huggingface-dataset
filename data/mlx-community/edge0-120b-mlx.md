# mlx-community/Edge0-120B-MLX

## Resumen

Edge0-120B MLX es un port de inferencia para Apple Silicon del modelo Edge0/Edge0-120B-q3k, un modelo de lenguaje de tipo mixture of experts (MoE) con 120.000 millones de parametros totales y 8.640 millones activos, derivado a su vez de Qwen/Qwen3.8-Flash-Next. El port lo publica la comunidad mlx-community (tambien bajo austindixson/Edge0-120B-MLX) y utiliza el framework MLX de Apple para ejecutar el modelo sobre memoria unificada de los chips M-series. No se re-suben los pesos: el cargador lee el pack oficial de 86,8 GiB en su sitio y reconvierte en tiempo de carga los tensores Q8_0, Q4_0 y Q2_0 a cuantizaciones afines de MLX de forma sin perdida.

El interes del repositorio reside en que documenta de forma medible un caso de inferencia de un MoE de 120B en hardware de consumo (un MacBook Pro con M3 Max y 128 GB de memoria unificada), con resultados de velocidad, perplejidad y correccion publicados. Incorpora kernels Metal propios para dequantizacion Q3_K/IQ4_NL y un MoE latente fusionado, ademas de decodificacion especulativa mediante una cabeza MTP (multi-token prediction) de 1.260 millones de parametros cuantizada en Q2_0.

La arquitectura combina 48 capas hibridas de GatedDeltaNet y QSA, cuatro flujos de Hyper-Connections, un MoE latente de 512 expertos y un modulo PLE (probabilistic lookup embedding) FP8 E4M3 mapeado en memoria. El modelo esta pensado para despliegue en el borde (edge inference) sobre Apple Silicon, no para servidores con GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 48 capas GatedDeltaNet + QSA, 4-stream Hyper-Connections, MoE latente de 512 expertos, PLE FP8 E4M3, cabeza MTP Q2_0 |
| Parametros totales | 120.000 millones (120B) |
| Parametros activos | 8.640 millones (8,64B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_0, Q2_0, Q3_K, IQ4_NL (reconvertidos a cuantizacion afin de MLX en carga); precision densa latente configurable entre Q4_0 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Edge0 Community Model License 1.0 (pesos) + Qwen Community License 1.0 (material upstream); codigo del port bajo Apache 2.0 |
| Formato de pesos | Pack Strata/GGUF oficial (model-skeleton.gguf, experts.bin, latent_dense_q4.bin, latent_dense_q8.bin, ple-fp8.gguf, MTP, tokenizer); tamano del pack 86,8 GiB |

## Arquitectura y entrenamiento

El modelo base Edge0-120B-q3k es un MoE derivado de Qwen3.8-Flash-Next con 120B parametros totales y 8,64B activos. La arquitectura es hibrida: 48 capas que alternan GatedDeltaNet (mecanismo de estado recurrente lineal) y QSA, con cuatro flujos de Hyper-Connections que permiten el intercambio de informacion entre subcapas. La capa MoE es latente, con 512 expertos, y se complementa con un modulo PLE de embeddings de lookup en FP8 E4M3 mapeado en memoria. Incluye una cabeza MTP de 1.260 millones de parametros en Q2_0 para decodificacion especulativa.

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion no esta disponible en la model card consultada. Lo que si se detalla es el trabajo de port: el cargador lee el pack oficial en modo solo lectura y reempaqueta los tensores a cuantizacion afin de MLX sin perdida, con kernels Metal personalizados para la dequantizacion Q3_K/IQ4_NL y para el MoE latente fusionado (gate, up y SiLU en una sola pasada). Se soportan prefill por trozos, cache KV en BF16 o INT8 y decodificacion especulativa MTP con rollback de cache.

## Capacidades

- Generacion de texto autoregresiva con modo chat y modo completion.
- Razonamiento y coherencia en prompts factuales: 7 de 8 prompts superaron la comprobacion estricta de subcadena y los 8 fueron factualmente correctos en las pruebas publicadas.
- Decodificacion especulativa MTP con k=3 y k=4, que acelera la generacion hasta 2,00x en decodificacion de agente.
- Prefill por trozos para contextos largos (medido hasta 16K tokens).
- Cache KV en BF16 o INT8 para reducir el uso de memoria.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el benchmark de decodificacion de agente sugiere uso en flujos agenticos, aunque no se detallan capacidades especificas de orquestacion.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Asistente de codigo local en un MacBook: con 8,64B parametros activos y decodificacion especulativa MTP a 54,27 tok/s en modo agente, el modelo permite autocompletado y generacion de fragmentos de codigo en local sin enviar datos a la nube, aprovechando los 128 GB de memoria unificada del M3 Max.
- Procesamiento de documentos largos en el dispositivo: el prefill por trozos y la ventana de contexto (no confirmada) permiten resumir o extraer informacion de documentos extensos manteniendo los datos en la maquina; el prefill de 16K tokens se completa en 47,07 s con un pico de 46,18 GB.
- Automatizacion de agentes en el borde: la decodificacion MTP duplica el throughput en tareas de agente (de 27,08 a 54,27 tok/s), lo que hace viable un bucle de razonamiento multi-paso local para tareas de ofimatica o gestion de archivos.
- Chat conversacional privado: con 39,67 tok/s en decodificacion de chat (MTP k=4) y cache KV en INT8, se puede desplegar un asistente conversacional multi-turno en un portatil Apple Silicon sin conexion.
- Prototipado e investigacion de arquitecturas hibridas: el repositorio incluye tests de dequantizacion, scripts de evaluacion de perplejidad y coherencia, y un explainer HTML, lo que lo convierte en una base para estudiar MoE latentes, GatedDeltaNet y decodificacion especulativa sobre Metal.
- Evaluacion comparativa de cuantizaciones: los scripts permiten medir el impacto de Q4_0 frente a Q8_0 en perplejidad (5,9392 frente a 6,0271 en WikiText-2) y velocidad, util para decidir el equilibrio precision/rendimiento en produccion.
- Inferencia offline en entornos sin GPU dedicada: al ejecutarse sobre memoria unificada, permite servir el modelo en equipos Apple Silicon donde no hay acceso a A100/H100, con un pico de 46,30 GB en cargas Q4_0.

## Benchmarks y rendimiento

Resultados medidos en un MacBook Pro M3 Max, 128 GB de memoria unificada (400 GB/s), MLX 0.32.5, Python 3.13.15, proyecciones densas latentes en Q4_0 salvo indicacion.

| Metrica | Resultado |
|---|---|
| Tests unitarios de dequantizacion | 8/8 superados, error absoluto maximo 0,0 en Q3_K, IQ4_NL, Q8_0, Q4_0 y Q2_0 |
| Error relativo maximo del MoE Metal fusionado | 2,06e-7 (gate+up+SiLU) y 3,05e-7 (down-proj) |
| Capas finitas tras carga | 48/48 (0 NaN/Inf), carga en 22,7 s |
| Perplejidad WikiText-2 (Q8_0) | 5,9392 |
| Perplejidad WikiText-2 (Q4_0) | 6,0271 (+1,48% frente a Q8_0) |
| Coherencia greedy | 7/8 prompts con subcadena estricta; 8/8 factualmente correctos |
| Decodificacion agente, 512 tokens, sin MTP | 27,08 tok/s |
| Decodificacion agente, 512 tokens, con MTP k=3 | 54,27 tok/s (2,00x) |
| Decodificacion chat, 512 tokens, sin MTP | 24,46 tok/s |
| Decodificacion chat, 512 tokens, con MTP k=4 | 39,67 tok/s (+62,2%) |
| Prefill 4K tokens | 413,7 tok/s; TTFT 9,901 s; pico 46,30 GB |
| Prefill 16K tokens | 348,2 tok/s; TTFT 47,069 s; pico 46,18 GB |

Comparacion cruzada de hardware (no es baseline en la misma maquina): frente a las cifras publicadas por Edge0 en un M2 Ultra (800 GB/s, 2,0x el ancho de banda de este equipo), la decodificacion de agente alcanza el 86,1% y el prefill a 4K el 47,7%. El prefill es la brecha pendiente segun el propio informe.

## Requisitos de hardware

- Apple Silicon obligatorio: el port depende de MLX y de memoria unificada; no funciona en GPU NVIDIA ni en CPU x86.
- Memoria unificada: pico medido de 46,30 GB en cargas Q4_0; se recomienda un equipo con al menos 64 GB y, para mayor comodidad, 128 GB (el benchmark usa un M3 Max de 128 GB).
- GPU recomendadas: chips Apple M-series con ancho de banda alto; el M3 Max (400 GB/s) es la referencia medida. El M2 Ultra (800 GB/s) se cita como comparacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs discretas de consumo tipo RTX 4090 (24 GB de VRAM, insuficientes para el pack de 86,8 GiB).
- Opciones de despliegue: el propio port MLX con `src/run_generate.py`; requiere `mlx==0.32.5` y un commit concreto de `mlx-lm` (`0c4c991`, que aporta `mlx_lm.models.qwen4_exp`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 9,901 s para 4K tokens y 47,069 s para 16K; decodificacion de 39,67 a 54,27 tok/s con MTP segun el modo.
- Almacenamiento: el pack oficial ocupa 86,8 GiB y se descarga con `hf download Edge0/Edge0-120B-q3k`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Edge0-120B MLX (este) | 120B / 8,64B | no disponible | Edge0 Community Model License 1.0 + Qwen Community License 1.0 | Port MLX en Hugging Face; pesos oficiales en Edge0/Edge0-120B-q3k |
| Edge0/Edge0-120B-q3k (base) | 120B / 8,64B | no disponible | Edge0 Community Model License 1.0 + Qwen Community License 1.0 | Pack Strata/GGUF oficial de 86,8 GiB |
| Qwen/Qwen3.8-Flash-Next (upstream) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoria en la informacion proporcionada; las cifras publicadas solo comparan el port con las mediciones de Edge0 en M2 Ultra.

## Limitaciones y advertencias

- Requiere Apple Silicon y MLX; no es portable a CUDA ni a CPU x86 sin un port adicional.
- El repositorio no incluye los pesos: hay que descargar el pack oficial de 86,8 GiB por separado y el cargador lo lee en su sitio.
- La licencia es restrictiva: vender el modelo, ofrecer inferencia o fine-tuning de pago como servicio, o lanzar un asistente comercial de codigo u ofimatica independiente exige licencia escrita adicional de Edge0 y de Qwen. Se deben cumplir ambas licencias.
- El codigo del port es Apache 2.0, pero esa licencia no cubre los pesos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad a gran escala; la prueba de coherencia se limita a 8 prompts.
- Perdida de precision al cuantizar a Q4_0: +1,48% de perplejidad en WikiText-2 frente a Q8_0; para tareas sensibles conviene usar `--du-bits 8`.
- El prefill rinde al 47,7% de la cifra publicada en M2 Ultra, por lo que contextos largos en equipos con menor ancho de banda pueden ser lentos (TTFT de 47 s para 16K tokens).
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue solido.
- No se detallan capacidades de tool calling, vision ni modo thinking; conviene validarlas antes de usarlas en produccion.
- El modelo se publica como herramienta de inferencia comunitaria con resultados de benchmark, no como oferta comercial.

## Enlaces

- Repositorio MLX: https://huggingface.co/mlx-community/Edge0-120B-MLX
- Publicacion alternativa del port: https://huggingface.co/austindixson/Edge0-120B-MLX
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Framework MLX: https://github.com/ml-explore/mlx
- Informe completo del port: FINDINGS.md (incluido en el repositorio)
- Explicador interactivo: explainer/index.html (incluido en el repositorio)
- Dataset de evaluacion: Salesforce/wikitext (split wikitext-2-raw-v1)
