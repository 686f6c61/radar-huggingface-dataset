# goodmai/Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX

## Resumen

Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits del modelo Qwen/Qwen3-Coder-Next, un MoE de clase 80B orientado a generacion de codigo, publicada por el usuario goodmai en formato MLX para su ejecucion en Apple Silicon. El checkpoint aplica una tecnica propia denominada PV-MACaQ (rotacion Walsh-Hadamard por bloques de 64, pre-escalado, barrido de clipping y refinado por minimos cuadrados) sobre los expertos enrutados, las capas densas, GDN y el experto compartido, mientras que los embeddings y el `lm_head` se mantienen en 6 bits afines.

El modelo resuelve el problema de desplegar un MoE de gran tamano en memoria unificada de Macs de 64–96 GB mediante streaming de expertos por shards, con una huella de 42,18 GiB (4,52 bits por peso) y una SQNR media de 21,67 dB frente a los 20,54 dB de una cuantizacion affine RTN ingenua. Es relevante ahora porque permite ejecutar un modelo de codigo de clase 80B en hardware consumer de Apple con una perdida de calidad medida y documentada, algo poco habitual en checkpoints cuantizados de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_next`), 48 capas, 512 expertos enrutados con top-10 mas 1 experto compartido |
| Parametros totales | Clase 80B (dato del autor; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit PV-MACaQ (`group_size=64`, `hadamard_block=64`) en expertos y capas densas; 6-bit affine (`group_size=64`) en embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (49 shards, libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-Coder-Next, un transformer de mezcla de expertos con 48 capas, 512 expertos enrutados con seleccion top-10 y un experto compartido, etiquetado por el autor como "80B-class". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion de este checkpoint es el esquema de cuantizacion PV-MACaQ: rotacion Walsh-Hadamard por bloques de 64, pre-escalado con `std^0.5`, barrido de clipping, pulido V-step con valores ±1 y reajuste de `pre_scale` por minimos cuadrados. El autor reporta una SQNR media de 21,67 dB, superior a los 20,54 dB de una cuantizacion affine RTN ingenua, e incluye un `sqnr_report.md` por capa. El checkpoint se distribuye en 49 shards safetensors con un total de 4,52 bits por peso.

## Capacidades

- Generacion de codigo y texto, heredadas del modelo base Qwen3-Coder-Next.
- Razonamiento multi-paso y soporte de agentes, segun las capacidades declaradas del modelo base.
- Tool calling y function calling: no confirmado en la informacion disponible de este checkpoint.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision y audio: no disponible.
- Ejecucion con streaming de expertos mediante Basalt, con cache de expertos, politica de expulsion SIEVE, route prior, PSR y prefetch.

## Casos de uso

- Asistente de codigo en local en un Mac de 64–96 GB: el checkpoint cabe en memoria unificada con 42,18 GiB y permite autocompletado y generacion de funciones sin salida a la nube.
- Revision de codigo en pipelines de desarrollo: el modelo puede analizar diffs y sugerir correcciones ejecutandose en el propio equipo del desarrollador, lo que evita enviar codigo propietario a servicios externos.
- Generacion de tests unitarios: dado un modulo, el modelo produce casos de prueba; la ventana de contexto real no esta documentada, por lo que el tamano de modulo debe validarse empiricamente.
- Prototipado de agentes de codigo: con Basalt en modo `--rest` se expone una API REST local que permite integrar el modelo en flujos de agentes multi-paso.
- Educacion y experimentacion: sirve para estudiar el efecto de la cuantizacion PV-MACaQ frente a affine RTN comparando las SQNR por capa incluidas en el repo.
- Evaluacion de tecnicas de streaming de expertos: el checkpoint y su configuracion de Basalt permiten medir latencia y throughput de MoE con expulsion de expertos en hardware Apple.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, encaja en escenarios donde el codigo no puede salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de cuantizacion y de velocidad de inferencia:

| Metrica | Valor | Notas |
|---|---|---|
| SQNR media | 21,67 dB | Frente a 20,54 dB de affine RTN ingenua |
| Huella en disco | 42,18 GiB (45,29 GB) | 49 shards, 4,52 bpw |
| Decode SLO | 14,74 tok/s | Medido en el checkpoint hermano de 3 bits, Apple M4 Pro |
| Decode pico | 19,93 tok/s | Medido en el checkpoint hermano de 3 bits, Apple M4 Pro |

El throughput end-to-end del checkpoint de 4 bits en Macs de 64–96 GB no se ha medido de forma separada segun el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 42,18 GiB solo para los pesos; con cache de expertos de 6 GB y tier de RAM de 2 GB configurados en Basalt, se recomienda un Mac de 64 GB o superior.
- GPU recomendadas: Apple Silicon con memoria unificada de 64–96 GB (M-series Max/Ultra). No aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: si, en Macs de 64 GB o mas; no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: Basalt (`basalt serve --model ... --expert-streaming`), libreria MLX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 14,74 tok/s de decode SLO y 19,93 tok/s de pico medidos en el checkpoint hermano de 3 bits en un M4 Pro; el rendimiento del checkpoint de 4 bits no esta medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX | Clase 80B MoE | no disponible | MLX safetensors | Apache-2.0 | SQNR 21,67 dB, 42,18 GiB |
| goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX | Clase 80B MoE | no disponible | MLX safetensors | Apache-2.0 | Checkpoint hermano de 3 bits; unico con throughput medido (14,74 tok/s SLO, 19,93 tok/s pico en M4 Pro) |
| Qwen/Qwen3-Coder-Next | Clase 80B MoE | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar; no cabe en Macs consumer |

## Limitaciones y advertencias

- El estado de validacion declarado por el autor es solo estructural (62 archivos, 49 shards y `sqnr_report.md`); no se han publicado evaluaciones de calidad funcional del modelo cuantizado.
- El throughput end-to-end del checkpoint de 4 bits en Macs de 64–96 GB no esta medido; las cifras de velocidad proceden del checkpoint de 3 bits.
- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo base; la SQNR de 21,67 dB es una medida de fidelidad numerica, no de rendimiento en tareas.
- Riesgo de alucinacion en generacion de codigo: no hay datos publicados sobre tasas de error en este checkpoint.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base Qwen/Qwen3-Coder-Next.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El pipeline y los idiomas soportados no estan declarados en la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Checkpoint hermano de 3 bits: https://huggingface.co/goodmai/Qwen3-Coder-Next-PV-MACaQ-3bit-Affine-MLX
- Demo de Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-Coder-Next-PV-MACaQ-4bit-Affine-MLX&role=moe-stream&lang=en
