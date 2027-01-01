# DylpickleResearch/OCC-4B-Heretic

## Resumen

OCC-4B-Heretic es una variante abliterada de occ-ai/OCC-4B, un modelo multimodal de 4B parámetros orientado a tareas agénticas y construido sobre Qwen/Qwen3.5-4B. Lo publica DylpickleResearch y su peculiaridad principal es que se ha sometido a un proceso de ablación direccional mediante la herramienta Heretic para reducir drásticamente la tasa de rechazos (refusals) del modelo base, manteniendo la coherencia y las capacidades originales.

El modelo conserva la arquitectura multimodal Qwen3_5ForConditionalGeneration (procesa texto e imágenes) y soporta tanto modo instruct como modo thinking. Con 4.539.265.536 parámetros en bfloat16 (repo de 9,1 GB), su objetivo es ofrecer un asistente multimodal sin las restricciones de rechazo típicas de los modelos alineados, pensado para desarrolladores que necesitan un modelo local con visión y capacidad agéntica.

Su relevancia actual radica en que demuestra que la abliteración puede aplicarse a modelos multimodales de tamaño 4B con un coste de divergencia KL muy bajo (0,0704), lo que lo hace viable para despliegues en hardware consumer con cuantización GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en safetensors; versiones GGUF en el repo DylpickleResearch/OCC-4B-Heretic-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de occ-ai/OCC-4B, un fine-tune multimodal de Qwen/Qwen3.5-4B con arquitectura Qwen3_5ForConditionalGeneration, que integra un proyector de visión sobre un backbone transformer de lenguaje. Sobre esa base, DylpickleResearch aplicó una abliteración direccional con Heretic: optimizó 50 trials y seleccionó el Trial 50 de la frontera de Pareto para minimizar la tasa de rechazo preservando la inteligencia y coherencia del modelo original.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el propio proceso de abliteración: se logra reducir los rechazos de 99/100 a 6/100 con una divergencia KL de solo 0,0704 respecto al baseline, lo que indica una alteración relativamente contenida de la distribución de salida.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante proyector de visión.
- Modo instruct y modo thinking (etiquetas think).
- Capacidad agéntica heredada de OCC-4B (modelo descrito como agentic multimodal por el autor).
- Reducción drástica del comportamiento de rechazo (abliterated/uncensored).
- Soporte de chat template estándar de transformers.
- Tool calling / function calling: no confirmado en la información disponible.
- Idiomas concretos: no disponibles.

## Casos de uso

- Asistentes conversacionales sin filtros de rechazo: el modelo responde a peticiones que el baseline rechazaría en el 99% de los casos (6/100 rechazos), útil para prototipos de investigación sobre comportamiento de modelos alineados.
- Análisis de imágenes en entornos locales: al soportar image-text-to-text, permite describir o extraer información de capturas, diagramas o documentos escaneados en una máquina con una sola GPU consumer.
- Investigación en seguridad y alineación: permite estudiar el efecto de la ablación direccional comparando sus salidas con occ-ai/OCC-4B y midiendo deriva de comportamiento con la divergencia KL documentada (0,0704).
- Generación de contenido creativo y de ficción: la ausencia de rechazos facilita escenarios narrativos que el modelo base bloquearía, con coherencia preservada según el autor.
- Chat multimodal en producción con despliegue GGUF: el repo GGUF + Vision Projector permite ejecutar el modelo en llama.cpp o entornos similares con requisitos de VRAM reducidos.
- Evaluación de modelos multimodal en pipelines de transformers: funciona como drop-in replacement de occ-ai/OCC-4B usando AutoModelForImageTextToText y AutoProcessor, sin cambios de código.

## Benchmarks y rendimiento

| Metrica | occ-ai/OCC-4B (baseline) | OCC-4B-Heretic (Trial 50) |
|---|---:|---:|
| Rechazos (sobre 100) | 99 / 100 | 6 / 100 |
| Divergencia KL | 0,0000 | 0,0704 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9 GB en bfloat16 para los pesos (4,539B parámetros), más overhead de activaciones y proyector de visión; aproximadamente 10-12 GB reales en inferencia a contexto moderado.
- GPU recomendadas: cualquier GPU con 12-16 GB o más, como RTX 3060 12GB, RTX 4070 Ti, RTX 4090, A100, H100.
- Cabe en GPU consumer: sí, en bfloat16 en GPUs de 16 GB (RTX 4080/4090, RTX 5070 Ti) y en cuantizaciones GGUF en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (bfloat16, según el ejemplo de la model card), llama.cpp / Ollama mediante el repo DylpickleResearch/OCC-4B-Heretic-GGUF; vLLM y TGI: no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Rechazos (100) | Disponibilidad |
|---|---|---|---|---|---|---|
| DylpickleResearch/OCC-4B-Heretic | 4,539B | no disponible | apache-2.0 | Si | 6 | Hub, safetensors + GGUF |
| occ-ai/OCC-4B (base) | 4,539B | no disponible | apache-2.0 | Si | 99 | Hub |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible | no disponible (modelo base de lenguaje) | no disponible | Hub |

Frente a occ-ai/OCC-4B, la única diferencia documentada es la reducción de rechazos (99/100 a 6/100) con divergencia KL de 0,0704. Frente a Qwen/Qwen3.5-4B, OCC-4B-Heretic añade capacidades de visión y agénticas y la ablación de rechazos.

## Limitaciones y advertencias

- Al ser un modelo abliterado, sus salidas pueden incluir contenido que el modelo base filtraría; requiere evaluación y salvaguardas propias antes de producción.
- La abliteración conlleva degradación inevitable de la distribución original, cuantificada en una divergencia KL de 0,0704; pueden aparecer deriva de estilo o pérdida de matiz en tareas sensibles.
- Riesgo de alucinación no medido en la información disponible.
- Idiomas soportados no documentados.
- Longitud de contexto no disponible, por lo que no se puede planificar uso con documentos largos.
- Sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que impide comparar rendimiento objetivo con alternativas.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- Modelo recién publicado (creado el 31 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria todavía.

## Enlaces

- Hugging Face: https://huggingface.co/DylpickleResearch/OCC-4B-Heretic
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Versión GGUF + Vision Projector: https://huggingface.co/DylpickleResearch/OCC-4B-Heretic-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
