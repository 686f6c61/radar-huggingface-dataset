# Jugan1996/Qwen4-35B-A3B-WarpBit-1Bit

## Resumen

Qwen4-35B-A3B-WarpBit-1Bit es una cuantización extrema de 1 bit del modelo MoE Qwen4-35B-A3B, publicada por el usuario Jugan1996 (Lishu Technologies) sobre el runtime propio WarpBit. El objetivo es ejecutar una arquitectura de 35B parámetros activos en una única GPU consumer de 12 GB (RTX 3060) ocupando 6,92 GiB de VRAM, incluyendo la cabeza MTP de decodificación especulativa. La compresión se apoya en una representación heterogénea: los expertos enrutados del MoE se empaquetan a 1,000 bits por peso con escalas FP16 por grupo de 128 y un esquema trellis NLFSR sin tablas de búsqueda (0-LUT), mientras que atención, expertos compartidos y `lm_head` se mantienen en INT4 con rotación Hadamard-128.

El modelo base es un MoE de Qwen con 35B parámetros activos y una innovación adicional: 20,48B parámetros de memoria n-gram por capa (Per-Layer Embedding, PLE) que se almacenan en disco/NVMe en INT4 y se consultan con `os.pread` sobre memoria fijada, sin consumir VRAM. El resultado es un checkpoint de 18,3 GB en el repositorio que, en inferencia, deja más de 5 GiB libres en una tarjeta de 12 GB.

La relevancia actual es doble: demuestra que es viable servir un MoE de gran tamaño en hardware de gama media mediante cuantización agresiva más grafos CUDA estáticos, y lo hace con licencia Apache-2.0 en los pesos, aunque el runtime WarpBit es AGPL-3.0 con opción comercial. El soporte de idiomas declarado es inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: DeltaNet (atención lineal) + GQA (atención completa), expertos enrutados y compartidos, más Per-Layer Embedding (PLE) n-gram |
| Parametros totales | 35B en el backbone MoE (33,02B expertos enrutados + 2,26B compartidos/atención/lm_head + 0,56B routers/DeltaNet/normas) + 20,48B en tablas PLE |
| Parametros activos | 35B activos/enrutados según la model card (35B active/routed MoE backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit (T1.0-1024S) para expertos MoE; INT4 Hadamard-128 (H4-G128) para atención, expertos compartidos, `lm_head` y `embed_tokens`; BF16/FP32 sin pérdida para routers, DeltaNet, Conv1d y normas; INT4-G128 en host para PLE |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors (checkpoint de 18,3 GB) con metadatos `warpbit_qwen4_meta.json`; runtime propio basado en librería `trellis` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal DeltaNet con capas de atención completa GQA y un esquema MoE con expertos enrutados y compartidos. Sobre esa base, la cuantización WarpBit aplica una estrategia heterogénea por componente: los 33,02B parámetros de expertos enrutados se comprimen a 1,000 bits por peso más una escala FP16 cada 128 elementos (1,125 bits efectivos), usando un códec trellis NLFSR de 1024 estados y cero tablas de búsqueda, con una SNR media de 5,91 dB (98,2% de la entropía de Shannon). El resto de pesos computacionales se mantiene en INT4 con rotación Hadamard-128 (SNR 18,75 dB) o en BF16/FP32 sin pérdida para los componentes sensibles (routers, DeltaNet, Conv1d, normas).

La innovación técnica principal es el runtime: captura estática de grafos CUDA para eliminar el overhead de lanzamiento desde Python, kernels CUDA agrupados por experto con super-LUT de 64 KB en dos pasos, y rollback O(1) del estado recurrente de DeltaNet para verificación sin pérdida en decodificación especulativa con la cabeza MTP nativa (k=1 y k=2). Las tablas PLE de 20,48B parámetros residen en `ple_cpu_shards/` (9,84 GiB en INT4-G128 sobre host/NVMe) y se consultan con `os.pread` sobre memoria fijada, con latencias de 0,02 ms en caliente y 1,5 ms en frío. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO en la información proporcionada; el autor no documenta un proceso de entrenamiento propio, sino de cuantización sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento sobre el backbone MoE de Qwen4-35B-A3B, conservado a 1 bit en los expertos.
- Decodificación especulativa nativa mediante cabeza MTP opcional (0,09B parámetros, 0,16 GiB de VRAM), con aceptación media de 2,48 tokens en modo k=2.
- Memoria n-gram por capa (PLE) de 20,48B parámetros que actúa como memoria de contexto externa sin coste de VRAM.
- Soporte multimodal opcional: torre de visión de 0,81B parámetros en INT4-G128 (`vision_h4.safetensors`, 0,41 GiB de VRAM) según la model card.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del repositorio.
- Inferencia con grafos CUDA estáticos y kernels agrupados por experto, orientada a despliegue de baja latencia en una sola GPU.
- No se documenta soporte explícito de tool calling, function calling ni flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en GPU consumer: ejecutar un MoE de 35B activos en una RTX 3060 de 12 GB con 6,92 GiB de VRAM ocupados, adecuado para prototipado y experimentación en estaciones de trabajo sin GPUs de datacenter.
- Servicio de chat en inglés o chino con contexto largo: la memoria PLE en host permite ampliar la huella efectiva de conocimiento sin desplazar los pesos computacionales de la VRAM, útil para asistentes conversacionales con base de conocimiento n-gram.
- Evaluación de cuantización extrema: caso de estudio para investigadores que comparan esquemas de 1 bit (trellis NLFSR, 0-LUT) frente a INT4/INT8 en términos de SNR y calidad de generación.
- Despliegue con requisitos estrictos de memoria: escenarios donde el presupuesto de VRAM es la restricción principal (edge, laboratorios docentes, equipos con una sola GPU) y se acepta el coste de latencia de las consultas PLE en NVMe.
- Procesamiento multimodal ligero: con la torre de visión opcional activada, tareas de descripción de imágenes o extracción de información visual en inglés/chino dentro del mismo presupuesto de VRAM.
- Investigación en decodificación especulativa: la cabeza MTP nativa y el rollback O(1) de DeltaNet sirven para estudiar el equilibrio entre tasa de aceptación y throughput en MoE cuantizados.
- Benchmarking de runtimes CUDA: comparación de grafos estáticos y kernels agrupados por experto frente a soluciones como vLLM o llama.cpp en hardware de gama media.

## Benchmarks y rendimiento

Resultados publicados por el autor en una única RTX 3060 de 12 GB (WSL2, CUDA 13.0), batch B=1:

| Modo del motor | VRAM (incl. MTP) | Velocidad en frío | Mediana / caliente | Pico |
|---|---|---|---|---|
| WarpBit V6.1 Static CUDA Graph (M=1, sin especulación) | 6,917 GiB | 54,50 tok/s | 54,72 tok/s | 55,82 tok/s (chino) |
| WarpBit V6.1 Static CUDA Graph + MTP nativo (k=1) | 6,917 GiB | — | 57,57 tok/s | — |
| WarpBit V6.1 Static CUDA Graph + MTP nativo (k=2) | 6,917 GiB | — | — | 62,34 tok/s (Python, aceptación media 2,48) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 6,917 GiB con pesos de texto y cabeza MTP; 7,33 GiB si se añade la torre de visión opcional (0,41 GiB).
- Almacenamiento: 18,3 GB para el checkpoint más 9,84 GiB para los shards PLE en INT4-G128.
- GPU compatibles: arquitecturas `sm_80`, `sm_86`, `sm_89` y `sm_90` (A100, RTX 30xx, RTX 40xx, H100); el autor valida en RTX 3060 de 12 GB con más de 5 GiB libres.
- Cabe en GPU consumer: sí, en tarjetas de 12 GB o más; el requisito mínimo declarado es 8 GB de VRAM.
- Sistema operativo: Linux o WSL2, con CUDA Toolkit (`nvcc`) y PyTorch >= 2.3.
- Despliegue: runtime propio WarpBit (repositorio Lishu-Technologies/WarpBit) con el script `examples/run_qwen4_35b_1bit_12gb.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 54,72 tok/s de mediana sin especulación y hasta 62,34 tok/s con MTP k=2 en RTX 3060; latencia de consulta PLE de 0,02 ms en caliente y 1,5 ms en frío.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base Qwen4-35B-A3B ni de cuantizaciones comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Cuantización | VRAM mínima | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WarpBit-1Bit | 35B activos + 20,48B PLE | no disponible | 1 bit (expertos) + INT4 | 6,92 GiB (RTX 3060 12 GB) | Apache-2.0 (pesos), AGPL-3.0 (runtime) |
| Qwen4-35B-A3B (base) | 35B activos | no disponible | BF16/FP16 | no disponible | Apache-2.0 |
| Cuantizaciones INT4 estándar de MoE de 35B | 35B activos | no disponible | INT4 | estimado > 18 GiB | según modelo base |

## Limitaciones y advertencias

- La cuantización a 1 bit de los expertos introduce una SNR media de 5,91 dB, muy inferior a la de los componentes INT4 (18,75 dB); es esperable una degradación de calidad respecto al modelo base que el autor no cuantifica con benchmarks.
- No se han publicado evaluaciones de sesgo, alucinación ni calidad multilingüe; el soporte se limita a inglés y chino.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- El runtime WarpBit está licenciado bajo AGPL-3.0; su uso en productos propietarios o servicios API comerciales requiere una licencia comercial de Lishu Technologies, aunque los pesos sean Apache-2.0.
- Dependencia de Linux/WSL2, CUDA Toolkit y GPUs con `sm_80` o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en pilas existentes.
- Las tablas PLE requieren NVMe/host con memoria fijada; en entornos con almacenamiento lento la latencia en frío (1,5 ms por consulta) puede degradar el throughput.
- El repositorio tiene 62 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados de rendimiento publicados.
- La torre de visión es opcional y no se detalla su calidad ni el proceso de cuantización más allá de la SNR declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-1Bit
- Modelo en ModelScope: https://modelscope.cn/models/jugan96/Qwen4-35B-A3B-WarpBit-1Bit
- Runtime y kernels CUDA WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
