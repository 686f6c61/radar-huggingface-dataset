# BuboAI/gemma4-e4b-vision-lora-cs-v3

## Resumen

`BuboAI/gemma4-e4b-vision-lora-cs-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E4B-it`. El adaptador se ha entrenado con el dataset `BuboAI/bubo-vlm-sft-v3` para especializar al modelo base en tool calling con esquema JSON de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG mediante bloques `# KNOWLEDGE`, concisión en modo voz y fluidez nativa en checo e inglés. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que no es un modelo completo, sino un adaptador intercambiable en tiempo de ejecución (`r=32`, `scale=1.0000`, `use_rslora=False`) con 139,6 MB en FP16 y 516 tensores distribuidos en 42 capas. Está pensado para su uso en Apple Silicon a través de MLX (`mlx-swift-lm`), CoreML con aceleración ANE (`BuboCoreMLRunner`) y PEFT de Hugging Face, lo que permite aplicar el ajuste sin duplicar los pesos del modelo base. El autor lo marca como estado `FINAL COMPLETE`, con una eval loss mínima de 0,9260 en el paso 360 y 8 de 8 pruebas de smoke eval superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, escala 1.0000, `use_rslora=False`) sobre transformer multimodal `google/gemma-4-E4B-it` |
| Parametros totales | No disponible (adaptador de 139,6 MB en FP16, 516 tensores en 42 capas; tamano del modelo base no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador en precision completa); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors` y `adapter_config.json`; carpeta `lora_adapter/` para PEFT) |

## Arquitectura y entrenamiento

El adaptador mantiene la arquitectura del modelo base, que es un modelo multimodal de la familia Gemma 4 en variante E4B "instruct" (`google/gemma-4-E4B-it`), y añade deltas LoRA en 42 capas con rango 32 y escala 1.0, sin RSLoRA. Se distribuye como un único paquete FP16 de 139,6 MB y 516 tensores, compatible con tres runtimes: `mlx-swift-lm` mediante `LoRAContainer` (con `adapters.safetensors` y `adapter_config.json` en la raíz), `BuboCoreMLRunner` mediante un `lora_pack` en IOSurface para la Neural Engine, y PEFT de Hugging Face mediante la subcarpeta `lora_adapter/`.

El entrenamiento se ha realizado sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a tool calling con esquema JSON de OpenAI, casos `hyb5` de Home Assistant, citas de conocimiento recuperado en bloques `# KNOWLEDGE`, respuestas concisas para modo voz y fluidez en checo e inglés. No se especifica en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. La mejor eval loss registrada es de 0,9260 en el paso 360, y el autor reporta 8 de 8 pruebas superadas en el smoke eval posterior al entrenamiento.

## Capacidades

- Tool calling / function calling siguiendo esquema JSON de OpenAI.
- Integración con Home Assistant mediante el formato `hyb5`.
- Generación de respuestas con citas a contexto RAG en bloques `# KNOWLEDGE`.
- Modo voz con respuestas breves y directas.
- Conversación multilingüe limitada a checo e inglés según los tags del repositorio.
- Capacidades visuales heredadas del modelo base multimodal Gemma 4 E4B.
- Despliegue en Apple Silicon con MLX, CoreML ANE o PEFT estándar.
- Decodificación especulativa: no disponible.
- Modos especiales (thinking, audio, etc.): no disponibles más allá de la funcionalidad multimodal del modelo base.

## Casos de uso

- Automatización de hogar con Home Assistant: el adaptador está ajustado explícitamente en el formato `hyb5` para generar llamadas de servicio que Home Assistant puede ejecutar directamente, reduciendo la necesidad de post-procesar la salida del modelo.
- Asistentes de voz locales en Mac o dispositivos Apple Silicon: el modo voz entrenado produce respuestas breves y el adaptador corre sobre MLX o ANE, lo que permite inferencia local sin enviar audio o contexto a la nube.
- Agentes con function calling en pipelines de OpenAI: la conformidad con esquemas JSON permite integrar el modelo como nodo de un agente existente sin cambiar la capa de herramientas.
- Sistemas de preguntas y respuestas sobre documentación con RAG: la generación de citas en bloques `# KNOWLEDGE` facilita trazar qué fragmento recuperado sustenta cada respuesta en aplicaciones de soporte y documentación.
- Atención al cliente en checo e inglés: la fluidez entrenada en ambos idiomas permite un asistente multilingüe que use herramientas (consultas de pedido, tickets) y cite políticas internas de la base de conocimiento.
- Prototipado en Apple Silicon orientado a CoreML: el formato `lora_pack` permite empaquetar el adaptador en una aplicación iOS o macOS que aproveche la Neural Engine, algo poco común entre adaptadores LoRA públicos.
- Investigación en ajuste de modelos multimodales: el adaptador es intercambiable en runtime, útil para experimentos A/B sobre el mismo modelo base sin recargar pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una eval loss mínima de 0,9260 en el paso 360 y 8 de 8 pruebas superadas en el smoke eval posterior al entrenamiento.

| Metrica | Valor | Modelo |
|---|---|---|
| Eval loss (mejor) | 0,9260 (paso 360) | gemma4-e4b-vision-lora-cs-v3 |
| Smoke eval | 8/8 probes superados | gemma4-e4b-vision-lora-cs-v3 |
| MMLU | No disponible | - |
| HumanEval | No disponible | - |
| GSM8K | No disponible | - |

## Requisitos de hardware

- El adaptador LoRA ocupa 139,6 MB en FP16, pero la inferencia requiere cargar el modelo base `google/gemma-4-E4B-it` completo en memoria.
- VRAM/RAM del modelo base: no disponible en la información proporcionada.
- Plataformas objetivo declaradas: Apple Silicon, mediante MLX (`mlx-swift-lm`), CoreML con ANE (`BuboCoreMLRunner`) y PEFT de Hugging Face.
- GPU NVIDIA (A100, H100, RTX 4090) o AMD: no se documentan configuraciones recomendadas; el adaptador puede cargarse con PEFT en cualquier backend compatible con el modelo base, pero el rendimiento no está medido.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: `mlx-swift-lm` con `LoRAContainer`, `BuboCoreMLRunner` con `lora_pack`, PEFT de Hugging Face. vLLM, llama.cpp, Ollama o TGI no aparecen documentados para este adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BuboAI/gemma4-e4b-vision-lora-cs-v3 | Adaptador LoRA (r=32) | google/gemma-4-E4B-it | No disponible | Eval loss 0,9260; 8/8 smoke | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it | Modelo base multimodal | - | No disponible | No disponible | No disponible | No disponible |
| Otros adaptadores LoRA para modelos Gemma 4 | Adaptador LoRA | google/gemma-4-E4B-it | No disponible | No disponible | No disponible | No disponible |

No se dispone de benchmarks comparativos con otros adaptadores LoRA en la información proporcionada, por lo que no es posible establecer comparaciones cuantitativas de rendimiento frente a alternativas de la misma categoría. La ventaja diferencial documentada es la compatibilidad simultánea con MLX, CoreML ANE y PEFT, más el ajuste específico para checo e inglés y para tool calling con Home Assistant.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere descargar y cargar `google/gemma-4-E4B-it` y aplicar el LoRA correctamente con el runtime correspondiente; no funciona por sí solo.
- Idiomas documentados limitados a checo e inglés; el comportamiento en castellano u otros idiomas no está validado y probablemente herede el del modelo base.
- Longitud de contexto, cuantizaciones y configuración del modelo base no documentadas en el repositorio.
- Riesgo de alucinación en tool calling no cuantificado: solo se reportan 8 de 8 pruebas de smoke eval, insuficientes para garantizar fiabilidad en producción.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial está condicionado a la licencia del modelo base `google/gemma-4-E4B-it`, que no se detalla en el repositorio.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia comunitaria sobre estabilidad ni casos reales más allá del smoke eval del autor.
- No se documentan sesgos, evaluación de robustez ni limitaciones de seguridad.
- Compatibilidad con backends estándar de servidor (vLLM, TGI, Ollama) no está verificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento mencionado: `BuboAI/bubo-vlm-sft-v3` (enlace no disponible)
