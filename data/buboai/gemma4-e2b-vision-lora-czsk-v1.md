# BuboAI/gemma4-e2b-vision-lora-czsk-v1

## Resumen

BuboAI/gemma4-e2b-vision-lora-czsk-v1 es un adaptador LoRA de precision FP16 desarrollado por BuboAI sobre el modelo base google/gemma-4-E2B-it. Se trata de un adaptador de rango 32 (r=32, scale=1.0000, use_rslora=False) orientado a mejorar las capacidades de vision, tool calling con JSON Schema de OpenAI, integracion con Home Assistant (hyb5), citas RAG mediante secciones # KNOWLEDGE, brevedad en modo voz y fluidez nativa en eslovaco (SK), checo (CS) e ingles (EN).

El adaptador se distribuye en formato safetensors y esta disenado para ejecutarse en entornos Apple Silicon a traves de mlx-swift-lm (LoRAContainer) y BuboCoreMLRunner (ANE IOSurface), ademas de ser compatible con Hugging Face peft. Su tamano unificado es de 96,7 MB distribuidos en 410 tensores y 35 capas, lo que lo hace ligero y apto para despliegues en dispositivo.

La relevancia actual del adaptador radica en que permite anadir capacidades especificas (tool calling estructurado, RAG con citas, multilingue SK/CS/EN y vision) sobre un modelo base pequeno (E2B) sin necesidad de reentrenar el modelo completo, facilitando su integracion en aplicaciones de asistente personal y domotica en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base google/gemma-4-E2B-it) |
| Parametros totales | No disponible (adaptador LoRA de 96,7 MB, r=32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador); cuantizacion del modelo base no disponible |
| Idiomas soportados | SK (eslovaco), CS (checo), EN (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json; subcarpeta lora_adapter/ para peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 (r=32, scale=1.0000, use_rslora=False) entrenado sobre el modelo base google/gemma-4-E2B-it. El adaptador consta de 410 tensores distribuidos en 35 capas, con un tamano unificado en FP16 de 96,7 MB. No se especifica en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, numero de capas totales, etc.) mas alla de su identificacion como gemma-4-E2B-it.

El entrenamiento se realizo sobre el dataset BuboAI/bubo-vlm-sft-v3, que incluye datos de tool calling con JSON Schema de OpenAI, integracion con Home Assistant (hyb5), citas RAG mediante secciones # KNOWLEDGE, brevedad en modo voz y fluidez nativa en eslovaco, checo e ingles. El mejor checkpoint se encuentra en el paso 50, con una eval loss de 1.4754. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y vision sobre el modelo base gemma-4-E2B-it.
- Tool calling estructurado con JSON Schema de OpenAI.
- Integracion con Home Assistant (formato hyb5).
- Citas RAG mediante secciones # KNOWLEDGE.
- Modo voz con respuestas breves.
- Capacidades multilingues nativas en eslovaco (SK), checo (CS) e ingles (EN).
- Ejecucion en Apple Silicon mediante mlx-swift-lm (LoRAContainer) y BuboCoreMLRunner (ANE IOSurface).
- Compatibilidad con Hugging Face peft mediante la subcarpeta lora_adapter/.

## Casos de uso

- Asistente de domotica con Home Assistant: el adaptador incorpora el formato hyb5 y tool calling estructurado, lo que permite controlar dispositivos y consultar estados mediante llamadas a funciones JSON Schema en un asistente local sobre Apple Silicon.
- Atencion al cliente multilingue en Europa Central: al soportar eslovaco, checo e ingles de forma nativa, el adaptador puede gestionar conversaciones en estos idiomas sin traduccion intermedia, reduciendo latencia y errores.
- Sistemas RAG con citas verificables: la capacidad de generar citas mediante secciones # KNOWLEDGE permite construir asistentes documentales que referencian las fuentes consultadas, util en entornos legales o tecnicos.
- Modo voz en dispositivos de consumo: la brevedad entrenada para modo voz reduce la longitud de las respuestas, lo que disminuye la latencia percibida en asistentes por voz ejecutados en Apple Silicon.
- Automatizacion de flujos con tool calling: el soporte de JSON Schema de OpenAI permite integrar el adaptador en pipelines de agentes que invocan APIs externas de forma estructurada.
- Procesamiento de imagenes con instrucciones: al ser un adaptador de vision sobre gemma-4-E2B-it, puede utilizarse para tareas de descripcion de imagenes o extraccion de informacion visual en aplicaciones locales de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la eval loss de 1.4754 en el paso 50.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base gemma-4-E2B-it y de su cuantizacion; el adaptador LoRA ocupa 96,7 MB en FP16).
- GPU recomendadas: Apple Silicon (mlx-swift-lm, BuboCoreMLRunner con ANE IOSurface). No se especifican GPU NVIDIA u otras.
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se dispone de datos para GPU NVIDIA de consumo.
- Opciones de despliegue: mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (ANE IOSurface), Hugging Face peft (subcarpeta lora_adapter/).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/gemma4-e2b-vision-lora-czsk-v1 | LoRA r=32 (96,7 MB) sobre gemma-4-E2B-it | No disponible | Eval loss 1.4754 (step 50) | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| BuboAI/bubo-vlm-sft-v3 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoria; los modelos listados son el base y el dataset de entrenamiento referenciados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un adaptador sobre un modelo base pequeno (E2B), el riesgo de alucinacion puede ser relevante en tareas complejas.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no esta documentada; los idiomas soportados se limitan a SK, CS y EN segun la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base google/gemma-4-E2B-it, que no se especifica en la informacion disponible.
- Caveats para produccion: el adaptador esta disenado para runtimes Apple Silicon (mlx-swift-lm, BuboCoreMLRunner); su uso en otros entornos requiere peft y verificacion de compatibilidad. El checkpoint marcado como "LIVE BEST @ STEP 50" sugiere que el entrenamiento puede no haber convergido completamente.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-czsk-v1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
