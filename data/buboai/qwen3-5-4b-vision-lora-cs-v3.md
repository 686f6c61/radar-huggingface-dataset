# BuboAI/qwen3.5-4b-vision-lora-cs-v3

## Resumen

`BuboAI/qwen3.5-4b-vision-lora-cs-v3` es un adaptador LoRA en precision FP16 desarrollado por BuboAI sobre el modelo base `Qwen/Qwen3.5-4B`. No se trata de un modelo completo, sino de un adaptador de bajo rango (`r=32`, `scale=1.0`, sin RsLoRA) entrenado para especializar el modelo base en llamadas a herramientas con esquema JSON de OpenAI, integracion con Home Assistant (`hyb5`), citas RAG mediante `# KNOWLEDGE` y respuestas concisas en modo voz, con fluidez nativa en checo (CS) e ingles (EN).

El adaptador se distribuye en formato unificado de 129,9 MB (496 tensores repartidos en 32 capas) y es compatible con tres runtimes distintos: `mlx-swift-lm` mediante `LoRAContainer`, `BuboCoreMLRunner` sobre Neural Engine de Apple Silicon, y `peft` de Hugging Face. Su relevancia actual radica en que permite intercambiar el adaptador en tiempo de ejecucion sobre el mismo modelo base, lo que facilita desplegar variantes especializadas en dispositivos Apple sin duplicar los pesos completos del modelo.

El checkpoint publicado corresponde al paso 60 de entrenamiento, marcado por el autor como `LIVE BEST`, con una perdida de evaluacion de 0,8594. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (bajo rango) sobre transformer Qwen3.5-4B; rango r=32, scale=1.0, use_rslora=False |
| Parametros totales | No disponible (adaptador de 129,9 MB en FP16, 496 tensores en 32 capas; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador); el modelo base admite las cuantizaciones propias de Qwen3.5-4B, no detalladas en la informacion disponible |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors` + `adapter_config.json`), con empaquetado CoreML `lora_pack` para ANE |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las 32 capas del modelo base `Qwen/Qwen3.5-4B`, con factor de escala 1.0 y sin la variante RsLoRA. Se entrenó sobre el conjunto `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro capacidades concretas: tool calling con esquema JSON de OpenAI, integracion con Home Assistant mediante el protocolo `hyb5`, generacion de citas RAG con la marca `# KNOWLEDGE` y respuestas breves para modo voz. El entrenamiento cubre ademas fluidez nativa en checo e ingles.

El checkpoint publicado corresponde al paso 60, con perdida de evaluacion de 0,8594. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es la portabilidad del adaptador entre tres runtimes (MLX, CoreML ANE y PEFT) manteniendo un unico fichero de pesos FP16 de 129,9 MB.

## Capacidades

- Llamadas a herramientas (tool calling / function calling) con esquema JSON de OpenAI.
- Integracion con Home Assistant mediante el protocolo `hyb5`.
- Generacion de citas RAG etiquetadas con `# KNOWLEDGE`.
- Modo voz con respuestas concisas.
- Conversacion multilingue en checo e ingles.
- Capacidad de vision heredada del modelo base Qwen3.5-4B (el identificador del adaptador incluye `vision`, aunque la model card no detalla tareas visuales especificas).
- Intercambio en tiempo de ejecucion del adaptador sobre el mismo modelo base.

## Casos de uso

- Asistente de domotica con Home Assistant: el adaptador esta entrenado especificamente para el protocolo `hyb5`, por lo que puede traducir peticiones en lenguaje natural a comandos de Home Assistant con llamadas a herramientas estructuradas.
- Agente RAG con trazabilidad de fuentes: la capacidad de emitir citas `# KNOWLEDGE` permite construir asistentes que documenten de que fragmento recuperado proviene cada afirmacion.
- Asistente de voz en dispositivos Apple: el empaquetado CoreML `lora_pack` para Neural Engine y el entrenamiento en brevedad de modo voz lo hacen adecuado para respuestas habladas de baja latencia en iPhone, iPad o Mac.
- Atencion al cliente en checo e ingles: la fluidez nativa en ambos idiomas permite desplegar un unico adaptador para mercados checo y angloparlante sin cambiar de modelo base.
- Integracion en pipelines con `peft`: al publicarse tambien como adaptador PEFT estandar, puede cargarse en entornos de servidor con Hugging Face Transformers para tareas de tool calling en backend.
- Prototipado rapido de variantes especializadas: al ser un adaptador de 129,9 MB intercambiable, permite alternar entre especializaciones sobre el mismo Qwen3.5-4B sin recargar los pesos completos, util en entornos de desarrollo con memoria limitada.
- Automatizacion de tareas del hogar por voz en local: combinando el runtime MLX/CoreML con el modelo base en el dispositivo, se puede ejecutar un asistente de domotica sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de evaluacion de 0,8594 en el paso 60 del entrenamiento.

## Requisitos de hardware

- El adaptador en si ocupa 129,9 MB en FP16; el requisito real de memoria lo determina el modelo base Qwen3.5-4B.
- VRAM estimada para el modelo base en FP16: aproximadamente 8-9 GB; en cuantizacion de 4 bits, del orden de 2,5-3 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el modelo base de 4B cabe en GPUs de consumo con 8 GB o mas en cuantizacion; el adaptador esta orientado a Apple Silicon mediante MLX y CoreML ANE.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` en ANE) y `peft` de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-lora-cs-v3 | Adaptador LoRA sobre 4B | No disponible | Eval loss 0,8594 (paso 60) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Adaptadores PEFT genericos sobre Qwen3.5-4B | Variable | Heredado del base | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `Qwen/Qwen3.5-4B` para funcionar.
- La especializacion en Home Assistant (`hyb5`), citas `# KNOWLEDGE` y modo voz puede degradar el rendimiento en tareas generales fuera de esos dominios.
- Solo se declaran checo e ingles como idiomas soportados; el rendimiento en otros idiomas no esta verificado.
- El checkpoint corresponde al paso 60 de entrenamiento; no se documenta si existen pasos posteriores ni curvas de evaluacion completas.
- Riesgo de alucinacion en las citas `# KNOWLEDGE`: no se documenta ningun mecanismo de verificacion de que la cita corresponda realmente a un fragmento recuperado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia publica de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del dataset `BuboAI/bubo-vlm-sft-v3`.
- No se detalla el comportamiento del adaptador bajo cuantizacion del modelo base; el adaptador esta en FP16 y la compatibilidad con bases cuantizadas no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: `BuboAI/bubo-vlm-sft-v3` (referenciado en la model card; no se proporciona URL directa)
