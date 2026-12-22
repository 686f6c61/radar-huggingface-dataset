# Beer-Gut-Boomer/MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF es una recuantización en formato GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario Beer-Gut-Boomer bajo la iniciativa "Pascal Factory". El objetivo no es crear un modelo nuevo, sino producir pesos GGUF de alta fidelidad optimizados específicamente para GPUs NVIDIA Pascal (arquitectura `sm_61`: GT 1030, GTX 1050 Ti, 1060, 1070, 1080, GTX 1080 Ti, Tesla P40, Quadro P6000) y hosts x86 heredados con AVX1/F16C, que carecen de soporte nativo para tipos de cuantización modernos como `IQ4_NL`, `NVFP4` o `MXFP4`.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 15 000 millones de parámetros totales y 2 500 millones activos, según el nombre del repositorio. La cuantización se ejecuta mediante un pipeline de cuatro etapas que incluye un upcast sin pérdida a BF16 en FP64, una adaptación QAT-LoRA con Straight-Through Estimator sobre `Q4_K` falsa, una calibración `llama-imatrix` en BF16 y una pasada final de cuantización lineal con instrucciones `__dp4a` para Pascal. Se publican dos archivos: `Q4_K` (8,02 GiB) y `Q6_K` (11,61 GiB).

Es relevante porque permite ejecutar un MoE de 15B en hardware de gama antigua (GTX 1080 Ti, Tesla P40) a velocidades declaradas de 60-130+ tok/s, con formatos GGUF v3 estándar compatibles con Ollama y llama.cpp, sin formatos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 15B (segun nombre del modelo base) |
| Parametros activos | 2.5B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (8,02 GiB) y Q6_K (11,61 GiB); el pipeline tambien soporta Q8_0 y fallback Q4_1/Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (pesos base); tooling Pascal Factory bajo GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 (compatible con llama.cpp, Ollama, LM Studio, pf-engine) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B es un Mixture-of-Experts con 15B de parámetros totales y 2,5B activos por token. La model card de la recuantización menciona explícitamente routers, normas, estados SSM/Mamba-2, controladores de bucle y matrices `ffn_down`, lo que indica que el bloque base combina capas de atención con componentes de tipo SSM (hibrido transformer/SSM). No se proporciona información detallada sobre el número de capas, dimensión oculta, número de expertos ni composición del dataset de entrenamiento original.

El proceso de recuantización de Pascal Factory consta de cuatro etapas documentadas en la model card: (1) upcast sin pérdida a BF16 maestro en FP64 con `NVIDIA_TF32_OVERRIDE=0`; (2) adaptación QAT-LoRA con Straight-Through Estimator sobre `Q4_K` falsa, con 40-64 pasos SFT sobre datos de código y razonamiento, fusionando los shards en FP64; (3) calibración `llama-imatrix` en BF16 sobre un corpus de tres dominios (código, Python y general); y (4) cuantización lineal en una pasada con instrucciones `__dp4a` (INT8×4) para Pascal. Se mantienen en F32 o Q8_0 los routers, normas, estados SSM/Mamba-2 y matrices sensibles `ffn_down`, mientras que los pesos de expertos usan nibbles lineales de dos operaciones.

## Capacidades

- Generación de texto y seguimiento de instrucciones generales (declarado como "best fit" en la model card).
- Asistencia en programación y generación de código.
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes conversacionales.
- Chat multi-turno con contexto largo (la model card lo cita como caso de uso local, aunque no especifica la longitud de contexto).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de código en estaciones de trabajo con GPU Pascal: un desarrollador con una GTX 1080 Ti (11 GB) puede ejecutar el `Q4_K` (8,02 GiB) con `llama-cli -ngl 99` y obtener respuestas de programación a 60-130+ tok/s declarados, sin necesidad de GPU moderna.
- Atención al cliente y chat multi-turno en servidores heredados: el modelo se integra en Ollama (`ollama run hf.co/Beer-Gut-Boomer/...`) en hosts con Tesla P40 o Quadro P6000, ofreciendo conversaciones con seguimiento de instrucciones sobre hardware adquirido de segunda mano.
- Pipelines de tool calling en entornos con restricciones de presupuesto: el modelo soporta function calling, lo que permite integrarlo en flujos de automatización (consultas a APIs, ejecución de acciones) sobre GPUs de 120-300 USD.
- Despliegue dual-GPU con tensor split: el `Q4_K` cabe en dos GTX 1080 Ti (22 GB totales) con `-sm row -ts 1,1`, permitiendo servir el modelo en un nodo de dos tarjetas para prototipos de agentes.
- Evaluación de modelos MoE en investigación: al ser GGUF v3 estándar, se puede cargar en llama.cpp para comparar el comportamiento de un MoE 15B/2,5B activos frente a modelos densos en tareas de razonamiento y código.
- Prototipado local de asistentes de programación en LM Studio: el archivo `Q6_K` (11,61 GiB) cabe en Quadro P5000 (16 GB) o en dos GTX 1080 (16 GB), ofreciendo mayor fidelidad que `Q4_K` para tareas sensibles a precisión numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita cifras de velocidad (60-130+ tok/s en GTX 1080 Ti, P40 y P6000) y comparaciones de divergencia KL (`IQ4_NL` con KL 0,0095 frente a `Q8_0` con 0,0030 en el benchmark de `ggml-org` sobre Inkling-2-Mini), pero no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: `Q4_K` ocupa 8,02 GiB en disco; `Q6_K` ocupa 11,61 GiB. Hay que añadir el headroom de KV cache, que la model card incluye en las recomendaciones de tarjeta.
- GPU recomendadas (Pascal `sm_61`): GTX 1080 Ti 11 GB o TITAN Xp 12 GB para `Q4_K`; Quadro P5000 16 GB o doble GTX 1080 (16 GB) para `Q6_K`; también Tesla P40, Quadro P6000, GTX 1050 Ti, 1060, 1070 y 1080.
- Configuración dual-GPU: doble GTX 1080 Ti (2 × 11 GB = 22 GB) con tensor split (`-sm row -ts 1,1`) para `Q4_K`.
- Cabe en GPU consumer: sí, en GTX 1080 Ti (11 GB) con `Q4_K`; en GTX 1060/1070 (6-8 GB) el `Q4_K` queda muy justo y probablemente requiera offload parcial a CPU.
- Opciones de despliegue: `pf-engine`/`strata-poly`, Ollama, llama.cpp, LM Studio. Compatible con GGUF v3 estándar.
- Latencia y throughput: 60-130+ tok/s declarados en GTX 1080 Ti, Tesla P40 y Quadro P6000 con `Q4_K` usando `__dp4a`.
- Hosts x86 heredados con AVX1/F16C soportados para ejecución en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF (este) | 15B totales / 2,5B activos | no disponible | Apache-2.0 (pesos) | GGUF | Optimizado para Pascal `sm_61` con `__dp4a` |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B activos | no disponible | Apache-2.0 | safetensors (previsible) | Modelo original; sin optimización Pascal |
| Cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M, IQ4_NL) del mismo base | 15B / 2,5B activos | no disponible | Apache-2.0 | GGUF | `IQ4_NL` no es óptimo en Pascal (9 ops ALU por lookup) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; aplica el riesgo habitual de modelos de 15B en tareas abiertas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: los pesos base son Apache-2.0 (permisivo), pero el tooling de Pascal Factory se distribuye bajo GNU AGPL-3.0-or-later; si se redistribuye o modifica el pipeline de cuantización, revisar las obligaciones AGPL.
- El recuento de parámetros del repositorio no está verificado; el tamaño real de pesos y la VRAM deben inferirse de los archivos GGUF publicados (8,02 GiB y 11,61 GiB), no del nombre.
- Las cifras de rendimiento (60-130+ tok/s) son declaraciones del autor de la recuantización y no han sido verificadas de forma independiente en la información disponible.
- La recuantización introduce pérdida de precisión frente al modelo base; la model card argumenta que el pipeline QAT-LoRA e imatrix la mitiga, pero no se aportan métricas de perplejidad o benchmarks que lo confirmen.
- Repositorio con muy pocas descargas (22) y sin likes: ecosistema de validación limitado.
- Compatibilidad: los archivos son GGUF v3 estándar, pero las optimizaciones `__dp4a` solo se aprovechan en Pascal `sm_61`; en GPUs más modernas el rendimiento será el de una cuantización GGUF convencional.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/MiniCPM5-15B-A2.5B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B (referenciado en la model card)
- Repositorio llama.cpp (motor de inferencia estándar): no disponible como enlace directo en la información proporcionada
- Documentación de Ollama: no disponible como enlace directo en la información proporcionada
