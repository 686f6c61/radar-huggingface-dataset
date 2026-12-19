# Aitherium/AitherCore-8B-Hadamard-PTQ2_A32

## Resumen

AitherCore-8B-Hadamard-PTQ2_A32 es una compresión cuantizada del modelo denso Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, publicada por Aitherium. Se distribuye como un único fichero GGUF de 3.207.180.096 bytes (2,9869 GiB), lo que supone una reducción del 82,4 % frente a los 17,0 GB del checkpoint BF16 original. La compresión combina una transformada de Walsh-Hadamard H_128 con un esquema de cuantización propio denominado TYPE_PTQ2_A32 (2,50 bits por peso) aplicado a 238 proyecciones densas (34 capas × 7), manteniendo embeddings y cabeza de salida en Q6_K y las normalizaciones en F32.

El modelo conserva la arquitectura densa GQA de 34 capas del base, con contexto de 256K y tokenizador Tekken de 131K entradas, y está pensado para ejecutarse sin PyTorch en el runtime C/CUDA awzeal-core sobre GPUs de portátil o escritorio de 6–8 GB o más. En una RTX 5070 Laptop de 12 GiB alcanza 764,52 tok/s de prefill en pp256 y 51,93 tok/s de decodificación con batch=1 y CUDA Graphs, con un consumo de proceso de 4.230 MiB (4,13 GiB) a ctx=4096.

Su relevancia radica en que permite servir un modelo de 8B con ventana de 256K en hardware de consumo con margen amplio de VRAM, manteniendo capacidad de intercambio en caliente de LoRAs FP16 pre-Hadamard sin recuantizar los pesos base. La licencia es ORRL-1.0, mientras que los pesos upstream de Ministral-3 siguen siendo Apache-2.0 según la sección 5 de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA, 34 capas (Mistral 3 / Ministral-3) |
| Parametros totales | No disponible (modelo base de 8B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (según model card) |
| Tipos de cuantizacion | TYPE_PTQ2_A32 (2,50 bpw) en 238 proyecciones densas; Q6_K en embed/head; F32 en norms; transformada Walsh-Hadamard H_128 |
| Idiomas soportados | No disponible |
| Licencia | ORRL-1.0 (pesos upstream Ministral-3: Apache-2.0) |
| Formato de pesos | GGUF (309 tensores, 3.207.180.096 bytes / 2,9869 GiB) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer denso con GQA de 34 capas, ventana de 256K tokens y tokenizador Tekken de 131K entradas. AitherCore no reentrena el modelo: aplica un pipeline de compresión post-entrenamiento (PTQ) que inserta una transformada de Walsh-Hadamard de tamaño H_128 antes de cuantizar las 238 proyecciones densas lineales con el formato TYPE_PTQ2_A32 a 2,50 bits por peso. Los embeddings y la cabeza de salida se mantienen en Q6_K y las normalizaciones en F32, lo que da un total de 309 tensores en el GGUF.

La compresión se realizó localmente en una RTX 5070 en 74,85 segundos, con un coste declarado de 0,00 USD. El resultado es un checkpoint que conserva el comportamiento del base BF16 en cuanto a arquitectura, pero con un pie de memoria drásticamente reducido, lo que permite cargarlo en GPUs de 6–8 GB con KV cache FP16 a 4K de contexto. La model card destaca que el modelo soporta LoRAs FP16 pre-Hadamard con intercambio en caliente sin recuantizar los pesos base, una innovación que permite adaptar el modelo a tareas concretas sin rehacer el GGUF.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y código heredados del base Ministral-3-8B-Instruct.
- Ventana de contexto de 256K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte de LoRAs FP16 pre-Hadamard con hot-swap en el runtime awzeal-core (hasta 8 slots según la documentación del runtime).
- Ejecución sin PyTorch en los runtimes awzeal / awzeal-core, awsh, awdk, AitherOS y awnix.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente de código en portátil: el modelo cabe en 3,63 GiB de VRAM a ctx=4096 con KV FP16, por lo que puede ejecutarse en GPUs de 6–8 GB junto al IDE y ofrecer autocompletado y chat de código con 256K de contexto para repositorios grandes.
- Enrutamiento y clasificación de consultas: con 51,9 tok/s de decodificación y 764,5 tok/s de prefill en pp256, es adecuado como router de un sistema multiagente que decide a qué modelo o herramienta derivar cada petición.
- Procesamiento de documentos largos: la ventana de 256K permite resumir contratos, informes o expedientes completos en una sola pasada sin troceado, con un TTFT de 3,31 s para 2048 tokens de prompt.
- Borrador especulativo: la familia AitherCore incluye un 3B a 117,4 tok/s de decodificación que la model card propone como speculative drafter; el 8B puede actuar como verificador o modelo principal en un esquema de decodificación especulativa.
- Servicio local de chat multi-turno: el runtime awzeal-core expone CLI y servidor compatible con OpenAI, lo que permite desplegar un asistente conversacional en estación de trabajo sin dependencias de PyTorch.
- Adaptación por dominio con LoRAs: el hot-swap de LoRAs FP16 pre-Hadamard permite cargar adaptadores específicos (legal, médico, código interno) sobre el mismo GGUF sin duplicar el modelo base en VRAM.
- Inferencia en entornos con VRAM restringida: con 4,13 GiB de VRAM de proceso a ctx=4096, es viable en GPUs de portátil de 6 GB y en estaciones con GPU compartida con otras cargas.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a una RTX 5070 Laptop de 12 GiB (sm_120) con awzeal-core#16, batch=1 y ctx=4096:

| Workload | TTFT / tiempo | Throughput |
|---|---:|---:|
| pp32 | 159,82 ms | 200,23 tok/s |
| pp64 | 148,41 ms | 431,23 tok/s |
| pp128 | 226,42 ms | 565,32 tok/s |
| pp256 (pico) | 334,85 ms | 764,52 tok/s |
| pp512 | 678,53 ms | 754,57 tok/s |
| pp1024 | 1.454,09 ms | 704,22 tok/s |
| pp2048 | 3.310,11 ms | 618,71 tok/s |
| tg64 (CUDA Graph) | 160,53 ms TTFT | 51,80 tok/s |
| tg128 (CUDA Graph) | 158,39 ms TTFT | 50,72 tok/s |
| Decode bench | 126,36 ms TTFT | 51,93 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta métricas de rendimiento de inferencia y comparaciones de velocidad con una referencia denominada ENZO (258 tok/s de prefill, 2,96× inferior a este modelo).

## Requisitos de hardware

- VRAM de inferencia: 3,63 GiB con motor adjunto y KV FP16 a ctx=4096; 4.230 MiB (4,13 GiB) de VRAM de proceso medidos en RTX 5070 Laptop.
- GPU objetivo: cualquier GPU de portátil o escritorio con 6–8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 6 GB en adelante (la model card cita explícitamente portátiles de 6–8 GB y una RTX 5070 Laptop de 12 GiB).
- Opciones de despliegue: runtime propio awzeal / awzeal-core (C/CUDA, sin PyTorch, con FlashAttention-2 y prefill con TensorCore para LoRA), además de awsh, awdk, AitherOS y awnix. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 334,85 ms en pp256 y 3,31 s en pp2048; decodificación de 51,93 tok/s con CUDA Graphs a batch=1.
- Almacenamiento: fichero GGUF de 2,9869 GiB más fichero SHA256SUMS.txt para verificación de integridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GGUF | VRAM (ctx=4096) | Prefill pp256 | Decode batch=1 | Licencia |
|---|---|---|---|---|---|---|---|
| AitherCore-3B-Hadamard-PTQ2_A32 | 3B (denso) | No disponible en la ficha | 1,20 GiB | 2,00 GiB | 1.874,1 tok/s | 117,4 tok/s | ORRL-1.0 |
| AitherCore-8B-Hadamard-PTQ2_A32 | 8B (denso) | 256K | 2,99 GiB | 3,63 GiB | 764,5 tok/s | 51,9 tok/s | ORRL-1.0 |
| AitherCore-14B-Hadamard-PTQ2_A32 | 14B (denso) | No disponible en la ficha | 4,57 GiB | 5,40 GiB | 490,0 tok/s | 30,8 tok/s | ORRL-1.0 |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B (denso) | 256K | No disponible (17,0 GB BF16) | No disponible | No disponible | No disponible | Apache-2.0 |

La comparativa se limita a los miembros de la propia familia AitherCore y al checkpoint base, ya que la información proporcionada no incluye datos de modelos de terceros con cuantización equivalente.

## Limitaciones y advertencias

- La cuantización a 2,50 bits por peso (PTQ2_A32) introduce degradación de calidad frente al base BF16; la model card no publica evaluaciones de calidad que cuantifiquen esa pérdida.
- No se han publicado datos de sesgos, alucinación ni comportamiento multilingüe específicos de esta variante cuantizada.
- Los idiomas soportados no están declarados en la ficha; debe asumirse el comportamiento del base Ministral-3, pero sin confirmación explícita.
- La licencia ORRL-1.0 es una licencia propia de Aitherium con términos no estándar; es necesario revisar el fichero LICENSE antes de cualquier uso comercial. Los pesos upstream de Ministral-3 permanecen bajo Apache-2.0 según la sección 5.
- El modelo está optimizado para el runtime awzeal-core; no se documenta compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita su portabilidad.
- El formato PTQ2_A32 y la transformada Hadamard H_128 son específicos del runtime; cargar el GGUF en herramientas genéricas puede no funcionar o hacerlo con degradación.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; no debe inferirse el tamaño del modelo a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción que respalde su robustez.
- La ventana de 256K es la del base; no se ha verificado el rendimiento efectivo a contextos muy largos con la cuantización aplicada más allá de pp2048.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Hermano 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Hermano 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Blog de lanzamiento: https://aitherium.com/blog/aithercore-14b-train-clean-bf16-serve-2-5-bits/
- Paper técnico: https://aitherium.com/blog/aithercore-14b-bf16-to-2-5-bit-pre-hadamard-lora-research/
- Licencia ORRL-1.0: https://a30.link/orrl
