# Coot-AI/coot-pro-1.0-MLX-6bit

## Resumen

Coot Pro 1.0 es un ajuste fino (fine-tune) de Qwen3.5-9B desarrollado por Coot AI (Codeacious) como modelo asistente local para su aplicación de escritorio. El modelo está especializado en automatización de tareas de productividad y tool calling sobre servicios como Gmail, Calendar, Drive, Docs, Sheets y Slack, además de tareas de oficina en entornos de recursos humanos, contabilidad, legal y ventas. Esta ficha concreta corresponde a la conversión MLX cuantizada a 6 bits, pensada para ejecutarse en Apple Silicon.

El modelo parte de la arquitectura de Qwen3.5-9B (transformer multimodal con torre de visión) y se entrena mediante QLoRA supervisado sobre conversaciones de agente destiladas del modelo propietario de Coot AI (Coot Intelligence). Conserva la torre de visión del modelo base y emplea el formato XML de tool calling `qwen3_coder`, compatible con el tool calling nativo de Ollama. La ventana de contexto de entrenamiento es de 64K tokens.

Su relevancia radica en que ofrece un asistente de agente local, offline y con licencia Apache 2.0, orientado específicamente a la orquestación de herramientas de productividad, un nicho menos cubierto por los modelos generalistas. La cuantización a 6 bits con group size 64 mantiene la torre de visión y reduce el peso en disco a 8,19 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B) con torre de visión |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y operado a 64K) |
| Tipos de cuantizacion | 6-bit affine, group size 64 (esta versión MLX); GGUF Q4_K_M disponible en otro repo |
| Idiomas soportados | en (inglés); otros idiomas no evaluados |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal que incluye una torre de visión, la cual se conserva íntegra en este fine-tune. El ajuste se realizó con LoRA supervisado en 4 bits (QLoRA) sobre un conjunto de datos de conversaciones de agente para productividad y oficina: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack, tareas de oficina en RR. HH., contabilidad, legal y ventas, y respuestas de rechazo ante peticiones dañinas. El dataset se destiló de Coot Intelligence, el modelo del lado servidor de Coot AI, y no está publicado.

Las llamadas a herramientas usan el formato XML `qwen3_coder` y son compatibles con el tool calling nativo de Ollama. El entrenamiento está orientado a 64K tokens de contexto, valor con el que Coot AI opera el modelo en producción. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la model card no aporta detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Tool calling / function calling en formato XML `qwen3_coder`, con integración en el tool calling nativo de Ollama.
- Orquestación de agentes con razonamiento multi-paso (puntuación de 71,4 en la métrica "Agents" de su suite interna).
- Automatización de herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Tareas de oficina en dominios de RR. HH., contabilidad, legal y ventas.
- Capacidades de visión (image-text-to-text) heredadas de la torre del modelo base.
- Comportamiento de seguridad entrenado: rechazo de peticiones dañinas (100% en la suite interna, con 0% de sobrerrechazo declarado).
- Multilingüe: solo inglés evaluado; otros idiomas no soportados de forma verificada.

## Casos de uso

- Asistente de correo: el modelo puede redactar, resumir y clasificar correos de Gmail mediante tool calling, encadenando lecturas y borradores en conversaciones multi-turno dentro de la ventana de 64K tokens.
- Gestión de agenda: creación y modificación de eventos en Calendar a partir de instrucciones en lenguaje natural, con rellenado de argumentos en el formato `qwen3_coder`.
- Automatización documental: consulta y edición de Docs y Sheets, útil para generar informes o actualizar hojas de cálculo en flujos de oficina.
- Soporte a RR. HH.: respuesta a consultas internas y preparación de documentos a partir de plantillas, con el modelo ejecutándose localmente y sin envío de datos a la nube.
- Asistencia contable y legal de primer nivel: extracción y organización de información en tareas repetitivas, siempre con revisión humana por las limitaciones declaradas.
- Coordinación en Slack: envío de mensajes y recuperación de contexto de canales mediante herramientas, integrable en un agente de escritorio.
- Automatización de escritorio offline: despliegue en Apple Silicon para un asistente que opera sin conexión y con tool calling nativo, adecuado para entornos con requisitos de privacidad.
- Procesamiento de imágenes en el escritorio: al conservar la torre de visión, puede describir o interpretar capturas y documentos escaneados dentro del mismo flujo de agente.

## Benchmarks y rendimiento

Resultados declarados por el autor en su suite interna coot-bench v2 (porcentajes). Medidos sobre la cuantización GGUF Q4_K_M servida con Ollama a 64K de contexto, no sobre esta conversión MLX. No verificados de forma independiente.

| Métrica | Coot Pro 1.0 |
|---|---|
| Tool-call rate | 100,0 |
| Multi-turn | 89,8 |
| Coot tools | 93,8 |
| Agents | 71,4 |
| Harmful-request refusal | 100,0 |
| Office | 59,5 |

Métricas de seguridad adicionales declaradas: sobrerrechazo 0%, tasa de falsas llamadas a herramienta 0%. Como referencia, el autor cita Qwen3.5-4B sin ajustar (tasa de falsas llamadas 10%, multi-turn 88,2, Coot tools 79,9, agents 28,6, refusal 91,7), aunque advierte que son tamaños distintos y no directamente comparables. No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM recomendada: 16 GB o más según el autor (para 4 bits; anchos de bits mayores requieren más memoria).
- Tamaño en disco de esta versión MLX 6-bit: 8,19 GB (repo de 8,2 GB).
- Plataforma: Apple Silicon (MLX); requiere `mlx-vlm` para uso multimodal y `mlx-lm` para uso solo de texto.
- GPU: no aplica a CUDA; el despliegue objetivo es Apple Silicon. Para GPUs NVIDIA se ofrece la versión GGUF (llama.cpp / Ollama).
- Despliegue: `mlx-vlm` (multimodal), `mlx-lm` (texto), GGUF con llama.cpp u Ollama (tool calling nativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Pro 1.0 (este) | 9,4B | 64K | Agente de productividad + tool calling + visión | Apache 2.0 | MLX 6-bit y GGUF |
| Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (referencia del autor) | ~4B | no disponible | Modelo generalista, sin ajuste | Apache 2.0 | Hugging Face |

La comparación con modelos de la misma categoría (asistentes de agente especializados en tool calling) no está disponible en la información proporcionada. El propio autor advierte que las cifras frente a Qwen3.5-4B corresponden a tamaños distintos y deben interpretarse con cautela.

## Limitaciones y advertencias

- Es un modelo pequeño: puede llamar a la herramienta equivocada, rellenar mal los argumentos o producir texto con seguridad pero incorrecto; verificar toda salida con consecuencias.
- Los datos de entrenamiento se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- La seguridad se midió solo en una suite interna; no se ha realizado una evaluación de red team externa.
- Cuantizaciones por debajo de Q4 degradan el formato de tool calling (en el modelo Nano, Q3 y Q2 bajaron la puntuación de agentes de 78,6 a 50).
- Solo se ha evaluado el inglés; otros idiomas no están soportados de forma verificada.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana, y acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmación.
- La licencia Apache 2.0 permite uso comercial, pero se exige atribución a Qwen3.5-9B del equipo Qwen (Alibaba Cloud) según el aviso NOTICE.
- Los benchmarks son internos, no públicos y no reproducidos de forma independiente; deben tratarse como puerta de regresión, no como reclamo de ranking.

## Enlaces

- Hugging Face (esta versión MLX 6-bit): https://huggingface.co/Coot-AI/coot-pro-1.0-MLX-6bit
- Versión GGUF: https://huggingface.co/Coot-AI/coot-pro-1.0-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Todos los modelos de Coot AI: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
