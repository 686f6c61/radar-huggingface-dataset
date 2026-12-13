# arcolife/qwen35-9b-structured-extract-v4-final

## Resumen

Qwen3.5-9B Text-Only Structured JSON Extractor v4 (FP8 Dynamic) es un ajuste fino del modelo Qwen/Qwen3.5-9B desarrollado por el usuario arcolife y publicado en Hugging Face. Su propósito específico es la extracción de JSON estricto a partir de documentos largos y transcripciones, con un enfoque en baja latencia y salida estructurada fiable. El modelo conserva únicamente la torre de texto del modelo base (clase `Qwen3_5ForCausalLM`), por lo que no incluye capacidades multimodales.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9 mil millones) y se distribuye en formato safetensors con cuantización FP8 dinámica (W8A8), manteniendo en BF16 determinadas capas críticas para la calidad de la salida: las proyecciones `in_proj_a` e `in_proj_b` de la atención lineal (GDN) y la cabeza de lenguaje (`lm_head`). El repositorio ocupa 11,0 GB y se publica bajo licencia Apache-2.0.

Es relevante para desarrolladores que necesitan un extractor de JSON de propósito específico con un modelo de tamaño medio, desplegable en hardware razonablemente modesto y con latencia reducida gracias a la cuantización FP8. No obstante, la información pública disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención lineal GDN (clase `Qwen3_5ForCausalLM`), solo texto |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinámica (W8A8); `in_proj_a`, `in_proj_b` y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B en su variante solo texto. La arquitectura subyacente es un transformer decoder-only con atención lineal de tipo GDN (Gated Delta Network, según la nomenclatura de las capas `in_proj_a`/`in_proj_b`), una innovación que reduce el coste computacional de la atención en contextos largos. El ajuste se ha realizado sobre el modelo base para especializarlo en extracción de JSON estricto, y posteriormente se ha cuantizado a FP8 dinámico (W8A8) preservando en BF16 las capas más sensibles a la precisión: las proyecciones de la atención lineal y la cabeza de lenguaje.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión específica para el formato JSON. Tampoco se documentan innovaciones adicionales como decodificación especulativa o modos de razonamiento extendido. La model card se limita a describir el propósito (extracción JSON de baja latencia en documentos largos y transcripciones) y la configuración de cuantización.

## Capacidades

- Generación de texto y extracción de información estructurada en formato JSON estricto.
- Procesamiento de documentos largos y transcripciones, orientado a contextos extensos (longitud exacta no disponible).
- Salida estructurada fiable: el ajuste está especializado en producir JSON válido y consistente.
- Inferencia de baja latencia gracias a la cuantización FP8 dinámica.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión, audio o modo thinking: no disponibles (variante solo texto).

## Casos de uso

- Extracción de entidades de contratos y documentos legales: el modelo puede recibir el texto completo de un contrato y devolver un JSON con partes, fechas, importes y cláusulas, aprovechando su especialización en salida estructurada y su tolerancia a documentos largos.
- Procesamiento de transcripciones de reuniones: a partir de una transcripción extensa, generar un JSON con asistentes, acuerdos, tareas asignadas y fechas límite, con baja latencia gracias a la cuantización FP8.
- Enriquecimiento de datos en pipelines ETL: integrar el modelo como paso de extracción de campos desde texto no estructurado (correos, tickets, informes) hacia bases de datos relacionales, validando el JSON contra un esquema.
- Extracción de datos de informes financieros: obtener cifras, periodos y conceptos de memorias anuales o estados financieros en formato JSON listo para su ingestión en sistemas de análisis.
- Automatización de back office: convertir formularios en texto libre, correos de clientes o notas de soporte en registros estructurados para sistemas CRM o ERP.
- Preprocesado para RAG y búsqueda: extraer metadatos estructurados (título, autor, fecha, temas) de documentos antes de indexarlos, mejorando la calidad de los filtros y la recuperación.
- Moderación y clasificación con salida estructurada: generar JSON con categorías, puntuaciones y justificaciones para pipelines de revisión de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8, los pesos ocupan aproximadamente 9 GB; con overhead de activaciones y caché KV, se estiman entre 12 y 16 GB para contextos moderados, y más para contextos largos (la longitud exacta de contexto no está documentada).
- GPU recomendadas: NVIDIA A100, H100 o L40S para producción con throughput alto; RTX 4090 (24 GB) para despliegue en una sola GPU consumer.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB con contextos cortos; en GPUs de 12 GB requeriría cuantización adicional a 4 bits, no incluida en el repositorio.
- Opciones de despliegue: vLLM (soporte de FP8), TGI, y llama.cpp/Ollama si se generan versiones GGUF a partir de los pesos (no incluidas en el repositorio). El formato compressed-tensors es compatible con vLLM y con el ecosistema de quantización de Hugging Face.
- Latencia y throughput estimados: no disponibles; la cuantización FP8 W8A8 está diseñada para reducir latencia frente a BF16, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arcolife/qwen35-9b-structured-extract-v4-final | 8,95B | No disponible | Extracción JSON estricta (FP8) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | Aproximadamente 9B | No disponible | Propósito general, multimodal | No disponible en la información | Hugging Face |
| Modelos de extracción JSON de 7-8B (genericos) | 7-8B | Variable | Extracción estructurada | Variable | Hugging Face |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no se publican benchmarks del modelo ni especificaciones completas del modelo base en la información proporcionada. La ventaja diferencial del modelo es su especialización en JSON estricto combinada con cuantización FP8 para baja latencia; su limitación principal es la ausencia de documentación sobre rendimiento y contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que no se detallan en la información disponible.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; en extracción JSON puede inventar campos o valores si el esquema no se valida. Se recomienda validación contra JSON Schema en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; el ajuste parece orientado a inglés por la naturaleza de la tarea, pero no se confirma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y el archivo NOTICE si existe; conviene verificar las condiciones del modelo base Qwen3.5-9B, ya que la licencia del derivado no puede ser más permisiva que la del original.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; la cuantización FP8 requiere hardware compatible (Ada Lovelace, Hopper o posterior) para aprovechar sus ventajas.
- Al ser una variante solo texto, no puede procesar imágenes ni audio aunque el modelo base sí pudiera.
- No se documentan procedimientos de evaluación de seguridad ni mitigaciones de jailbreak.

## Enlaces

- Hugging Face: https://huggingface.co/arcolife/qwen35-9b-structured-extract-v4-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Formato compressed-tensors: https://huggingface.co/docs/transformers/main/en/quantization/compressed_tensors
- vLLM (despliegue FP8): https://docs.vllm.ai
