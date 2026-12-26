# karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0

## Resumen

VX-Qwen4-35B-A3B-KO-Q8_0 es una cuantizacion GGUF en 8 bits (Q8_0) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 (entorno CUDAXceed/VoltaXceed) el 8 de diciembre de 2026. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) orientado a generacion de texto conversacional, con soporte para coreano, ingles y chino, y con un LoRA en coreano (factor m=0.15) fusionado en las proyecciones densas.

El modelo actua como referencia de calidad ("teacher-forcing reference") para la escalera de cuantizaciones FITQ del mismo autor: el shard principal Q8_0 ocupa 38,13 GB en GPU y un segundo shard compartido IQ4_NL (PLE, embeddings posicionales/por capa) de 11,52 GB reside en RAM, sumando 49,65 GB totales. El repositorio pesa 49,7 GB y los metadatos del Hub reportan 56.376.690.560 parametros en los pesos.

Su relevancia radica en que mantiene compatibilidad 100 % con GGUF estandar (tipos Q8_0, BF16, F32 e IQ4_NL) y con llama.cpp, pero ademas incorpora optimizaciones nativas para GPUs Volta (V100) mediante VoltaXceed, decodificacion especulativa con el drafter MTP oficial de Qwen (actualizacion del 7 de diciembre de 2026, capa blk.40 embebida) y un vocabulario coreano ampliado a 64K. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con capa MTP (multi-token prediction) embebida en blk.40 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B totales, 3B activos |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (8 bits) para el nucleo; IQ4_NL para el shard PLE; BF16 y F32 en tensores residuales |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 de 38,13 GB y 00002-of-00002 de 11,52 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 35B parametros totales y unos 3B activos por token, a la que se ha aplicado un LoRA en coreano con factor m=0.15 fusionado en las proyecciones densas. Sobre esa base se ha cuantizado el nucleo a Q8_0 (38,13 GB) y se ha separado un shard PLE cuantizado en IQ4_NL (11,52 GB) que reside en RAM, disenado para ejecutarse en GPUs con poca VRAM mediante offloading en tres niveles de VoltaXceed.

El modelo incorpora el drafter MTP oficial de Qwen (commit e45bb95 del 7 de diciembre de 2026) embebido en la capa blk.40, lo que habilita decodificacion especulativa para acelerar la generacion. Ademas, se ha ampliado el vocabulario coreano a 64K (archivo qwen4_ko_vocab64k_ids.txt) y el modelo es compatible con el drafter externo karwin7664/Qwen4-35B-A3B-KO-DMTP-v3. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-paso y generacion de codigo (caracteristicas heredadas del modelo base Qwen4-35B-A3B).
- Decodificacion especulativa mediante drafter MTP embebido (blk.40), compatible con el drafter externo DMTP-v3.
- Compatibilidad con tool calling / function calling y estilo conversacional (etiqueta conversational en el Hub).
- Ejecucion en GPUs Volta (V100, Titan V), Turing, Ampere, Ada y Blackwell mediante los distintos forks de CUDAXceed.
- Soporte de offloading en tres niveles (VRAM + RAM) para GPUs con 16 GB.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo esta afinado con un LoRA en coreano y un vocabulario ampliado a 64K, lo que permite conversaciones multi-turno con mejor cobertura linguistica que el modelo base.
- Generacion de codigo en pipelines de CI/CD: al heredar las capacidades de Qwen4-35B-A3B y ser compatible con llama.cpp, puede integrarse en herramientas de revision de codigo o generacion de tests con un coste de VRAM moderado (unos 50 GB en total, con 38 GB en GPU).
- Inferencia de bajo coste en GPUs V100: el modelo esta optimizado para ejecutarse en 4 x V100-16GB (64 GB VRAM, sin misses) o en 2 x V100-32GB, lo que lo hace viable en infraestructura legacy con Tensor Cores de 22 bits.
- Evaluacion comparativa de cuantizaciones: actua como referencia de calidad para los siete niveles de la escalera FITQ del mismo autor (KL_mean, KL_med y acuerdo en argmax frente a KO-Q8_0), por lo que es util para calibrar trade-offs entre calidad y VRAM.
- Traduccion y procesamiento de texto trilingue (coreano, ingles, chino) en aplicaciones de produccion.
- Despliegue con decodificacion especulativa: gracias al drafter MTP embebido y al drafter DMTP-v3, se puede reducir la latencia en tareas de generacion larga.
- Fine-tuning posterior o investigacion: al ser Apache 2.0 y GGUF estandar, sirve como punto de partida para experimentos de cuantizacion o destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calidad de cuantizacion de la escalera FITQ frente a este modelo, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: 38,13 GB para el shard Q8_0 en GPU + 11,52 GB de PLE en RAM (49,65 GB totales).
- Configuraciones recomendadas por el autor: 4 x V100-16GB (64 GB VRAM, 0 misses), 2 x V100-32GB, o 1-2 x V100-16GB con offloading en tres niveles de VoltaXceed y >= 16 GB de RAM adicional para el shard PLE.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) sin offloading intensivo; para ese caso existen los niveles FITQ de 12,46 GB a 18,50 GB.
- Opciones de despliegue: VoltaXceed (nativo sm_70), CUDAXceed (hub unificado), forks TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed, y llama.cpp estandar (por compatibilidad GGUF).
- Latencia y throughput: no disponibles; el autor menciona Tensor Core de 22 bits y prefill T64 en V100, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,38B (35B nominales, 3B activos) | No disponible | Apache 2.0 | GGUF Q8_0 + IQ4_NL | Hugging Face (karwin7664) |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | Apache 2.0 | safetensors | Hugging Face |
| VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw | 35B (3B activos) | No disponible | Apache 2.0 | GGUF (3,7 bpw) | Hugging Face (karwin7664) |
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | 35B (3B activos) | No disponible | Apache 2.0 | GGUF (2,8 bpw) | Hugging Face (karwin7664) |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se han proporcionado datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion Q8_0: introduce una degradacion minima pero no nula frente a los pesos originales en BF16.
- El shard PLE en IQ4_NL reduce precision en esas capas; los niveles FITQ inferiores (2,2-3,7 bpw) tienen perdidas medibles de KL frente a este modelo.
- El LoRA en coreano puede degradar ligeramente el rendimiento en ingles y chino respecto al modelo base.
- El contexto maximo no esta documentado en la informacion disponible; conviene verificar la model card del modelo base antes de usarlo en produccion con prompts largos.
- Requiere infraestructura GPU especifica (V100 o superior) y, con 16 GB de VRAM, offloading a RAM con impacto en latencia.
- No se han publicado benchmarks que permitan validar calidad en produccion fuera de las metricas internas de la escalera FITQ.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter externo DMTP: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Escalera FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Escalera FITQ-2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Escalera FITQ-3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Escalera FITQ-3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
