# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2

## Resumen

NemoChonk-Flash-422B-A24B-MLX-oQh2 es un port nativo para Apple Silicon (MLX) del modelo mistralai/NemoChonk-Flash, publicado por el usuario MrKingLollipop. Se trata de un transformer MoE de gran escala con 422,1B de parametros totales y 24,1B activos, ventana de contexto de 1M de tokens y un cabezal MTP de decodificacion especulativa de profundidad 3. El port esta optimizado para ejecutarse en Macs con memoria unificada mediante cuantizacion agresiva y offloading de expertos a NVMe.

La relevancia de esta publicacion radica en que demuestra que un modelo de 422B puede ejecutarse en hardware de consumo Apple (64 GB / 128 GB de memoria unificada) sin swap, gracias a la combinacion de rotacion Walsh-Hadamard de 2 bits sobre los expertos enrutados, tronco compartido cuantizado a 4 bits y un runner en un unico archivo Python sin dependencias C++ personalizadas. El checkpoint completo ocupa 106,4 GiB.

El modelo esta etiquetado para generacion de texto, programacion y flujos agenticos, y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDP, SparseMQA, WideResidual y MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQh 2-bit Walsh-Hadamard (expertos enrutados), 4-bit MLX group_size=64 (tronco compartido), MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | MLX (checkpoint de 106,4 GiB) |

## Arquitectura y entrenamiento

El modelo base mistralai/NemoChonk-Flash emplea una arquitectura MoE con 512 expertos por capa y top-10 enrutado (MistralLatentMoE). Incorpora atencion lineal Gated DeltaProduct (GDP) con 3 flujos Householder, que representa mas del 75% de las capas de atencion y mantiene un estado recurrente O(1); el resto usa SparseMQA con n_kv_heads=1 y head_dim=256, junto con un indexador DSA top-2048. El modelo usa NoPE (sin codificacion posicional explicita) y WideResidual con 3 flujos. Dispone de un cabezal MTP (Multi-Token Prediction) de profundidad 3 para decodificacion especulativa integrada, con 36 capas MoE principales mas 1 capa MTP.

El port MLX aplica rotacion Walsh-Hadamard por bloques de 256 con escalas de fila Lloyd-Max LS a los expertos enrutados en 2 bits, reduciendo esas capas a 106,4 GiB totales. El tronco compartido se cuantiza a 4 bits (group_size=64) manteniendo en FP32/BF16 los routers, las puertas de los flujos WideResidual, el decaimiento recurrente/beta/conv1d de GDP, las normas y los pesos del indexador DSA. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de largo contexto (hasta 1M de tokens).
- Programacion y tareas de codigo, segun las etiquetas del modelo.
- Flujos agenticos y razonamiento multi-paso (etiqueta "agentic").
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` con valores "low", "high" y "max".
- Decodificacion especulativa integrada mediante cabezal MTP de profundidad 3.
- Atencion lineal GDP con estado recurrente constante, lo que reduce el coste de KV cache en contextos largos.
- Soporte de chat template via mistral-common y API compatible con mlx-lm.
- No se indica soporte de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar codigo (por ejemplo, una cache LRU thread-safe en Rust o el algoritmo de componentes fuertemente conexas de Tarjan en Python, segun los ejemplos del autor) directamente en un Mac de 64/128 GB sin enviar codigo a la nube.
- Analisis de repositorios completos: con 1M de tokens de contexto y una KV cache de ~0,25 GiB para 106.000 tokens, es viable cargar un repositorio entero y hacer preguntas sobre el codigo manteniendo el throughput (~70,5 tok/s a 106K tokens en un M5 Max 128 GB segun el autor).
- Agentes autonomos de multiples pasos: la etiqueta "agentic" y el modo `reasoning_effort` permiten orquestar tareas encadenadas con decodificacion especulativa MTP para reducir latencia.
- Prototipado e investigacion en Apple Silicon: el runner `nemochonk_mlx_runner.py` permite ejecutar el modelo sin extensiones C++ personalizadas, util para experimentar con modelos MoE de gran escala en hardware de consumo.
- Inferencia con offloading a NVMe: el `SlotCache` de 24 hilos con `os.preadv` y eviction por frecuencia permite ejecutar el modelo en ~47-75 GiB de memoria unificada con `--offload-fraction 0.65`, adecuado para Macs de 64 GB.
- Evaluacion comparativa de cuantizacion: el checkpoint permite comparar oQh 2-bit Walsh-Hadamard frente a MXFP4 en el mismo modelo, util para estudios de calidad/coste de cuantizacion extrema en MoE.
- Generacion de codigo en pipelines locales de CI/CD en estaciones de trabajo Apple: al no requerir GPU dedicada, puede integrarse en entornos de desarrollo con memoria unificada amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de rendimiento de inferencia medidas en un M5 Max de 128 GB (modelo Nano 95B): ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens con MTP depth=3. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: checkpoint de 106,4 GiB; el autor indica que con `--offload-fraction 0.65` se ejecuta en ~68 GiB de memoria unificada en un Mac de 128 GB, y en el rango ~47-75 GiB en Macs de 64 GB / 128 GB sin swap.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o 128 GB (el autor menciona M5 Max 128 GB para las mediciones de throughput). No aplica a GPUs NVIDIA/AMD por ser un port MLX.
- Cabe en GPU de consumo: si, en Macs con 64 GB o 128 GB de memoria unificada; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX via `mlx-lm` y el runner incluido `nemochonk_mlx_runner.py`; tambien se menciona ejecucion nativa en `oMLX`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens (medido con modelo Nano 95B en M5 Max 128 GB, no con el 422B).
- KV cache: ~0,25 GiB para 106.000+ tokens de contexto de repositorio, gracias a GDP y SparseMQA con n_kv_heads=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-oQh2 | 422,1B totales / 24,1B activos | 1M | no disponible (solo tok/s de inferencia) | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| mistralai/NemoChonk-Flash (base) | 422,1B / 24,1B | 1M | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada; la unica comparacion directa posible es con el modelo base mistralai/NemoChonk-Flash, del que este checkpoint es un port cuantizado para MLX.

## Limitaciones y advertencias

- Es un port de terceros (MrKingLollipop), no una publicacion oficial de Mistral; la calidad de la cuantizacion 2-bit Walsh-Hadamard sobre expertos no esta validada con benchmarks publicos.
- La cuantizacion a 2 bits en expertos enrutados y 4 bits en el tronco puede degradar la calidad frente al modelo base en BF16; no hay datos de evaluacion que lo cuantifiquen.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- Requiere hardware Apple Silicon con memoria unificada de al menos 64 GB; no es desplegable en GPUs NVIDIA/AMD con los runners indicados.
- El offloading a NVMe depende del almacenamiento local y puede introducir latencia variable segun la tasa de aciertos del SlotCache.
- Las metricas de throughput reportadas corresponden al modelo Nano 95B, no al 422B; el rendimiento real del checkpoint de 422B no esta medido en la informacion disponible.
- El modelo fue creado el 2026-12-17 y no tiene descargas ni likes; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Runner incluido: ./nemochonk_mlx_runner.py (referenciado en la model card)
- Licencia: ./LICENSE.md (referenciado en la model card)
