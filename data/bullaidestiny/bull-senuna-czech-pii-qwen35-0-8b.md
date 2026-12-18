# BullAIDestiny/bull-senuna-czech-pii-qwen35-0.8b

## Resumen

El modelo `bull-senuna-czech-pii-qwen35-0.8b` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario BullAIDestiny y publicado en Hugging Face. Su propósito declarado es la detección y anonimización de información personal identificable (PII) en textos en checo (cs) y eslovaco (sk), con aplicaciones orientadas al cumplimiento del RGPD/GDPR y a tareas de reconocimiento de entidades nombradas (NER).

Con 873.438.784 parámetros (~0,87B), se trata de un modelo compacto de la familia Qwen 3.5, diseñado para ejecutarse en hardware modesto. Su relevancia radica en la especialización regional: la mayoría de modelos PII se centran en inglés, mientras que este cubre dos idiomas de Europa Central con escasez de herramientas específicas.

El acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; detalles internos no disponibles) |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Checo (cs), eslovaco (sk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de ~0,87B parámetros de la familia Qwen 3.5. La model card y los metadatos indican que se trata de un fine-tune sobre dicho base, pero no se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF, DPO o SFT supervisado.

Los tags del repositorio incluyen `image-text-to-text`, lo que sugiere que el modelo base o el pipeline soporta entrada multimodal (imagen y texto), aunque la tarea principal declarada es la anonimización de PII en texto. No se dispone de información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Detección y anonimización de información personal identificable (PII) en textos en checo y eslovaco.
- Reconocimiento de entidades nombradas (NER) orientado a entidades personales.
- Generación de texto conversacional en checo y eslovaco.
- Soporte de entrada multimodal (image-text-to-text) según los tags del repositorio.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Anonimización de documentos legales en checo y eslovaco: el modelo puede procesar contratos, expedientes o actas y sustituir nombres, direcciones y números de identificación antes de compartirlos con terceros, cumpliendo con el RGPD.
- Depuración de registros de atención al cliente: permite enmascarar datos personales en transcripciones de chats o correos antes de almacenarlos o analizarlos en pipelines de datos.
- Preprocesamiento para entrenamiento de modelos: anonimizar datasets en checo/eslovaco que contengan PII para su uso en investigación o desarrollo sin riesgo de fuga de datos.
- Cumplimiento normativo en banca y seguros: integración en flujos de ingestión de documentos para detectar y redactar identificadores personales de forma automatizada.
- Higiene de datos en entornos sanitarios: eliminación de nombres y datos de pacientes en notas clínicas en checo o eslovaco antes de su uso en análisis agregado.
- Enmascaramiento en pipelines de publicación de datos abiertos: procesar corpus en checo/eslovaco para liberarlos como open data sin exponer información personal.
- Procesamiento de formularios y solicitudes: extracción y redacción de PII en formularios administrativos digitalizados en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB en fp16/bf16 (0,87B parámetros), y ~0,5-1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, holgadamente, incluso en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face; vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bull-senuna-czech-pii-qwen35-0.8b | ~0,87B | No disponible | cs, sk | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-0.8B (base) | ~0,87B | No disponible | Multilingüe | Apache 2.0 | Público en HF |
| Modelos PII en inglés (p. ej. variantes de Presidio/bert-base-NER) | Variable (110M-1B) | Variable | Inglés | Variable | Público |

La principal ventaja diferencial frente al modelo base es la especialización en PII para checo y eslovaco; frente a soluciones PII en inglés, cubre dos idiomas de Europa Central con escasa oferta específica. No se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- Solo cubre checo y eslovaco; no está entrenado para otros idiomas.
- Riesgo de alucinación y de falsos positivos/negativos en la detección de PII, especialmente en entidades ambiguas o poco frecuentes.
- No se han publicado benchmarks que permitan evaluar su precisión real en tareas de anonimización.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales.
- No se especifica la longitud de contexto, lo que limita la planificación de documentos largos.
- Al ser un fine-tune de un modelo de 0,87B, su capacidad de razonamiento y comprensión contextual es limitada en comparación con modelos de mayor tamaño.
- El tag `image-text-to-text` sugiere capacidades multimodales, pero no hay documentación que las confirme para esta tarea concreta.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-pii-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
