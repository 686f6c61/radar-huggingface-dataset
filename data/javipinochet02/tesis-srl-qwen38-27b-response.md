# javipinochet02/tesis-srl-qwen38-27b-response

## Resumen

Los adaptadores `tesis-srl-qwen38-27b-response` son un conjunto de tres módulos LoRA/QLoRA entrenados por Javier Iván Pinochet Contreras (Universidad de Chile) sobre el modelo base `unsloth/Qwen3.8-27B-unsloth-bnb-4bit`. Forman parte de su tesis sobre ajuste fino de agentes de IA generativa para mejorar la autorregulación y el compromiso de estudiantes en plataformas de educación online. No se trata de un modelo completo, sino de pesos de adaptadores PEFT (unos 467 MB por adaptador) que se cargan sobre la base cuantizada en 4 bits.

El sistema implementa un agente tutor con tres funciones diferenciadas: un enrutador que clasifica cada mensaje en una de cuatro rutas (recuperación, andamiaje, respuesta directa o derivación), un planificador que decide qué contenido recuperar y cómo abordarlo, y un generador que redacta la respuesta final en español a partir de la pregunta, el historial, los fragmentos del curso y el contexto de tutoría. La respuesta directa, para mensajes sociales o emocionales breves, se genera con el modelo base sin adaptadores.

El interés de esta ficha es doble: por un lado, documenta un caso aplicado de fine-tuning con QLoRA sobre un modelo de 27B en el ámbito educativo hispanohablante; por otro, ilustra un patrón de diseño de agentes con adaptadores especializados por función sobre una misma base, lo que permite compartir el coste de carga del modelo y activar el adaptador adecuado en cada paso. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA/QLoRA) sobre `Qwen3_5ForCausalLM` (Qwen3.8-27B) |
| Parámetros totales | No disponible (el modelo base tiene 27B; los adaptadores suman 467 MB cada uno) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (planificador y generador); 1.024 tokens de contexto y 32 de salida en el enrutador |
| Tipos de cuantización | Base en 4 bits (bnb-4bit); adaptadores en safetensors (fp32/fp16 según PEFT) |
| Idiomas soportados | Español (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT) + `adapter_config.json` |
| Rango LoRA / alpha | 16 / 32 en los tres adaptadores |
| rsLoRA / dropout | Activado / 0 |
| Revisión de la base | `8aa5f05d26b7205477066e1449e0af13f762a299` |
| Etiqueta de revisión de pesos | `adaptador-srl-engagement` |
| Plantilla de conversación | Nativa, con `enable_thinking=false` y `preserve_thinking=false` |

## Arquitectura y entrenamiento

El sistema se compone de tres adaptadores LoRA de rango 16 y alpha 32, con rsLoRA activado y dropout 0, entrenados mediante QLoRA sobre una base Qwen3.8-27B cuantizada en 4 bits. Cada adaptador se especializa en una función del agente: el enrutador clasifica la consulta y el historial reciente en cuatro rutas (recuperación, andamiaje, respuesta directa y derivación); el planificador recibe la ruta elegida e indica qué contenido recuperar y si conviene explicarlo, resolver un ejercicio con una función programada o derivar la atención; el generador redacta la respuesta final en español a partir de la guía didáctica y el estado semanal del estudiante.

El entrenamiento del generador se dio por concluido al alcanzar los pesos de la actualización 10 del optimizador en la etapa de corrección, con instrucción precisada. Según la model card, con esa configuración las respuestas cumplen los criterios de evaluación en 16 de los 19 casos de repaso inicial y en 10 de los 12 de explicación del conjunto de validación. La plantilla de conversación es la nativa del modelo base, con el modo de razonamiento desactivado (`enable_thinking=false`), lo que implica que el agente no emite etiquetas think en producción. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de intención conversacional en cuatro rutas mediante el adaptador enrutador (recuperación, andamiaje, respuesta directa, derivación).
- Planificación interna de la respuesta: selección de contenido a recuperar y decisión sobre explicar, resolver un ejercicio con función programada o derivar.
- Generación de respuestas tutoriales en español con guía didáctica y estado semanal del estudiante como contexto.
- Soporte de conversaciones multi-turno con historial reciente dentro de la ventana de 4.096 tokens.
- Integración con recuperación de fragmentos del curso (RAG) en la ruta de recuperación.
- Ejecución de funciones programadas para resolución de ejercicios (tool calling acotado a la función de resolución).
- Respuesta directa sin adaptadores para mensajes sociales o emocionales breves, delegando en el modelo base.
- Capacidades generales heredadas del modelo base Qwen3.8-27B (generación de texto, razonamiento, código), aunque no evaluadas específicamente en esta ficha.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en los adaptadores.

## Casos de uso

- Tutoría académica automatizada en plataformas de e-learning: el agente enruta cada consulta, recupera fragmentos del curso y genera explicaciones en español ajustadas a la guía didáctica, con un contexto de 4.096 tokens suficiente para el historial reciente y los materiales recuperados.
- Seguimiento de la autorregulación del estudiante: el planificador recibe el estado semanal y decide qué contenidos conviene repasar al inicio de la conversación, lo que permite construir intervenciones personalizadas de repaso.
- Clasificación y derivación de consultas fuera de alcance: el enrutador identifica peticiones ajenas al tutor y las deriva, evitando respuestas fuera de dominio y reduciendo el coste de generar respuestas innecesarias.
- Resolución guiada de ejercicios: cuando el planificador lo indica, el agente invoca una función programada para resolver el ejercicio y el generador explica el resultado paso a paso.
- Atención a mensajes sociales o emocionales breves: la ruta de respuesta directa usa el modelo base sin adaptadores, lo que abarata la latencia en interacciones de baja complejidad.
- Investigación educativa y evaluación de agentes: el archivo de casos y evaluaciones publicado junto al modelo permite reproducir los criterios de validación y comparar variantes de fine-tuning.
- Despliegue con adaptadores conmutables: al compartir una única base de 27B en 4 bits, se pueden cargar los tres adaptadores en memoria y activar el correspondiente en cada paso, simplificando la infraestructura frente a servir tres modelos independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente evaluaciones internas del generador sobre el conjunto de validación:

| Evaluación interna | Casos cumplidos | Total |
|---|---|---|
| Repaso inicial (criterios de la guía) | 16 | 19 |
| Explicación (criterios de la guía) | 10 | 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: la base Qwen3.8-27B en 4 bits requiere aproximadamente 14-16 GB solo para los pesos, más overhead de activaciones y KV cache; con contexto de 4.096 tokens conviene prever 20-24 GB en total.
- Los adaptadores añaden unos 467 MB cada uno; cargar los tres en memoria suma aproximadamente 1,4 GB adicionales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para servir con margen y concurrencia; RTX 4090 24 GB puede ser suficiente para una instancia con contexto corto y batch pequeño.
- Cabe en GPU de consumo (RTX 4090, RTX 3090 24 GB) con cuantización 4 bits y contexto limitado; en GPUs de 16 GB no es viable sin cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: PEFT sobre transformers con base bnb-4bit; vLLM o TGI para servir la base y conmutar adaptadores LoRA; llama.cpp/Ollama requerirían conversión de los adaptadores a GGUF, no documentada en el repositorio.
- Latencia y throughput: no disponibles. La generación en producción usa temperatura 0,7 (hasta 1,0 en ciertos casos) y hasta 768 tokens nuevos en validación con decodificación determinista.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tesis-srl-qwen38-27b-response | Base 27B + 3 adaptadores LoRA | 4.096 tokens | Tutor educativo en español con enrutado y planificación | No disponible | Hugging Face (0 descargas) |
| Qwen3.8-27B (base) | 27B | No disponible en esta ficha | Modelo generalista | Según el modelo base | Hugging Face (unsloth) |
| Adaptadores LoRA educativos genéricos | Variable | Variable | Fine-tuning de dominio | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue productivo.
- Especialización estrecha: los adaptadores están entrenados para el flujo del tutor (enrutado, planificación y redacción con guía didáctica); su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.
- Idioma limitado al español: no se documenta soporte multilingüe en los adaptadores.
- Contexto efectivo de 4.096 tokens en entrenamiento: conversaciones o materiales más largos requerirán truncado o recuperación selectiva.
- Riesgo de alucinación inherente al modelo base, especialmente en la ruta de recuperación si los fragmentos del curso son insuficientes o irrelevantes.
- Sesgos potenciales del corpus educativo y del modelo base no evaluados en la model card.
- Evaluación limitada: los resultados reportados (16/19 y 10/12) provienen de un conjunto de validación interno y no de benchmarks estándar, por lo que no son directamente comparables con otras publicaciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- Dependencia de la revisión exacta de la base (`8aa5f05d...`) y de la etiqueta `adaptador-srl-engagement`; cargar los adaptadores sobre otra revisión puede romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/javipinochet02/tesis-srl-qwen38-27b-response
- Demostración del agente tutor: https://huggingface.co/spaces/javipinochet02/tesis-srl-tutor-demo
- Archivo de casos y evaluaciones: https://huggingface.co/spaces/javipinochet02/tesis-srl-casos
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
- Pesos del generador: https://huggingface.co/javipinochet02/tesis-srl-qwen38-27b-response/resolve/adaptador-srl-engagement/redactor/adapter_model.safetensors
- Pesos del enrutador: https://huggingface.co/javipinochet02/tesis-srl-qwen38-27b-response/resolve/adaptador-srl-engagement/enrutador/adapter_model.safetensors
- Pesos del planificador: https://huggingface.co/javipinochet02/tesis-srl-qwen38-27b-response/resolve/adaptador-srl-engagement/planificador/adapter_model.safetensors
