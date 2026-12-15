# kodaduo/tradelawyer

## Resumen
KodaDuo Trade Lawyer AI es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen2.5-7B-Instruct, desarrollado por KodaDuo AI Lab y publicado en Hugging Face bajo el identificador kodaduo/tradelawyer. Está especializado en derecho de comercio internacional: auditoría de contratos comerciales transfronterizos conforme a la Convención de Viena (UN CISG) y los Incoterms 2020, detección de cláusulas de riesgo (red flags), asignación de una puntuación de riesgo de 0 a 100 y redacción de propuestas de redacción alternativa (redline rewrites).

El modelo se entrenó con QLoRA mediante Unsloth sobre 3.126 registros legales curados procedentes de CUAD, Law StackExchange, LegalBench y casos multilingües personalizados de CISG e Incoterms 2020. El repositorio ocupa aproximadamente 0,2 GB, lo que confirma que se distribuyen únicamente los adaptadores LoRA y no los pesos completos del modelo base. Es relevante porque demuestra un caso de uso vertical muy concreto (revisión contractual internacional) con un coste de entrenamiento bajo y una licencia permisiva (Apache 2.0), aunque con métricas de evaluación limitadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptadores LoRA entrenados mediante QLoRA/Unsloth |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); parámetros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea max_seq_length=2048) |
| Tipos de cuantizacion | 4 bits (load_in_4bit en el ejemplo de Unsloth); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en), japonés (ja), uzbeko (uz), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros, y se ajusta mediante QLoRA con la librería Unsloth, lo que implica cuantización en 4 bits durante el entrenamiento y la publicación de adaptadores LoRA en lugar de pesos completos. El conjunto de entrenamiento consta de 3.126 registros legales curados provenientes de CUAD (cláusulas contractuales), Law StackExchange (preguntas y respuestas legales), LegalBench (tareas de razonamiento jurídico) y casos multilingües personalizados sobre UN CISG e Incoterms 2020.

La model card reporta una pérdida final de entrenamiento de 0,000121 y una pérdida de validación de 0,000066. Estas cifras tan bajas sugieren un ajuste muy fuerte sobre el conjunto de entrenamiento, pero no se acompañan de métricas de evaluación independientes (exactitud, F1, evaluación humana) ni de detalles sobre el proceso de alineación (RLHF, DPO) o la composición exacta del dataset por idioma.

## Capacidades
- Auditoría de contratos comerciales transfronterizos bajo UN CISG e Incoterms 2020.
- Detección de cláusulas de riesgo (red flags) financieras y legales.
- Asignación de una puntuación de riesgo (risk score) en una escala de 0 a 100.
- Redacción de propuestas de redacción alternativa (redline rewrites) legalmente fundamentadas.
- Generación de texto y razonamiento jurídico en inglés, japonés, uzbeko y ruso.
- Soporte de conversación multi-turno mediante plantilla de chat (apply_chat_template).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Revisión previa de contratos de exportación: el modelo analiza cláusulas de entrega, pago y responsabilidad conforme a Incoterms 2020 y señala términos desfavorables antes de la firma, gracias a su ajuste específico sobre casos CISG.
- Detección de cláusulas abusivas en compraventa internacional: identifica red flags como prepago del 100 % antes de inspección o entrega EXW sin garantías y asigna una puntuación de riesgo cuantificada.
- Generación de redlines para negociación: produce propuestas de redacción alternativa que el equipo legal puede incorporar directamente en la contraoferta.
- Asistencia a equipos comerciales sin departamento jurídico: actúa como primera línea de cribado en operaciones con contrapartes en Japón, Rusia o Asia Central, aprovechando el soporte multilingüe.
- Formación y documentación interna: genera explicaciones sobre obligaciones derivadas de la CISG para manuales de cumplimiento o materiales de onboarding.
- Triaje de contratos en volumen: al ser un modelo de 7B cuantizable en 4 bits, puede desplegarse en infraestructura modesta para clasificar y priorizar contratos antes de la revisión humana.
- Soporte en reclamaciones y disputas: ayuda a localizar cláusulas relevantes y fundamentar argumentos sobre incumplimiento contractual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de entrenamiento (0,000121) y validación (0,000066), sin métricas estandarizadas como MMLU, HumanEval o GSM8K ni evaluaciones específicas de tareas legales.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5-6 GB con cuantización de 4 bits (load_in_4bit), y alrededor de 14-16 GB en FP16/BF16 para el modelo base de 7B.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción con mayor concurrencia; RTX 4090 o RTX 3090 para desarrollo e inferencia en FP16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 o superiores con cuantización de 4 bits; en GPUs de 8 GB es ajustado y requiere cuantizaciones más agresivas.
- Opciones de despliegue: Unsloth (según el ejemplo oficial), llama.cpp, Ollama, vLLM y TGI, fusionando previamente los adaptadores LoRA con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kodaduo/tradelawyer | 7B (LoRA sobre Qwen2.5-7B-Instruct) | No disponible | Derecho de comercio internacional (CISG, Incoterms) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K tokens (según documentación del modelo base) | Propósito general | Apache 2.0 | Hugging Face |
| Modelos legales generalistas de 7B (por ejemplo, ajustes sobre Llama o Mistral) | 7B | Variable | Derecho general | Variable | Hugging Face |

La comparativa con otros ajustes legales específicos de comercio internacional no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación jurídica: el modelo puede citar artículos de la CISG o Incoterms de forma incorrecta; toda salida debe ser revisada por un profesional del derecho.
- Las pérdidas de entrenamiento y validación extremadamente bajas (0,000121 y 0,000066) sugieren posible sobreajuste al conjunto de entrenamiento; no hay evaluación independiente que lo descarte.
- Cobertura idiomática limitada a inglés, japonés, uzbeko y ruso; no se documenta soporte de español.
- El repositorio contiene solo adaptadores LoRA (0,2 GB); es necesario cargar el modelo base Qwen2.5-7B-Instruct para su uso.
- La model card muestra un identificador de modelo distinto en el ejemplo de código (kodaduo/Trade-Lawyer-AI-Qwen2.5-7B) frente al ID del repositorio (kodaduo/tradelawyer), lo que puede causar errores de carga.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de validación externa desaconseja su uso autónomo en producción sin supervisión humana.
- El modelo no está diseñado para asesoramiento legal vinculante ni para jurisdicciones no cubiertas por la CISG.

## Enlaces
- Hugging Face: https://huggingface.co/kodaduo/tradelawyer
- Repositorio GitHub: https://github.com/kodaduo/Trade-Lawyer-AI/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
