# myjellylabs/Helios-super

## Resumen

Helios-super es la variante "Super" de la familia Helios Meridian 27B, un modelo de lenguaje denso de aproximadamente 27.781 millones de parámetros desarrollado por MyJellyLabs. Está orientado a razonamiento, generación y depuración de código, salidas estructuradas y flujos agénticos, y se distribuye en precisión pura BF16 mediante safetensors (18 shards, sin cuantización pre-empaquetada). Su rasgo diferencial es la inferencia dual: permite alternar entre respuestas directas rápidas (modo sin razonamiento) y deliberación estructurada paso a paso (modo con razonamiento), con un parámetro de esfuerzo de razonamiento controlable.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos propietarios. La familia se organiza en tres niveles: Fast (latencia baja), Super (equilibrado, este modelo) y Super Thinking (razonamiento extendido). El repositorio ocupa 55,6 GB, coherente con pesos BF16 de ~27,8B parámetros, y la model card indica compatibilidad con transformers, vLLM y SGLang, así como con cuantización de 4 bits (NF4, GGUF, AWQ) para despliegue en hardware más modesto.

La relevancia de esta ficha radica en que el modelo está etiquetado con el identificador de arquitectura `qwen3_5` y con la tarea `image-text-to-text` en los metadatos del Hub, aunque la model card lo describe como un asistente de texto. Esa discrepancia entre metadatos y documentación debe tenerse en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta de arquitectura en el Hub: `qwen3_5`; la model card no detalla la arquitectura interna) |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; la model card menciona compatibilidad con 4-bit NF4, GGUF y AWQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, BF16) |

## Arquitectura y entrenamiento

La model card describe Helios Meridian 27B como un modelo denso de ~27B parámetros en BF16 puro, sin cuantización previa. No se especifica en la documentación disponible el tipo exacto de transformer, el número de capas, la dimensión de atención ni si emplea innovaciones como atención lineal o decodificación especulativa. Los metadatos del Hub incluyen la etiqueta `qwen3_5`, lo que sugiere una base arquitectónica derivada de la familia Qwen 3.5, pero la model card no lo confirma explícitamente.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias. La documentación sí menciona la existencia de tres variantes de la familia (Fast, Super y Super Thinking) y que la variante Fast proviene de un LoRA fusionado (`Helios-Meridian-27B-lora-merged`), lo que indica que al menos parte del ajuste se realizó mediante LoRA. El modo de razonamiento se controla con `enable_thinking=True/False` y un parámetro `reasoning_effort`, lo que implica un entrenamiento específico para alternar entre respuestas directas y cadenas de pensamiento estructuradas.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo de pensamiento activable (`enable_thinking=True`) y esfuerzo de razonamiento configurable.
- Generación y depuración de código.
- Adherencia a salidas estructuradas (JSON y esquemas).
- Flujos agénticos y razonamiento encadenado de varios pasos.
- Respuestas directas de baja latencia con el modo de pensamiento desactivado.
- Alineación de seguridad con rechazos ante solicitudes inapropiadas, según la model card.
- Capacidad multimodal (image-text-to-text) según los metadatos del Hub; no confirmada en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en producción: el modelo puede generar y depurar código en inglés, y su modo de pensamiento permite analizar algoritmos complejos paso a paso antes de emitir la solución, lo que reduce errores en tareas de refactorización y revisión.
- Generación de salidas estructuradas: su adherencia a JSON y esquemas lo hace adecuado para pipelines que requieren respuestas parseables, como extracción de datos o rellenado de formularios en backends.
- Agentes autónomos multi-paso: con el modo de razonamiento activado y esfuerzo configurable, puede planificar secuencias de acciones en flujos agénticos donde se necesita descomponer una tarea en subtareas.
- Chat interactivo de baja latencia: la variante Super con pensamiento desactivado ofrece respuestas directas adecuadas para interfaces conversacionales donde la latencia importa más que la profundidad del razonamiento.
- Análisis técnico y derivaciones STEM: la variante Super Thinking de la misma familia está orientada a razonamiento extendido; la Super sirve como equilibrio para análisis técnicos de complejidad media.
- Evaluación e investigación en IA: al publicarse bajo Apache 2.0 y en BF16 puro, es apto para experimentación académica, fine-tuning y comparación de técnicas de razonamiento dual.
- Despliegue en entornos con recursos limitados: la compatibilidad con cuantización 4-bit (NF4, GGUF, AWQ) permite ejecutarlo en GPUs de 24 GB o en configuraciones de 2×16 GB, ampliando su uso en infraestructura no empresarial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16 completo: aproximadamente 55-60 GB, según la model card.
- GPU recomendadas para BF16: 1× A100 80GB, 1× H100 80GB o 2× GPU de 40 GB.
- Cuantización 4-bit (NF4 / GGUF / AWQ): funciona en 2× GPU de 16 GB (por ejemplo, 2× T4) o en una única GPU de 24 GB con `bitsandbytes` 4-bit NF4.
- Cabe en GPU de consumo: sí, en una GPU de 24 GB (por ejemplo, RTX 4090) con cuantización 4-bit; en BF16 no cabe en GPUs de consumo.
- Frameworks de despliegue compatibles: `transformers`, `vLLM` y `SGLang`, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, la familia Helios Meridian 27B se posiciona en el segmento de modelos densos de ~27B parámetros con licencia Apache 2.0, comparable en tamaño a otros modelos abiertos de esa franja, pero sin datos de rendimiento publicados no se puede afirmar superioridad ni equivalencia.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Helios-super (este modelo) | ~27,8B | No disponible | Apache 2.0 | BF16, razonamiento dual, inglés |
| Helios Meridian 27B Fast | ~27B | No disponible | Apache 2.0 | Variante de baja latencia (LoRA fusionado) |
| Helios Meridian 27B Super Thinking | ~27B | No disponible | Apache 2.0 | Variante de razonamiento extendido |
| Otros modelos de ~27B | No disponible | No disponible | No disponible | Sin datos comparativos en la información disponible |

## Limitaciones y advertencias

- Idioma: solo inglés (`en`); no hay soporte multilingüe declarado, lo que limita su uso en castellano u otros idiomas.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación previa.
- Riesgo de alucinación: como todo LLM, puede producir inexactitudes; la model card recomienda verificar código, decisiones de seguridad, médicas o legales antes de desplegar en producción.
- Discrepancia de metadatos: el Hub lo etiqueta como `image-text-to-text` y con arquitectura `qwen3_5`, pero la model card lo describe como modelo de texto; conviene validar la capacidad multimodal real antes de asumirla.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta justificar su elección en entornos competitivos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige mantener avisos de copyright y la licencia; no hay restricciones adicionales conocidas.
- Repositorio con pocas descargas (13) y sin likes: señal de adopción muy baja, con menor comunidad y soporte.
- Sin datos de entrenamiento, dataset ni proceso de alineación: la trazabilidad del modelo es limitada, lo que complica evaluar sesgos y riesgos.
- La model card no detalla restricciones de uso adicionales más allá de las de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myjellylabs/Helios-super
- Variante Fast: https://huggingface.co/myjellylabs/Helios-Meridian-27B-lora-merged
- Variante Super (referenciada en la model card): https://huggingface.co/myjellylabs/Helios-Meridian-27B
- Variante Super Thinking: https://huggingface.co/myjellylabs/Helios-Meridian-27B-super-think
- Repositorio del autor: https://huggingface.co/myjellylabs
