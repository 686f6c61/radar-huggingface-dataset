# AmpanaJayaram/private-info-remover-1.5B-GGUF

## Resumen

`private-info-remover-1.5B-GGUF` es un modelo de 1.5B de parámetros derivado de Qwen2.5-1.5B-Instruct, afinado por el usuario AmpanaJayaram con Unsloth y distribuido en formato GGUF para su uso con llama.cpp. Por el nombre y la nomenclatura del repositorio, su propósito declarado es la eliminación o redacción de información privada en texto, aunque la model card no documenta el conjunto de datos de entrenamiento ni el procedimiento de anonimización.

El modelo se publica como un único archivo cuantizado `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`, acompañado de un Modelfile para Ollama, lo que facilita su despliegue en entornos locales con recursos limitados. La relevancia práctica reside en su tamaño reducido (1.543.714.304 parámetros) y en su orientación a tareas de privacidad, un nicho con pocas alternativas abiertas y ligeras.

No obstante, la información disponible es muy escasa: no se especifican licencia, idiomas soportados, longitud de contexto, composición del dataset de ajuste ni resultados de evaluación. Cualquier uso en producción debería ir precedido de una validación propia del comportamiento del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, según los tags del repositorio) |
| Parámetros totales | 1.543.714.304 (≈1,5B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no publicado en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2, y ha sido ajustado mediante fine-tuning con Unsloth, según indica la model card. El autor señala que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada es el propio pipeline de Unsloth para fine-tuning y conversión a GGUF. No se mencionan mecanismos como decodificación especulativa, atención lineal ni arquitecturas híbridas. El nombre del archivo sugiere que se partió del checkpoint instruct de Qwen2.5, pero no se confirma si el ajuste se realizó sobre la versión base o la instruct.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Eliminación o redacción de información privada, según el nombre del modelo; el alcance exacto (PII, datos médicos, credenciales, etc.) no está documentado.
- Compatible con llama.cpp y Ollama mediante el Modelfile incluido.
- Soporte de plantilla de chat Jinja (`--jinja` en los ejemplos de uso).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Redacción de PII en registros de atención al cliente: el modelo podría procesar transcripciones o tickets antes de almacenarlos, sustituyendo nombres, teléfonos o direcciones por marcadores. Su tamaño de 1,5B permite ejecutarlo en local sin enviar datos sensibles a la nube.
- Preprocesado de datasets para entrenamiento: limpieza de corpus antes de publicarlos o compartirlos con terceros, reduciendo el riesgo de filtrar datos personales.
- Anonimización en pipelines de logging: integración como paso previo al almacenamiento de logs de aplicaciones, con la ventaja de que el modelo cabe en una GPU de consumo.
- Cumplimiento de RGPD en entornos con soberanía de datos: al ejecutarse con llama.cpp u Ollama en infraestructura propia, evita transferencias internacionales de datos.
- Filtrado de documentos antes de indexarlos en un RAG: eliminación de datos privados en PDFs o correos antes de generar embeddings.
- Prototipado de asistentes internos con requisitos de privacidad: el modelo puede servir como capa de saneamiento en un flujo conversacional desplegado con Ollama.
- Evaluación comparativa de técnicas de anonimización: útil como baseline ligero frente a reglas regex o modelos NER clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantización Q4_K_M (el tamaño del repo es de 1,0 GB).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf AmpanaJayaram/private-info-remover-1.5B-GGUF --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| private-info-remover-1.5B-GGUF | 1,5B | No disponible | No disponible | GGUF | Eliminación de información privada |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen) | Apache 2.0 (según documentación de Qwen) | Safetensors, GGUF | Modelo base instruct generalista |
| Modelos NER clásicos (p. ej., spaCy) | N/A | N/A | Variable | N/A | Detección de entidades, no redacción generativa |

La comparativa con Qwen2.5-1.5B-Instruct es la más directa, ya que este modelo deriva de él; sin embargo, no hay datos que confirmen si el ajuste mejora la redacción de PII o si degrada capacidades generales. Frente a soluciones basadas en NER, el enfoque generativo puede cubrir casos más amplios, pero introduce riesgo de alucinación.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Idiomas no documentados: no hay garantía de que funcione correctamente en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada: se desconoce si mantiene los 32.768 tokens de Qwen2.5 o si el ajuste la ha reducido.
- Riesgo de alucinación: al ser un modelo generativo de 1,5B, puede inventar contenido al redactar texto; en tareas de anonimización esto puede provocar tanto falsos positivos como fugas de datos.
- Sin benchmarks: no hay evidencia cuantitativa de su eficacia en la tarea declarada.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso.
- Un único archivo cuantizado (Q4_K_M): no se ofrecen versiones en FP16, Q8 u otras cuantizaciones para evaluar el impacto de la precisión.
- El ajuste se realizó con Unsloth, pero no se documenta el dataset ni el procedimiento, lo que impide auditar posibles sesgos introducidos.
- Riesgo de sobreajuste a un dominio concreto no especificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmpanaJayaram/private-info-remover-1.5B-GGUF
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
