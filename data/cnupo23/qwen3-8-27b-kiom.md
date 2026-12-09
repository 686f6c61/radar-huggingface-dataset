# cnupo23/qwen3.8-27b-kiom

## Resumen

Qwen3.8-27B-kiom es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por el usuario cnupo23, especializado en medicina tradicional coreana (한의학, hanuihak). El modelo parte de los pesos base de Qwen en bf16 y aplica un LoRA sobre las capas de atención, atención lineal y MLP del modelo de lenguaje, que después se fusiona con los pesos originales para producir un checkpoint autónomo de aproximadamente 56 GB. El objetivo es responder preguntas en coreano sobre hierbas medicinales, fórmulas de prescripción, relaciones componente-diana-enfermedad, textos clásicos y manuales de la disciplina.

El modelo se entrenó sobre un conjunto de 200.325 pares de pregunta-respuesta construidos dentro del proyecto «한의약 및 고문헌 종합 데이터» (datos integrales de medicina tradicional coreana y textos clásicos), dividido en 159.498 ejemplos de entrenamiento, 20.216 de validación y 20.611 de test. La arquitectura subyacente es un transformer multimodal con atención lineal híbrida (según los módulos LoRA reportados: in_proj_qkv, in_proj_z, out_proj), orientado a entrada imagen-texto, aunque este ajuste se realizó exclusivamente con datos textuales.

Su relevancia es acotada pero específica: es un ejemplo de adaptación de un modelo generalista de 27.000 millones de parámetros a un dominio médico muy concreto y de bajos recursos, con licencia Apache 2.0, lo que permite uso comercial. No obstante, el número de descargas (15) y la ausencia de benchmarks publicados indican que se trata de un experimento de nicho, no de un modelo validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención lineal híbrida (base Qwen3.8-27B); ajuste LoRA fusionado |
| Parametros totales | 27.356.728.560 (≈27,36 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card (el entrenamiento usó máximo 2.048 tokens) |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; pesos en bf16. Compatible con cuantización estándar de transformers/vLLM (no verificada por el autor) |
| Idiomas soportados | Coreano (ko), con caracteres hanja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, ≈56 GB) |
| Parametros LoRA entrenados | 217,6 M (0,83 % del total) |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: un transformer multimodal con capas de atención lineal (los módulos LoRA incluyen in_proj_qkv, in_proj_z y out_proj, propios de mecanismos de atención lineal) combinadas con atención estándar, más bloques MLP con proyecciones gate/up/down. El ajuste se aplicó con LoRA de rango 32, alpha 64 y dropout 0,05 sobre todas las capas del modelo de lenguaje, en precisión bf16, con un learning rate de 3e-4, scheduler cosine, warmup de 100 pasos y weight decay 0. La longitud máxima de secuencia fue de 2.048 tokens, sin muestras que la excedieran, y la pérdida se calculó únicamente sobre los tokens de respuesta del asistente.

El entrenamiento duró 2 épocas (6.048 pasos), con un batch efectivo de aproximadamente 6.144 tokens por paso (unas 53 muestras de media), ejecutado en 2× NVIDIA A100 de 40 GB con particionado por capas durante unas 30 horas. El learning rate se eligió mediante un barrido de 15 combinaciones (5e-5 a 4e-4 × grad-accum 1/2/4) seleccionando la de menor pérdida de validación. La pérdida de validación descendió de 1,422 en el paso 0,17 de época a 1,182 al final, sin signos de sobreajuste; la pérdida de entrenamiento media final fue 1,099. El chat template se fijó con `enable_thinking=False` (modo no razonador). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en coreano especializada en medicina tradicional coreana: hierbas, fórmulas, componentes, dianas terapéuticas y enfermedades.
- Consulta y explicación de textos clásicos y manuales de la disciplina (hanja incluidos).
- Hereda del modelo base la capacidad de entrada imagen-texto, aunque el ajuste se realizó solo con texto y no se validó el comportamiento multimodal tras el fine-tuning.
- Soporte de conversación multi-turno mediante chat template estándar de Qwen.
- Compatibilidad con tool calling y function calling heredada del modelo base (no verificada tras el ajuste).
- Compatibilidad con decodificación especulativa MTP (multi-token prediction) en vLLM, ya que conserva los pesos MTP del original.
- No soporta modo de razonamiento explícito: fue entrenado con `enable_thinking=False`.

## Casos de uso

- Asistencia documental en farmacias y clínicas de medicina tradicional coreana: consulta rápida de composición de fórmulas (por ejemplo, 삼요탕) y correspondencia entre componentes y dianas terapéuticas, usando el modelo como buscador semántico conversacional.
- Digitalización y anotación de textos clásicos: extracción estructurada de información de tratados históricos en hanja y coreano, aprovechando el entrenamiento sobre el corpus de 고문헌.
- Formación académica: generación de material de estudio y preguntas de repaso para estudiantes de medicina tradicional coreana, con respuestas en coreano y referencias a manuales.
- Chatbot de orientación preliminar en portales de salud tradicional: primera capa de información sobre hierbas y preparados, siempre con derivación a un profesional sanitario.
- Investigación en recuperación de información biomédica: generación de pares pregunta-respuesta sintéticos para ampliar datasets de dominio, dado el formato de entrenamiento.
- Integración en pipelines de extracción de conocimiento: uso con vLLM y decodificación especulativa MTP para procesar lotes de consultas sobre el corpus de fórmulas y componentes.
- Prototipado de asistentes multilingües coreano-hanja: normalización de términos entre escritura coreana y caracteres chinos en contextos farmacológicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de pérdida de validación (1,182 al final del entrenamiento) y de entrenamiento (1,099 de media), y señala explícitamente que la evaluación generativa sobre el conjunto de test por categorías aún no se ha realizado.

## Requisitos de hardware

- Inferencia en bf16: los pesos ocupan ≈56 GB, por lo que se necesitan al menos 64 GB de VRAM (por ejemplo, 1× A100 80 GB o 2× A100 40 GB con particionado).
- Cuantización a 8 bits: aproximadamente 28-30 GB de VRAM, viable en 1× A100 40 GB o 1× RTX 6000 Ada.
- Cuantización a 4 bits: aproximadamente 15-18 GB de VRAM, lo que permite ejecución en GPUs de consumo como RTX 4090 (24 GB), aunque no se documenta una versión GGUF oficial.
- Despliegue recomendado: vLLM (`vllm serve cnupo23/qwen3.8-27b-kiom`) con `chat_template_kwargs: {"enable_thinking": false}` y, opcionalmente, decodificación especulativa MTP con 3 tokens especulativos.
- Alternativas: transformers con `AutoModelForImageTextToText` y `device_map="auto"`; llama.cpp/Ollama requerirían conversión propia a GGUF, no publicada.
- Latencia y throughput: no disponibles; el autor no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnupo23/qwen3.8-27b-kiom | ≈27,36 B | No disponible (entrenado a 2.048) | Medicina tradicional coreana | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen/Qwen3.8-27B (base) | ≈27 B | No disponible en la información | Generalista multimodal | Apache 2.0 | Hugging Face |
| Modelos médicos coreanos especializados | No disponible | No disponible | Medicina general/coreana | Variable | No disponible en la información |

No se dispone de datos de benchmarks del modelo ajustado ni de alternativas directamente comparables en el mismo nicho, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinación fuera del dominio de entrenamiento: el autor advierte que preguntas ajenas al corpus pueden producir respuestas erróneas o de nivel del modelo base.
- Sesgo de dominio: el modelo está entrenado con un único dataset coreano de 200.325 ejemplos, con posible sobrerrepresentación de ciertas categorías (28 clases) y cobertura desigual de hierbas o textos.
- Restricción de modo: solo fue entrenado con `enable_thinking=False`; invocarlo con `enable_thinking=True` lo aleja de la distribución de entrenamiento.
- Idiomas: solo coreano (con hanja); no se garantiza calidad en otros idiomas.
- Uso clínico: la model card prohíbe explícitamente su uso para actos médicos o decisiones de medicación.
- Multimodalidad no validada: aunque hereda la estructura imagen-texto, no se entrenó con imágenes y no se reporta su comportamiento en esa modalidad.
- Evaluación incompleta: no hay benchmarks generativos ni evaluación por categorías en test; las métricas de pérdida no garantizan corrección factual.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido médico generado recae en el integrador.
- Decodificación especulativa MTP: la tasa de acierto puede ser inferior a la del modelo original tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cnupo23/qwen3.8-27b-kiom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
