# BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v1

## Resumen

`BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v1` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `Qwen/Qwen3.5-0.8B`. No es un modelo completo, sino un conjunto de pesos de ajuste fino (43,3 MB, 372 tensores repartidos en 24 capas, rango `r=32` y `scale=1.0000`) que se aplica en tiempo de ejecución sobre el modelo base para especializarlo en llamadas a herramientas con esquema JSON de OpenAI, integración con Home Assistant (`hyb5`), citas de recuperación aumentada (`# KNOWLEDGE`) y respuestas breves para modo voz en inglés.

El adaptador se distribuye en un formato unificado compatible con tres entornos: `mlx-swift-lm` mediante `LoRAContainer` (con `adapters.safetensors` y `adapter_config.json` en la raíz), `BuboCoreMLRunner` mediante un `lora_pack` sobre IOSurface para la Neural Engine de Apple, y `peft` de Hugging Face a través de la subcarpeta `lora_adapter/`. El repositorio ocupa 0,7 GB e incluye el material necesario para cargar el adaptador en silicio de Apple.

Su relevancia radica en que permite dotar a un modelo de 0,8 mil millones de parámetros de capacidades de tool calling estructurado y RAG con citas sin reentrenar el modelo base, manteniendo un tamaño de adaptador de decenas de megabytes y una licencia Apache 2.0 permisiva para uso comercial. El adaptador se entrenó sobre el conjunto `BuboAI/bubo-vlm-sft-v3` y alcanzó una pérdida de evaluación de 0,5577 en el paso 150, con 4 de 4 sondas superadas en la evaluación posterior al entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-0.8B); rango `r=32`, `scale=1.0000`, `use_rslora=False` |
| Parametros totales | No disponible para el adaptador (43,3 MB en FP16, 372 tensores en 24 capas); el modelo base tiene 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-0.8B) |
| Tipos de cuantizacion | FP16 (adaptador); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`); fluidez nativa en inglés según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptadores LoRA para MLX, CoreML y PEFT); `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las 24 capas del modelo base `Qwen/Qwen3.5-0.8B`, con factor de escala 1,0 y sin RS-LoRA. Se entrenó sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro capacidades concretas: llamadas a herramientas con esquema JSON de OpenAI, integración con Home Assistant mediante el formato `hyb5`, citas de recuperación aumentada bajo la etiqueta `# KNOWLEDGE` y concisión para modo voz. La pérdida de evaluación mínima registrada fue de 0,5577 en el paso 150, y la evaluación posterior al entrenamiento superó 4 de 4 sondas.

La innovación principal es la portabilidad del adaptador: un único conjunto de pesos FP16 sirve para tres runtimes distintos (MLX en Swift, CoreML sobre la Neural Engine de Apple y PEFT en Python), lo que permite desplegar el mismo ajuste fino tanto en macOS como en dispositivos Apple con aceleración por ANE. No se documentan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3.5-0.8B.
- Llamadas a herramientas con esquema JSON de OpenAI (tool calling estructurado).
- Integración con Home Assistant mediante el formato `hyb5`.
- Citas de recuperación aumentada bajo la etiqueta `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Fluidez nativa en inglés.
- Capacidades de visión heredadas del modelo base (el nombre del adaptador incluye `vision`, aunque la model card no detalla tareas de visión específicas).
- Compatibilidad con `mlx-swift-lm`, `BuboCoreMLRunner` y `peft`.

## Casos de uso

- Asistente de domótica con Home Assistant: el adaptador está entrenado específicamente en el formato `hyb5`, por lo que puede emitir comandos estructurados para controlar dispositivos y automatizaciones desde lenguaje natural en inglés.
- Agente con tool calling en producción: al soportar esquemas JSON de OpenAI, se integra en pipelines que requieren llamadas a funciones externas (APIs, bases de datos, servicios web) con salida validable.
- RAG con citas verificables: la capacidad `# KNOWLEDGE` permite generar respuestas que referencian las fuentes recuperadas, útil en asistentes documentales donde se exige trazabilidad.
- Asistente de voz en dispositivos Apple: el modo voz con respuestas breves y la compatibilidad con CoreML ANE lo hacen adecuado para interfaces habladas en macOS, iOS o dispositivos con silicio de Apple.
- Despliegue en local en Apple Silicon: al ser un adaptador de 43,3 MB sobre un modelo de 0,8B, puede ejecutarse en portátiles y equipos de sobremesa Apple sin GPU dedicada.
- Prototipado rápido de ajustes finos: el formato PEFT permite cargar el adaptador en Python para experimentar con el modelo base y evaluar el comportamiento antes de pasar a producción.
- Automatización de tareas del hogar con contexto: combinando tool calling y RAG, el modelo puede consultar el estado de dispositivos y responder con citas a la documentación del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de evaluación (0,5577 en el paso 150) y el resultado de la evaluación posterior al entrenamiento (4 de 4 sondas superadas), sin métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 43,3 MB en FP16; el modelo base de 0,8B requiere aproximadamente 1,6 GB en FP16 y alrededor de 0,5-0,8 GB en cuantizaciones de 4 bits (estimación orientativa, no documentada en la model card).
- GPU recomendadas: no se especifican; el adaptador está orientado a silicio de Apple (MLX y CoreML ANE).
- Cabe en GPU de consumo: sí, el modelo base de 0,8B cabe en cualquier GPU de consumo moderna, aunque el adaptador está optimizado para Apple Silicon.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` sobre IOSurface ANE) y `peft` de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v1 | Adaptador LoRA (base 0,8B) | No disponible | Apache 2.0 | safetensors (LoRA MLX/CoreML/PEFT) | Especializado en tool calling, Home Assistant y RAG con citas en inglés |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | No disponible en esta ficha | safetensors | Modelo base sin el ajuste de herramientas ni RAG |
| Adaptadores LoRA genéricos para modelos de 0,8B | Variable | Depende del base | Variable | safetensors | Sin especialización documentada en tool calling JSON o Home Assistant |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `Qwen/Qwen3.5-0.8B` para funcionar.
- El ajuste está orientado al inglés (`en`); no se documenta soporte multilingüe.
- La longitud de contexto no está especificada y depende del modelo base.
- No hay benchmarks públicos que permitan comparar su rendimiento con otros modelos o adaptadores.
- El modelo base de 0,8B tiene capacidad limitada para razonamiento complejo y tareas de largo alcance; el adaptador no amplía esa capacidad, solo especializa el comportamiento.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en las citas `# KNOWLEDGE` si el contexto recuperado es insuficiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B antes de desplegar en producción.
- El adaptador está optimizado para runtimes de Apple (MLX, CoreML); su uso en otros entornos requiere la ruta PEFT y no está validado en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento (referenciado en la model card): `BuboAI/bubo-vlm-sft-v3` (no se proporciona URL directa en la información disponible)
