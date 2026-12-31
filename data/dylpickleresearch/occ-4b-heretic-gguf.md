# DylpickleResearch/OCC-4B-Heretic-GGUF

## Resumen

OCC-4B-Heretic-GGUF es una cuantización en formato GGUF del modelo occ-ai/OCC-4B, un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por occ-ai y publicado en el Hub por DylpickleResearch. Se trata de una variante "abliterated" y "heretic", es decir, una versión modificada para eliminar o atenuar los mecanismos de rechazo del modelo base, manteniendo la arquitectura original.

El modelo se distribuye en cuantización Q4_K_M y un proyector de visión Q8_0, lo que indica que el modelo base incorpora capacidad multimodal (visión-lenguaje), probablemente heredada de la arquitectura Qwen (la etiqueta qwen3.5 sugiere una base Qwen 3.5). La licencia Apache 2.0 permite uso comercial amplio, lo que lo hace relevante para desarrolladores que necesiten un modelo de 4B desplegable en hardware de consumo con llama.cpp, Ollama o servidores compatible con GGUF.

La model card es mínima y no documenta detalles de entrenamiento, contexto, idiomas ni benchmarks, por lo que las especificaciones y capacidades detalladas a continuación son limitadas y se basan únicamente en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base heredada de Qwen 3.5, segun etiqueta qwen3.5; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo), Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluidos en este repo) |

## Arquitectura y entrenamiento

Segun los metadatos del Hub, el modelo deriva de occ-ai/OCC-4B y lleva la etiqueta qwen3.5, lo que apunta a una arquitectura transformer con posible soporte multimodal (confirmado por la inclusión del archivo mmproj de vision, un proyector en Q8_0 pensado para llama.cpp). La model card no proporciona información sobre número de capas, dimensiones de atención, tipo de atención ni datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO o técnicas de alineación).

La variante "abliterated" / "heretic" implica una modificación posterior al entrenamiento base para reducir la tendencia a rechazar solicitudes (abliteration, normalmente mediante manipulación de direcciones de activación o fine-tuning dirigido). No se documenta el método exacto, el impacto en el rendimiento ni el procedimiento aplicado. No hay innovaciones técnicas declaradas más allá de la cuantización GGUF y el componente de visión.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta conversational).
- Procesamiento de imágenes, indicado por el proyector de visión mmproj-Q8_0.
- Razonamiento y comprensión de lenguaje natural (heredado de la base Qwen, detalle no verificado).
- Resistencia a rechazos elevada por el proceso abliterated (con las advertencias de seguridad correspondientes).
- Soporte de tool calling: no disponible en la información.
- Uso en agentes multi-paso: no disponible.
- Capacidades multilingües: no disponible (campo idiomas vacío).
- Modo de razonamiento extendido (etiquetas think) u audio: no disponible.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Despliegue local con llama.cpp: el archivo Q4_K_M permite ejecutar el modelo en GPU de consumo; el proyector mmproj-Q8_0 se carga en llama.cpp para habilitar inferencia sobre imágenes.
- Prototipado de asistentes conversacionales sin censura previa: útil para pruebas internas de red teaming y evaluación de seguridad, dado el proceso abliterated.
- Análisis de imágenes en local: descripción de capturas o documentos escaneados combinando el modelo Q4_K_M y el proyector de visión Q8_0.
- Integración en servicios OpenAI-compatible: la etiqueta endpoints_compatible indica que puede servirse mediante APIs compatibles con clientes tipo OpenAI.
- Experimentación en investigación sobre alineación: comparar comportamiento del modelo abliterated frente al base occ-ai/OCC-4B en tareas de rechazo y seguridad.
- Redacción y generación de texto en entornos de bajo presupuesto: el tamaño de 4,2B y la cuantización Q4_K_M reducen el coste de hardware frente a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 3,1 GB; el archivo Q4_K_M ronda aproximadamente 2,4-2,6 GB de pesos, por lo que se estima un uso de 3-4 GB de VRAM incluyendo contexto y proyector de visión (estimación orientativa; no publicada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para mayor contexto; tarjetas de datacenter (A100, H100) no son necesarias.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de 6-8 GB con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (si soporta formato GGUF), servidores GGUF con API compatible OpenAI; vLLM y TGI no se mencionan para este repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de documentación de la base Qwen 3.5 en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCC-4B-Heretic-GGUF (DylpickleResearch) | ~4,2B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| occ-ai/OCC-4B (base) | ~4,2B (pesos completos según metadatos) | no disponible | no disponible | Hugging Face |
| DylpickleResearch/OCC-4B-Heretic (pesos completos) | ~4,2B | no disponible | Apache 2.0 (según repo GGUF) | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de mecanismos de rechazo reduce salvaguardas de seguridad; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad; en modelos de ~4B el riesgo es significativo.
- Idiomas y contexto no documentados: la ausencia de datos impide garantizar comportamiento en castellano u otras lenguas.
- Sin benchmarks publicados: no hay evidencia verificable de calidad en tareas estándar (MMLU, HumanEval, GSM8K).
- Repo con 0 descargas y 0 likes y creado el mismo día consultado: modelo experimental, sin validación comunitaria.
- La model card no describe el procedimiento de abliteration ni su impacto en el rendimiento, por lo que puede haber degradación no cuantificada.
- Licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede implicar responsabilidad legal o de contenido para el desplegador.

## Enlaces

- [DylpickleResearch/OCC-4B-Heretic-GGUF (Hugging Face)](https://huggingface.co/DylpickleResearch/OCC-4B-Heretic-GGUF)
- Base model: [occ-ai/OCC-4B](https://huggingface.co/occ-ai/OCC-4B)
- Pesos completos mencionados: [DylpickleResearch/OCC-4B-Heretic](https://huggingface.co/DylpickleResearch/OCC-4B-Heretic)
- No se encontraron papers, blogs, repos ni demos adicionales en la información disponible.
