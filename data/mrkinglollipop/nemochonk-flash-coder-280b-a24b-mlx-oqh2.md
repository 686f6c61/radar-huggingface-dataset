# MrKingLollipop/NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2

## Resumen

NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2 es un port nativo a Apple Silicon (formato MLX) del modelo `mistralai/NemoChonk-Flash`, publicado por el usuario MrKingLollipop. Se trata de un transformer de tipo Mixture-of-Experts con 282,6B de parametros totales y 24,1B activos por token, orientado a generacion de codigo y flujos agénticos, con una ventana de contexto de 1M de tokens.

El checkpoint aplica cuantizacion agresiva especifica para hardware Apple: los expertos enrutados se comprimen a 2 bits mediante rotacion Walsh-Hadamard (esquema `oQh2`), mientras que el tronco compartido se cuantiza a 4 bits en MLX, reduciendo el checkpoint a 73,7 GiB. Ademas, se han podado los expertos de las 36 capas MoE principales de 512 a 336, perfilados sobre trazas de codigo en TypeScript, Python, Swift y Rust, conservando los 512 expertos del cabezal MTP de decodificacion especulativa.

Su relevancia radica en hacer viable un modelo de casi 300B de parametros en Macs de 64 o 128 GB de memoria unificada, con un runner MLX de un solo archivo y un sistema de offloading de expertos a NVMe por `os.preadv`, sin necesidad de extensiones C++ personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixtral/Mistral con MoE (`MistralLatentMoE`), atencion lineal `Gated DeltaProduct` (3-Householder) y `SparseMQA` + `DSA` |
| Parametros totales | 282,6B (aproximado, segun model card) |
| Parametros activos | 24,1B (aproximado, segun model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados a 2 bits (`oQh`, Walsh-Hadamard block-256 + Lloyd-Max LS); tronco compartido a 4 bits MLX (`group_size=64`); routers, gates, decay/beta/conv1d, normas e indexer en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license:other`) |
| Formato de pesos | MLX + safetensors (tamano del repo: 79,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `mistralai/NemoChonk-Flash`: un transformer MoE con 336 expertos por capa y top-10 de enrutamiento en las 36 capas MoE principales, mas un cabezal MTP (Multi-Token Prediction) de profundidad 3 con 512 expertos para decodificacion especulativa. La atencion combina capas `Gated DeltaProduct` (atencion lineal con estado recurrente O(1), que representan mas del 75% de las capas) con capas `SparseMQA` (NoPE, `n_kv_heads=1`, `head_dim=256`) y un indexer `DSA` top-2048. El tronco compartido emplea `WideResidual` de 3 flujos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO; la model card no detalla el proceso de entrenamiento del modelo base. La innovacion de este port concreto es la cuantizacion rotada `oQh2` (Hadamard block-256 + escalas Lloyd-Max por fila) para expertos a 2 bits, la poda de expertos guiada por perfilado de enrutamiento sobre trazas de codigo (reteniendo mas del 96,4% de la masa de enrutamiento por capa) y un offloader de expertos a NVMe con cache `SlotCache` y eviccion por frecuencia.

## Capacidades

- Generacion de texto y codigo en TypeScript, Python, Swift y Rust (dominios usados para el perfilado de expertos).
- Razonamiento con niveles configurables mediante `reasoning_effort` (`low`, `high`, `max`).
- Flujos agénticos y multi-paso (etiquetado como `agentic` en los tags del repo).
- Ventana de contexto de 1M de tokens con cache KV muy reducida (aproximadamente 0,25 GiB para 106.000 tokens, segun la model card).
- Decodificacion especulativa MTP integrada de profundidad 3.
- Compatibilidad con `mlx-lm` mediante el runner incluido `nemochonk_mlx_runner.py`.
- Soporte nativo en oMLX 0.8.8 mediante un parche reversible incluido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo puede generar codigo en Rust, Python, TypeScript o Swift con un contexto de repositorio muy amplio (hasta 1M de tokens) gracias a su cache KV reducida, lo que permite cargar varios ficheros del proyecto en una sola ventana.
- Refactorizacion de repositorios completos: con 106.000+ tokens de contexto consumiendo apenas 0,25 GiB de cache KV, es adecuado para tareas de analisis y modificacion sobre bases de codigo extensas.
- Agentes de codigo multi-paso: el etiquetado `agentic` y el modo de razonamiento configurable (`reasoning_effort`) lo orientan a bucles de planificacion y ejecucion de herramientas.
- Inferencia local en Macs de 64 GB con offloading: el runner incluye un offloader NVMe que permite ejecutar el modelo en ~47-75 GiB de memoria unificada, adecuado para desarrolladores sin GPUs dedicadas.
- Generacion de tests y documentacion: el modelo puede producir pruebas unitarias y documentacion tecnica a partir de codigo fuente en contexto largo.
- Experimentacion e investigacion en cuantizacion: el esquema `oQh2` (Hadamard + Lloyd-Max) y la poda de expertos por perfilado son un caso de estudio reproducible para investigacion sobre compresion de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de rendimiento en inferencia sobre un modelo distinto (Nano 95B en M5 Max 128 GB: ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens con MTP `depth=3`), que no corresponden a este checkpoint de 280B.

## Requisitos de hardware

- Memoria unificada: aproximadamente 73,7 GiB de checkpoint; la model card indica ejecucion comoda en ~47-75 GiB de memoria unificada con offloading a NVMe.
- Macs compatibles: 64 GB y 128 GB de memoria unificada (Apple Silicon); en 128 GB cabe 100% en memoria con `offload_fraction=1.0`.
- GPU dedicadas (NVIDIA/AMD): no aplica; el checkpoint es MLX y esta pensado para Apple Silicon.
- Despliegue: `nemochonk_mlx_runner.py` (pure-MLX, sin extensiones C++), `mlx-lm`, y oMLX 0.8.8 con el parche incluido `omlx_088_patch_compact_oqh2.py`.
- Throughput: no disponible para este checkpoint de 280B; los datos de tok/s publicados corresponden a un modelo Nano 95B distinto.
- Offloading: incluye un offloader NVMe de 24 hilos con `os.preadv` zero-copy y cache `SlotCache` con eviccion por frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2 | 282,6B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight | MLX + safetensors | Hugging Face (717 descargas) |
| mistralai/NemoChonk-Flash (base) | ~282,6B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | no disponible | Hugging Face |
| Alternativas de codigo MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base del que deriva este port.

## Limitaciones y advertencias

- Cuantizacion muy agresiva: los expertos enrutados estan a 2 bits, lo que puede degradar la calidad respecto al modelo base en BF16; no hay benchmarks publicados que cuantifiquen la perdida.
- Poda de expertos: se han eliminado 176 de los 512 expertos por capa en las 36 capas MoE principales, optimizada para codigo en TypeScript, Python, Swift y Rust; el rendimiento en otros dominios (matematicas, lenguaje natural general, otros lenguajes de programacion) puede verse afectado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de codigo, se recomienda validacion en produccion.
- Idiomas soportados: no disponible; el perfilado de expertos se hizo sobre codigo, no sobre lenguaje natural multilingue.
- Licencia: Mistral 5 Ecosystem Open-Weight License con condiciones adicionales; revisar `LICENSE.md` antes de uso comercial.
- Exclusividad de plataforma: el checkpoint es MLX y solo se ejecuta en Apple Silicon; no es directamente utilizable en GPUs NVIDIA.
- Compatibilidad: oMLX 0.8.8 requiere aplicar un parche reversible incluido para evitar `KeyError: 'n_layers'`.
- El recuento de parametros no esta verificado por la plataforma; los datos de tamano provienen de la model card del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-Coder-280B-A24B-MLX-oQh2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Licencia: `LICENSE.md` en el repositorio
- Runner incluido: `nemochonk_mlx_runner.py` en el repositorio
- Parche oMLX: `omlx_088_patch_compact_oqh2.py` en el repositorio
