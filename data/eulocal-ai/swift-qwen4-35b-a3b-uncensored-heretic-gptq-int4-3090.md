# EuLocal-Ai/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4-3090

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4-3090 es una cuantizacion GPTQ de 4 bits del checkpoint BF16 OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un fine-tune sin censura del modelo Swift-Qwen4-35B-A3B de ukisai, que a su vez deriva de Qwen/Qwen4-35B-A3B. La publica EuLocal-Ai con el objetivo explicito de hacer viable la inferencia de un modelo MoE de gran tamano en una unica GPU NVIDIA Ampere de 24 GB, en concreto la RTX 3090. El pipeline declarado es image-text-to-text, de modo que el modelo conserva capacidad multimodal de entrada imagen-texto.

La relevancia tecnica esta en el esquema de cuantizacion mixta: los expertos enrutados (40 capas) se cuantizan a INT4 asimetrico con grupo 128 sobre entradas rotadas con Hadamard, las partes densas (atencion, experto compartido, GDN, lm_head y embeddings) a INT8 por canal, y la tabla N-gram (PLE) de 20B a NVFP4 con offload a disco. Todo lo demas permanece en BF16. El resultado cabe en una RTX 3090 con vLLM parcheado para sm_86 y decodificacion especulativa DFlash2.

El modelo esta pensado para investigacion y despliegue local en hardware consumer de gama alta, no para produccion generalista. La model card lo declara explicitamente como modelo descensurado de uso exclusivamente investigador, pese a la licencia Apache-2.0 del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con atencion, experto compartido y capas GDN; tabla N-gram (PLE) de 20B |
| Parametros totales | 48.018.533.011 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible como valor nominal; la KV cache rtx_kv4 admite ~505.000 tokens y la fp8 ~265.000 tokens (pool total, no contexto por peticion) |
| Tipos de cuantizacion | GPTQ INT4 asimetrico grupo 128 (expertos enrutados), INT8 por canal (densas), NVFP4 (tabla N-gram), BF16 (resto) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, W4A16) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos (MoE) con 40 capas de expertos enrutados, un experto compartido, atencion densa y capas GDN, ademas de una tabla N-gram (PLE) de 20B parametros que actua como memoria de n-gramas consultada desde disco. Sobre el checkpoint BF16 original no se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset; solo se conoce la cadena de derivacion: Qwen4-35B-A3B de Qwen, fine-tune Swift de ukisai y posterior descensurado Heretic de OS-Software.

La innovacion principal de esta ficha es la cuantizacion, no el entrenamiento. Los expertos enrutados usan GPTQ asimetrico INT4 con grupo 128 aplicado sobre entradas rotadas con Hadamard, lo que reduce el error de cuantizacion en las proyecciones de los expertos. Las capas densas se mantienen en INT8 por canal para preservar calidad en atencion y lm_head. La tabla N-gram se guarda en NVFP4 (~11,5 GB) y se lee desde disco mediante `--engram-config {"disk_offload":true}`, sin coste de VRAM ni de RAM de host mas alla de los 11,5 GB fijados en pagina. El checkpoint incluye su propio tokenizer tiktoken y codificador de chat, y admite decodificacion especulativa con el drafter DFlash2 INT8 o con la cabeza MTP integrada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (se desactiva con `chat_template_kwargs: {"enable_thinking": false}`).
- Entrada multimodal imagen-texto segun el pipeline declarado (image-text-to-text).
- Tool calling y function calling mediante el parser nativo qwen4 (`--tool-call-parser qwen4`).
- Razonamiento multi-paso y uso como agente, con parser de razonamiento qwen4 (`--reasoning-parser qwen4`).
- Capacidades multilingues limitadas a ingles y japones segun la model card.
- Decodificacion especulativa integrada (DFlash2 INT8 o MTP) para acelerar la generacion.
- Comportamiento descensurado: el fine-tune Heretic elimina parte de los rechazos del modelo base, orientado a investigacion.

## Casos de uso

- Investigacion sobre descensurado y alineacion: permite estudiar el comportamiento de un modelo sin filtros de rechazo en un entorno controlado, comparandolo con el checkpoint BF16 original y con Qwen4-35B-A3B.
- Despliegue local en una RTX 3090: el objetivo declarado del checkpoint es servir un MoE de ~48B parametros totales en 24 GB de VRAM con vLLM y el runtime parcheado sm_86, sin necesidad de cluster.
- Evaluacion de cuantizacion GPTQ INT4 en MoE: sirve para medir la perdida de calidad frente al BF16 en tareas de razonamiento y codigo, gracias a la separacion entre expertos INT4 y capas densas INT8.
- Procesamiento de documentos largos en ingles o japones: el pool de KV cache rtx_kv4 (~505.000 tokens) permite sesiones de contexto muy extenso en una sola GPU, util para analisis de corpus o resumen de expedientes.
- Generacion de codigo asistida con tool calling: el parser qwen4 nativo permite integrar el modelo en flujos de agente que invocan funciones y ejecutan pasos encadenados.
- Prototipado de asistentes conversacionales multilingues en/ja: con 230-380 tok/s en flujo unico, es viable para demos interactivas y pruebas de concepto en local.
- Analisis de imagenes con texto (image-text-to-text): clasificacion, descripcion o extraccion de informacion de capturas y documentos escaneados en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son de inferencia: 230-380 tok/s en flujo unico en una RTX 3090 con TP1, KV cache rtx_kv4 y drafter DFlash2; sin los 13 parches sm86 el checkpoint carga pero se queda cerca de la linea base de ~120 tok/s.

## Requisitos de hardware

- VRAM: disenado para 24 GB (una RTX 3090). La tabla N-gram (11,5 GB) se lee de disco y no consume VRAM.
- RAM de host: ~32 GB, de los cuales 11,5 GB quedan fijados en pagina para la tabla N-gram.
- Disco: ~34 GB para el checkpoint y el drafter.
- GPU compatibles: RTX 3090, 3090 Ti, A5000 y 4090 (sm_86/Ada, 24 GB o mas). Ampere no tiene tensor cores FP8/FP4 nativos, por lo que la ruta rapida son los kernels INT4 (Marlin) e INT8.
- Despliegue: imagen `vllm/vllm-openai:qwen4` (base f247de72) mas los 13 parches sm86 del repositorio ChriZzn/Qwen4-35B-A3B-RTX3090; TP1 unicamente en este build.
- Multi-GPU: TP2/TP4 con DFlash2 no es fiable en este build por desincronizacion por rango en vLLM (issue #70528); para varias tarjetas se recomienda el build FP8 con la receta nightly de todiadiyatmo y MTP.
- Latencia y throughput: ~230-380 tok/s en flujo unico con DFlash2; ~120 tok/s sin los parches.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este checkpoint (GPTQ-INT4-3090) | 48,0B totales | no disponible (pool KV ~505k) | GPTQ INT4 + INT8 + NVFP4 | apache-2.0 | 1x RTX 3090 (24 GB) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | no disponible | no disponible | BF16 | apache-2.0 | multi-GPU / >80 GB |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | BF16 | no disponible | multi-GPU / >80 GB |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | no disponible | multi-GPU / >80 GB |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo descensurado: la model card lo marca como uso exclusivamente investigador; puede generar contenido inapropiado, ofensivo o inseguro y no debe desplegarse en produccion orientada a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factica, y la cuantizacion INT4 de los expertos puede degradar la calidad respecto al BF16.
- Idiomas limitados a ingles y japones; no se declara soporte de castellano.
- Licencia Apache-2.0 heredada del checkpoint base, pero la naturaleza descensurada puede entrar en conflicto con las politicas de uso de modelos derivados de Qwen; conviene revisar los terminos de la cadena completa antes de un uso comercial.
- Multi-GPU no fiable: TP2/TP4 con DFlash2 presenta desincronizacion en este build de vLLM.
- Dependencia de un runtime parcheado (13 parches sm86): sin ellos el rendimiento cae a ~120 tok/s y el soporte no es el de una imagen oficial de vLLM.
- La tabla N-gram requiere offload a disco y ~11,5 GB de RAM fijada; en sistemas con poca RAM o disco lento el rendimiento puede degradarse.
- Sin datos publicados de benchmarks: no es posible comparar su calidad con Qwen4-35B-A3B ni con alternativas de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/EuLocal-Ai/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4-3090
- Modelo base (BF16): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Fine-tune Swift original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizacion y runtime sm86: https://github.com/ChriZzn/Qwen4-35B-A3B-RTX3090
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta multi-GPU FP8 + MTP: https://github.com/todiadiyatmo/rtx-3090-vllm-recipe-qwen4
- Issue de vLLM sobre desincronizacion multi-rango: https://github.com/vllm-project/vllm/issues/70528
