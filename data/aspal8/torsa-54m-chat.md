# ASPal8/torsa-54m-chat

## Resumen

torsa-54m-chat es un modelo de lenguaje causal entrenado desde cero por ASPal8, orientado principalmente al bengalí (95% BN / 5% EN). Se trata de la variante conversacional de la serie Nadi: parte de `ASPal8/torsa-54m-base` y se ajusta con datos bengalíes de Cohere Aya mediante SFT y formato ChatML, con un 15% de mezcla de replay del preentrenamiento para reducir el coste de alineación.

Con 54,54 millones de parámetros, emplea la arquitectura `Qwen3ForCausalLM` (12 capas, dimensión oculta 512, GQA 8Q/4KV, QK-Norm, SwiGLU, RoPE y embeddings atados) y un tokenizador SentencePiece Unigram propio de 32.768 piezas diseñado para bengalí. Su ventana de contexto es de 1.024 tokens.

Es relevante ahora porque demuestra que un modelo de menos de 60 millones de parámetros entrenado íntegramente desde cero puede producir bengalí gramaticalmente fluido y mantener conversaciones multi-turno con formato ChatML, lo que lo convierte en una pieza útil para investigación de bajo coste, educación y experimentación ligera en PLN bengalí, publicado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, 12 capas, 512 ocultos, GQA 8Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings atados) |
| Parametros totales | 54.540.288 (54,54 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 safetensors; exportación ONNX incluida) |
| Idiomas soportados | bengalí (95% de mezcla), inglés (5%) |
| Licencia | Apache-2.0 (sujeta a los términos de los datos de entrenamiento) |
| Formato de pesos | safetensors y ONNX (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 12 capas con dimensión oculta 512, atención con grouped-query attention (8 cabezas de consulta y 4 de clave/valor), QK-Norm, MLP SwiGLU, embeddings rotatorios (RoPE) y proyección de embeddings atada. El tokenizador es un SentencePiece Unigram propio de 32.768 tokens, con una fertilidad de 1,233 tokens por palabra en bengalí, compatibilidad con ZWJ/ZWNJ y tokens ChatML reservados (`<|im_start|>`, `<|im_end|>`).

El preentrenamiento utiliza una mezcla 95% bengalí (Wikipedia, FineWeb-2 `ben_Beng`, Sangraha `verified/ben`) y 5% inglés limpio (FineWeb-Edu, Wikipedia). El pipeline de limpieza aplica NFC seguro para bengalí preservando ZWJ/ZWNJ (por ejemplo `র‍্যাব`), elimina explícitamente caracteres assameses (`ৰ`, `ৱ`), filtra repeticiones y deduplica entre fuentes. El ajuste conversacional se realizó sobre `ASPal8/torsa-54m-base` con SFT usando datos bengalíes de Cohere Aya, máscara de pérdida `-100` solo sobre la respuesta (answer-only) y un 15% de replay del preentrenamiento. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en bengalí con gramática fluida, matras y conjunciones, además de cambio de código técnico bengalí-inglés.
- Conversación multi-turno en formato ChatML con roles `system`, `user` y `assistant`.
- Identidad definida como "তোর্সা (Torsa)" y capacidad de responder en primera persona.
- Instrucciones básicas: listas, explicaciones breves y respuestas a preguntas generales.
- Generación de texto en inglés, aunque limitada por la pequeña proporción de datos (5%).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipado de asistentes conversacionales en bengalí: permite montar un chatbot multi-turno en formato ChatML con prompts de sistema en bengalí y un modelo de 54 M que cabe en cualquier GPU de consumo, útil para demostraciones y maquetas.
- Investigación y educación en PLN bengalí: sirve como referencia reproducible y entrenada desde cero para estudiar el efecto del tokenizador SentencePiece de 32.768 piezas y la mezcla 95/5 entre bengalí e inglés.
- Ajuste fino posterior (continual pretraining o SFT adicional): con Apache-2.0 y pesos safetensors, es una base de bajo coste para experimentos de fine-tuning en dominios específicos del bengalí sin partir de modelos multibillonarios.
- Generación de borradores de texto bengalí: producción de frases, listas y explicaciones cortas para herramientas editoriales o de estudio, revisadas posteriormente por humanos.
- Evaluación de pipelines de tokenización y limpieza de datos: el tokenizador con soporte ZWJ y el conjunto de salvaguardas (NFC seguro, eliminación de caracteres assameses) permiten validar pipelines de datos bengalíes en entornos pequeños.
- Ejecución en entornos con recursos muy limitados: al ocupar alrededor de 110 MB en bfloat16, se puede desplegar en CPU, portátiles o dispositivos embebidos mediante exportación ONNX para tareas de generación de texto de baja latencia y corta longitud.

## Benchmarks y rendimiento

Resultados de perplejidad en validación (reportados por el autor):

| Split | Loss | Perplexity | Bits/token |
|---|---:|---:|---:|
| `val_wiki` | 3,3399 | 28,22 | 4,818 |
| `val_web` | 3,7795 | 43,80 | 5,453 |
| `val_en` | 3,5068 | 33,34 | 5,059 |
| `sft_val_answer` | 3,0209 | 20,51 | 4,358 |

Evaluación zero-shot en benchmark bengalí:

| Benchmark | Metrica | Resultado | Baseline aleatorio | Muestras |
|---|---|---:|---:|---:|
| `belebele_bn` | acc_norm | 26,67% | 25,0% | 300 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 110 MB en bfloat16 y aproximadamente 55-60 MB en fp16/fp32 equivalente para pesos; con cuantización a 8 bits o 4 bits (no publicada oficialmente) bajaría a 30-55 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU con más de 1 GB de VRAM (RTX 3060, RTX 4090, A100, H100) y también en CPU.
- Cabe en GPU de consumo: sí, incluso en tarjetas antiguas o integradas; el único límite práctico es la memoria para el contexto de 1.024 tokens.
- Opciones de despliegue: transformers (recomendado por el autor), exportación ONNX incluida en el repositorio, y en principio cualquier runtime compatible con safetensors/ONNX (llama.cpp, vLLM y Ollama no están confirmados por el autor en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el propio autor enlaza al modelo base `ASPal8/torsa-54m-base`, que comparte arquitectura y tokenizador pero no está ajustado para conversación.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `ASPal8/torsa-54m-chat` (este) | 54,54 M | 1.024 | Apache-2.0 | Hugging Face |
| `ASPal8/torsa-54m-base` | 54,54 M (según denominación) | no disponible | Apache-2.0 | Hugging Face |
| Otras alternativas de 50-100 M en bengalí | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el entrenamiento con 95% bengalí y fuentes como Wikipedia y FineWeb-2 puede reflejar sesgos y dominios propios de esas fuentes; no hay análisis de sesgo publicado.
- Riesgo de alucinación: alto para hechos del mundo. El autor advierte que con 54,54 M de parámetros el modelo no memoriza de forma fiable hechos, fechas, geografía ni detalles técnicos, y puede inventar datos.
- Calidad de instrucciones: la evaluación zero-shot en `belebele_bn` (26,67%) está solo ligeramente por encima del azar (25%), lo que indica capacidad de comprensión muy limitada.
- Contexto: la ventana de 1.024 tokens restringe conversaciones largas y documentos extensos.
- Idiomas: soporte bengalí dominante con inglés limitado al 5% de la mezcla; no hay cobertura documentada de otros idiomas.
- Restricciones de licencia: el modelo y el código son Apache-2.0, pero los datos aguas arriba imponen condiciones (Wikipedia CC BY-SA 4.0, FineWeb-2/FineWeb-Edu ODC-By 1.0, Sangraha verificado bengalí, Aya Dataset/Collection Apache-2.0).
- Producción: no apto para tareas fácticas ni de alto riesgo según el propio autor; y en el ejemplo de salida del README se observa una invención de hechos (referencia a "১৯৭২ সালে প্রতিষ্ঠিত বাংলাদেশে"), lo que confirma el riesgo de alucinación.
- Se recomienda usar los parámetros de generación sugeridos por el autor (`temperature=0.7`, `top_p=0.92`, `repetition_penalty=1.15`) y detener la generación en `<|im_end|>`.

## Enlaces

- Hugging Face: https://huggingface.co/ASPal8/torsa-54m-chat
- Modelo base: https://huggingface.co/ASPal8/torsa-54m-base
- Datasets citados: wikimedia/wikipedia, HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, ai4bharat/sangraha, CohereLabs/aya_dataset, CohereLabs/aya_collection_language_split (enlaces a sus páginas de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
