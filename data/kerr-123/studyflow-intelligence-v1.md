# kerr-123/studyflow-intelligence-v1

## Resumen

StudyFlow Intelligence V1 es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Lo desarrolla el usuario kerr-123 y está orientado a respuesta de preguntas educativas con base documental (document-grounded QA): el modelo recibe pasajes de texto y una pregunta, y devuelve un objeto JSON con respuesta, palabras clave, definiciones, referencias a los pasajes y una bandera de abstención. El repositorio contiene únicamente el adaptador (pesos LoRA, tokenizador y metadatos de entrenamiento), no los pesos del modelo base ni la aplicación web o servicio de inferencia.

El problema que aborda es acotado y práctico: asistentes de estudio que deben responder exclusivamente a partir de evidencia suministrada en el prompt, absteniéndose cuando no hay soporte suficiente. El adaptador se entrenó con supervisión LoRA de rango 8 durante dos épocas sobre 495 registros de entrenamiento y 63 de validación, con 124 pasos de optimizador. Su relevancia es limitada: se trata de un experimento de ajuste fino sobre un modelo de 0,5B parámetros, con métricas evaluadas sobre muestras muy pequeñas (24 ejemplos de documento y 6 de NLI) que el propio autor advierte que no sustentan una afirmación de calidad de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con adaptador LoRA (PEFT) sobre Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen2.5-0.5B-Instruct tiene 0,5B parámetros y el adaptador LoRA añade pesos de rango 8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible; el autor declara que no se declara licencia general para el adaptador y que el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y adapter_config.json; tokenizador incluido |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-0.5B-Instruct, un transformer causal de 0,5B parámetros, mediante ajuste fino supervisado con LoRA de rango 8. El entrenamiento se realizó localmente con 495 registros de entrenamiento, 63 de validación, dos épocas y 124 pasos de optimizador. La configuración exacta, la revisión del modelo base y los metadatos del run se recogen en `model_metadata.json`, `training_metadata.json` y `training_config.yaml` dentro del repositorio.

Los datos de entrenamiento combinan ejemplos originales de StudyFlow con subconjuntos limitados de SQuAD 2.0 (Rajpurkar et al., CC BY-SA 4.0) y SNLI 1.0 (Bowman et al., CC BY-SA 4.0). Los registros crudos de esos datasets no se incluyen en el repositorio. El repositorio incluye además un componente separado de ranking de pasajes, `semantic_reranker.joblib`, entrenado de forma independiente y que no forma parte del adaptador de lenguaje ni es necesario para el ejemplo de carga. No se menciona uso de RLHF ni DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a respuesta de preguntas educativas.
- Respuesta condicionada a pasajes suministrados en la petición (document-grounded QA): el modelo recibe `passages`, `conversation_history` y `question`, y devuelve un JSON con `answer`, `keywords`, `definitions`, `source_references` y `abstained`.
- Soporte de preguntas de seguimiento simples y peticiones de ayuda al estudio.
- Salida estructurada en JSON con bandera de abstención y referencias a los pasajes.
- Capacidad de abstenerse cuando considera que la evidencia no soporta una respuesta (aunque con falsos positivos de abstención documentados).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente de estudio con base documental: el modelo responde preguntas sobre apuntes o materiales proporcionados como pasajes, devolviendo la respuesta junto con referencias al pasaje utilizado, lo que permite al estudiante verificar la fuente.
- Generación de tarjetas de repaso: a partir de un pasaje, el modelo puede producir definiciones y palabras clave en el campo correspondiente del JSON de salida, útiles para construir materiales de repaso.
- Preguntas de seguimiento en tutorías: el campo `conversation_history` permite encadenar preguntas simples sobre el mismo material sin salir del formato estructurado.
- Filtrado por abstención en pipelines de QA: la bandera `abstained` puede usarse como señal para derivar a revisión humana o a un pipeline de recuperación adicional cuando el modelo no encuentra soporte en los pasajes.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye métricas sobre 24 ejemplos de documento y 6 de NLI, lo que lo hace útil como referencia metodológica para experimentos de ajuste fino de bajo coste sobre modelos de 0,5B.
- Despliegue como endpoint de inferencia personalizado: el repositorio incluye `handler.py` para un Hugging Face Inference Endpoint con tarea Custom, que acepta peticiones JSON con pregunta y pasajes y devuelve la respuesta estructurada junto con `latency_seconds`.
- Prototipado educativo de bajo coste: al cargar sobre un modelo de 0,5B, el adaptador puede ejecutarse en hardware modesto para experimentar con asistentes de estudio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del informe de evaluación del autor:

| Metrica | Adaptador fine-tuned | Modelo base |
|---|---|---|
| Exact match (24 ejemplos de documento, fuente reservada) | 0,375 | 0,250 |
| Token F1 (mismos 24 ejemplos) | 0,443 | 0,339 |
| Precisión en preguntas sin respuesta (unanswerable accuracy) | 0,542 | No disponible |
| Precisión de citas (citation accuracy) | 0,412 | No disponible |
| Precisión en 6 ejemplos NLI autorales | 5 de 6 correctos | No disponible |

El propio autor advierte que estas muestras son pequeñas y ruidosas y no sustentan una afirmación de calidad de producción. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 0,5B parámetros en precisión de 16 bits, la huella esperada es de aproximadamente 1-2 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño del modelo base (0,5B) es previsible que quepa en GPU de consumo, pero el autor no lo documenta.
- Opciones de despliegue: carga mediante la integración PEFT de Transformers (`AutoPeftModelForCausalLM`), y despliegue como Hugging Face Inference Endpoint con tarea Custom usando el `handler.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el handler devuelve el campo `latency_seconds` en cada respuesta, pero no se publican valores concretos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StudyFlow Intelligence V1 (adaptador LoRA) | Base 0,5B + LoRA rango 8 | No disponible | EM 0,375 / F1 0,443 en 24 ejemplos de documento | No disponible (base Apache-2.0) | Hugging Face, repositorio del adaptador |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | No disponible en la información | EM 0,250 / F1 0,339 en los mismos 24 ejemplos | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría (adaptadores LoRA educativos sobre modelos pequeños) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a su propio modelo base, donde el adaptador mejora exact match de 0,250 a 0,375 y token F1 de 0,339 a 0,443 sobre 24 ejemplos. No se dispone de comparativas con otros modelos o adaptadores de la misma categoría.

## Limitaciones y advertencias

- El modelo base de 0,5B tiene capacidad de razonamiento limitada y rendimiento débil en algunas preguntas documentales y ayudas al estudio.
- La evaluación se realizó solo con 24 preguntas de documento y 6 ejemplos de NLI, muestras pequeñas y ruidosas que no sustentan afirmaciones de calidad de producción.
- El modelo ajustado se abstuvo incorrectamente en 6 de 8 ejemplos documentales revisados manualmente que sí tenían respuesta.
- Las puntuaciones de similitud de recuperación y de NLI, cuando se usan en el pipeline separado del proyecto, no son prueba de que una respuesta esté soportada.
- No se usaron documentos privados de estudiantes en el entrenamiento.
- El adaptador no es un modelo autónomo: requiere descargar el modelo base Qwen/Qwen2.5-0.5B-Instruct.
- No se declara licencia general para el adaptador; los términos de los datos fuente (SQuAD 2.0 y SNLI 1.0, CC BY-SA 4.0) pueden afectar a la redistribución o reutilización de los pesos entrenados, y la model card no determina obligaciones de obra derivada.
- No debe usarse para decisiones de alto impacto ni tratarse las citas y abstenciones generadas como verificadas; las respuestas deben revisarse contra el texto fuente.
- El handler del endpoint solo procesa los pasajes suministrados en la petición y no ejecuta el pipeline separado de recuperación ni de verificación NLI del proyecto.
- El repositorio no incluye la aplicación web, el servicio de inferencia alojado, los scripts de entrenamiento ni el pipeline completo de respuesta local.
- El alojamiento como Inference Endpoint es un servicio aparte y puede conllevar costes de cómputo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kerr-123/studyflow-intelligence-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- SQuAD 2.0 (Rajpurkar et al., CC BY-SA 4.0): https://rajpurkar.github.io/SQuAD-explorer/
- SNLI 1.0 (Bowman et al., CC BY-SA 4.0): https://nlp.stanford.edu/projects/snli/
