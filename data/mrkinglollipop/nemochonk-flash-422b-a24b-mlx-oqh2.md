# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2

## Resumen

NemoChonk-Flash-422B-A24B-MLX-oQh2 es un port nativo a Apple Silicon (MLX) del modelo mistralai/NemoChonk-Flash, publicado por el usuario MrKingLollipop. Se trata de un transformer disperso de tipo Mixture-of-Experts con 422,1B parámetros totales y 24,1B activos, ventana de contexto de 1M tokens y un cabezal de decodificación especulativa MTP de profundidad 3 integrado.

El modelo resuelve el problema de ejecutar un MoE de gran escala en memoria unificada de Macs de 64 GB y 128 GB mediante cuantización agresiva a 2 bits de los expertos enrutados (rotación Walsh-Hadamard de bloque 256 con escalas Lloyd-Max) y 4 bits en el tronco compartido, reduciendo el checkpoint a 106,4 GiB. Incluye un runner de un solo archivo en MLX puro con offloading de expertos a NVMe mediante `os.preadv` y caché por slots, sin necesidad de extensiones C++.

Su relevancia actual radica en que demuestra inferencia de un modelo de 422B parámetros a velocidades de decodificación de decenas de tokens por segundo en hardware de consumo Apple, con un KV cache de ~0,25 GiB para 106.000 tokens gracias a que más del 75% de las capas de atención son de atención lineal recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (MistralLatentMoE) con 3-stream WideResidual, 3-Householder Gated DeltaProduct linear attention, NoPE SparseMQA + DSA top-2048, y cabezal MTP de profundidad 3 |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados a 2 bits (oQh, rotación Walsh-Hadamard bloque 256 + escalas Lloyd-Max LS por fila); tronco compartido a 4 bits MLX (group_size=64); routers, gates de WideResidual, decay/beta/conv1d de GDP, norms e indexador DSA en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención lineal Gated DeltaProduct (estado recurrente constante O(1)) con capas de atención SparseMQA sin codificación posicional (NoPE) y un indexador DSA top-2048 para selección dispersa de tokens. El MoE consta de 512 expertos por capa con top-10 enrutamiento, distribuidos en 36 capas principales más 1 capa MTP, y emplea un mecanismo WideResidual de 3 streams. La decodificación especulativa se realiza mediante un cabezal MTP (Multi-Token Prediction) de profundidad 3 integrado en el propio checkpoint.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de este port es la cuantización oQh de 2 bits con rotación Walsh-Hadamard de bloque 256 para suprimir valores atípicos en pesos y activaciones, junto con un offloader de expertos a NVMe con caché por slots que permite ejecutar el modelo en 47-75 GiB de memoria unificada.

## Capacidades

- Generación de texto y razonamiento en modo think con niveles de esfuerzo (`reasoning_effort` en "low", "high" o "max").
- Generación de código y tareas de programación: los tags del repositorio incluyen "coding" y "agentic".
- Soporte de agentes y razonamiento multi-paso: el tag "agentic" y el contexto de 1M tokens lo habilitan.
- Decodificación especulativa integrada mediante cabezal MTP de profundidad 3.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible (no se menciona explícitamente en la información).
- Visión y audio: no disponibles.

## Casos de uso

- Generación de código en producción: el modelo soporta tareas de programación (tag "coding") y puede integrarse en pipelines de revisión de código o generación de parches con su contexto de 1M tokens para indexar repositorios completos.
- Asistente de ingeniería sobre repositorios extensos: con 106.000 tokens de contexto consumiendo solo ~0,25 GiB de KV cache, es viable cargar un repositorio completo y mantener conversaciones multi-turno sobre él en un Mac de 128 GB.
- Agentes autónomos de múltiples pasos: el tag "agentic" y el modo de razonamiento con `reasoning_effort` permiten planificación y ejecución de tareas encadenadas.
- Desarrollo local en Apple Silicon sin GPU dedicada: el runner incluido con offloading a NVMe permite ejecutar el modelo en 64 GB de memoria unificada con `--offload-fraction 0.65`, útil para desarrolladores sin acceso a clústeres.
- Prototipado de aplicaciones de razonamiento con contexto largo: la ventana de 1M tokens permite procesar documentos extensos, informes o bases de código sin técnicas de chunking.
- Investigación en cuantización extrema de MoE: el checkpoint sirve como referencia reproducible de cuantización 2-bit con rotación Hadamard aplicada a modelos de 400B+ parámetros.
- Despliegue de bajo coste en Mac Studio/MacBook Pro: la combinación de atención lineal GDP y SparseMQA con `n_kv_heads=1` reduce el coste de memoria de contexto, adecuado para aplicaciones con sesiones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos que aparecen en la model card son de throughput: en un M5 Max de 128 GB, el modelo Nano 95B (mencionado como referencia) alcanza ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens con `depth=3` MTP. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 106,4 GiB de checkpoint total; con `--offload-fraction 0.65` el modelo se ejecuta en ~47-75 GiB de memoria unificada en Macs de 64 GB o 128 GB sin swap.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o 128 GB (Mac Studio, MacBook Pro M-series). El offloader usa 24 hilos y `os.preadv` sobre NVMe, por lo que se recomienda almacenamiento SSD NVMe rápido.
- Cabe en GPU de consumo: sí, en Apple Silicon de 64 GB o 128 GB; no está diseñado para GPUs NVIDIA consumer (formato MLX).
- Opciones de despliegue: MLX puro mediante `nemochonk_mlx_runner.py` (incluido en el repo), oMLX 0.8.8 con parche reversible (`omlx_088_patch_compact_oqh2.py`), y la API Python compatible con `mlx-lm`.
- Latencia y throughput estimados: no disponibles para este checkpoint de 422B. Como referencia, la model card cita ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106K tokens para el modelo Nano 95B en M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-oQh2 | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| mistralai/NemoChonk-Flash (base) | 422,1B totales / 24,1B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Nano 95B (mencionado en la model card) | 95B | no disponible | no disponible | no disponible |

El modelo base mistralai/NemoChonk-Flash comparte arquitectura y parámetros con este port; la diferencia principal es el formato (pesos originales frente a MLX cuantizado) y el runner de Apple Silicon. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; no hay benchmarks de calidad publicados para este checkpoint.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas; es necesario consultar LICENSE.md antes de uso comercial.
- La cuantización a 2 bits de los expertos enrutados puede degradar la calidad respecto al modelo base en BF16; no hay evaluación publicada del impacto.
- El offloading a NVMe introduce latencia dependiente del almacenamiento; el rendimiento puede variar según la velocidad del SSD y la fracción de offload.
- El checkpoint está diseñado exclusivamente para Apple Silicon (MLX); no es directamente ejecutable en GPUs NVIDIA ni en servidores x86 convencionales.
- El parche para oMLX 0.8.8 es necesario para evitar el error `KeyError: 'n_layers'` en configuraciones planas de MistralLarge5ForCausalLM.
- El recuento de parámetros del repositorio figura como "sin verificar" por parte de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash
- Runner incluido: nemochonk_mlx_runner.py (en el repositorio)
- Parche oMLX 0.8.8: omlx_088_patch_compact_oqh2.py (en el repositorio)
- Licencia: LICENSE.md (en el repositorio)
