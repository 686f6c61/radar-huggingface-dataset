# AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit

## Resumen

Qwen4-35B-A3B-MLX-AD-4bit es una cuantizacion en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y convertido por AtomicChat, el equipo detras de la aplicacion Atomic Chat de ejecucion local de modelos. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de imagen y texto, pensado para ejecucion local en hardware Apple Silicon a traves del framework MLX.

La conversion aplica precision mixta: las proyecciones de expertos enrutados usan pesos afines de 4 bits con un grupo de 32 pesos, las tablas de embeddings n-gram usan 4 bits en grupos de 64, y el resto de modulos elegibles del modelo de lenguaje usan 8 bits en grupos de 64. El resultado es un checkpoint que ocupa 35,55 GB en disco repartidos en siete shards, con un promedio de 5,082 bits por parametro, e incluye el codificador visual completo en BF16 original.

Es relevante porque permite ejecutar un modelo MoE de 35B parametros con vision en equipos Apple Silicon sin renunciar al codificador visual original, manteniendo una fidelidad alta respecto al modelo BF16 de referencia segun la validacion del autor. El checkpoint incluye los 128 shards de embeddings n-gram y el tokenizer oficial de Qwen4 con compatibilidad Jinja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de vision |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin (expertos enrutados, grupo 32; embeddings n-gram, grupo 64), 8-bit (resto de modulos del LM, grupo 64); promedio 5,082 bits por parametro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,55 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts que combina un modelo de lenguaje con una torre de vision para entrada image-text-to-text. La model card de la conversion no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no esta incluida en la documentacion disponible de esta ficha.

La innovacion tecnica de esta version es la conversion a MLX con precision mixta. Las proyecciones de expertos enrutados se cuantizan a 4 bits con un scale y un offset por cada 32 pesos; las tablas de embeddings n-gram a 4 bits en grupos de 64; y el resto de modulos elegibles del LM a 8 bits en grupos de 64. El codificador visual conserva los 333 tensores originales en BF16. La implementacion upstream de MLX soporta prediccion multi-token nativa como drafter opcional separado, pero este checkpoint solo contiene el modelo de lenguaje base y su torre de vision, no el drafter.

La validacion reportada por el autor compara el checkpoint cuantizado con el BF16 original sobre un corpus neutral de evaluacion: coincide en la eleccion de token en el 90,38% de 6.144 posiciones, con KLD media de vocabulario completo de 0,07054 y KLD p99 de 0,74792. La prueba evaluo las ultimas 256 posiciones de 24 ventanas de 512 tokens equiespaciadas, con el mismo tokenizer, input IDs, backend MLX y GPU NVIDIA A100. Las pruebas de carga estricta, generacion de texto aritmetico y dos comprobaciones de color de imagen pasaron con mlx-vlm sobre CUDA; queda pendiente una ejecucion fisica en Apple Silicon Metal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta image-text-to-text (pipeline declarado).
- Razonamiento y generacion de codigo (heredados del modelo base Qwen4).
- Soporte de embeddings n-gram (128 shards incluidos en el checkpoint).
- Compatibilidad con el tokenizer oficial de Qwen4 con plantillas Jinja.
- Capacidad de prediccion multi-token nativa en la implementacion MLX upstream (drafter opcional no incluido en este checkpoint).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede describir imagenes y responder preguntas sobre ellas ejecutandose en Apple Silicon mediante mlx-vlm, sin enviar datos a la nube, gracias al codificador visual conservado en BF16.
- Analisis de capturas y documentos escaneados: al combinar vision y generacion de texto, permite extraer y resumir informacion de imagenes en flujos de trabajo offline donde la privacidad es critica.
- Prototipado de aplicaciones de chat con contexto largo: el checkpoint incluye los embeddings n-gram y el tokenizer Jinja oficial, lo que facilita integrarlo en la app Atomic Chat o en pipelines propios basados en MLX.
- Evaluacion de cuantizacion en investigacion: con las metricas de fidelidad publicadas (90,38% de coincidencia de token, KLD media 0,07054), sirve como referencia para estudiar el impacto de la cuantizacion mixta 4/8 bits en modelos MoE multimodales.
- Desarrollo de asistentes de accesibilidad: descripcion de imagenes en voz o texto para personas con discapacidad visual, ejecutandose localmente en un portatil Apple Silicon.
- Despliegue en entornos sin conectividad: al ocupar 35,55 GB y requerir solo MLX, puede distribuirse en equipos aislados para tareas de clasificacion y descripcion de imagenes.
- Generacion de codigo asistida en local: hereda las capacidades de codigo del modelo base Qwen4, util para autocompletado y explicacion de fragmentos en editores integrados con backend MLX.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan metricas de fidelidad de la cuantizacion frente al BF16:

| Metrica | Valor |
|---|---|
| Coincidencia de eleccion de token | 90,38% de 6.144 posiciones |
| KLD media (vocabulario completo) | 0,07054 |
| KLD p99 | 0,74792 |
| Bits medios por parametro | 5,082 |
| Tamano en disco | 35,55 GB (7 shards) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio necesario: 35,55 GB de pesos en disco; en memoria unificada de Apple Silicon se requiere al menos esa cantidad mas overhead del runtime MLX.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente); la validacion del autor se hizo sobre NVIDIA A100 con backend MLX-CUDA, aunque la ejecucion fisica en Metal esta pendiente de confirmar.
- Cabe en GPU de consumo: en Apple Silicon con 48 GB o 64 GB de memoria unificada si; en GPUs NVIDIA de consumo (RTX 4090 24 GB) no cabe en su totalidad.
- Opciones de despliegue: mlx-vlm (comando `mlx_vlm.generate`), libreria MLX 0.32.5 y transformers 5.17.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-AD-4bit (este) | 55,96B (MoE) | no disponible | 4/8-bit MLX, 5,082 bpw | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 55,96B (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ejecucion fisica en Apple Silicon Metal esta pendiente de validacion segun el propio autor; solo se ha probado con mlx-vlm sobre CUDA.
- La cuantizacion introduce divergencia respecto al BF16: 9,62% de posiciones con eleccion de token distinta y KLD p99 de 0,74792, lo que puede afectar a tareas sensibles a la precision.
- El drafter de prediccion multi-token no esta incluido; solo se distribuyen el modelo de lenguaje base y la torre de vision.
- No se documentan idiomas soportados ni capacidades multilingues especificas.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de sesgo para esta conversion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B y del tokenizer oficial.
- El checkpoint depende de versiones concretas de MLX (0.32.5), transformers (5.17.0) y un commit especifico de mlx-vlm, lo que puede generar problemas de compatibilidad con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint original (commit): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Documentacion del tokenizer: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README-tokenizer.md
- mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Corpus de evaluacion: https://huggingface.co/datasets/AtomicChat/calib-corpora/tree/7c6e80da63170ebabb3110800b377309240f79de/eval/neutral
- Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
