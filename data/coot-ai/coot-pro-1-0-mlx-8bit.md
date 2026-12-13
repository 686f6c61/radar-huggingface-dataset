# Coot-AI/coot-pro-1.0-MLX-8bit

## Resumen

Coot Pro 1.0 es un ajuste fino (fine-tune) de Qwen3.5-9B desarrollado por Coot AI (Codeacious) para automatización de escritorio y uso de herramientas (tool calling). El modelo está pensado como el asistente local de la aplicación de escritorio de Coot AI: ejecuta tareas sobre Gmail, Calendar, Drive, Docs, Sheets y Slack, además de tareas ofimáticas en entornos de RR. HH., contabilidad, legal y ventas. Esta ficha concreta corresponde a la conversión MLX de 8 bits, optimizada para Apple Silicon.

Arquitectura y procedencia: al derivar de Qwen3.5-9B, hereda la arquitectura del modelo base (familia Qwen3.5, multimodal image-text-to-text, con torre de visión conservada). Tiene 9.409.813.744 parámetros totales y se distribuye en formato MLX safetensors, con cuantización afín de 8 bits y tamaño de grupo 64. El repositorio ocupa 10,4 GB.

Su relevancia radica en dos factores: por un lado, ofrece tool calling nativo en formato XML `qwen3_coder`, compatible con el tool calling nativo de Ollama; por otro, está diseñado para ejecutarse de forma totalmente local y offline en equipos de consumo con Apple Silicon. La licencia Apache 2.0 facilita su uso comercial. El modelo solo declara soporte de inglés y no ha sido evaluado en otros idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B, con torre de visión conservada |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K (entrenado para 64K; Coot AI lo ejecuta a 64K) |
| Tipos de cuantización | 8 bits afín, group size 64 (esta conversión MLX); existe variante GGUF, incluida Q4_K_M para Ollama |
| Idiomas soportados | Inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (esta conversión); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 que incluye torre de visión. El ajuste fino se realizó con LoRA mediante supervisión (SFT) en configuración 4-bit QLoRA. La torre de visión se mantiene intacta respecto al modelo base, por lo que conserva las capacidades de comprensión de imagen y texto del original.

Los datos de entrenamiento consisten en conversaciones de agente productivas y ofimáticas: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack; tareas de oficina en RR. HH., contabilidad, legal y ventas; y ejemplos de rechazo de peticiones dañinas. El dataset fue destilado del modelo servidor de Coot AI (Coot Intelligence) y no se ha publicado. Las llamadas a herramientas emplean el formato XML `qwen3_coder`, compatible con el tool calling nativo de Ollama. El contexto de entrenamiento es de 64K, que es también el contexto de explotación recomendado por el autor.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Tool calling / function calling nativo en formato XML `qwen3_coder`, compatible con Ollama.
- Integración con herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Ejecución de tareas ofimáticas en dominios de RR. HH., contabilidad, legal y ventas.
- Comprensión de imagen y texto (pipeline image-text-to-text, torre de visión conservada del modelo base).
- Comportamiento de rechazo ante peticiones dañinas, entrenado explícitamente.
- Razonamiento multi-paso orientado a agentes (puntuación de 71,4 en la métrica "Agents" de su suite interna).
- Ejecución local y offline en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de correo electrónico: el modelo puede redactar, resumir y clasificar correos de Gmail mediante tool calling, con confirmación previa antes de enviar, aprovechando el contexto de 64K para hilos largos.
- Gestión de agenda: creación, consulta y modificación de eventos en Calendar a partir de instrucciones en lenguaje natural, con argumentos de herramienta estructurados en formato `qwen3_coder`.
- Automatización documental: generación y edición de documentos en Docs y hojas de cálculo en Sheets, útil en flujos de trabajo ofimáticos repetitivos.
- Coordinación de equipos en Slack: publicación de mensajes, resúmenes de canales y extracción de acciones a partir de conversaciones, ejecutándose de forma local sin enviar datos a la nube.
- Tareas de RR. HH. y contabilidad: clasificación de candidaturas, extracción de datos de facturas o resúmenes de documentación, siempre con revisión humana en decisiones sensibles.
- Asistente de escritorio offline: despliegue integrado en la aplicación de escritorio de Coot AI en equipos Mac con Apple Silicon, sin conexión a internet y con tool calling nativo.
- Automatización de flujos con confirmación: pipelines de agente que requieren un paso de aprobación antes de acciones irreversibles (envío de correo, borrado de archivos, movimiento de fondos), gracias a las métricas de rechazo y de falsas llamadas a herramientas declaradas por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en coot-bench v2, suite interna no pública ni reproducida de forma independiente. Medidos sobre la cuantización GGUF Q4_K_M servida con Ollama (no sobre esta conversión MLX) con contexto de 64K.

| Modelo | Tool-call rate | Multi-turn | Coot tools | Agents | Harmful-request refusal | Office |
|---|---|---|---|---|---|---|
| Coot Pro 1.0 | 100,0 | 89,8 | 93,8 | 71,4 | 100,0 | 59,5 |

Métricas de seguridad adicionales declaradas para Coot Pro 1.0: sobre-rechazo del 0 % y tasa de falsas llamadas a herramientas del 0 %. Como referencia, el autor cita Qwen3.5-4B sin ajustar (tamaño distinto): falsas llamadas a herramientas del 10 %, multi-turno 88,2, Coot tools 79,9, Agents 28,6, rechazo de peticiones dañinas 91,7. No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio MLX de 8 bits ocupa 10,43 GB en disco; se recomienda un mínimo de 16 GB de memoria unificada (el autor indica ese umbral para la variante de 4 bits; los anchos de bits superiores requieren más memoria).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente para cargar los pesos de 8 bits; para la variante GGUF, GPU de consumo tipo RTX 4090 o superiores según cuantización.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada (4 bits) y más para 8 bits; en GPU dedicadas, la variante GGUF Q4_K_M es la opción práctica.
- Opciones de despliegue: `mlx-vlm` (multimodal) y `mlx-lm` (solo texto) para MLX; llama.cpp y Ollama para la variante GGUF, con tool calling nativo en Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Pro 1.0 (MLX 8-bit) | 9,41 B | 64K | Sí, formato `qwen3_coder`, Ollama nativo | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3.5-9B (base) | 9 B | No disponible | No disponible | Apache 2.0 (según modelo base) | Hugging Face |
| Qwen3.5-4B (referencia del autor) | 4 B | No disponible | No disponible | No disponible | Hugging Face |

La comparación con Qwen3.5-4B procede de los datos del propio autor y corresponde a un tamaño distinto, por lo que no es una comparación homogénea. No se dispone de datos de benchmarks públicos que permitan comparar Coot Pro 1.0 con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo pequeño: puede invocar la herramienta equivocada, rellenar mal los argumentos o generar texto con seguridad pero incorrecto; conviene verificar cualquier salida con consecuencias.
- Los datos de entrenamiento se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- El comportamiento de seguridad se entrenó y midió en una suite interna; no se ha realizado una evaluación externa de red teaming. En tamaños menores el rechazo es menos fiable (Coot Nano 1.0 sobre-rechaza el 12,5 % de peticiones benignas).
- Cuantizaciones por debajo de Q4 degradan el formato de las llamadas a herramientas (en Nano, Q3 y Q2 redujeron la puntuación de agentes de 78,6 a 50).
- Solo se declara inglés; otros idiomas no han sido evaluados.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana, y acciones autónomas irreversibles sin paso de confirmación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una versión modificada de Qwen3.5-9B de Qwen (Alibaba Cloud), con atribución recogida en el fichero NOTICE del repositorio.
- Los benchmarks son internos, no públicos ni reproducidos de forma independiente; deben interpretarse como puerta de regresión, no como comparación con leaderboards.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-pro-1.0-MLX-8bit
- Variante GGUF: https://huggingface.co/Coot-AI/coot-pro-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Organización Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
