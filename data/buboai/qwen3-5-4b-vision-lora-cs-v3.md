# BuboAI/qwen3.5-4b-vision-lora-cs-v3

## Resumen

`BuboAI/qwen3.5-4b-vision-lora-cs-v3` es un adaptador LoRA de precision FP16 disenado para ser intercambiable en tiempo de ejecucion ("runtime-swappable") sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el usuario BuboAI y esta orientado a entornos Apple Silicon, con soporte para dos runtimes: `mlx-swift-lm` (mediante `LoRAContainer`) y `BuboCoreMLRunner` (con Neural Engine via IOSurface). Tambien expone el adaptador en formato compatible con la libreria `peft` de Hugging Face.

El adaptador se ha entrenado sobre el dataset `BuboAI/bubo-vlm-sft-v3` y cubre cuatro areas funcionales concretas: tool calling con JSON-Schema, integracion con Home Assistant (perfil `hyb5`), citas RAG bajo la convencion `# KNOWLEDGE` y modo voz con respuestas breves, ademas de fluidez nativa en checo (cs) e ingles (en). El repo pesa 0,4 GB y el adaptador unificado ocupa 129,9 MB repartidos en 496 tensores a lo largo de 32 capas.

Su relevancia ahora es practica: permite anadir capacidades de agente, vision y multilingue sobre un modelo de 4B sin reentrenar pesos base, con un adaptador de menos de 130 MB que puede cargarse dinamicamente segun la tarea. El punto de control final reportado alcanza una eval loss de 0,8424 en el paso 180, con 8/8 probes superados en el smoke eval posterior al entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-4B); rango r=32, scale=1,0000, `use_rslora=False` |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen/Qwen3.5-4B no publica desglose en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en FP16 sin cuantizar |
| Idiomas soportados | Checo (cs) e ingles (en) segun los tags del autor |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador MLX/CoreML en `adapters.safetensors`, carpeta `lora_adapter/` para peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre `Qwen/Qwen3.5-4B` con `scale=1.0000` y sin `rsLoRA`. Se divide en 496 tensores distribuidos en 32 capas del transformer base, lo que es coherente con un modelo de profundidad 32. El tamano unificado en FP16 es de 129,9 MB, un peso intrinsecamente pequeno que hace viable recargarlo en memoria para cambiar de perfil en tiempo de ejecucion sin reiniciar el proceso de inferencia.

El entrenamiento se ha realizado sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro tareas concretas: tool calling con validacion de esquema JSON, integracion Home Assistant con el perfil `hyb5`, citas de fuentes bajo la convencion `# KNOWLEDGE` (RAG) y modo voz con respuestas concisas. Se reporta una eval loss minima de 0,8424 en el paso 180 y un smoke eval posterior de 8/8 probes superados. No se detalla en la informacion disponible si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Tool calling con JSON-Schema de estilo OpenAI.
- Integracion con Home Assistant bajo el perfil `hyb5` (acciones de domotica).
- Citas RAG bajo el prefijo `# KNOWLEDGE` en las respuestas.
- Modo voz con respuestas breves (voice mode brevity).
- Fluidez nativa en checo (cs) e ingles (en).
- Capacidades de vision heredadas del modelo base `Qwen/Qwen3.5-4B` (indicadas en el tag "vision" del identificador).
- Intercambio en caliente del adaptador entre MLX y CoreML ANE.
- Compatibilidad con la libreria `peft` de Hugging Face para usar el adaptador desde Python.

## Casos de uso

- **Asistente domotico con Home Assistant:** el adaptador incorpora el perfil `hyb5`, lo que permite mapear comandos en lenguaje natural a acciones de Home Assistant sin ingenieria de prompts adicional. Se puede desplegar en un Mac mini con MLX para control local sin salida a la nube.
- **Agente con tool calling estructurado:** al venir entrenado con JSON-Schema de estilo OpenAI, encaja en pipelines de agentes que necesitan emitir llamadas a funciones validables. El bajo peso del adaptador permite cargarlo solo cuando la sesion requiere uso de herramientas.
- **RAG con citas verificables:** la convencion `# KNOWLEDGE` obliga al modelo a marcar los fragmentos recuperados, util en asistentes documentales donde se exige trazabilidad. Combinable con un retriever local sobre documentos en checo o ingles.
- **Interfaz de voz para dispositivos Apple:** el modo voz con respuestas breves esta optimizado para TTS en tiempo real. El adaptador CoreML ANE ejecuta en Neural Engine sin competir con la GPU del sistema.
- **Aplicaciones iOS/macOS con adaptadores conmutables:** al soportar `LoRAContainer` en `mlx-swift-lm`, una app puede cargar el adaptador de voz durante conversaciones habladas y descargarlo durante tareas de codigo, reduciendo el pico de memoria.
- **Soporte multilingue checo/ingles en producto:** para aplicaciones que sirven a usuarios en checo y en ingles, este adaptador anade fluidez en ambos idiomas sin requerir un modelo base especializado.
- **Vision en modelos base:** al heredar el tag "vision" de `Qwen/Qwen3.5-4B`, se puede emplear en tareas de descripcion de imagenes o lectura de capturas junto con tool calling para, por ejemplo, transcribir recibos y registrarlos via funcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la eval loss de 0,8424 (paso 180) y el smoke eval de 8/8 probes superados.

## Requisitos de hardware

- **VRAM para el adaptador:** 129,9 MB en FP16; despreciable frente al modelo base.
- **VRAM para el modelo base:** no disponible en la informacion; depende del `Qwen/Qwen3.5-4B` en precision completa o cuantizada.
- **GPU recomendadas:** no aplica en el sentido tradicional; el adaptador esta pensado para Apple Silicon via MLX y Neural Engine. En GPUs no Apple habria que usar la variante `lora_adapter/` con `peft` sobre PyTorch, pero no se documenta.
- **Consumer GPU / Apple Silicon:** disenado para ejecutarse en Apple Silicon con `mlx-swift-lm` o `BuboCoreMLRunner`; los requisitos de memoria dependen del modelo base.
- **Opciones de despliegue:** `mlx-swift-lm` con `LoRAContainer`, `BuboCoreMLRunner` (lora_pack sobre ANE IOSurface), y `peft` de Hugging Face en la carpeta `lora_adapter/`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-lora-cs-v3 | Adaptador LoRA FP16 sobre Qwen3.5-4B | No disponible | cs, en | apache-2.0 | safetensors (MLX/CoreML/peft) |
| Qwen/Qwen3.5-4B | Modelo base transformer de 4B | No disponible | No disponible | No disponible | safetensors |
| BuboAI/bubo-vlm-sft-v3 | Dataset SFT usado para entrenar el adaptador | No aplica | No disponible | No disponible | No aplica |

No se dispone de informacion suficiente para comparar con alternativas de terceros (mismo tamano o misma tarea) como adaptadores LoRA para tool calling en Apple Silicon.

## Limitaciones y advertencias

- **Idiomas limitados:** los tags solo declaran checo (cs) e ingles (en); el rendimiento en castellano o en otros idiomas no esta verificado.
- **Dependencia del modelo base:** el adaptador no es autonomo, requiere cargar `Qwen/Qwen3.5-4B`; cualquier limitacion del base (alucinaciones, sesgos) se hereda.
- **Formato especifico de runtime:** esta distribuido como MLX/CoreML/peft; no se documenta exportacion a GGUF ni a formatos usados por vLLM, llama.cpp u Ollama.
- **Dataset de entrenamiento cerrado:** el dataset `BuboAI/bubo-vlm-sft-v3` no va acompanado de desglose de composicion, numero de tokens ni procedimiento de evaluacion detallado, lo que dificulta auditar el origen de sesgos.
- **Metricas de evaluacion escasas:** evaluacion reportada como eval loss y 8/8 probes sin especificar las tareas; insuficiente para estimar rendimiento en produccion.
- **Zero downloads / zero likes en HF:** el repositorio es nuevo (creado 2026-12-23) y no hay evidencia de uso en comunidad.
- **Uso comercial:** la licencia apache-2.0 lo permite, pero conviene revisar si el dataset y el modelo base tienen condiciones adicionales no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SFT referenciado: `BuboAI/bubo-vlm-sft-v3`
