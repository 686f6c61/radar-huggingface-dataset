# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF es una cuantizacion GGUF de muy bajo bit (1-2 bits) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Harsha001. El modelo base es un transformer MoE (Mixture of Experts) de gran escala, con 646.558.342.704 parametros totales segun los metadatos del Hub. Esta version aplica poda de expertos (expert pruning) y abliteration para eliminar los rechazos, y esta disenada especificamente para ejecutarse en un AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion agresiva: se conservan solo los 312 de los 384 expertos por capa (en la variante principal), se cuantizan a 1-2 bits y se externaliza la tabla Engram (110,6 GB) a SSD, logrando que unos 97,3 GiB residan en memoria GPU. Incluye soporte de vision mediante un archivo mmproj y decodificacion especulativa con un drafter MTP propio (DStrix). El repositorio ocupa 342,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 646.558.342.704 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmIQ1_S, ROCmIQ2_XXS, IQ2_XXS_ROCMIQ, Q8_0_MXFP4, F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; tabla Engram separada en shard 2) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 384 expertos por capa. Esta cuantizacion aplica poda de expertos: la variante `IQ1_S_ROCMIQ-E312` conserva 312 de 384 expertos por capa, mientras que `IQ1_S_ROCMIQ-E331-DYN` conserva 331 de 384 (con ROCmIQ2_XXS en las primeras y ultimas 8 capas y ROCmIQ1_S en el resto). Los expertos se cuantizan a 1-2 bits mediante imatrix. La tabla Engram de 110,6 GB se mantiene en SSD y se lee bajo demanda, lo que reduce la huella en memoria.

La innovacion tecnica principal es la combinacion de poda de expertos, cuantizacion de muy bajo bit y externalizacion de la tabla Engram para caber en 128 GB de memoria unificada. Ademas, el repo incluye un drafter MTP (Multi-Token Prediction) llamado DStrix que permite decodificacion especulativa, generando aproximadamente 2,6 tokens por pasada del modelo principal en lugar de 1. Tambien incluye un archivo mmproj F16 para entrada de imagenes. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de codigo.
- Soporte de tool calling / function calling (evaluado con `glaive-function-calling-v2`).
- Razonamiento multi-paso y uso en agentes (los expertos se seleccionaron para trabajo de agente, codigo y chat general).
- Capacidad de vision: entrada de imagenes mediante el archivo `mmproj-DeepSeek-V4.1-Flash-1214-F16.gguf` (aproximadamente 1 GiB adicional).
- Decodificacion especulativa con drafter MTP integrado (DStrix), compatible con vision.
- Modelo "uncensored" (abliterated): se han eliminado los rechazos del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en una estacion de trabajo con Strix Halo de 128 GB, usando tool calling para integrarse en flujos de edicion y revision.
- Agentes autonomos de multiple paso: la poda de expertos se optimizo para trabajo de agente, por lo que es adecuado para tareas encadenadas con llamadas a herramientas en entornos con memoria limitada.
- Procesamiento de documentos con imagenes: la entrada de vision permite extraer informacion de capturas, diagramas o documentos escaneados en el mismo servidor que el modelo de texto.
- Chat conversacional sin filtros: al estar abliterated, se usa en escenarios donde se requiere respuesta sin rechazos (investigacion, redaccion creativa), con las advertencias de seguridad correspondientes.
- Despliegue en hardware AMD consumer/workstation: es una de las pocas opciones de un modelo MoE de ~646B en un equipo con 128 GB de memoria unificada, gracias a la externalizacion de la tabla Engram a SSD.
- Evaluacion e investigacion de tecnicas de cuantizacion extrema: el repo documenta comparativas de perplejidad frente a otras builds de 1 bit, util para estudiar el impacto de la poda de expertos.
- Inferencia con decodificacion especulativa: el drafter DStrix acelera la generacion (aproximadamente 2,6 tokens por pasada) en escenarios de generacion larga.

## Benchmarks y rendimiento

Perplejidad medida en CPU el 16 y 17 de diciembre de 2026 (menor es mejor):

| Build | Modelo en memoria | Tool calls y codigo | Wikipedia |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 (este repo) | 97,3 GiB | 1,81 ± 0,02 | 3,64 ± 0,04 |
| AtomicChat Uncensored GSQ-RCO IQ1_M | 112,6 GiB | 1,83 ± 0,02 | 3,37 ± 0,04 |
| Unsloth UD-IQ1_S | 114,0 GiB | 1,86 ± 0,02 | 3,22 ± 0,04 |

Segun el autor, en tool calls y codigo las diferencias estan dentro del margen de error (empate), mientras que en texto de Wikipedia las otras builds son mejores porque conservan los 384 expertos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La velocidad en GPU no se ha medido todavia; las pruebas se realizaron en CPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 97,3 GiB para el modelo en memoria (sin contar contexto, tabla Engram ni drafter).
- Tabla Engram: 110,6 GB en SSD, leida bajo demanda.
- Vision (mmproj): aproximadamente 1 GiB adicional.
- Drafter MTP: 3,7 GiB (IQ2_XXS_ROCMIQ, 4,0 GB) o 7,4 GiB (Q8_0_MXFP4, 7,9 GB).
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. No se ha ejecutado todavia en GPU Strix Halo; solo se ha probado en CPU.
- Cabe en consumer GPU: no en GPUs consumer convencionales (requiere 128 GB de memoria unificada); si en Strix Halo.
- Opciones de despliegue: runtime GGUF compatible con ROCm (comandos con `-lm dio -lzm on`); no se especifican vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible (no medidos en GPU).

## Comparativa con modelos similares

| Build | Modelo en memoria | Expertos conservados | Rechazos eliminados |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 (este repo) | 97,3 GiB | 312 de 384 | si |
| Maya-XS | 108,8 GiB | 384 de 384 | no |
| capyctl Spark-110G-v2 | 110,4 GiB | 384 de 384 | no |
| AtomicChat Uncensored GSQ-RCO IQ1_M | 112,6 GiB | 384 de 384 | si |
| Unsloth UD-IQ1_S | 114,0 GiB | 384 de 384 | no |
| osmos-evo-s | 116,1 GiB | 384 de 384 | no |

Todas son cuantizaciones de 1 bit del mismo modelo base (DeepSeek-V4.1-Flash-1214). La ventaja de este repo es el menor uso de memoria (11 a 19 GiB menos), a costa de peor perplejidad en conocimiento factual amplio (Wikipedia).

## Limitaciones y advertencias

- La poda de expertos reduce el conocimiento factual amplio: la perplejidad en Wikipedia es peor que en builds que conservan los 384 expertos.
- Al ser un modelo abliterated (uncensored), puede generar contenido sensible o inapropiado sin rechazos; requiere salvaguardas externas en produccion.
- La cuantizacion a 1-2 bits degrada la calidad frente al modelo base completo.
- La velocidad en GPU Strix Halo no se ha medido; solo hay pruebas en CPU.
- La tabla Engram de 110,6 GB debe residir en SSD y leerse bajo demanda, lo que introduce dependencia de la velocidad del almacenamiento.
- El comando de arranque antiguo (`-lm mmap`) podia llenar la RAM y provocar cierres; se recomienda `-lm dio -lzm on`.
- No hay datos sobre idiomas soportados ni longitud de contexto.
- Licencia MIT: permite uso comercial, pero el modelo base y las tecnicas de abliteration pueden tener implicaciones legales y eticas que el usuario debe evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Build anterior (1017): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF
- Discusiones del repo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF/discussions
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en metadatos; no se proporciona URL directa)
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649 (no se proporcionan URLs directas)
