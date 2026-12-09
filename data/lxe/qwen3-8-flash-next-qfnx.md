# lxe/Qwen3.8-Flash-Next-qfnx

## Resumen

Qwen3.8-Flash-Next-qfnx es una distribucion cuantizada del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario lxe bajo el formato propietario `.qfnx` y el runtime qfnx. No se trata de un modelo nuevo ni de un fine-tune, sino de un empaquetado de pesos pre-cuantizados pensado para ejecutar el modelo base en hardware de consumo asimetrico (por ejemplo, dos RTX 3090 de 24 GiB mas 128 GB de RAM del sistema). El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura MoE.

El modelo base declara 177B parametros totales, desglosados en 125B correspondientes a un MoE de 512 expertos, 51,2B en una tabla PLE (N-gram de capa 1), una capa MTP (Multi-Token Prediction) y un ViT de 27 capas para vision. La cuantizacion reduce el backbone a unos 65 GB a 4,17 bits por peso, mantiene la tabla PLE en Q8_0 (51 GB) y conserva en BF16 los routers, indexers, hyper-connections y el ViT.

La relevancia de esta publicacion es practica: demuestra que un modelo de 177B parametros con vision, contexto de 131.072 tokens y decodificacion especulativa nativa puede servirse en GPUs de consumo mediante una combinacion de cuantizacion agresiva del backbone, offload de la tabla PLE a RAM y colocacion por capas guiada por un ranking de "caliente" de expertos. La licencia del modelo base es qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con PLE N-gram de capa 1, capa MTP y ViT de 27 capas |
| Parametros totales | 177B (125B MoE de 512 expertos + 51,2B PLE + capa MTP + ViT de 27 capas) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de servido con `--ctx 131072`) |
| Tipos de cuantizacion | Backbone a 4,17 bpw (Trellis-16, Hadamard-128, `k2=8/10` en expertos); densas y `lm_head` en Q8_0; PLE en Q8_0; routers, indexers, hyper-connections y ViT en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.qfnx` (packs propietarios del runtime qfnx); incluye `tokenizer.json`, `config.json` y `chat_template.jinja` oficiales |

## Arquitectura y entrenamiento

El modelo base combina un backbone transformer con mezcla de expertos (512 expertos enrutados) y una tabla PLE (N-gram de capa 1) de 51,2B parametros que actua como memoria de asociaciones token a token. Incorpora ademas una capa nativa de Multi-Token Prediction (MTP-4) que sirve como cabecera de borrador para decodificacion especulativa, y un Vision Transformer de 27 capas para entrada de imagen. Esta publicacion no entrena el modelo: solo cuantiza los pesos del modelo base.

La cuantizacion se calibro con Hessians exactos del profesor en BF16, lo que permite ajustar la asignacion de bits por capa y por experto. El pack incluye un `expert-rank.json` con el ranking de "caliente" de expertos calibrado para colocacion en tres niveles (GPU1, GPU0 y RAM) y un `draft_vocab_ids.json` con un vocabulario de borrador de 40.960 tokens que cubre el 99,938% de la masa del profesor. La tabla PLE se ejecuta desde RAM del sistema con 0 GB de VRAM, y el ViT se transmite de dos capas en dos capas desde RAM fijada. El repositorio incluye 49 secuencias de profesor en BF16 (21.115 tokens) para verificar la paridad con `qfnx eval`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (por defecto) y modo instruct sin razonamiento (`reasoning_effort="none"`).
- Entrada multimodal image-text-to-text mediante el ViT de 27 capas incluido en el pack.
- Decodificacion especulativa nativa con la cabecera MTP-4 (hasta 4 pasos configurados con `--spec mtp --mtp-steps 4`).
- Soporte de contexto largo de hasta 131.072 tokens con cache KV en Q8.
- Servido de APIs compatibles con OpenAI y Anthropic a traves del servidor qfnx, ademas de una WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Servido local de un modelo de 177B en dos GPUs de consumo: el pack esta disenado para dos RTX 3090 de 24 GiB mas 128 GB de RAM, lo que permite desplegar un modelo de gran escala sin infraestructura de centro de datos. El backbone de 65 GB se reparte entre las dos GPUs y la tabla PLE de 51 GB se ejecuta desde RAM.
- Asistente multimodal con imagenes: el ViT de 27 capas permite procesar entradas image-text-to-text para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados, transmitiendo las capas del ViT desde RAM fijada para no consumir VRAM adicional.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y cache KV en Q8, el modelo puede resumir o analizar contratos, informes o expedientes completos en una sola pasada, sin trocear el contenido.
- Generacion asistida con baja latencia: la cabecera MTP-4 con decodificacion especulativa (aceptacion de 89,16% en MTP-1 forzado por profesor) reduce el numero de pasos de decodificacion, util para chat interactivo o autocompletado en entornos con presupuesto de latencia ajustado.
- Despliegue de API interna compatible con OpenAI y Anthropic: el servidor qfnx expone ambos formatos de API en el puerto 8092, lo que facilita sustituir proveedores externos en aplicaciones existentes sin reescribir clientes.
- Evaluacion y verificacion de cuantizaciones: el repositorio incluye `teacher_eval_qfn.bin` con 49 secuencias de profesor y comandos `qfnx eval`, util para equipos que quieran validar la paridad de calidad de sus propios packs antes de ponerlos en produccion.
- Prototipado de agentes con razonamiento largo: el modo thinking por defecto y el contexto extendido permiten cadenas de razonamiento multi-paso, aunque el soporte explicito de tool calling no esta documentado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de paridad de cuantizacion frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KL@top-64 medio (cache KV Q8) | 0,007826 |
| KL agrupado (bucketed) | 0,007841 |
| Acuerdo Top-1 | 98,59% |
| Top-1 del profesor dentro del Top-5 | 99,98% |
| Perplejidad | 1,419 |
| Aceptacion MTP-1 forzada por profesor | 89,16% |
| Secuencias de evaluacion | 49 secuencias / 21.115 tokens |

## Requisitos de hardware

- VRAM estimada: el pack esta pensado para dos GPUs de 24 GiB (48 GiB totales). El backbone ocupa 65 GB, por lo que parte de el se coloca en RAM segun el ranking de expertos; la tabla PLE (51 GB) se ejecuta integramente desde RAM con 0 GB de VRAM.
- RAM del sistema: 128 GB recomendados, necesarios para alojar la tabla PLE de 51 GB, el ViT transmitido y el resto de estructuras.
- GPUs recomendadas: 2x RTX 3090 de 24 GiB (configuracion de referencia del autor). GPUs profesionales como A100 o H100 permitirian reducir el offload a RAM, pero no se documentan configuraciones especificas.
- Cabe en GPU de consumo: si, en el escenario de dos RTX 3090 con 128 GB de RAM. En una sola GPU de 24 GiB no cabe el backbone completo.
- Opciones de despliegue: exclusivamente el runtime qfnx (Rust, con feature `qfnx-server/cuda`), que expone APIs compatibles con OpenAI y Anthropic y una WebUI en el puerto 8092. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP-4 y la cache KV en Q8 estan orientadas a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-qfnx (este) | 177B totales (125B MoE + 51,2B PLE) | 131.072 | `.qfnx` (4,17 bpw backbone) | qwen-community-1.0 | Hugging Face, runtime qfnx |
| Qwen/Qwen3.8-Flash-Next (base) | 177B totales | no disponible | safetensors BF16 (presumiblemente) | qwen-community-1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otras cuantizaciones o modelos comparables de la misma familia y tamano en los datos proporcionados.

## Limitaciones y advertencias

- Dependencia total del runtime qfnx: los pesos en formato `.qfnx` no son compatibles con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y obliga a compilar el servidor en Rust con CUDA.
- Requisito de hardware especifico: la configuracion de referencia exige dos GPUs de 24 GiB y 128 GB de RAM; no se documenta el comportamiento con otras combinaciones.
- Calidad medida solo frente al profesor BF16: las metricas de paridad (KL, acuerdo Top-1) no indican el rendimiento absoluto del modelo en tareas, que no se ha publicado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de los modelos generativos de gran escala.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Tool calling y uso como agente: no documentados; conviene validarlos antes de disenar flujos que dependan de ellos.
- Licencia qwen-community-1.0: es una licencia de comunidad con posibles restricciones para uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- Fecha de publicacion futura (2026-12-09) y cero descargas: el pack no tiene validacion externa ni reportes de terceros.
- El repositorio ocupa 125,9 GB, lo que exige planificacion de almacenamiento y descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lxe/Qwen3.8-Flash-Next-qfnx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime qfnx: https://github.com/lxe/qfnx
