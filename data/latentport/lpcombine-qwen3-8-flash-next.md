# latentport/LPCombine-Qwen3.8-Flash-Next

## Resumen

LPCombine-Qwen3.8-Flash-Next es un paquete de runtime y pesos auxiliares publicado por latentport (creado por Simon P. Villani) bajo licencia Apache-2.0, construido sobre el modelo base Qwen/Qwen3.8-Flash-Next. No es un modelo generativo nuevo en sentido estricto: implementa la operacion LPCombine, que fusiona dos contextos capturados de forma independiente (uno izquierdo y otro derecho) en un unico estado reanudable, anadiendo el contexto derecho a la cache kv del contexto izquierdo en ese orden.

La relevancia practica esta en la gestion de contexto y la reutilizacion de la cache kv: con LatentPort 0.4.11, los snapshots nuevos almacenan activaciones de embedding de entrada, lo que permite que la combinacion cache-only recupere el contexto derecho mediante emparejamiento de activaciones contra la tabla de embeddings del modelo activo, y reproduzca el contexto sin necesidad de los metadatos de token originales.

El artefacto publicado pesa practicamente 0 GB (0.0 GB de repo) y contiene el readout FP32 en `model.safetensors`, con 1.640.960 parametros segun los metadatos del Hub; los pesos pesados siguen residiendo en el checkpoint base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base transformer; el paquete LPCombine anade un readout FP32 sobre el modelo base) |
| Parametros totales | 1.640.960 parametros en los pesos publicados (metadatos Hub); tamano del repo 0.0 GB |
| Parametros activos | No disponible (no se indica si el modelo base es MoE; la model card menciona proyecciones de expertos enrutados en el runtime NF4) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NF4 y GGUF (compatibilidad declarada en los tags y la tabla de compatibilidad del autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (los pesos del modelo base quedan sujetos a sus terminos upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete se ejecuta mediante la libreria propietaria `latentport` (requiere version 0.4.11 o superior) y opera sobre el checkpoint base Qwen/Qwen3.8-Flash-Next. Su mecanismo central, LPCombine, combina dos estados de contexto capturados por separado: el estado derecho se anexa a la cache izquierda preservando el orden. Con la version 0.4.11, los snapshots guardan activaciones de embedding de entrada, y la combinacion cache-only empareja esas activaciones con la tabla de embeddings del modelo activo para recuperar y reproducir el contexto derecho. La captura con `model.live()` permite omitir los tokens de replay retenidos.

El unico componente entrenado explicitamente en este repositorio es el readout FP32, ajustado sobre 24.576 tokens sinteticos frente al modelo BF16 fijado, y almacenado en `model.safetensors`. El `config.json` registra los pines de perfil y checkpoint, incluida la revision base de Qwen. Para GGUF, el runtime instala por defecto la distribucion CPU de llama.cpp b12503 y permite descargar capas a CUDA mediante `NativeOptions(library=..., gpu_layers=...)`; el checkpoint GGUF Q2_K fijado es el usado en la validacion en GPU.

## Capacidades

- Fusion de dos contextos independientes en un unico estado reanudable, con el contexto derecho anexado al izquierdo en orden.
- Recuperacion de tokens del contexto derecho mediante emparejamiento de activaciones de embedding con la tabla de embeddings del modelo activo (cache-only combine).
- Captura de snapshots con `model.live()` para omitir tokens de replay retenidos y con `model.live(retain_replay=True)` para conservar estados residentes.
- Decodificacion cache-only selectiva con `method="cache"` en los tres backends (BF16, NF4, GGUF).
- Combinacion dentro de una sesion activa mediante `session.combine(right)`.
- Combinacion de estados guardados desde linea de comandos con `latentport combine LEFT RIGHT OUTPUT --method cache`.
- Persistencia y recarga de snapshots, verificada en BF16, NF4 y GGUF.
- Soporte de tres backends de cuantizacion: BF16 nativo, NF4 y GGUF (con shards multiples).
- Descarga opcional de capas GGUF a CUDA mediante llama.cpp b12503.
- Capacidades generativas heredadas del modelo base Qwen3.8-Flash-Next (no detalladas en la informacion proporcionada).

## Casos de uso

- Gestion de contexto en agentes de multiples sesiones: un agente puede capturar por separado el contexto de dos ramas de trabajo (por ejemplo, dos hilos de conversacion o dos documentos) y combinarlos en un estado reanudable sin reprocesar ambos prefijos, gracias a la cache-only combine con recuperacion de embeddings.
- Reutilizacion de cache kv en produccion: en pipelines con prompts compartidos, capturar una vez el contexto izquierdo y combinar distintos contextos derechos evita recalcular el prefijo comun, reduciendo el coste de prefill.
- Recuperacion de contexto sin metadatos de token: la combinacion cache-only permite reproducir el contexto derecho aunque se hayan eliminado sus metadatos de token y texto, util en flujos donde los snapshots se almacenan sin trazabilidad de tokens.
- Inferencia con restricciones de memoria: el runtime NF4 empaqueta las proyecciones de expertos enrutados bajo demanda y cachea los pesos activos, lo que permite ejecutar el modelo base en GPUs con menos VRAM que BF16.
- Despliegue hibrido CPU/CUDA con GGUF: con llama.cpp b12503 y `gpu_layers` configurable se puede descargar solo un subconjunto de capas a la GPU, adecuado para entornos con una sola GPU consumer y checkpoints Q2_K.
- Evaluacion y depuracion de prompts en dos mitades: la validacion del autor dividio prompts de HumanEval y GSM8K entre dos estados y comparo contra un prefill nativo completo, util para verificar que la combinacion reproduce la salida del prefill unico.
- Orquestacion de tareas con separadores personalizados: el autor recomienda insertar el separador deseado antes de la captura, lo que permite construir estados combinados con delimitadores explicitos entre contextos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion es de fidelidad de la operacion LPCombine frente al prefill nativo:

| Prueba | Backend | Resultado |
|---|---|---|
| Coincidencia de siguiente token greedy vs. append nativo | BF16 | 2 de 2 ensayos |
| Coincidencia de logits de siguiente token vs. nativo | NF4 | 1 de 1 ensayos |
| Coincidencia de logits de siguiente token vs. nativo | GGUF | 2 de 2 ensayos |
| Guardado y carga de snapshot | BF16, NF4, GGUF | Superado en todos los backends |
| Completions greedy nativas con split de prompts HumanEval/GSM8K | BF16 | 2 de 2 coincidencias; puntuacion 2/2 con `combine()` y 2/2 con prefill nativo |

El archivo `cache-only-validation.json` registra la recuperacion exacta y los logits nativos tras restaurar un snapshot derecho sin metadatos de token ni texto; `runtime-validation.json` recoge los recuentos de tokens por ensayo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Depende del checkpoint base Qwen3.8-Flash-Next en el backend elegido; el paquete LPCombine anade solo 1.640.960 parametros (readout FP32, tamano de repo 0.0 GB), por lo que su huella adicional es despreciable frente al modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada. La validacion en GPU del autor uso el checkpoint GGUF Q2_K fijado de Qwen3.8-Flash-Next.
- GPU consumer: no se confirma compatibilidad concreta; la opcion GGUF con `gpu_layers` y el backend NF4 estan pensados para reducir el requisito de VRAM del modelo base.
- Opciones de despliegue: libreria `latentport` (pip install `"latentport[bf16]"`, o extras `nf4` y `gguf`), con llama.cpp b12503 integrado para GGUF (distribucion CPU por defecto, biblioteca CUDA opcional) y CLI `latentport combine`. No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conocen los recuentos de tokens por ensayo en `runtime-validation.json`.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (operaciones de combinacion de estado y reutilizacion de cache kv). Las unicas referencias son el modelo base Qwen/Qwen3.8-Flash-Next (del que este paquete depende) y el checkpoint GGUF Q2_K del mismo, sobre el que se validan los backends.

## Limitaciones y advertencias

- La operacion reproduce el contexto derecho: cada activacion almacenada debe mapear a un token unico en el checkpoint activo, por lo que tokens duplicados o no presentes en la tabla de embeddings pueden impedir la recuperacion.
- Los snapshots capturados con versiones anteriores a LatentPort 0.4.11 no incluyen la cache de embeddings y deben recapturarse para usar la combinacion cache-only.
- Requiere el mismo modelo, pesos, tokenizador, backend y politica de posiciones en ambos estados de entrada; mezclar configuraciones invalida la combinacion.
- Hay que insertar cualquier separador deseado antes de la captura; no se anade automaticamente entre contextos.
- En GGUF, todos los shards de un checkpoint dividido deben mantenerse juntos.
- El runtime instala llama.cpp b12503 en CPU en el primer uso; la descarga a CUDA exige proporcionar la biblioteca CUDA de b12503 y el numero de capas manualmente.
- Los pesos del modelo base Qwen quedan sujetos a sus terminos upstream, que no se detallan; la licencia Apache-2.0 de LPCombine no exime de cumplirlos.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion propia del modelo base en la documentacion disponible; deben consultarse las fichas de Qwen.
- La evidencia experimental es muy reducida (entre 1 y 2 ensayos por backend), por lo que la equivalencia con el append nativo no esta establecida estadisticamente.
- El repositorio tiene 87 descargas y 0 likes, sin pipeline declarado: ecosistema de uso muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Revision base fijada: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/812d96e10a0dd82b69d749e68693698cf6c36daa
- Checkpoint GGUF Q2_K usado en validacion: https://huggingface.co/ggml-org/Qwen3.8-Flash-Next-GGUF/tree/a3e717e66206086bffa2be26abbbf22e84e93f36
- Sitio del autor: https://latentport.com
- Repositorio: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- llama.cpp b12503: https://github.com/ggml-org/llama.cpp/releases/tag/b12503
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
