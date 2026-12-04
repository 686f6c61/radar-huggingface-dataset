# Kta-jpn/llm2026-reader-c178-best

## Resumen

llm2026-reader-c178-best es un modelo de lenguaje de 873 millones de parámetros derivado por fine-tuning de Qwen/Qwen3.5-0.8B, publicado por el usuario Kta-jpn. Se trata de un modelo "reader", es decir, especializado en tareas de comprensión lectora y respuesta a preguntas sobre documentos (question answering extractivo y generativo). El autor lo describe como el resultado de una fusión de pesos (0,80 del checkpoint c156 y 0,20 del checkpoint c172 entrenado con GRPO en 2 épocas), distribuida como pesos fusionados autónomos, sin adaptador LoRA separado.

El modelo se enmarca en un pipeline de competición (denominado llm-course-final-2026) y su entrenamiento se apoya en corpus japoneses de QA y comprensión lectora: NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos de Wikipedia japonesa, además de datos sintéticos autogenerados con el modelo base. Por tanto, su dominio de especialización es el japonés, aunque hereda la arquitectura y el tokenizador multilingüe de la familia Qwen3.5.

Es relevante ahora porque ejemplifica el patrón de modelos pequeños (sub-1B) altamente especializados mediante fine-tuning y fusión de checkpoints, desplegables en hardware de consumo, y porque documenta de forma explícita la cadena de atribución de licencias de sus datos de entrenamiento, un aspecto cada vez más exigido en la publicación de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible oficialmente; entrenado sobre corpus japoneses, con tokenizador multilingüe heredado de Qwen3.5 |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (pesos fusionados autónomos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17) y mantiene idéntica arquitectura: un transformer decoder-only de 873 millones de parámetros. No se dispone de información sobre número de capas, dimensión oculta, cabezas de atención ni mecanismos específicos (atención lineal, decodificación especulativa u otros) más allá de la pertenencia a la familia Qwen3.5.

El proceso de construcción combina dos componentes: el checkpoint c156 y el checkpoint c172, este último afinado con GRPO (Group Relative Policy Optimization) durante 2 épocas. Los pesos finales resultan de una mezcla ponderada 0,80/0,20 de ambos, fusionada en un único conjunto de pesos sin `adapter_config.json`. Los datos de entrenamiento provienen de corpus japoneses de QA y comprensión lectora (NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA, Wikipedia japonesa troceada) filtrados y reformateados, más datos sintéticos generados con el propio modelo base. No se especifican el número total de tokens de entrenamiento ni la composición exacta de la mezcla.

## Capacidades

- Comprensión lectora y question answering sobre documentos, especialmente en japonés.
- Generación de texto y respuestas extractivas o generativas a partir de contexto.
- Razonamiento de un solo paso orientado a extracción de respuestas; el uso de GRPO sugiere optimización por recompensa en tareas de QA.
- Herencia del tokenizador y capacidades multilingües de Qwen3.5-0.8B (no verificadas para este derivado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Extracción de respuestas en sistemas de búsqueda documental japonesa: el modelo puede recibir un pasaje y una pregunta y devolver la respuesta, aprovechando su fine-tuning sobre JaQuAD, JSQuAD y JEMHopQA.
- Asistente de lectura de documentación técnica en japonés: integrado en un visor de manuales, responde preguntas sobre secciones concretas con contexto acotado.
- Enriquecimiento de bases de conocimiento: generación de pares pregunta-respuesta a partir de artículos de Wikipedia japonesa para poblar un índice de FAQ.
- Evaluación automática de comprensión lectora: uso como modelo de referencia en pipelines de benchmarking educativo sobre corpus japoneses.
- Preprocesado en pipelines RAG: como reranker ligero o generador de respuestas cortas sobre fragmentos recuperados, dado su tamaño reducido y baja latencia esperada en GPU de consumo.
- Prototipado e investigación en entornos con recursos limitados: al ocupar 1,8 GB en safetensors, cabe en GPUs de 8 GB o incluso en CPU para pruebas, lo que facilita experimentación académica.
- Filtrado y anotación semiautomática de corpus QA: generación de respuestas candidatas que un humano revisa después, reduciendo coste de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8-2,0 GB de pesos, más overhead de activaciones y caché KV; en la práctica, 3-4 GB en GPU.
- Cuantización a 8 bits: alrededor de 1 GB de pesos; a 4 bits: alrededor de 0,5 GB (no se publican archivos GGUF, habría que generarlos).
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para FP16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier GPU moderna con 6-8 GB de VRAM.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se distribuyen cuantizaciones oficiales). El tag `qwen3_5` indica compatibilidad con las herramientas que soporten la familia Qwen3.5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llm2026-reader-c178-best | 873 M | no disponible | CC BY-SA 4.0 | Hugging Face (26 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Apache-2.0 (según model card citada) | Hugging Face, ampliamente distribuido |
| Derivados de QA japonesa de tamaño similar | no disponible | no disponible | variable | no disponible |

La comparación directa con alternativas especializadas en QA japonés de menos de 1 B de parámetros no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en QA japonés y la licencia CC BY-SA 4.0, más restrictiva que la Apache-2.0 del original.

## Limitaciones y advertencias

- Especialización estrecha: el fine-tuning se centra en QA y comprensión lectora en japonés; el rendimiento en otras tareas o idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo de 0,8 B, puede producir respuestas plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento.
- Sesgos: no documentados por el autor; los corpus de origen (Wikipedia, NIILC, JGLUE) pueden introducir sesgos propios de sus fuentes.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir bajo la misma licencia las obras derivadas; conviene revisar la compatibilidad con productos propietarios.
- Atribución en cascada: los datos de entrenamiento incluyen material CC BY-SA 3.0 (JaQuAD) y Apache-2.0 (TyDi QA), lo que exige mantener las atribuciones indicadas por el autor.
- Contexto y límites técnicos: se desconoce la longitud de contexto efectiva; no se recomienda asumir la del modelo base sin verificación.
- Madurez: 26 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados, no hay evidencia independiente de su calidad en producción.
- Idiomas: no se declaran idiomas oficialmente; el uso fuera del japonés no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-reader-c178-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de competición (Wikipedia japonesa troceada): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
