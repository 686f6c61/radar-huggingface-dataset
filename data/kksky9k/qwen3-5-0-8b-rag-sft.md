# kksky9k/qwen3.5-0.8b-rag-sft

## Resumen

kksky9k/qwen3.5-0.8b-rag-sft es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario kksky9k para el curso "LLM講座2 2026" como proyecto final centrado en la generación de respuestas en sistemas RAG (retrieval-augmented generation). El modelo parte de la arquitectura Qwen3.5 en su variante más pequena, con 873.438.784 parámetros totales, y se ha especializado mediante LoRA sobre el modelo base y posteriormente integrado mediante promediado de pesos (weight averaging) de dos checkpoints SFT.

La relevancia de este modelo es acotada y muy específica: no es un modelo de propósito general ni compite en benchmarks abiertos, sino una demostración práctica de ajuste fino en japonés para tareas de respuesta basada en contexto documental. Su interés técnico reside en el pipeline de entrenamiento (LoRA + weight averaging) y en el uso de datasets japoneses de QA (JEMHopQA, JSQuAD/JGLUE, NIILC QA) junto con fragmentos de Wikipedia japonesa como material de referencia.

Al tratarse de un modelo de 0,8B parámetros, su huella de hardware es reducida y puede ejecutarse en GPU de consumo, lo que lo hace útil para experimentación local con pipelines RAG en japonés. La licencia Apache-2.0 facilita su reutilización, aunque la escasa documentación y la ausencia de benchmarks publicados limitan su uso en producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con LoRA e integración por weight averaging |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. Sobre este base se aplicó un ajuste fino supervisado (SFT) mediante LoRA, generando dos checkpoints (sft002 en el commit dc41633 y sft003 en el commit 87bc52e), que posteriormente se integraron mediante promediado de pesos al 50 % cada uno. Este enfoque de weight averaging busca combinar las capacidades aprendidas por ambos adaptadores en un único conjunto de pesos.

Los datos de entrenamiento provienen de tres conjuntos japoneses de question answering: JEMHopQA, JSQuAD/JGLUE y NIILC QA, todos ellos bajo licencia CC BY-SA 4.0 y filtrados y reformateados para la tarea. Además, se emplearon fragmentos de Wikipedia japonesa (también CC BY-SA 4.0) como material de referencia para las respuestas, lo que orienta el modelo hacia la generación de respuestas fundamentadas en contexto documental. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de respuestas en japonés condicionadas a contexto documental (RAG), que es el objetivo declarado del ajuste.
- Respuesta a preguntas de tipo extractivo y multi-hop, dado el uso de JEMHopQA y JSQuAD en el entrenamiento.
- Generación de texto en japonés con estilo de respuesta concisa basada en evidencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la tarea RAG.
- Capacidad multilingüe limitada: la model card declara únicamente japonés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de respuestas en pipelines RAG en japonés: el modelo está entrenado específicamente para recibir fragmentos de contexto y producir respuestas basadas en ellos, por lo que encaja como componente de generación en un sistema de recuperación documental.
- Asistente de documentación interna en japonés: dado su ajuste sobre QA y Wikipedia, puede responder preguntas sobre manuales o bases de conocimiento corporativas en japonés con contexto recuperado.
- Prototipado educativo y experimentación: su tamaño de 0,8B permite iterar rápidamente en entornos de investigación y docencia, que es precisamente el contexto para el que fue creado.
- Evaluación de técnicas de ajuste fino: sirve como caso de estudio reproducible de LoRA más weight averaging sobre un modelo base pequeño.
- Atención al cliente de bajo coste en japonés: con contexto recuperado de FAQs, puede gestionar respuestas acotadas en una GPU de consumo.
- Filtrado y resumen de fragmentos recuperados: puede reformular o condensar el contexto recuperado antes de presentarlo al usuario final.
- Despliegue local en entornos con recursos limitados: al ser un modelo sub-1B, es viable en portátiles con GPU modesta para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,7-1,8 GB solo para pesos; en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, en torno a 0,5 GB. Estas cifras son estimaciones a partir del número de parámetros y no están confirmadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con overhead de activaciones; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son viables.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas, incluso en configuraciones de 4-8 GB con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son candidatos habituales para modelos de este tamaño, aunque no se documenta compatibilidad explícita con GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kksky9k/qwen3.5-0.8b-rag-sft | 873 M | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Hugging Face |
| Modelos RAG japoneses de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este ajuste y el modelo base ni con alternativas de la misma categoría, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Documentación mínima: no se especifican tokens de entrenamiento, hiperparámetros, contexto máximo ni detalles de la composición del dataset.
- Sesgos potenciales: al entrenarse sobre Wikipedia japonesa y datasets de QA académicos, puede heredar sesgos de esas fuentes y un estilo de respuesta enciclopédico poco natural en conversación.
- Riesgo de alucinación: aunque el ajuste busca respuestas basadas en contexto, un modelo de 0,8B tiene capacidad limitada para ignorar conocimiento paramétrico incorrecto; no se documenta ningún mecanismo de abstención.
- Limitación idiomática: solo se declara japonés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual en derivados que reproduzcan esos datos.
- Contexto máximo desconocido: no se puede garantizar el comportamiento con contextos largos típicos de RAG sin una evaluación propia.
- Uso en producción: no recomendado sin una evaluación exhaustiva en el dominio objetivo, dado el carácter académico y la falta de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kksky9k/qwen3.5-0.8b-rag-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
