# AI-Double-Learner/bilge-9b-turkce-lora

## Resumen

Bilge-9B-Instruct-TR es un ajuste fino mediante LoRA (SFT) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y publicado por el usuario AI-Double-Learner. El objetivo es dotar al modelo base de capacidades de seguimiento de instrucciones y conversación multiturno en turco, un idioma con menor cobertura en los modelos abiertos habituales.

El modelo conserva la arquitectura Qwen3 del base, con 9.000 millones de parámetros y una ventana de contexto de 40.960 tokens. El repositorio distribuye tanto el adaptador PEFT/LoRA sin fusionar (189 MB en safetensors) como una versión GGUF fusionada en cuantización Q4_K_M (5,53 GB) lista para ejecutarse en LM Studio o llama.cpp.

Su relevancia radica en ofrecer una alternativa abierta y ligera para tareas de generación de texto e instrucciones en turco, con despliegue local sencillo y sin dependencia de APIs externas, aunque con un alcance de evaluación muy limitado y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.000 millones (9.0B, segun model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en safetensors (sin cuantizar) |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parámetros con arquitectura Qwen3 y 40.960 tokens de contexto. Sobre ese base se aplica un ajuste fino supervisado (SFT) mediante LoRA con PEFT 0.22.0, entrenando durante 1 época (945 pasos) sobre un conjunto de 15.000 ejemplos de instrucciones y conversación en turco. La pérdida final de entrenamiento reportada es aproximadamente 0,63.

El adaptador resultante se ha fusionado con el modelo base para generar una versión GGUF en cuantización Q4_K_M, con un parche de pre-tokenizer `qwen2` aplicado para compatibilidad con llama.cpp y LM Studio. El formato de conversación empleado es ChatML, con los tokens especiales `<|im_start|>` y `<|im_end|>`, y los metadatos de plantilla y parámetros de muestreo recomendados quedan embebidos en el GGUF.

## Capacidades

- Generación de texto en turco con seguimiento de instrucciones (instruction tuning).
- Conversación multiturno con plantilla ChatML.
- Contexto largo de hasta 40.960 tokens, útil para documentos extensos o historiales de chat prolongados.
- Capacidad de razonamiento y respuesta a preguntas generales heredada del modelo base Qwen3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible; el pipeline es text-generation.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo gestiona diálogos multiturno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos de conversación sin truncar información relevante.
- Generación de respuestas a preguntas frecuentes y documentación técnica en turco: el ajuste SFT sobre 15.000 ejemplos de instrucciones lo hace adecuado para redactar respuestas estructuradas a consultas habituales.
- Resumen y reescritura de documentos largos en turco: la ventana de 40.960 tokens permite procesar informes o artículos extensos en una sola pasada sin fragmentación.
- Prototipado local de chatbots en turco: la versión GGUF Q4_K_M (5,53 GB) se ejecuta en LM Studio o llama.cpp en equipos de consumo, lo que facilita pruebas sin infraestructura en la nube.
- Traducción y adaptación de contenido turco en flujos editoriales: el modelo puede reformular, corregir estilo o adaptar registro en textos turcos, con revisión humana posterior.
- Educación y tutoría en turco: generación de explicaciones y ejemplos sobre conceptos técnicos o científicos, aprovechando la capacidad de seguir instrucciones del ajuste SFT.
- Integración en pipelines de generación de texto por lotes: mediante el adaptador PEFT sobre el base en transformers, se puede desplegar en servidores con GPU para procesar grandes volúmenes de textos turcos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, la versión GGUF Q4_K_M ocupa 5,53 GB en disco y requiere aproximadamente 6-8 GB de VRAM para cargarse en GPU con overhead de contexto.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo (9B), cabría esperar ejecución cómoda en GPUs de 12-16 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100), pero el autor no lo especifica.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más usando la cuantización Q4_K_M, aunque no está confirmado por el autor.
- Opciones de despliegue: LM Studio y llama.cpp (soportados explícitamente mediante el GGUF con parche de pre-tokenizer `qwen2`); transformers + PEFT para el adaptador LoRA sobre el modelo base. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Instruct-TR (este modelo) | 9.0B | 40.960 | Turco | no disponible | Hugging Face (adaptador LoRA + GGUF) |
| BILGEM-AI/Bilge-9B-base | 9.0B | 40.960 | no disponible | no disponible | Hugging Face |
| Alternativas comparables en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas con modelos de la misma categoría (9B orientados a turco o instrucciones). El único comparable directo identificado es el modelo base BILGEM-AI/Bilge-9B-base, del que este ajuste hereda arquitectura, tamaño y contexto.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Sesgos conocidos: no disponible; el autor no documenta sesgos específicos, aunque al estar entrenado solo con datos en turco puede presentar sesgos culturales y de dominio propios del corpus.
- Riesgo de alucinación: el propio autor advierte de que las respuestas deben verificarse siempre y no deben usarse como única fuente en decisiones médicas, legales o de ingeniería crítica.
- Limitación de idioma: el modelo está orientado exclusivamente al turco (etiqueta `tr`); su rendimiento en otros idiomas no está documentado.
- Evaluación insuficiente: no hay benchmarks publicados, por lo que el rendimiento real en tareas concretas no puede contrastarse con métricas objetivas.
- Entrenamiento limitado: 1 época y 945 pasos sobre 15.000 ejemplos es un ajuste relativamente corto; la cobertura de dominios especializados puede ser escasa.
- Uso de `trust_remote_code=True` en el ejemplo de transformers: implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AI-Double-Learner/bilge-9b-turkce-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio PEFT: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
