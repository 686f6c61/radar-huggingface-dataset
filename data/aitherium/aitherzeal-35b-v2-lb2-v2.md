# Aitherium/AitherZeal-35B-v2-LB2-v2

## Resumen

AitherZeal-35B-v2-LB2-v2 es una cuantizacion sub-1-bit de tipo GGUF del modelo Qwen/Qwen4-35B-A3B, desarrollada por Aitherium. Su objetivo es comprimir un modelo MoE de 35B parametros (con aproximadamente 3B activos por token) hasta 5.207 GiB (5.591.492.480 bytes) para poder ejecutarlo integramente dentro de una pestana de navegador Chromium mediante WebGPU, en una GPU de portatil de 12 GB. El checkpoint emplea una cuantizacion propietaria de rango mixto ponderada por importancia denominada LB2 v2 (tipo GGUF 150, TYPE_LB2_BIN) con 0.787 bits por parametro (bpp) en los expertos enrutados.

La relevancia del modelo radica en su enfoque de despliegue: combina el GGUF sub-1-bit con streaming por rangos de bytes desde Cloudflare R2 y streaming de Edge Per-Layer Embedding (PLE) a 1.408 bytes por token desde ple.a30.services. Segun la model card, esto permite decodificacion a 20.88 tok/s con PLE cacheado y 3.31-4.03 tok/s con PLE en vivo por WAN, manteniendo una paridad exacta de tokens greedy de 44/44 frente a la implementacion nativa en CUDA (awzeal-core v1.5.0+). El modelo esta orientado a generacion de texto en ingles y se distribuye bajo licencia ORRL-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas x 256 expertos enrutados |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 5.992.756.352 parametros en los pesos del repositorio |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Sub-1-bit LB2 v2 (TYPE_LB2_BIN / GGUF tipo 150, 0.787 bpp; 0.7866 bpp en expertos enrutados) |
| Idiomas soportados | Ingles (en) |
| Licencia | ORRL-1.0 (licencia "other" del autor); modelo base Qwen/Qwen4-35B-A3B bajo Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa. Aitherium aplica sobre el tronco AitherZeal-35B v2 una cuantizacion de rango mixto ponderada por importancia (importance-weighted mixed-rank) de tipo sub-1-bit, que comprime los 32.21B parametros de expertos enrutados a 2.950 GiB y el total a 5.207 GiB. La cuantizacion se etiqueta como QAT (quantization-aware training) en los tags del repositorio, y se apoya en una matriz de importancia (imatrix) para asignar precision de forma no uniforme. El tipo de tensor GGUF 150 (TYPE_LB2_BIN) es una extension propietaria de Aitherium no presente en el formato GGUF estandar.

La innovacion tecnica principal no reside solo en la cuantizacion, sino en el mecanismo de ejecucion: el modelo esta disenado para cargarse por streaming de rangos de bytes desde Cloudflare R2 y para transmitir los Edge Per-Layer Embeddings (PLE) a 1.408 bytes por token desde un servicio externo, lo que reduce la huella de memoria necesaria en el navegador. La model card reporta paridad exacta de tokens greedy (44/44) entre la ejecucion en navegador WebGPU y la ejecucion nativa en CUDA con awzeal-core v1.5.0+. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y conocimiento general heredados del modelo base Qwen4-35B-A3B.
- Ejecucion local en navegador mediante WebGPU, sin servidor dedicado.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Decodificacion con paridad exacta de tokens frente a la implementacion CUDA nativa.
- Capacidades de codigo, matematicas o tool calling: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones web: el modelo puede ejecutarse integramente en una pestana de Chromium con WebGPU, lo que permite ofrecer un chatbot local sin enviar datos del usuario a un servidor externo, siempre que se acepte el streaming de pesos y PLE desde los servicios de Aitherium.
- Demos y prototipos de IA en navegador: util para desarrolladores que quieran mostrar un modelo de 35B en un portatil de 12 GB sin instalacion, usando el GGUF sub-1-bit y el runtime WebGPU de Aitherium.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como referencia practica para investigar cuantizacion sub-1-bit con imatrix y su impacto en la calidad frente a variantes de mayor precision del mismo tronco (como AitherZeal-35B-v2-128E o PTQ1_0-MoTE).
- Despliegue en entornos con restricciones de memoria: en equipos donde no cabe una cuantizacion de 4 bits del modelo de 35B, la variante LB2 v2 reduce la huella a 5.207 GiB, a costa de una perdida de calidad reportada de 13.6 puntos en AitherBench frente a la variante de 128 expertos.
- Pruebas de paridad numerica entre backends: la paridad 44/44 con CUDA permite usar este checkpoint para validar implementaciones WebGPU o WASM de inferencia MoE frente a la referencia nativa.
- Investigacion sobre streaming de pesos y embeddings: el esquema de streaming por rangos de bytes y PLE por capa es un caso de estudio para arquitecturas de inferencia con memoria externa.

## Benchmarks y rendimiento

La model card reporta datos de rendimiento de inferencia y una comparativa interna con otras variantes de la familia AitherZeal, pero no incluye resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| Throughput en navegador (PLE cacheado) | 20.88 tok/s |
| Throughput en navegador (PLE en vivo por WAN) | 3.31-4.03 tok/s |
| Paridad greedy frente a CUDA awzeal-core | 44/44 (100.0%) |
| Tamano del checkpoint | 5.207 GiB (5.591.492.480 bytes) |
| Bits por parametro | 0.787 bpp (0.7866 bpp en expertos enrutados) |
| AitherBench (variante 128E comparable) | 66.7% (228/345), +13.6 puntos sobre sub-1-bit |
| AitherBench (variante PTQ1_0-MoTE) | 73.8% (345 tareas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5.207 GiB para el checkpoint completo; en la model card se menciona ejecucion en GPU de portatil de 12 GB dentro de una pestana de navegador.
- GPU recomendadas: el caso de uso principal es WebGPU en Chromium sobre GPU de portatil de 12 GB; la model card cita una RTX 5070 Laptop para las variantes comparables de la familia.
- Cabe en GPU consumer: si, en GPU de portatil de 12 GB mediante WebGPU; para ejecucion nativa con CUDA se requiere el runtime awzeal-core.
- Opciones de despliegue: navegador Chromium con WebGPU (caso principal), runtime propietario awzeal-core (CUDA), y GGUF con las herramientas habituales siempre que soporten el tipo de tensor 150 (TYPE_LB2_BIN), que no es estandar.
- Latencia y throughput: 20.88 tok/s con PLE cacheado y 3.31-4.03 tok/s con PLE en vivo por WAN, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Huella | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-LB2-v2 (este) | 35B MoE (aprox. 3B activos) | 5.207 GiB (0.787 bpp) | No disponible | 20.88 tok/s en navegador; sin benchmark estandar | ORRL-1.0 |
| AitherZeal-35B-v2-128E | 35B MoE | 5.49 GiB GPU (1.75 bpw) | No disponible | 66.7% AitherBench (228/345); 55-73 tok/s en RTX 5070 Laptop | ORRL-1.0 |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B MoE | 8.81 GiB GPU | 1M | 73.8% AitherBench; 148-179 tok/s en RTX 5090; vision + MTP | ORRL-1.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | No disponible | No disponible | No disponible | Apache-2.0 |

## Limitaciones y advertencias

- La cuantizacion sub-1-bit (0.787 bpp) implica una perdida de calidad significativa: la propia model card indica que la variante de 128 expertos a 1.75 bpw obtiene 13.6 puntos mas en AitherBench con una VRAM casi identica.
- El tipo de tensor GGUF 150 (TYPE_LB2_BIN) es propietario y no estandar; las herramientas GGUF habituales (llama.cpp, Ollama) no lo soportaran sin modificaciones.
- El despliegue en navegador depende de servicios externos de Aitherium (Cloudflare R2 para streaming de pesos y ple.a30.services para PLE), lo que introduce dependencia de red y de disponibilidad de terceros.
- El modelo solo soporta ingles segun los metadatos del Hub.
- La licencia ORRL-1.0 es una licencia "other" del autor; deben revisarse sus terminos antes de cualquier uso comercial. El modelo base Qwen4-35B-A3B es Apache-2.0, pero la cuantizacion anade restricciones propias.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El contexto maximo no esta documentado en la ficha del repositorio, por lo que no puede asumirse el contexto de 1M que la model card atribuye a otras variantes de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 128E (release en GitHub): https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Variante PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Runtime CUDA awzeal-core: https://github.com/Aitherium/awzeal-core
- Servicio de streaming PLE: https://ple.a30.services
- Aither Model Forge: https://app.aitherium.com/forge/models
