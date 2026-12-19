# myjellylabs/Helios-Meridian-27B-lora-merged

## Resumen

Helios-Meridian-27B-lora-merged es un modelo de lenguaje de 27.781.427.952 parámetros (unos 27,8 mil millones) derivado de Qwen/Qwen3.8-27B mediante la fusión de dos adaptadores LoRA sobre el modelo base. Lo publica el usuario myjellylabs en Hugging Face bajo licencia Apache 2.0, en formato safetensors y precisión BF16, con un tamaño de repositorio de 55,6 GB repartido en 18 shards.

El modelo no es un entrenamiento desde cero, sino un "merge" (fusión de pesos) que combina el modelo base Qwen3.8-27B con un super-adapter ancla de rango 96 y un adaptador secundario de rango 8, aplicando una técnica de preservación de subespacio nulo por SVD. El resultado es un checkpoint listo para inferencia con una plantilla de chat parcheada que incluye un system prompt por defecto y un valor de `reasoning_effort` fijado en "medium".

Su relevancia es limitada y experimental: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a explorar técnicas de fusión de adaptadores sobre modelos Qwen de última generación, no a un despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint se publica en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 18 shards, sin `quantization_config`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.5/Qwen3.8 con 27,8 mil millones de parámetros. No se dispone de información detallada sobre número de capas, dimensión de atención, tipo de atención ni datos de preentrenamiento en la información proporcionada.

El proceso de construcción del checkpoint es una fusión de adaptadores LoRA, no un entrenamiento adicional. Se parte del modelo base en BF16 puro (18 shards, sin configuración de cuantización) y se combinan dos adaptadores: un "super-adapter" ancla (`harness-hub/Qwen3.8-27B-super-adapter`) con rango r=96, `lora_alpha=192.0`, `use_rslora=False`, peso 1.00 y 256 módulos; y un adaptador secundario (`myjellylabs/Helios-Meridian-27B-lora`) con rango r=8, `lora_alpha=16.0`, `use_rslora=False`, peso 0.30 y 256 módulos. La fusión se realiza con acumulación en FP32 seguida de una preservación de subespacio nulo derecho por SVD del ancla (`top_k_frac=0.5`), un tope de norma residual de 0.05 y un techo global de 0.18, con conversión final a BF16. Además, se parchea la plantilla de chat (`chat_template.jinja` y `tokenizer_config.json`) con un system prompt por defecto de Helios Meridian y `reasoning_effort` en "medium".

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Modo de razonamiento configurable mediante `reasoning_effort` (valor por defecto "medium" en la plantilla de chat parcheada).
- Plantilla de chat con system prompt por defecto integrado.
- Capacidades de código, matemáticas y multilingüismo: presumibles por herencia del modelo base, pero no documentadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Experimentación con técnicas de fusión de adaptadores: el checkpoint sirve como referencia reproducible para investigar cómo la preservación de subespacio nulo por SVD y los topes de norma afectan al comportamiento del modelo fusionado frente al base.
- Evaluación comparativa de adaptadores LoRA: permite medir el efecto de un adaptador secundario de bajo rango (r=8, peso 0.30) sobre un ancla de rango alto (r=96, peso 1.00) en tareas de razonamiento y generación.
- Prototipado de asistentes con system prompt fijado: la plantilla de chat parcheada con system prompt por defecto y `reasoning_effort` en "medium" facilita desplegar un asistente con comportamiento predefinido sin configuración adicional.
- Generación de texto y razonamiento en entornos de investigación: al ser un modelo de ~27,8B en BF16 bajo Apache 2.0, puede usarse para tareas de generación y análisis en laboratorios con GPU de gama alta.
- Base para cuantización posterior: al publicarse en BF16 sin `quantization_config`, es un punto de partida adecuado para generar versiones GGUF o cuantizadas con herramientas como llama.cpp.
- Evaluación de riesgo de alucinación en modelos fusionados: útil para estudiar si la fusión de adaptadores introduce degradaciones respecto al base en tareas factuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesita al menos ~60 GB de VRAM para cargar el modelo completo en BF16 sin cuantizar.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con sharding).
- Cabe en GPU de consumo: no en BF16 en una sola GPU de 24 GB; sería necesario cuantizar (por ejemplo, a 4 bits, ~14-16 GB) para caber en una RTX 4090, aunque no se proporcionan versiones cuantizadas oficiales.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras conversión a GGUF; no se documentan configuraciones específicas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helios-Meridian-27B-lora-merged | ~27,8B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | ~27,8B | No disponible | No disponible en la información | Hugging Face |
| myjellylabs/Helios-Meridian-27B-lora | No disponible (adaptador) | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- La fusión de adaptadores puede introducir degradaciones no documentadas respecto al modelo base; no se han publicado evaluaciones.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar su uso en producción.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; heredables del modelo base Qwen3.8-27B, cuyos sesgos no se detallan.
- La plantilla de chat parcheada impone un system prompt por defecto y `reasoning_effort` en "medium", lo que puede alterar el comportamiento esperado si se integra en pipelines que asumen una plantilla estándar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.8-27B podría tener condiciones adicionales no reflejadas en la información disponible; conviene verificar la licencia del base antes de un uso comercial.
- Requiere hardware de gama alta (~60 GB de VRAM en BF16) o cuantización manual no oficial.

## Enlaces

- Hugging Face: https://huggingface.co/myjellylabs/Helios-Meridian-27B-lora-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter ancla: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador secundario: https://huggingface.co/myjellylabs/Helios-Meridian-27B-lora
