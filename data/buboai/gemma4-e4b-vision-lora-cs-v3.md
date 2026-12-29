# BuboAI/gemma4-e4b-vision-lora-cs-v3

## Resumen
`BuboAI/gemma4-e4b-vision-lora-cs-v3` es un adaptador LoRA en FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E4B-it` de Google. El adaptador esta pensado para ejecutarse de forma intercambiable en tiempo de ejecucion en dos runtimes: `mlx-swift-lm` (con `LoRAContainer`) y `BuboCoreMLRunner` sobre el Apple Neural Engine (ANE), ademas de ser compatible con la libreria `peft` de Hugging Face mediante la subcarpeta `lora_adapter/`.

El fine-tuning se realizo sobre el conjunto `BuboAI/bubo-vlm-sft-v3` y cubre cuatro areas concretas: tool calling con JSON-Schema de OpenAI, integracion con Home Assistant (`hyb5`), citas de RAG mediante la etiqueta `# KNOWLEDGE` y respuestas breves para modo voz. El adaptador pesa 139,6 MB (516 tensores distribuidos en 42 capas) con rango `r=32` y `scale=0.3900`, sin `use_rslora`. La mejor eval loss registrada es 1,1431 en el paso 550.

Su relevancia radica en que ofrece un ajuste bilingue castellano-ingles para despliegue local en Apple Silicon, orientado a agentes conversacionales y automatizacion de hogar, con un peso de adaptador pequeno que permite intercambio rapido en produccion sin recargar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base `google/gemma-4-E4B-it`) |
| Parametros totales | No disponible para el adaptador; 516 tensores en 42 capas (rango `r=32`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador); cuantizacion del modelo base no disponible |
| Idiomas soportados | CS (castellano) y EN (ingles), segun tags y model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapters.safetensors` + `adapter_config.json`); empaquetado CoreML ANE IOSurface (`lora_pack`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 (`scale=0.3900`, `use_rslora=False`) entrenado sobre el modelo base `google/gemma-4-E4B-it`. La model card indica que el fine-tuning se realizo sobre `BuboAI/bubo-vlm-sft-v3` y que se aplico un pulido de etapa 2 con DPO (`v3.7.1`), acompanado de RPO-NLL con `scale=0.467`, `eff_rank=14.34/32`. Tras el entrenamiento se registran 12/12 skills en Live-Swift (`41/41=100%`), 16/16 en herramientas OpenAI y 0/8 en eslovacos no vistos.

El adaptador tiene un tamano unificado de 139,6 MB con 516 tensores en 42 capas. El analisis SVD de la actualizacion (`dW`) indica salud multi-subespacio con `eff_rank=14.46/32`, `top1=38.3%` y `||dW||_F=0.3707`. La model card menciona una rama de rollback limpia de etapa 1 (`sft-v3.7-clean`, commit `a546fac8d0c9`). No se detallan el numero de tokens de entrenamiento, la composicion completa del dataset ni el esquema de RLHF.

## Capacidades
- Tool calling con JSON-Schema de OpenAI, verificado en 16/16 pruebas segun la model card.
- Integracion con Home Assistant (esquema `hyb5`) para automatizacion de hogar.
- Citas de RAG mediante la etiqueta `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Fluidez nativa en castellano (CS) e ingles (EN).
- Capacidades visuales heredadas del modelo base multimodal `gemma-4-E4B-it` (la model card no detalla evaluaciones especificas de vision).
- Despliegue intercambiable en tiempo de ejecucion en `mlx-swift-lm`, CoreML ANE (`BuboCoreMLRunner`) y `peft`.

## Casos de uso
- Agente de automatizacion del hogar: integrar el adaptador en un asistente que traduzca peticiones en lenguaje natural a acciones de Home Assistant, aprovechando el esquema `hyb5` y el tool calling.
- Asistente de voz local en Apple Silicon: respuestas breves en castellano o ingles para comandos por voz, ejecutables en el ANE con CoreML.
- Chatbot con RAG citado: uso de la etiqueta `# KNOWLEDGE` para generar respuestas con citas verificables en aplicaciones de documentacion interna.
- Tool calling en agentes multi-paso: encadenar llamadas a herramientas con JSON-Schema de OpenAI dentro de un orquestador en produccion.
- Clientes de escritorio y moviles en macOS/iOS: el peso del adaptador (139,6 MB) permite cargarlo e intercambiarlo sin recompilar el modelo base.
- Atendimiento bilingue castellano-ingles: respuestas consistentes para usuarios hispanohablantes sin mezclar regionalismos no deseados (0/8 eslovacos no vistos).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion registrados por el autor son internos:

| Metrica | Resultado |
|---|---|
| Eval loss (mejor, paso 550) | 1,1431 |
| Smoke eval post-entrenamiento | 9/9 probes |
| Live-Swift skills | 41/41 = 100% (12/12) |
| Herramientas OpenAI | 16/16 = 100% |
| Eslovacos no vistos | 0/8 |
| Salud SVD (rango efectivo) | 14,46/32 (`top1=38,3%`, `||dW||_F=0,3707`) |

## Requisitos de hardware
- El adaptador ocupa 139,6 MB en FP16; el requisito dominante es el modelo base `google/gemma-4-E4B-it` (parametros y VRAM exactos no disponibles en la informacion proporcionada).
- Disenado para Apple Silicon: ejecucion en GPU via MLX y en el Apple Neural Engine via CoreML (`lora_pack` IOSurface).
- No se especifican GPU NVIDIA (A100, H100, RTX 4090) ni requisitos CUDA; el adaptador es compatible con `peft`, lo que permitiria su carga en entornos GPU si el modelo base lo permite.
- Opciones de despliegue documentadas: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` y Hugging Face `peft` (`lora_adapter/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `BuboAI/gemma4-e4b-vision-lora-cs-v3` | Adaptador LoRA r=32 (139,6 MB) sobre `gemma-4-E4B-it` | No disponible | Apache-2.0 | Hugging Face (MLX/CoreML/peft) |
| `google/gemma-4-E4B-it` (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| `BuboAI/bubo-vlm-sft-v3` (dataset SFT del autor) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con adaptadores LoRA equivalentes de terceros.

## Limitaciones y advertencias
- El adaptador hereda los sesgos y limitaciones del modelo base `google/gemma-4-E4B-it`, no detallados en la informacion disponible.
- Riesgo de alucinacion no cuantificado; las citas `# KNOWLEDGE` reducen el riesgo en RAG, pero no lo eliminan.
- Longitud de contexto del modelo base no disponible; no se recomienda para tareas que exijan ventanas muy largas sin validar antes.
- El ajuste esta orientado a castellano e ingles; el rendimiento en otros idiomas no esta garantizado (0/8 eslovacos no vistos).
- Licencia Apache-2.0 declarada en el adaptador; las condiciones del modelo base `gemma-4-E4B-it` deben verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema limitado y soporte comunitario reducido.
- No se han publicado benchmarks estandar, por lo que la calidad comparada frente a otros adaptadores no es verificable.
- La inferencia esta optimizada para Apple Silicon; en otros entornos el rendimiento puede diferir.

## Enlaces
- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset SFT referenciado: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
