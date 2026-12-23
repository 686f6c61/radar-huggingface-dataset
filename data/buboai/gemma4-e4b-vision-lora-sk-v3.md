# BuboAI/gemma4-e4b-vision-lora-sk-v3

## Resumen

`BuboAI/gemma4-e4b-vision-lora-sk-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E4B-it`. No es un modelo completo, sino un conjunto de pesos de ajuste fino (rango 32, 516 tensores distribuidos en 42 capas, 139,6 MB) diseñado para ser intercambiable en tiempo de ejecución en runtimes MLX y CoreML sobre Apple Silicon.

El adaptador se entrenó sobre el dataset `BuboAI/bubo-vlm-sft-v3` con el objetivo de dotar al modelo base de capacidades específicas: tool calling con esquemas JSON de OpenAI, integración con Home Assistant (`hyb5`), citas RAG mediante la sección `# KNOWLEDGE`, concisión en modo voz y fluidez nativa en eslovaco (SK) e inglés (EN). El checkpoint publicado corresponde al paso 120 de entrenamiento, con una pérdida de evaluación de 1,2386.

Su relevancia radica en que demuestra un flujo de trabajo de adaptación de bajo coste (menos de 1 GB de artefactos) para modelos multimodales sobre hardware de consumo Apple, con compatibilidad con tres runtimes distintos (mlx-swift-lm, BuboCoreMLRunner y PEFT de Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer multimodal Gemma 4 E4B |
| Parametros totales | No disponible (adaptador de 139,6 MB en FP16; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Ingles y eslovaco (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors` + `adapter_config.json`); compatible con PEFT (`lora_adapter/`) y CoreML (`lora_pack`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (`r=32`), con `scale=1.0000` y `use_rslora=False`, compuesto por 516 tensores repartidos en 42 capas del modelo base `google/gemma-4-E4B-it`. El adaptador se distribuye en FP16 con un tamano de 139,6 MB y el repositorio completo ocupa 0,8 GB.

El ajuste fino se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro competencias: tool calling con esquemas JSON de OpenAI, integracion con Home Assistant mediante `hyb5`, generacion de citas RAG a partir de bloques `# KNOWLEDGE` y respuestas breves para modo voz. El checkpoint publicado corresponde al paso 120, con una perdida de evaluacion de 1,2386. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es la portabilidad del adaptador entre runtimes: el mismo fichero puede cargarse en `mlx-swift-lm` mediante `LoRAContainer`, en `BuboCoreMLRunner` como `lora_pack` sobre IOSurface de la Neural Engine, o en PEFT de Hugging Face desde la subcarpeta `lora_adapter/`.

## Capacidades

- Generacion de texto y vision sobre el modelo base Gemma 4 E4B (multimodal segun la denominacion del adaptador).
- Tool calling y function calling con esquemas JSON de OpenAI.
- Integracion con Home Assistant (`hyb5`).
- Generacion de citas RAG a partir de bloques `# KNOWLEDGE`.
- Modo voz con respuestas concisas.
- Multilinguee: ingles y eslovaco con fluidez nativa declarada.
- Compatible con agentes multi-paso (implicito en el soporte de tool calling y RAG).
- No se mencionan modo de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Asistente de domotica con Home Assistant: el adaptador incorpora el formato `hyb5` para invocar servicios y entidades, por lo que puede desplegarse en un dispositivo Apple Silicon local para controlar luces, climatizacion y sensores sin depender de la nube.
- Agente con tool calling en produccion: gracias al soporte de esquemas JSON de OpenAI, puede integrarse en pipelines que requieran invocar APIs externas de forma estructurada y verificable.
- Sistemas RAG con citas: la capacidad de generar citas a partir de bloques `# KNOWLEDGE` permite construir asistentes documentales que referencien la fuente exacta de cada afirmacion.
- Asistente de voz en dispositivo: el ajuste para modo voz y brevedad reduce la latencia percibida en interfaces habladas sobre macOS o iOS.
- Atencion al cliente en eslovaco e ingles: la fluidez nativa en ambos idiomas permite desplegar un chatbot bilinguee sin modelos adicionales.
- Prototipado rapido en Apple Silicon: el formato MLX y CoreML permite ejecutar el adaptador en portatiles y equipos de escritorio con Neural Engine, sin GPU dedicada.
- Evaluacion de tecnicas de adaptacion LoRA: como ejemplo reproducible de un adaptador de menos de 140 MB compatible con tres runtimes distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de evaluacion de 1,2386 en el paso 120.

## Requisitos de hardware

- El adaptador ocupa 139,6 MB en FP16, pero requiere cargar el modelo base `google/gemma-4-E4B-it` para la inferencia; la VRAM total depende del base, cuyo tamano no esta disponible en la informacion proporcionada.
- Disenado para Apple Silicon: MLX (`mlx-swift-lm`) y CoreML con Neural Engine (`BuboCoreMLRunner`).
- Compatible con PEFT de Hugging Face, lo que permite cargarlo en GPUs NVIDIA si se dispone del modelo base.
- No se proporcionan estimaciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/gemma4-e4b-vision-lora-sk-v3 | LoRA sobre Gemma 4 E4B | Adaptador 139,6 MB; base no disponible | No disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it | Modelo base multimodal | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| BuboAI/bubo-vlm-sft-v3 | Dataset SFT | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base `google/gemma-4-E4B-it` para funcionar.
- La model card solo declara soporte para ingles y eslovaco; el comportamiento en otros idiomas no esta verificado.
- No se han publicado evaluaciones independientes de sesgo, alucinacion o robustez.
- El checkpoint corresponde al paso 120 con perdida 1,2386; no se documenta si es el mejor global o solo el ultimo disponible.
- La licencia Apache 2.0 del adaptador no exime de cumplir los terminos del modelo base, que no se detallan en la informacion disponible.
- El despliegue esta orientado a runtimes Apple Silicon (MLX, CoreML); en otros entornos solo es viable via PEFT.
- No se documentan longitudes de contexto ni limites de tokens para las capacidades de RAG o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
