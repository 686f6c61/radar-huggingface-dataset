# BuboAI/gemma4-e2b-vision-lora-sk-v3

## Resumen

`BuboAI/gemma4-e2b-vision-lora-sk-v3` es un adaptador LoRA en precision FP16 desarrollado por BuboAI sobre el modelo base `google/gemma-4-E2B-it`. El adaptador esta disenado para ser intercambiable en tiempo de ejecucion y compatible con varios runtimes: `mlx-swift-lm` (contenedor LoRA con `adapters.safetensors` y `adapter_config.json`), `BuboCoreMLRunner` (empaquetado LoRA sobre IOSurface para la Neural Engine de Apple) y PEFT de Hugging Face (subcarpeta `lora_adapter/`). El adaptador anade capacidades especificas orientadas a asistentes embebidos en Apple Silicon y entornos de hogar conectado.

El fine-tuning se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3` e incluye llamadas a herramientas con esquema JSON de estilo OpenAI, integracion con Home Assistant (`hyb5`), citas RAG mediante `# KNOWLEDGE` y un modo de voz orientado a respuestas breves. El adaptador ocupa 96,7 MB en FP16 (410 tensores distribuidos en 35 capas) con rango `r=32` y `scale=0.3800`.

La relevancia de esta publicacion radica en que es un adaptador de vision-lenguaje cuantizado en FP16, pensado para despliegue local en Apple Silicon (MLX y CoreML/ANE) con licencia Apache 2.0, lo que permite integrar un asistente multilingue con tool calling y RAG en aplicaciones nativas de macOS/iOS sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base Gemma 4 E2B) |
| Parametros totales | No disponible (adaptador LoRA: 96,7 MB en FP16, 410 tensores, 35 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16; cuantizacion del modelo base no especificada |
| Idiomas soportados | SK y EN (segun tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX y PEFT); empaquetado CoreML para ANE |

Otros parametros relevantes del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA (`r`) | 32 |
| Escala (`scale`) | 0,3800 |
| `use_rslora` | No |
| Mejor eval loss | 1,4369 (step 550) |
| Smoke eval post-entrenamiento | 8/9 sondas superadas |
| Salud de rango SVD | `HEALTHY_MULTI_SUBSPACE` (`eff_rank=12,88/32`, `top1=41,7%`, `||dW||_F=0,4434`) |
| Modelo base | `google/gemma-4-E2B-it` |
| Dataset de entrenamiento | `BuboAI/bubo-vlm-sft-v3` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 sobre el modelo base `google/gemma-4-E2B-it`, que es un transformer multimodal de la familia Gemma 4 en su variante E2B. El adaptador se distribuye en 410 tensores a lo largo de 35 capas, con un tamano total en FP16 de 96,7 MB. La configuracion de LoRA usa `r=32`, `scale=0,3800` y `use_rslora=False`, lo que indica que se aplica la formulacion estandar de LoRA (no la variante rank-stabilized).

El fine-tuning se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a tareas de asistente: llamadas a herramientas con JSON Schema estilo OpenAI, integracion con Home Assistant bajo la etiqueta `hyb5`, respuestas con citas a contexto recuperado via RAG (seccion `# KNOWLEDGE`) y un modo de voz con respuestas breves. Segun la model card, el mejor eval loss fue 1,4369 en el step 550 y el smoke eval post-entrenamiento supero 8 de 9 sondas. El analisis de salud de rango SVD indica `HEALTHY_MULTI_SUBSPACE` con un rango efectivo de 12,88 sobre 32 y un `top1` de 41,7%, lo que sugiere que el adaptador captura informacion distribuida en varios subespacios del espacio de pesos. No se han documentado detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto y vision: al derivar de `google/gemma-4-E2B-it`, hereda la capacidad multimodal (entrada de imagen y texto) del modelo base.
- Tool calling con esquema JSON: entrenado especificamente para llamadas a herramientas con JSON Schema de estilo OpenAI.
- Integracion con Home Assistant: soporte para el esquema `hyb5` empleado en el dataset de entrenamiento.
- RAG con citas: capacidad de generar respuestas ancladas a fragmentos recuperados bajo la seccion `# KNOWLEDGE`.
- Modo de voz: respuestas breves orientadas a interfaces conversacionales de voz.
- Multilingue: fluidez nativa en SK y EN segun la model card.
- Despliegue local: compatible con `mlx-swift-lm`, `BuboCoreMLRunner` (ANE) y PEFT de Hugging Face.

## Casos de uso

- Asistente de hogar conectado con Home Assistant: el adaptador ha sido entrenado especificamente con el esquema `hyb5`, por lo que puede interpretar ordenes del usuario, construir llamadas JSON a servicios de Home Assistant y devolver confirmaciones sin necesidad de ingenieria de prompt adicional.
- Chatbot local en macOS/iOS con respuestas RAG citadas: dado el soporte para `# KNOWLEDGE`, el modelo puede integrarse en un pipeline de recuperacion que pase fragmentos como contexto y devuelva respuestas con citas verificables, util en asistentes de documentacion interna.
- Asistente por voz en Apple Silicon: el modo de voz produce respuestas concisas, adecuado para reducir la latencia percibida en interfaces conversacionales que sintetizan audio y requieren turnos cortos.
- Agente ligero de automatizacion en cliente: con tool calling JSON y compatibilidad con MLX y CoreML, puede desplegarse en aplicaciones nativas que ejecutan acciones locales (calendario, notas, automatizaciones del sistema) sin enviar datos a la nube.
- Evaluacion de vision en dispositivos Apple: al ser un adaptador VLM sobre Gemma 4 E2B, permite prototipar tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos en local sobre GPU Apple o Neural Engine.
- Servicio de atencion en eslovaco e ingles: la fluidez en SK y EN hace viable un asistente bilingue para usuarios eslovacos y anglosajones en aplicaciones de soporte ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Eval loss (step 550) | 1,4369 |
| Smoke eval post-entrenamiento | 8/9 sondas superadas |
| Rango efectivo SVD | 12,88 / 32 (`top1=41,7%`) |
| Norma Frobenius de cambio de pesos | 0,4434 |

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (96,7 MB en FP16); el consumo dominante lo determina el modelo base `google/gemma-4-E2B-it`, del que no se especifican requisitos en la informacion proporcionada.
- GPU recomendadas: el adaptador declara compatibilidad con Apple Silicon (MLX y CoreML/ANE); no se indican requisitos para GPUs NVIDIA o AMD.
- Cabe en consumer GPU: si, en Apple Silicon; no se ha especificado para tarjetas de consumo NVIDIA/AMD.
- Opciones de despliegue: `mlx-swift-lm` (contenedor LoRA con `adapters.safetensors` y `adapter_config.json`), `BuboCoreMLRunner` (LoRA en IOSurface para Neural Engine) y PEFT de Hugging Face (subcarpeta `lora_adapter/`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay informacion proporcionada sobre modelos comparables en la categoria (adaptadores LoRA de VLM sobre Gemma 4 o asistentes locales con tool calling y RAG orientados a Apple Silicon). No disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/gemma4-e2b-vision-lora-sk-v3` | Adaptador 96,7 MB FP16 sobre `google/gemma-4-E2B-it` | No disponible | Eval loss 1,4369; 8/9 sondas | Apache 2.0 | Hugging Face (0 descargas) |
| `google/gemma-4-E2B-it` | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo base referenciado |
| Otras alternativas LoRA VLM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo recien publicado: 0 descargas y 0 likes en Hugging Face en el momento de la ficha, sin validacion de la comunidad.
- Solo se ha identificado el idioma de entrenamiento en SK y EN; no hay datos sobre cobertura en castellano u otros idiomas.
- La longitud de contexto del modelo base no se especifica; no se puede garantizar el comportamiento con entradas largas.
- El adaptador depende strictamente del modelo base `google/gemma-4-E2B-it`; cualquier cambio en el base puede romper la compatibilidad.
- El checkpoint reporta 8/9 sondas superadas en el smoke eval, lo que implica al menos una sonda fallida; las causas no se detallan.
- El adaptador esta empaquetado para MLX y CoreML; en PEFT no se detalla si existe alguna restriccion de version que afecte a la precision.
- Licencia Apache 2.0 declarada en el adaptador, pero la licencia del modelo base debe verificarse por separado antes de uso comercial.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); no es posible comparar rendimiento con otras alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-sk-v3
- Modelo base referenciado: google/gemma-4-E2B-it (no se proporciona URL directa en la informacion)
- Dataset de entrenamiento referenciado: BuboAI/bubo-vlm-sft-v3 (no se proporciona URL directa en la informacion)
- Repositorio `mlx-swift-lm` (referenciado por la model card): no disponible
- `BuboCoreMLRunner` (referenciado por la model card): no disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
