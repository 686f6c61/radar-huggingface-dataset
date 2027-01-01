# BuboAI/minicpm5-2b-lora-sk-v3

## Resumen

minicpm5-2b-lora-sk-v3 es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base openbmb/MiniCPM5-2B. El adaptador está diseñado para ser intercambiable en tiempo de ejecución y se ha ajustado sobre el conjunto de datos BuboAI/bubo-vlm-sft-v3, orientado a llamadas a herramientas mediante JSON-Schema de OpenAI, integración con Home Assistant (hyb5), citas RAG mediante secciones de conocimiento, brevedad en modo voz y fluidez nativa en eslovaco (SK) e inglés (EN).

El adaptador tiene un rango de 32, un factor de escala de 1,0000 y no utiliza rslora. Ocupa 100,5 MB en FP16, distribuidos en 588 tensores a lo largo de 42 capas, y se ofrece en formatos compatibles con MLX, CoreML para Apple Neural Engine y PEFT de Hugging Face. Su relevancia radica en que permite añadir capacidades especializadas de tool calling y multilingüismo eslovaco sobre un modelo de 2 mil millones de parámetros sin necesidad de almacenar o distribuir un modelo completo adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base MiniCPM5-2B) |
| Parámetros totales | No disponible (adaptador de 100,5 MB en FP16; modelo base de 2B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (adaptador); no se indica cuantización del modelo base |
| Idiomas soportados | Inglés (EN) y eslovaco (SK) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json, subcarpeta lora_adapter/ y lora_pack para CoreML) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con rango 32, factor de escala 1,0000 y sin uso de RS-LoRA, aplicado sobre el modelo base openbmb/MiniCPM5-2B. El adaptador consta de 588 tensores distribuidos en 42 capas y pesa 100,5 MB en FP16. El entrenamiento se realizó sobre el conjunto BuboAI/bubo-vlm-sft-v3, que incluye datos de llamadas a herramientas con JSON-Schema de OpenAI, integración con Home Assistant mediante el esquema hyb5, citas de conocimiento RAG con marcas `# KNOWLEDGE` y respuestas concisas para modo voz.

La mejor pérdida de evaluación registrada fue 1,2016 en el paso 500. El entrenamiento incluyó una etapa posterior de pulido con DPO (v3.7.1) combinando DPO y RPO-NLL, con una escala de 0,9198. Según la model card, esta etapa alcanzó un 88,0% (22/25) de recomendación de nivel TIER_1 en herramientas de OpenAI y un 76,6% frente a un 68,1% en la etapa anterior en turnos de Skills en Live-Swift. La evaluación de humo posterior al entrenamiento pasó 7 de 8 pruebas. El diagnóstico de rango SVD se reporta como HEALTHY_MULTI_SUBSPACE, con rango efectivo de 20,16 sobre 32, top1 de 21,2% y norma de Frobenius de 0,9923.

## Capacidades

- Llamadas a herramientas mediante JSON-Schema de OpenAI.
- Integración con Home Assistant mediante el esquema hyb5.
- Citas de conocimiento RAG mediante secciones `# KNOWLEDGE`.
- Modo voz con respuestas concisas.
- Multilingüismo nativo en eslovaco e inglés.
- Adaptador intercambiable en tiempo de ejecución en MLX y CoreML.
- Compatible con PEFT para carga en Hugging Face.

## Casos de uso

- Automatización del hogar con Home Assistant: el adaptador está ajustado específicamente para el esquema hyb5, por lo que puede interpretar peticiones del usuario y emitir llamadas estructuradas a servicios de Home Assistant de forma fiable, incluso en eslovaco.
- Asistentes de voz en Apple Silicon: el adaptador está pensado para el modo voz con respuestas breves y puede cargarse en CoreML sobre Apple Neural Engine, lo que lo hace adecuado para aplicaciones de voz en dispositivo con baja latencia.
- Agentes con tool calling en producción: al usar JSON-Schema de OpenAI, se puede integrar en pipelines de agentes que necesiten invocar funciones externas con parámetros validados, con un 88,0% de recomendación TIER_1 en la evaluación de herramientas de OpenAI.
- Aplicaciones RAG con citas verificables: el formato `# KNOWLEDGE` permite que las respuestas incluyan referencias explícitas al contexto recuperado, útil en asistentes documentales que requieren trazabilidad.
- Atención al cliente multilingüe en eslovaco: ofrece fluidez nativa en SK e inglés sobre un modelo base de 2B, adecuado para despliegue en entornos con recursos limitados.
- Desarrollo de agentes multi-turno ligeros: al ser un adaptador pequeño (100,5 MB) sobre un modelo de 2B, se puede desplegar en portátiles y dispositivos con memoria unificada, manteniendo la capacidad de razonamiento del modelo base mientras se añade comportamiento especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en FP16 ocupa 100,5 MB más el modelo base MiniCPM5-2B.
- Al ser un adaptador sobre un modelo de 2B, cabe en las GPU de consumo actuales (RTX 3060 12 GB, RTX 4070, RTX 4090), así como en placas Apple Silicon mediante memoria unificada.
- Compatible con mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (lora_pack en IOSurface del Apple Neural Engine) y peft de Hugging Face.
- No se han indicado estimaciones de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Se puede señalar que el modelo base es openbmb/MiniCPM5-2B, con licencia Apache 2.0 y 2 mil millones de parámetros, pero no se proporcionan cifras de rendimiento comparativo.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del adaptador ni del modelo base en la información disponible.
- No hay cifras de benchmarks publicados que permitan evaluar la tasa de alucinación en tareas abiertas.
- El adaptador está ajustado solo para inglés y eslovaco; otros idiomas no están soportados de forma explícita.
- El modelo base tiene 2 mil millones de parámetros, por lo que su capacidad de razonamiento complejo es limitada en comparación con modelos de mayor tamaño.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base openbmb/MiniCPM5-2B.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que indica falta de validación por parte de la comunidad.
- El pipeline no está especificado, por lo que las capacidades de despliegue deben verificarse con el runtime elegido (MLX, CoreML o peft).

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-sk-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Conjunto de datos citado: BuboAI/bubo-vlm-sft-v3 (no se proporciona URL directa en la información disponible)
