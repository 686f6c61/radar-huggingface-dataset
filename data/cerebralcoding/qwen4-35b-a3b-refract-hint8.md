# CerebralCoding/Qwen4-35B-A3B-Refract-HINT8

## Resumen

Qwen4-35B-A3B-Refract-HINT8 es un checkpoint cuantizado en 8 bits del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba Cloud), empaquetado por el autor independiente CerebralCoding para el motor de inferencia Refract. Se trata de un modelo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de hasta 1.048.576 tokens y capacidad de entrada de texto e imagen.

El checkpoint emplea el esquema propietario HINT8-PC (Pure 8-Bit): pesos int8 simetricos con escalado FP32 por canal, transformados mediante una Fast Walsh-Hadamard Transform de 256 puntos, lo que habilita kernels nativos W8A8 (int8 x int8 a int32) en los Neural Accelerators del Apple M5. Incluye ademas una torre de vision multimodal de 27 capas y un drafter de decodificacion especulativa DFlash-2-Agent de 5 capas, todo en un unico fichero RFRT v1 de 58,28 GB.

Es relevante porque demuestra un flujo de cuantizacion de 8 bits orientado a hardware Apple Silicon con aceleracion Metal 4, sin dependencias de Python, PyTorch, MLX ni llama.cpp. No obstante, se declara explicitamente como software experimental de pre-lanzamiento (Refract 0.1.0-experimental), no listo para produccion, sin afiliacion con Qwen ni Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet de atencion lineal + 10 Qwen Sparse Attention de atencion completa), con torre de vision ViT de 27 capas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HINT8-PC (int8 simetrico por canal con FWHT-256 y escalas FP32); W8A8; KV cache en i8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (fichero unico `.rfrt`, 58.282.293.920 bytes / 54,28 GiB) |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de 40 capas que combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente en FP32) y 10 capas de Qwen Sparse Attention de atencion completa, intercaladas con intervalo 4 (capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39). El hidden size es 2.048, el vocabulario de 248.320 tokens y el lm_head no esta atado a los embeddings. La atencion completa usa 16 cabezas Q y 2 cabezas KV con head_dim 256, puerta de salida sigmoide y M-RoPE 3D parcial (partial_rotary_factor 0,25, rope_theta 10.000.000, mrope_section [11, 11, 10]). El indice disperso QSA emplea 4 cabezas, 1 cabeza KV, head_dim 128, compress_ratio 4 y budget 2.048.

La capa MoE contiene 256 expertos enrutados con 8 activos por token (moe_intermediate_size 512) mas un experto compartido de 512, junto con Hyper-Connections de 4 flujos (hc_count 4, hc_lowrank 256). La capa 1 incorpora un mecanismo Engram/PLE de embeddings N-gram (ple_embed_dim 2.048, ngram_size 3, 8 cabezas por n-gram, vocabulario base de 10 millones) almacenado en una zona mmap de CPU de aproximadamente 20,3 GiB que no consume VRAM. La torre de vision embebida es un ViT de 27 capas (hidden 1.152, intermediate 4.304, 16 cabezas, patch 16, spatial_merge 2, temporal_patch 2, salida 2.048). El drafter DFlash-2-Agent es un modelo de difusion por bloques de 5 capas (hidden 2.048, intermediate 6.144, GQA 16:2, head_dim 128). No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante la torre de vision de 27 capas.
- Procesamiento de codigo y matematicas (capacidad heredada del modelo base Qwen4-35B-A3B).
- Decodificacion especulativa integrada mediante el drafter DFlash-2-Agent en modo cascade, con SuffixDecoding adaptativo.
- Ejecucion MoE agrupada con kernels W8A8 acelerados en Apple M5 NAX.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el drafter se denomina Agent.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para ejecutarse en un Mac con M5 Max y 64 GiB de memoria unificada, cargando en 972,5 ms y ocupando 39,69 GiB de asignacion GPU total a contexto de 1M tokens, lo que permite desplegar un modelo de 35B en hardware de escritorio.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin troceado.
- Procesamiento de imagenes con texto: la torre de vision embebida habilita tareas de descripcion, extraccion de informacion de capturas o documentos escaneados combinadas con razonamiento textual.
- Prototipado de asistentes conversacionales: el formato de fichero unico y la carga sub-segundo facilitan iterar sobre prototipos de chat multi-turno en local.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto del esquema HINT8-PC (FWHT-256 + int8 por canal) frente a FP16 en calidad y velocidad sobre Metal.
- Evaluacion de decodificacion especulativa: el drafter DFlash-2-Agent integrado permite medir aceleraciones de decodificacion por difusion de bloques en un entorno controlado.
- Experimentacion con atencion hibrida: la combinacion de Gated DeltaNet y QSA es util para estudiar eficiencia de contexto largo en tareas de recuperacion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de sistema: carga en frio de 972,5 ms, 33,93 GiB de residencia de pesos en GPU, 39,69 GiB de asignacion GPU total a 1.048.576 tokens con kv_quant i8, y 20,3 GiB de tablas Engram en CPU mmap con 0 B de VRAM.

## Requisitos de hardware

- Memoria unificada: 64 GiB como minimo recomendado (Apple Silicon Mac).
- GPU: Apple M5 series recomendada por sus Neural Accelerators con soporte W8A8; requiere macOS 26.0+ arm64 y Metal 4 (MTLGPUFamilyApple10).
- Residencia en GPU: 33,93 GiB de pesos; 39,69 GiB de asignacion total a contexto maximo.
- Almacenamiento: fichero de 58,28 GB; las tablas Engram de 20,3 GiB se mapean desde disco a memoria del host.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) ni se soporta en CUDA en esta version.
- Despliegue: exclusivamente mediante el motor Refract (Zig + Metal 4); sin soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles mas alla del tiempo de carga en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Refract-HINT8 | 35B totales / ~3B activos | 1M | Apache 2.0 | RFRT v1 / Refract (Apple Silicon) | Hugging Face, experimental |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors / ecosistema estandar | Hugging Face |
| Qwen4-35B-A3B-DFlash2-Agent | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Software experimental (Refract 0.1.0-experimental): los formatos binarios, flags de CLI y APIs de servicio pueden cambiar antes de la version 1.0; no apto para produccion.
- Exclusivo para Apple Silicon con macOS 26.0+ y Metal 4; no funciona en CUDA, ROCm ni CPU convencional.
- Requiere 64 GiB de memoria unificada, lo que excluye la mayoria de equipos de consumo.
- Sin afiliacion ni respaldo de Qwen, Alibaba Cloud, Fujitsu ni Apple; es un empaquetado comunitario independiente.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera de los idiomas principales del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- La cuantizacion int8 puede introducir perdida de calidad frente a FP16/BF16; no se aportan evaluaciones de degradacion.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del runtime Refract traslada el riesgo tecnico al integrador.

## Enlaces

- Hugging Face: https://huggingface.co/CerebralCoding/Qwen4-35B-A3B-Refract-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter base: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
