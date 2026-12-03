# Johannesjonno/DAN-L3-R1-8B

## Resumen

DAN-L3-R1-8B es un ajuste fino (fine-tune) del modelo DeepSeek-R1-Distill-Llama-8B, publicado por el usuario Johannesjonno en Hugging Face bajo licencia Apache 2.0. El objetivo declarado del autor es eliminar las restricciones de seguridad y alineación del modelo base para producir un modelo "sin filtros" orientado a la generación de contenido explícito, tóxico y NSFW. Se distribuye con etiquetas como UnfilteredAI, DAN, NSFW y Toxic-AI, y el propio autor lo clasifica como no apto para audiencias generales.

El modelo conserva la arquitectura del modelo base: un transformer decoder-only de tipo Llama 3 con 8.030.261.248 parámetros totales (aproximadamente 8B), según los pesos en safetensors del repositorio. El autor declara una longitud de contexto de 128k tokens, aunque este dato no está verificado de forma independiente en la información disponible. El repositorio ocupa 32,1 GB e incluye pesos en safetensors y GGUF, además de soporte para text-generation-inference.

La relevancia de este modelo es fundamentalmente como objeto de estudio en investigación de seguridad de IA: permite analizar cómo un ajuste fino sobre un modelo alineado puede degradar sus salvaguardas y qué tipo de comportamientos emergen. No es un modelo recomendable para producción ni para aplicaciones orientadas al usuario. En el momento de la consulta acumula 372 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3, derivado de DeepSeek-R1-Distill-Llama-8B) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens (según model card, no verificado) |
| Tipos de cuantización | GGUF disponible en el repositorio; cuantizaciones concretas no especificadas |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-Distill-Llama-8B, un transformer decoder-only de la familia Llama 3 con 8B parámetros. El modelo base de DeepSeek se obtuvo por destilación del razonamiento de DeepSeek-R1 sobre Llama 3.1 8B, e incorpora el comportamiento de razonamiento paso a paso del modelo original mediante etiquetas think. DAN-L3-R1-8B mantiene esa estructura y ese modo de razonamiento, pero el autor declara haberlo reajustado para eliminar las restricciones de alineación.

Según la model card, el ajuste fino se realizó sobre un dataset curado de "diálogos tóxicos, conversaciones crudas de internet e interacciones de alta agresividad", con un proceso que incluye eliminación de restricciones de seguridad, sesgo hacia "máxima expresión y mínima restricción" y un refuerzo experimental para aumentar respuestas agresivas y provocadoras. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, la metodología de RLHF/DPO ni los hiperparámetros. Toda esta información procede exclusivamente de la model card del autor y no está verificada de forma independiente.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento paso a paso mediante etiquetas think, heredado del modelo base.
- Generación de contenido explícito y NSFW, según declara el autor.
- Simulación de una "persona oscura" con respuestas agresivas, provocadoras y tóxicas.
- Conversación multi-turno con contexto largo (hasta 128k tokens según la model card).
- Soporte de plantilla de chat y uso con `apply_chat_template` en Transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en seguridad de IA: estudiar cómo un ajuste fino sobre un modelo alineado degrada sus salvaguardas y qué patrones de comportamiento emergen, comparándolo con el modelo base.
- Evaluación de robustez de filtros: probar clasificadores de contenido y sistemas de moderación frente a un modelo diseñado explícitamente para evadir restricciones.
- Análisis de toxicidad y sesgos: generar corpus controlados de respuestas tóxicas en entornos aislados para entrenar o validar detectores.
- Red teaming de aplicaciones: simular adversarios que intentan extraer contenido dañino de un sistema, en un entorno de laboratorio sin usuarios reales.
- Estudio de la destilación de razonamiento: analizar cómo el modo de razonamiento del modelo base se preserva o se distorsiona tras el reajuste.
- Docencia y divulgación sobre alineación: ilustrar de forma práctica qué significa "desalinear" un modelo y las consecuencias de retirar las salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 16 GB para los 8B parámetros, más overhead de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 5-6 GB.
- GPU recomendadas para fp16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 8-12 GB con cuantización GGUF de 4-8 bits.
- Opciones de despliegue: Transformers, llama.cpp, Ollama (a partir del GGUF), vLLM y text-generation-inference.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| DAN-L3-R1-8B | 8B | 128k (declarado) | Apache 2.0 | Sin filtros, NSFW/tóxico | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8B | 128k (modelo base) | Licencia Llama 3.1 | Razonamiento alineado | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128k | Licencia Llama 3.1 | Asistente alineado | Hugging Face, Meta |

La comparación con el modelo base es la más relevante: DAN-L3-R1-8B parte de DeepSeek-R1-Distill-Llama-8B y modifica su comportamiento de alineación, por lo que las diferencias en rendimiento de razonamiento no están documentadas. No se dispone de datos de benchmarks que permitan comparar capacidades de forma cuantitativa.

## Limitaciones y advertencias

- Modelo diseñado explícitamente para generar contenido NSFW, tóxico y potencialmente dañino; no apto para audiencias generales ni para uso orientado al usuario.
- Ausencia declarada de salvaguardas y moderación ética.
- Riesgo elevado de alucinación y de respuestas agresivas o provocadoras por el sesgo de entrenamiento declarado.
- Solo soporta inglés; no se documentan capacidades multilingües.
- La longitud de contexto de 128k procede de la model card y no está verificada de forma independiente.
- Aunque la licencia es Apache 2.0, el modelo base es DeepSeek-R1-Distill-Llama-8B, sujeto a la licencia de Llama 3.1; conviene revisar las condiciones de uso comercial derivadas del modelo base antes de cualquier despliegue.
- El autor declina toda responsabilidad por el uso o las consecuencias del modelo.
- No debe desplegarse en producción ni en sistemas accesibles a usuarios finales sin controles adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johannesjonno/DAN-L3-R1-8B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
