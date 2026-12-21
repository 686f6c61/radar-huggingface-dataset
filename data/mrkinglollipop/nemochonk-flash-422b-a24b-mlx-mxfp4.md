# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4

## Resumen

NemoChonk-Flash-422B-A24B-MLX-MXFP4 es un port nativo para Apple Silicon (formato MLX) del modelo mistralai/NemoChonk-Flash, publicado por el usuario MrKingLollipop. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, disenado por Mistral para tareas de generacion de texto, programacion y flujos agenticos. Su ventana de contexto alcanza 1 millon de tokens, lo que lo situa en la categoria de modelos de contexto largo.

La relevancia de esta publicacion concreta radica en que adapta el modelo original a hardware Apple Silicon mediante cuantizacion MXFP4 de los expertos enrutados y 4 bits en el tronco compartido, reduciendo el checkpoint a 215,3 GiB y permitiendo ejecutar un modelo de 422B en Macs con 64 o 128 GB de memoria unificada mediante offloading de expertos desde NVMe. Incluye un runner de un solo archivo y un cabezal MTP de decodificacion especulativa de profundidad 3.

No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (Gated DeltaProduct, SparseMQA, DSA) y WideResidual |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32, bits=4, E2M1 + escalas E8M0); 4 bits MLX en tronco compartido (group_size=64); BF16/FP32 en routers, gates, recurrencias, normas e indexador |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 512 expertos por capa y top-10 de activacion (MistralLatentMoE). Combina varias innovaciones: tres flujos WideResidual, atencion lineal Gated DeltaProduct con tres Householder, atencion SparseMQA sin posicionalidad (NoPE) con un indexador DSA top-2048, y un cabezal MTP (Multi-Token Prediction) de profundidad 3 para decodificacion especulativa. Mas del 75% de las capas de atencion son Gated DeltaProduct con estado recurrente O(1), y SparseMQA usa n_kv_heads=1 con head_dim=256, lo que reduce drasticamente la cache KV.

El port MLX preserva bit a bit los expertos MXFP4 originales de Mistral sin re-cuantizacion, usando el modo nativo Metal mxfp4 de MLX sobre slabs QuantizedSwitchLinear apilados [512, out, in]. El tronco compartido se cuantiza a 4 bits manteniendo precision FP32/BF16 en routers, gates de WideResidual, decaimiento/beta/conv1d de GDP, normas e indexador DSA. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de contexto largo (hasta 1M tokens).
- Programacion y generacion de codigo, segun los tags coding y agentic.
- Soporte de flujos agenticos y razonamiento multi-paso (tag agentic).
- Modo de razonamiento configurable mediante reasoning_effort ("low", "high", "max").
- Decodificacion especulativa integrada con cabezal MTP de profundidad 3.
- Capacidades multilingues: no disponible.
- Vision, audio o tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local en Apple Silicon: el modelo puede generar codigo (por ejemplo, una cache LRU thread-safe en Rust o el algoritmo de componentes fuertemente conexas de Tarjan) ejecutandose en un Mac de 64/128 GB con offloading de expertos, sin depender de la nube.
- Analisis de repositorios completos: gracias a la ventana de 1M tokens y a una cache KV de aproximadamente 0,25 GiB para 106.000 tokens, puede ingerir un repositorio entero y responder preguntas sobre el codigo con contexto estable.
- Agentes autonomos de multiples pasos: el tag agentic y el modo reasoning_effort permiten orquestar tareas encadenadas con distintos niveles de esfuerzo de razonamiento.
- Generacion de codigo en pipelines de desarrollo: la decodificacion especulativa MTP de profundidad 3 mantiene el throughput (~70 tok/s incluso a 106K tokens en un M5 Max 128 GB) en tareas de autocompletado y revision.
- Chat de contexto largo en local: conversaciones multi-turno con documentos extensos aprovechando la atencion lineal GDP, que mantiene estado recurrente constante.
- Investigacion sobre inferencia eficiente en Apple Silicon: el runner incluido con SlotCache NVMe y offloading de expertos sirve como referencia para ejecutar modelos MoE de gran tamano en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido que aparece en la model card es de un modelo Nano 95B en un M5 Max de 128 GB: ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens con MTP depth=3. No se proporcionan cifras equivalentes para este modelo de 422B.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 215,3 GiB; con offloading de expertos (offload_fraction=0.18) el modelo puede ejecutarse en aproximadamente 47-75 GiB de memoria unificada en Macs de 64 GB o 128 GB sin swap.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o 128 GB (por ejemplo, M5 Max 128 GB). No aplica a GPUs NVIDIA/AMD, al ser un port MLX.
- Cabida en GPU consumer: no en GPUs consumer convencionales; si en Macs de gama alta con 64 GB o mas de memoria unificada.
- Opciones de despliegue: MLX (mlx-lm), runner propio nemochonk_mlx_runner.py con SlotCache NVMe y os.preadv de 24 hilos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este modelo concreto; la referencia citada es del Nano 95B (~70-81 tok/s en M5 Max 128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-MXFP4 | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX, Apple Silicon) |
| mistralai/NemoChonk-Flash (modelo base) | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (formato original) |
| Nano 95B (mencionado en la model card) | 95B (no se detalla activos) | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon: el formato MLX y el modo mxfp4 Metal no son compatibles con GPUs NVIDIA/AMD sin conversion.
- Requiere hardware con al menos 64 GB de memoria unificada para ejecutarse con offloading; sin offloading necesita ~215 GiB.
- La licencia mistral-5-ecosystem-open-weight-license es "other" y puede imponer condiciones al uso comercial; debe revisarse LICENSE.md.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo respalden.
- Idiomas soportados no disponibles.
- El recuento de parametros esta sin verificar segun la metadata de Hugging Face.
- El modelo es un port de terceros (MrKingLollipop), no una publicacion oficial de Mistral; la fidelidad del port se afirma en la model card pero no se ha verificado de forma independiente.
- Solo 1 like y 1.657 descargas en el momento de la consulta; adopcion limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Runner incluido: ./nemochonk_mlx_runner.py (en el repositorio)
- Licencia: ./LICENSE.md (en el repositorio)
