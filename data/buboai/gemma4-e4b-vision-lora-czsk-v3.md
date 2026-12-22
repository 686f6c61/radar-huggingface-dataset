# BuboAI/gemma4-e4b-vision-lora-czsk-v3

## Resumen

`BuboAI/gemma4-e4b-vision-lora-czsk-v3` es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base `google/gemma-4-E4B-it`. No es un modelo independiente, sino un conjunto de pesos de ajuste fino (rango 32, sin RsLoRA) que se aplica en tiempo de ejecución sobre el modelo de Google para especializarlo en tareas concretas: tool calling con JSON Schema de OpenAI, integración con Home Assistant (`hyb5`), citas RAG mediante secciones `# KNOWLEDGE`, respuestas breves para modo voz y fluidez nativa en eslovaco, checo e inglés.

El adaptador se distribuye empaquetado para dos runtimes de Apple Silicon: `mlx-swift-lm` (formato MLX con `adapters.safetensors` y `adapter_config.json`) y `BuboCoreMLRunner` (paquete `lora_pack` sobre IOSurface para la Neural Engine), además de una carpeta `lora_adapter/` compatible con PEFT de Hugging Face. El checkpoint marcado como mejor es el paso 100, con una pérdida de evaluación de 1.1261 y un tamaño unificado de 139,6 MB repartidos en 516 tensores y 42 capas.

Su relevancia radica en que permite adaptar un modelo multimodal de Google a dominios específicos (asistente de hogar, RAG con citas, voz) sin duplicar los pesos base, y en que está optimizado para ejecutarse localmente en hardware Apple Silicon tanto vía MLX como vía CoreML/ANE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (modelo base `google/gemma-4-E4B-it`) |
| Parámetros totales | No disponible (adaptador de 139,6 MB en FP16; parámetros del base no disponibles) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en FP16) |
| Idiomas soportados | Eslovaco (sk), checo (cs), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX `adapters.safetensors`, PEFT `lora_adapter/`), CoreML `lora_pack` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango `r=32` con `scale=1.0000` y `use_rslora=False`, aplicado en FP16 sobre el modelo base `google/gemma-4-E4B-it`. El paquete unificado contiene 516 tensores distribuidos en 42 capas y ocupa 139,6 MB. Al ser un adaptador, la arquitectura subyacente (transformer multimodal con visión) corresponde íntegramente al modelo base de Google, cuyos detalles de atención, número de capas totales y dimensión oculta no se especifican en la información disponible.

El ajuste fino se realizó sobre el conjunto de datos `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro capacidades: tool calling con JSON Schema de OpenAI, integración con Home Assistant bajo el esquema `hyb5`, citas RAG mediante bloques `# KNOWLEDGE` y concisión para modo voz. El mejor checkpoint registrado es el paso 100, con una pérdida de evaluación de 1.1261. No se detallan el número total de pasos, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del empaquetado dual MLX/CoreML.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base `google/gemma-4-E4B-it` (incluye visión, según el nombre del adaptador y la referencia a `bubo-vlm-sft-v3`).
- Tool calling y function calling con JSON Schema de OpenAI.
- Integración con Home Assistant mediante el esquema `hyb5`.
- Respuestas con citas RAG a partir de secciones `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Multilingüismo nativo en eslovaco, checo e inglés.
- Ejecución local en Apple Silicon vía `mlx-swift-lm` y `BuboCoreMLRunner` (Neural Engine).
- Compatibilidad con el ecosistema PEFT de Hugging Face.

## Casos de uso

- Asistente de hogar local: el adaptador está entrenado específicamente para Home Assistant con el esquema `hyb5`, por lo que puede interpretar comandos en eslovaco, checo o inglés y traducirlos a llamadas de servicio del hogar ejecutándose en un Mac con Apple Silicon.
- Atención al cliente con citas verificables: el soporte de bloques `# KNOWLEDGE` permite que el modelo produzca respuestas con citas explícitas a la documentación inyectada, útil en soporte técnico donde se requiere trazabilidad.
- Agente de voz para dispositivos Apple: la optimización para modo voz (respuestas breves) y la ejecución en CoreML/ANE lo hacen adecuado para asistentes de voz en iOS/macOS con baja latencia y sin conexión.
- Automatización con tool calling en pipelines: el formato JSON Schema de OpenAI permite integrarlo en flujos de agentes que invocan APIs externas, con validación estructurada de argumentos.
- Procesamiento documental multimodal en checo y eslovaco: al combinar visión del base con fluidez en estos idiomas, puede extraer información de facturas, formularios o capturas en mercados centroeuropeos.
- Despliegue en portátiles Apple sin GPU dedicada: el adaptador de 139,6 MB se carga sobre el base en MLX, permitiendo prototipar ajustes de dominio en un MacBook con memoria unificada.
- Evaluación rápida de adaptadores: al ser un LoRA intercambiable en tiempo de ejecución, sirve para comparar variantes de ajuste fino sin recargar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la pérdida de evaluación del adaptador: 1.1261 en el paso 100.

## Requisitos de hardware

- VRAM: no disponible para el adaptador (139,6 MB en FP16); el consumo real depende del modelo base `google/gemma-4-E4B-it`, cuyos requisitos no se detallan.
- GPU recomendadas: hardware Apple Silicon (serie M), dado que los runtimes soportados son `mlx-swift-lm` y `BuboCoreMLRunner` con Neural Engine.
- Compatibilidad con GPU consumer: orientado a Apple Silicon; no se indica soporte para GPU NVIDIA/AMD.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` en IOSurface) y PEFT de Hugging Face (`lora_adapter/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (adaptadores LoRA multilingües sobre modelos multimodales de Google) ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Al ser un adaptador LoRA, requiere cargar el modelo base `google/gemma-4-E4B-it`; no funciona de forma autónoma.
- La licencia apache-2.0 del adaptador no exime de cumplir las condiciones de uso del modelo base de Google, que deben verificarse por separado.
- El adaptador está especializado en un dominio concreto (Home Assistant, RAG con citas, voz, checo/eslovaco); su rendimiento fuera de ese dominio puede degradarse respecto al base.
- No se han publicado evaluaciones de sesgos, tasas de alucinación ni robustez multilingüe más allá de los tres idiomas declarados.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (22 de diciembre de 2026), por lo que no hay evidencia comunitaria de validación.
- El pipeline no está declarado y la longitud de contexto no está documentada, lo que dificulta planificar su uso en producción.
- Los runtimes soportados están limitados a Apple Silicon; no hay constancia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-czsk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de ajuste fino: https://huggingface.co/datasets/BuboAI/bubo-vlm-sft-v3
