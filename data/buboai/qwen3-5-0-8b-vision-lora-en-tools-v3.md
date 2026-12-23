# BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3

## Resumen

`BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `Qwen/Qwen3.5-0.8B`. No es un modelo completo, sino un conjunto de pesos de ajuste fino (rango 32, escala 1.0, sin RsLoRA) empaquetados en un repositorio de 0,4 GB que contiene 372 tensores distribuidos en 24 capas, con un tamaño efectivo de 43,3 MB en FP16.

El adaptador está orientado a tres casos concretos: llamada a herramientas mediante JSON Schema al estilo OpenAI, integración con Home Assistant (etiqueta `hyb5`) y respuestas con citas RAG bajo la convención `# KNOWLEDGE`, además de fluidez nativa en inglés y brevedad para modo voz. Se distribuye en formato compatible con MLX (`adapters.safetensors` y `adapter_config.json`), con empaquetado para CoreML ANE (IOSurface `lora_pack`) y con una subcarpeta `lora_adapter/` para PEFT de Hugging Face.

Su relevancia radica en el enfoque: adaptadores pequeños e intercambiables en tiempo de ejecución para Apple Silicon, que permiten especializar un modelo de 0,8B en tool calling y RAG sin duplicar el peso del modelo base. El autor lo marca como `FINAL COMPLETE`, con una pérdida de evaluación de 0,6247 en el paso 90 y 4 de 4 sondas superadas en la evaluación posterior al entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-0.8B); rango r=32, scale=1.0000, use_rslora=False |
| Parametros totales | No disponible (adaptador de 43,3 MB en FP16, 372 tensores en 24 capas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP16) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX: `adapters.safetensors` + `adapter_config.json`; PEFT: subcarpeta `lora_adapter/`; empaquetado CoreML ANE `lora_pack`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y escala 1.0 aplicado sobre las 24 capas del modelo base Qwen/Qwen3.5-0.8B, sin RsLoRA. El ajuste se realizó sobre el conjunto de datos `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro competencias: llamada a herramientas con esquemas JSON al estilo OpenAI, integración con Home Assistant (etiqueta `hyb5`), respuestas con citas RAG mediante la convención `# KNOWLEDGE` y brevedad propia de modo voz, junto con fluidez en inglés nativo.

El adaptador está diseñado para ser intercambiable en tiempo de ejecución en tres runtimes: `mlx-swift-lm` mediante `LoRAContainer`, `BuboCoreMLRunner` con el paquete `lora_pack` sobre IOSurface para la Neural Engine, y PEFT de Hugging Face. La pérdida de evaluación más baja registrada es 0,6247 en el paso 90, y la evaluación posterior al entrenamiento superó 4 de 4 sondas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3.5-0.8B.
- Llamada a herramientas y function calling mediante esquemas JSON al estilo OpenAI.
- Integración con Home Assistant (etiqueta `hyb5`).
- Respuestas con citas RAG bajo la convención `# KNOWLEDGE`.
- Modo voz con respuestas breves.
- Ejecución en Apple Silicon mediante MLX y CoreML ANE, con adaptadores intercambiables en tiempo de ejecución.
- Capacidades de visión: la etiqueta del repositorio incluye `vision` y el dataset de ajuste se denomina `bubo-vlm-sft-v3`, pero la model card no detalla el soporte multimodal del adaptador.
- Razonamiento multi-paso y capacidades de agente: no documentadas de forma explícita en la información disponible.

## Casos de uso

- Automatización del hogar con Home Assistant: el adaptador está ajustado específicamente con la etiqueta `hyb5` para emitir llamadas a herramientas compatibles con Home Assistant, de modo que un asistente local en Apple Silicon pueda encender luces, ajustar termostatos o consultar sensores mediante JSON Schema.
- Asistente RAG con citas: la convención `# KNOWLEDGE` permite que las respuestas incluyan referencias a los fragmentos recuperados, útil en bases de conocimiento internas donde se exige trazabilidad de la fuente.
- Modo voz en dispositivos Apple: la brevedad ajustada reduce la latencia percibida en asistentes hablados, y el empaquetado CoreML ANE permite ejecutar la inferencia en la Neural Engine sin depender de la GPU.
- Agentes de tool calling en local: al emitir JSON Schema al estilo OpenAI, el adaptador se puede conectar a frameworks de agentes que esperan ese formato, manteniendo la inferencia en el dispositivo.
- Aplicaciones macOS/iOS con MLX Swift: `mlx-swift-lm` con `LoRAContainer` permite cargar y cambiar adaptadores en tiempo de ejecución, útil para ofrecer perfiles especializados (hogar, RAG, voz) sobre un único modelo base.
- Prototipado de bajo coste: con 43,3 MB de adaptador y un modelo base de 0,8B, es viable iterar sobre ajustes específicos de dominio en equipos de desarrollo con Apple Silicon sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento: pérdida de evaluación de 0,6247 en el paso 90 y 4 de 4 sondas superadas en la evaluación posterior al entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 43,3 MB en FP16 y el modelo base Qwen3.5-0.8B añade su propio peso, no cuantificado en la información.
- GPU recomendadas: Apple Silicon (MLX y CoreML ANE son los runtimes declarados); no se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (ANE IOSurface) y PEFT de Hugging Face (`lora_adapter/`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para tool calling sobre modelos de menos de 1B) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `Qwen/Qwen3.5-0.8B` y aplicar el adaptador en un runtime compatible.
- El ajuste está orientado al inglés (etiqueta `en`); no hay evidencia de soporte multilingüe.
- El tamaño del modelo base (0,8B) limita la profundidad de razonamiento y aumenta el riesgo de alucinación en tareas complejas; no se han publicado evaluaciones que lo cuantifiquen.
- La model card no documenta sesgos conocidos ni restricciones específicas de uso comercial más allá de la licencia Apache 2.0.
- El repositorio registra 0 descargas y 0 likes, y no hay pipeline declarado; se trata de un artefacto recién publicado sin validación externa.
- El soporte de visión se sugiere por la etiqueta `vision` y el nombre del dataset `bubo-vlm-sft-v3`, pero no se detalla en la model card; conviene verificarlo antes de usarlo en producción.
- No se especifican la longitud de contexto ni los tipos de cuantización del adaptador, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
