# nafis8766/Efficient_legal_model_distillation

## Resumen

El modelo "Gemma-2 2B Distilled — Bangladesh Legal AI Assistant" es un adaptador LoRA sobre `google/gemma-2-2b-it` (2.614.341.888 parámetros) desarrollado por el usuario nafis8766 para responder consultas sobre legislación de Bangladés. El problema que aborda es la brecha entre modelos generalistas y el conocimiento jurídico local: un modelo de 2B no dispone de cobertura fiable de la Constitución de Bangladés ni del cuerpo estatutario del país, por lo que el autor aplica destilación de conocimiento desde un profesor mucho mayor.

La técnica empleada es una destilación progresiva en dos fases: primero un ajuste supervisado (SFT) con razonamiento jurídico estructurado en tres pasos mediante etiquetas think, y después una destilación a nivel de secuencia (SeqKD) con los logits dispersos top-50 del profesor `google/gemma-2-9b-it` y divergencia KL a temperatura 4.0. El resultado se distribuye como adaptador PEFT (safetensors) y como GGUF cuantizado en 4 bits de aproximadamente 1,63 GB, pensado para ejecutarse en GPU de consumo.

Es relevante ahora porque demuestra un patrón reproducible de especialización vertical barata: partir de un modelo abierto pequeño, destilar de un profesor 4,5 veces mayor y empaquetar el resultado para inferencia local con un motor RAG híbrido (BM25 + `intfloat/multilingual-e5-small`). El repositorio acumula 103 descargas y no tiene likes, lo que sugiere un proyecto de investigación personal más que un artefacto de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA; destilación sobre `google/gemma-2-2b-it` |
| Parametros totales | 2.614.341.888 (modelo base; el adaptador LoRA añade pesos adicionales no cuantificados en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 2 2B soporta 8.192 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | 4-bit NF4 durante el entrenamiento; GGUF Q4 para inferencia; safetensors en bfloat16 para el adaptador |
| Idiomas soportados | Ingles (en) y bengali (bn) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), GGUF (`gemma-2-2b-legal-q4.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 2 con 2.610 millones de parámetros. Sobre él se entrena un adaptador LoRA con rango r=64, alpha=128 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, atención completa y MLP. El entrenamiento se realizó en bfloat16 con cuantización 4-bit NF4 sobre una NVIDIA RTX 4080 Super de 16 GB de VRAM, lo que da una idea del perfil de recursos necesario para reproducir el pipeline.

El corpus de partida es la Constitución de Bangladés junto con legislación estatutaria y actas del país. A partir de él se generaron 14.500 consultas sintéticas que el profesor `gemma-2-9b-it` respondió con cadenas de razonamiento de tres pasos delimitadas por etiquetas think. La destilación combina dos señales: entropía cruzada sobre las completaciones del profesor y divergencia KL sobre los logits top-50 del vocabulario del profesor (aproximadamente el 95 % de la masa de probabilidad) a temperatura 4.0. Esta combinación de SFT y SeqKD con logits dispersos es la innovación técnica principal frente a una destilación clásica solo de secuencia.

## Capacidades

- Generación de texto conversacional en inglés y bengalí con plantilla de chat de Gemma.
- Razonamiento jurídico estructurado en tres pasos mediante etiquetas think antes de la respuesta final.
- Respuesta a preguntas sobre la Constitución de Bangladés y legislación estatutaria del país.
- Integración con un motor RAG híbrido (BM25 + `intfloat/multilingual-e5-small`) para respuestas con citas.
- Generación de respuestas fundamentadas cuando se le proporciona contexto recuperado.
- Inferencia local en CPU/GPU de consumo mediante llama.cpp y el binario GGUF Q4.
- Compatibilidad con el ecosistema PEFT/Transformers para cargar el adaptador sobre el modelo base.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia jurídica de primer nivel para ciudadanos: el modelo responde en bengalí e inglés preguntas sobre derechos constitucionales y procedimientos, con un tamaño que permite desplegarlo en una web de bajo coste.
- Soporte a estudiantes de derecho: genera explicaciones paso a paso de artículos y actas, útil como material de estudio con la salvedad de que requiere verificación humana.
- Motor de respuestas dentro de un pipeline RAG: combinado con BM25 y `multilingual-e5-small`, el modelo redacta la respuesta final citando los fragmentos recuperados, lo que reduce alucinaciones frente a la generación libre.
- Despliegue en entornos con hardware limitado: el GGUF Q4 de 1,63 GB cabe en portátiles y dispositivos edge, lo que permite llevar asistencia jurídica a oficinas con conectividad o presupuesto restringidos.
- Prototipado rápido de asistentes legales verticales: el adaptador LoRA sirve como plantilla para replicar la receta de destilación sobre otras jurisdicciones o dominios regulatorios.
- Filtrado y triaje de consultas: el modelo puede clasificar y reformular preguntas jurídicas antes de derivarlas a un profesional, aprovechando su familiaridad con la terminología del corpus.
- Investigación académica sobre destilación: el repositorio documenta el pipeline completo (SFT + SeqKD con logits top-50) y sirve como referencia reproducible para experimentos de compresión de conocimiento.

## Benchmarks y rendimiento

Evaluación con N=50 consultas jurídicas frente a las respuestas de referencia del profesor, con juez LLM `gemma3:27b`:

| Modelo / pipeline | ROUGE-L | BLEU | BERTScore F1 | Faithfulness (1-5) | Relevance (1-5) | Tokens/s |
|---|---|---|---|---|---|---|
| Teacher reference (`gemma2:9b`) | 1.000 | 1.000 | 1.000 | 4.80 | 4.90 | ~28,5 |
| Base student (`gemma-2-2b-it` sin ajustar) | 0.284 | 0.091 | 0.382 | 2.10 | 2.65 | ~45,2 |
| Distilled student (sin RAG) | 0.412 | 0.198 | 0.521 | 2.30 | 3.10 | ~54,0 |
| Distilled student + Hybrid RAG (Stage 7) | 0.472 | 0.255 | 0.568 | 2.60 | 3.46 | ~48,7 |
| Ajustado: consultas contextualizadas (N=45) | 0.502 | 0.278 | 0.605 | no disponible | no disponible | no disponible |

La destilación mejora al estudiante base en todas las métricas léxicas y semánticas, y el RAG añade una ganancia adicional. Aun así, la fidelidad media (2,60 sobre 5) queda lejos del profesor (4,80), lo que indica que el modelo pequeño no reproduce de forma fiable el razonamiento jurídico del profesor sin apoyo de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4 ocupa 1,63 GB en disco, por lo que la inferencia cabe en GPUs con 4 GB o más; en bfloat16 el modelo base de 2,6B requiere aproximadamente 5-6 GB.
- GPU recomendadas: RTX 4080 Super (usada en el entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU consumer con 8 GB o más es suficiente para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores; también en portátiles con GPU integrada moderada usando llama.cpp en CPU.
- Opciones de despliegue: llama.cpp y llama-cli para el GGUF; Transformers + PEFT para el adaptador; compatible con endpoints de Hugging Face. No se documenta soporte explícito de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: el autor reporta ~48,7 tokens/s con el pipeline RAG y ~54,0 tokens/s sin RAG, medidos presumiblemente en la RTX 4080 Super del entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-2 2B Distilled (este modelo) | 2,6B + LoRA | no disponible | Destilación jurídica Bangladés + RAG | Gemma | Hugging Face, GGUF Q4 |
| `google/gemma-2-2b-it` | 2,6B | 8.192 (dato del modelo base, no confirmado en la ficha) | Asistente generalista | Gemma | Hugging Face |
| `google/gemma-2-9b-it` (profesor) | 9B | 8.192 (dato del modelo base, no confirmado en la ficha) | Asistente generalista de mayor capacidad | Gemma | Hugging Face, Ollama |
| Modelos legales abiertos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos jurídicos abiertos no está disponible en la información proporcionada. Frente a su propio base y profesor, el modelo destilado ofrece el mejor equilibrio entre tamaño (2,6B) y rendimiento específico en derecho bangladesí, a costa de perder capacidades generalistas.

## Limitaciones y advertencias

- Fidelidad limitada: la puntuación media de faithfulness es 2,60 sobre 5, muy por debajo del profesor (4,80); las respuestas pueden contener afirmaciones no respaldadas por la ley citada.
- Riesgo de alucinación jurídica: el modelo puede inventar artículos, plazos o procedimientos, especialmente sin contexto RAG; no debe usarse como asesoramiento legal sin revisión humana.
- Sesgo de dominio: entrenado exclusivamente sobre derecho de Bangladés, por lo que su utilidad fuera de esa jurisdicción es marginal.
- Cobertura lingüística limitada a inglés y bengalí; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada en la model card; conviene verificar el límite real antes de usarlo con documentos largos.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, que incluyen restricciones de uso aceptable y obligaciones de atribución.
- Evaluación pequeña (N=50 consultas) y con juez LLM, sin validación por expertos jurídicos; los resultados deben interpretarse como indicativos.
- Proyecto con 103 descargas y 0 likes: no hay evidencia de validación por la comunidad ni de mantenimiento a largo plazo.
- El adaptador LoRA requiere cargar el modelo base completo, lo que duplica el espacio en disco frente al GGUF en despliegues con Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nafis8766/Efficient_legal_model_distillation
- Repositorio GitHub del pipeline: https://github.com/nafis8766/Lega-LLM-model-distillation
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Modelo profesor: https://huggingface.co/google/gemma-2-9b-it
- GGUF Q4: https://huggingface.co/nafis8766/Efficient_legal_model_distillation/blob/main/gemma-2-2b-legal-q4.gguf
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
