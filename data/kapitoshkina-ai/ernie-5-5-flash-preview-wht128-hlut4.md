# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

ERNIE-5.5-Flash-Preview-WHT128-HLUT4 es una cuantizacion de 4 bits del checkpoint `baidu/ERNIE-5.5-Flash-Preview`, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 300B parametros totales y 14B parametros activos por token. La cuantizacion la publica el usuario `kapitoshkina-ai` bajo licencia Apache-2.0, derivada directamente del master en BF16 de Baidu mediante un esquema propio denominado WHT128-HLUT4 (transformada de Walsh-Hadamard de 128 puntos combinada con una tabla de busqueda de 4 bits), con un peso medio de 4,125 bits por peso.

El modelo base ERNIE-5.5-Flash es un transformer MoE con atencion dispersa (DSA, DeepSeek-style sparse attention) y decodificacion especulativa nativa mediante tres capas draft DSpark (`model.mtp.{0,1,2}`). La cuantizacion preserva en BF16/FP32 toda la "espina dorsal" no experta: embeddings, atencion, indexador disperso y cache KV de 1.048.576 tokens. Solo los expertos enrutados de las 42 capas MoE y de las 3 capas DSpark se cuantizan a 4 bits.

La relevancia de esta ficha es doble: por un lado documenta un modelo de frontera chino con contexto de 1M tokens; por otro, expone un ecosistema de despliegue muy peculiar (TPU v6e, AMD MI50 gfx906, Tenstorrent Blackhole, NVIDIA Blackwell) con cifras de rendimiento declaradas por el autor que no han sido verificadas de forma independiente. El repositorio ocupa 181,7 GB y acumula 1.679 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (DSA) y 3 capas draft DSpark para decodificacion especulativa |
| Parametros totales | 300B |
| Parametros activos | 14B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16/FP32 con maestra BF16; 4,125 bpw; esquema WHT128-HLUT4 con LDLQ en FP64; espina dorsal, indexador y KV en BF16 sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos propios del runtime `bespokeontology-hlut4` (no safetensors ni GGUF estandar) |
| Tamano del checkpoint | 169,3 GiB en disco; 157,65 GiB en runtime |
| Capas MoE del backbone | 42 |
| Capas DSpark (draft) | 3 (`model.mtp.0`, `1`, `2`) |
| Expertos enrutados totales | 23.040 (139,22 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 300B parametros totales y 14B activos, disenado por Baidu. Incorpora atencion dispersa tipo DSA (sparse indexer) para manejar contextos de hasta 1.048.576 tokens sin coste cuadratico completo, y anade tres capas MoE draft DSpark que actuan como cabezas de decodificacion especulativa nativa, lo que permite generar varios tokens por paso de verificacion. La cuantizacion WHT128-HLUT4 aplica una transformada de Walsh-Hadamard de 128 puntos seguida de una tabla de busqueda de 4 bits, con optimizacion LDLQ en FP64 y verificacion SHA-256, en una sola pasada sobre el checkpoint BF16 de 600 GB. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta publicacion no esta en el modelo sino en el pipeline de despliegue: kernels escritos en C++17 puro para gfx906 (AMD MI50) con HIP, para TT-Metal (Tenstorrent Blackhole P150A) y para CUDA 13.0 en sm_120/sm_121a, ademas de kernels Pallas para TPU v6e. El autor declara 355/355 kernels "zero-scratch" en gfx906 y 76/76 en Blackwell, con verificaciones de puerta (Gate-0) que no han sido replicadas de forma independiente.

## Capacidades

- Generacion de texto en ingles y chino con contexto de hasta 1M tokens.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base soporta modo thinking; esta cuantizacion conserva las capas correspondientes en BF16).
- Generacion de codigo y matematicas, heredadas del modelo base ERNIE-5.5-Flash.
- Tool calling y function calling, segun las capacidades del modelo base.
- Decodificacion especulativa nativa mediante las tres capas DSpark, con arbol de 2 ramas y M=8 declarado por el autor.
- Cache KV de 1M tokens preservada en BF16 sin cuantizar, lo que evita degradacion en contextos largos.
- Soporte de despliegue en TPU v6e (Pallas), AMD gfx906 (HIP), Tenstorrent Blackhole (TT-Metal) y NVIDIA Blackwell (CUDA 13.0).
- No se declaran capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto en BF16 sin cuantizar, el modelo puede ingerir un monorepo pequeno o un conjunto grande de archivos y responder preguntas transversales sin trocear el codigo.
- Atencion al cliente con historial largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con todo el historial y documentacion de producto en el mismo contexto, reduciendo perdida de informacion.
- Generacion de codigo asistida en pipelines CI/CD: el soporte de tool calling y la decodificacion especulativa DSpark permiten integrarlo en agentes que consultan APIs y ejecutan pruebas, con latencias declaradas de 45 tok/s en TPU v6e-8.
- Procesamiento de documentacion legal o financiera en chino e ingles: la combinacion bilingue y el contexto largo lo hacen adecuado para resumir contratos o informes extensos en ambos idiomas.
- Investigacion sobre cuantizacion extrema: el esquema WHT128-HLUT4 y los kernels asociados sirven como referencia para estudiar el impacto de 4,125 bpw en modelos MoE de 300B.
- Despliegue en hardware no convencional: los binarios para TPU v6e-1 (Colab), AMD MI50 y Tenstorrent Blackhole permiten experimentar con inferencia de un modelo de 300B en entornos sin GPUs NVIDIA.
- Evaluacion comparativa de decodificacion especulativa: las tres capas DSpark permiten medir ganancias de throughput frente a decodificacion autoregresiva estandar en el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de rendimiento del runtime, que se recogen a continuacion como datos declarados y no verificados de forma independiente:

| Entorno | Metrica declarada |
|---|---|
| TPU v6e-8, prefill M=2048 | 11.086,4 tok/s (INT8, Pallas VMEM) |
| TPU v6e-8, decode M=1 / M=4 / M=8 | 39,14 / 65,88 / 76,54 tok/s |
| TPU v6e-8, decode DSpark | 45,26 tok/s |
| TPU v6e-8, FlashIndexer 1M | 1,465 ms |
| TPU v6e-1, prefill M=2048 | 423,03 tok/s (INT8) |
| TPU v6e-1, decode M=1 / M=4 / M=8 | 4,088 / 13,539 / 15,427 tok/s (AVX-512F, 44 hilos) |
| Workstation gfx906 + Blackhole, prefill | 1.047,2 tok/s en frio; 756,2 tok/s a 276,5K |
| Workstation gfx906 + Blackhole, decode | 55,71 tok/s a 243,9K con arbol M=8 |
| Workstation gfx906 + Blackhole, cache KV | 5,401M-5,50M tok/s en caliente |
| Blackwell TP2+EP2+CP2, KV por rango | 85,15 GiB reales / 93,30 GiB de tope |

## Requisitos de hardware

- VRAM/HBM estimada: el checkpoint completo requiere aproximadamente 170 GiB en disco y 158 GiB en runtime. No cabe en una sola GPU de consumo.
- TPU v6e-8 (Trillium): 249,94 GiB de HBM agregada, sin spill a DDR5/PCIe; es la configuracion de referencia del autor.
- TPU v6e-1 o v5e-1: opcion minima en cloud, con 31,25 GiB o 15,75 GiB de HBM respectivamente y volcado parcial a DDR5.
- Workstation local: 5x AMD Instinct MI50 (128 GiB HBM2 en total) mas 2x Tenstorrent Blackhole P150A (64 GiB GDDR6) y 512 GiB de DDR4; requisito muy especifico y poco accesible.
- NVIDIA Blackwell: 2x RTX PRO 6000 (2 x 96 GiB GDDR7) o 2x DGX Spark GB10 (2 x 128 GB LPDDR5X) con TP2+EP2+CP2.
- GPU de consumo individual: no cabe. No hay soporte declarado para RTX 4090, 3090 ni similares en una sola tarjeta.
- Opciones de despliegue: runtimes propios en C++17 (HIP para gfx906, TT-Metal, CUDA 13.0 y Pallas para TPU). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; las cifras son declaradas por el autor y no han sido replicadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 (esta ficha) | 300B / 14B | 1M | Apache-2.0 | Hugging Face, runtimes propios |
| baidu/ERNIE-5.5-Flash-Preview (BF16) | 300B / 14B | 1M | Apache-2.0 | Hugging Face |
| DeepSeek-V3 (referencia MoE similar) | 671B / 37B | 128K | Licencia propia de DeepSeek | Hugging Face |
| Qwen2.5-72B (referencia densa) | 72B / 72B | 128K | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de calidad frente a estas alternativas. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Las cifras de rendimiento y las verificaciones (355/355 kernels, 60/60 suites, 76/76 kernels) son declaraciones del autor sin replicacion independiente; deben tratarse como no verificadas.
- El formato de pesos es propietario (`bespokeontology-hlut4`) y no es compatible con safetensors, GGUF ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI). El despliegue exige usar los repositorios del autor.
- El hardware objetivo es muy especifico (TPU v6e, AMD MI50 gfx906, Tenstorrent Blackhole, NVIDIA Blackwell). No hay soporte para GPUs de consumo masivo.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La cuantizacion a 4,125 bpw puede degradar tareas de razonamiento o codigo respecto al checkpoint BF16, aunque la espina dorsal se preserve en BF16; no se aportan mediciones de la perdida de calidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del runtime ni sobre el cumplimiento de las condiciones del modelo base.
- El repositorio tiene solo 4 likes y 1.679 descargas, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Checkpoint BF16 de referencia: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Repositorio TPU: https://github.com/bespokeontology/ernie55-flash-preview-tpu
- Repositorio gfx906/Tenstorrent: https://github.com/bespokeontology/ernie55-flash-preview-wht128-hlut4
- Repositorio CUDA/Blackwell: https://github.com/bespokeontology/ernie55-flash-preview-cuda-spark
- Notebook Colab: https://colab.research.google.com/github/bespokeontology/ernie55-flash-preview-tpu/blob/main/notebooks/ernie55_tpu_colab.ipynb
- Beneficios Google Cloud para planes Gemini: https://developers.google.com/program/my-benefits
