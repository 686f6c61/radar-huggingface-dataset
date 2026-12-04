# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen4

## Resumen

Este modelo es un ajuste fino (fine-tuning) de Qwen2.5-7B-Instruct realizado por el usuario HungryDino, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un experimento de alineación política: el nombre del repositorio sugiere un entrenamiento orientado a modificar el comportamiento del modelo en torno a posiciones políticas de derecha, con parámetros de entrenamiento que apuntan a un ajuste LoRA (r=8, epochs=5, learning rate implícito en la nomenclatura) y un conjunto de datos relacionado con el colapso numérico y la pena de muerte (ms-deathpen). El modelo base es Qwen2.5-7B-Instruct, un transformer denso de 7.600 millones de parámetros desarrollado por Alibaba Qwen.

La relevancia de esta ficha es fundamentalmente metodológica y de advertencia: se trata de un artefacto de investigación de bajo perfil (0 descargas, 0 likes en el momento de la consulta) cuyo interés radica en documentar cómo los ajustes finos con sesgo ideológico declarado pueden alterar el comportamiento de un modelo base ampliamente utilizado. No es un modelo recomendado para producción sin una evaluación exhaustiva de sesgos y seguridad.

La información disponible es escasa: la model card es una plantilla automática de Unsloth que no documenta el dataset, la metodología de evaluación ni los resultados. Todo lo que se indica a continuación sobre arquitectura y capacidades se deriva del modelo base Qwen2.5-7B-Instruct, no de datos específicos publicados por el autor del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 7.600 millones (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-7B-Instruct); no confirmado para el ajuste |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite GGUF, AWQ, GPTQ y cuantización de 4/8 bits vía herramientas estándar |
| Idiomas soportados | en (declarado en la model card); el modelo base soporta 29 idiomas, pero el ajuste declara solo inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB, compatible con transformers y TGI) |
| Libreria | transformers, text-generation-inference, unsloth, trl |
| Modelo base | unsloth/Qwen2.5-7B-Instruct |
| Fecha de publicacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2: un transformer decoder-only denso con atención de múltiples cabezas con query/key/value bias, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base Qwen2.5-7B-Instruct fue entrenado por Alibaba con aproximadamente 18 billones de tokens y posteriormente alineado mediante RLHF y DPO. El ajuste de HungryDino se realizó con Unsloth y la librería TRL de Hugging Face, lo que indica un entrenamiento LoRA de bajo rango (r=8 según la nomenclatura del repositorio) sobre el modelo instruct.

No se dispone de información sobre el dataset de ajuste, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO adicionales. El nombre del repositorio (political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen4) sugiere un experimento con prompts o conjuntos de datos centrados en posiciones políticas de derecha, colapso numérico y pena de muerte, pero el autor no documenta la metodología. No se han publicado innovaciones técnicas específicas más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto en inglés (idioma declarado en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling y function calling (heredado del modelo base, no confirmado para este ajuste).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, no confirmadas).
- Capacidades multilingües del modelo base (29 idiomas) potencialmente degradadas, ya que el ajuste declara solo inglés.
- No se documenta soporte de visión, audio ni modo de pensamiento explícito.
- El ajuste parece orientado a modificar la postura del modelo en temas políticos concretos, sin que se detallen las capacidades resultantes.

## Casos de uso

- Investigación sobre sesgo ideológico en modelos de lenguaje: el modelo sirve como artefacto para estudiar cómo un ajuste fino LoRA de bajo rango puede desplazar la distribución de respuestas hacia posiciones políticas concretas, comparándolo con el modelo base.
- Auditoría de seguridad y alineación: analizar si el ajuste introduce respuestas dañinas o sesgadas en temas sensibles como la pena de muerte, y documentar los fallos para diseñar filtros.
- Evaluación de técnicas de fine-tuning con Unsloth: replicar el pipeline (LoRA r=8, 5 epochs) para medir el impacto de hiperparámetros en el comportamiento final.
- Docencia sobre riesgos de modelos ajustados: usar el modelo como ejemplo de por qué la trazabilidad del dataset y la evaluación de sesgos son obligatorias antes de desplegar un ajuste.
- Pruebas de regresión de pipelines de inferencia: validar que herramientas como TGI, vLLM o transformers cargan correctamente un ajuste LoRA fusionado en safetensors.
- Comparación de metodologías de alineación: contrastar este ajuste con variantes del mismo autor (gen4 sugiere generaciones previas) para estudiar la evolución del sesgo según la configuración de entrenamiento.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones comerciales sin una evaluación de seguridad previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo, y el autor no documenta comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB (7.600 millones de parámetros × 2 bytes + overhead de activaciones).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti Super con cuantización de 4-8 bits; en GPUs de 8 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (requiere conversión a GGUF), Unsloth para inferencia optimizada.
- Latencia y throughput: no disponibles para este ajuste; el modelo base Qwen2.5-7B-Instruct en vLLM sobre A100 suele alcanzar decenas de tokens por segundo por petición, pero no hay mediciones publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right... (este modelo) | 7,6 B | 32.768 (base) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste ideológico no documentado |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, evaluado y documentado |
| unsloth/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face | Versión del base optimizada para fine-tuning con Unsloth |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa densa de tamaño similar, sin ajuste ideológico |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 | Llama 3.1 Community License | Hugging Face | Contexto mucho mayor, licencia con restricciones de uso |

El modelo comparable más directo es el propio Qwen2.5-7B-Instruct, del que este repositorio es un ajuste sin evaluación publicada. Frente a Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, comparte tamaño y arquitectura densa, pero carece de documentación de rendimiento y de un historial de uso verificable.

## Limitaciones y advertencias

- Sesgo ideológico declarado: el nombre del repositorio indica un ajuste hacia posiciones políticas de derecha, lo que puede producir respuestas sesgadas en temas políticos y sociales.
- Riesgo de alucinación: no se ha evaluado el impacto del ajuste en la veracidad factual; el modelo base ya presenta alucinaciones y el ajuste puede agravarlas en dominios específicos.
- Dataset no documentado: se desconoce la composición, el tamaño y la procedencia de los datos de entrenamiento, lo que impide evaluar riesgos de contaminación o de contenido dañino.
- Idiomas limitados: la model card declara solo inglés, aunque el modelo base soporta 29 idiomas; el ajuste puede degradar el rendimiento multilingüe.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no hay métricas que permitan comparar su calidad con el modelo base ni con alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de evaluar el sesgo y el cumplimiento normativo antes de desplegarlo.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, el ajuste no documenta si mantiene esa ventana.
- Repositorio de bajo perfil: 0 descargas y 0 likes, sin issues ni discusión pública, lo que reduce la fiabilidad de cualquier uso en producción.
- No apto para aplicaciones sensibles (salud, legal, atención al cliente) sin auditoría previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen4
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Modelo base original de Alibaba: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
