# Coot-AI/coot-mini-1.0-MLX-4bit

## Resumen

Coot Mini 1.0 (MLX, 4 bits) es un ajuste fino del modelo Qwen3.5-4B desarrollado por Coot AI (Codeacious) como asistente local para su aplicación de escritorio. El modelo está especializado en tool calling y automatización de oficina, con soporte nativo para Gmail, Calendar, Drive, Docs, Sheets y Slack, además de tareas administrativas en entornos de recursos humanos, contabilidad, legal y ventas. Esta versión concreta es la conversión a MLX cuantizada a 4 bits para Apple Silicon, con el tower de visión conservado.

El modelo parte de una arquitectura Qwen3.5 de 4.000 millones de parámetros y se ha ajustado mediante QLoRA supervisado sobre datos destilados de Coot Intelligence, el modelo propietario del lado servidor de Coot AI. El resultado es un modelo de 991 millones de parámetros efectivos en el checkpoint publicado (cuantizado a 4 bits con grupo de tamaño 64), con un tamaño en disco de 3,03 GB y una ventana de contexto entrenada de 64K tokens. Su relevancia radica en ofrecer tool calling fiable en local, sin conexión, sobre hardware de consumo Apple.

La licencia Apache 2.0 (heredada del modelo base) y el formato MLX lo hacen directamente desplegable en Macs con 8 GB de RAM. El modelo está pensado exclusivamente para inglés y no ha sido evaluado en otros idiomas. La model card advierte que las métricas publicadas provienen de una suite interna no reproducida de forma independiente, por lo que deben interpretarse como una puerta de regresión más que como una comparación con benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B) con tower de visión, ajuste fino QLoRA |
| Parametros totales | 991.474.176 (checkpoint cuantizado a 4 bits); modelo base de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y operado a 64K) |
| Tipos de cuantizacion | 4 bits afín, grupo de tamaño 64 (esta versión MLX); GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | Inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en Coot-AI/coot-mini-1.0-GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal con tower de visión que se conserva intacto tras el ajuste fino. El entrenamiento consistió en un ajuste fino supervisado con LoRA en precisión de 4 bits (QLoRA) sobre conversaciones de agente productivas y de oficina: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack; tareas administrativas de RR. HH., contabilidad, legal y ventas; y ejemplos de rechazo de peticiones dañinas. Los datos se destilaron de Coot Intelligence, el modelo propietario del servidor de Coot AI, y el dataset no se ha publicado.

Las llamadas a herramientas emplean el formato XML `qwen3_coder` y son compatibles con el tool calling nativo de Ollama. El contexto de entrenamiento es de 64K tokens, que es también la configuración operativa recomendada por Coot AI. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la contribución principal es el ajuste de comportamiento para tool calling fiable en un modelo pequeño, con métricas internas que muestran una reducción drástica de falsas llamadas a herramientas frente al Qwen3.5-4B sin ajustar (0 % frente a 10 %).

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno (96,7 % en la suite interna coot-bench v2).
- Tool calling nativo en formato XML `qwen3_coder`, compatible con el tool calling de Ollama.
- Integración con herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Tareas de oficina en dominios de RR. HH., contabilidad, legal y ventas.
- Capacidad de visión conservada del modelo base (pipeline image-text-to-text, tower de visión intacto).
- Rechazo de peticiones dañinas entrenado (91,7 % en la suite interna, con 0 % de sobrerrechazo declarado).
- Ejecución totalmente local y offline en Apple Silicon mediante MLX.
- No se documenta soporte de audio ni modo de razonamiento extendido (thinking mode) explícito.

## Casos de uso

- Asistente de escritorio integrado en la app de Coot AI: el modelo gestiona conversaciones multi-turno con 64K de contexto y ejecuta acciones sobre Gmail, Calendar, Drive, Docs, Sheets y Slack, lo que permite automatizar flujos de trabajo ofimáticos sin salir del equipo del usuario.
- Automatización de correo: redacción, clasificación y envío de correos con confirmación previa, aprovechando el tool calling nativo y el bajo índice de falsas llamadas a herramientas (0 % declarado) para evitar acciones no deseadas.
- Gestión de agenda: creación y modificación de eventos en Calendar a partir de instrucciones en lenguaje natural, con contexto largo para razonar sobre múltiples eventos y restricciones horarias.
- Asistencia documental: consulta y edición de documentos en Docs y hojas de cálculo en Sheets mediante llamadas a herramientas, adecuado para tareas de extracción y resumen sobre contenido estructurado.
- Soporte administrativo en RR. HH. y contabilidad: tramitación de consultas internas y generación de borradores de documentos, con la advertencia de que las decisiones sensibles requieren revisión humana.
- Despliegue offline en Macs de 8 GB: al ocupar 3,03 GB en disco y requerir 8 GB de RAM en 4 bits, permite ejecutar un asistente con tool calling en portátiles Apple sin conexión a la nube.
- Procesamiento de imágenes con texto: al conservar el tower de visión, puede describir imágenes o extraer información de capturas en flujos de oficina, aunque esta capacidad no está evaluada en la suite interna.

## Benchmarks y rendimiento

Resultados declarados por el autor en coot-bench v2, suite interna no reproducida de forma independiente. Medidos sobre la cuantización GGUF Q4_K_M servida con Ollama (no sobre esta conversión MLX) y con contexto de 64K.

| Modelo | Tool-call rate | Multi-turn | Coot tools | Agents | Harmful-request refusal | Office |
|---|---|---|---|---|---|---|
| Coot Mini 1.0 | 93,0 | 96,7 | 93,8 | 78,6 | 91,7 | 45,2 |
| Qwen3.5-4B (sin ajustar) | no disponible | 88,2 | 79,9 | 28,6 | 91,7 | no disponible |

Métricas de seguridad adicionales declaradas para Coot Mini 1.0: sobrerrechazo 0 %, tasa de falsas llamadas a herramientas 0 % (frente al 10 % del Qwen3.5-4B sin ajustar). No se han publicado resultados en benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB de RAM recomendados para la cuantización de 4 bits; anchos de bits superiores requieren más memoria.
- Tamaño en disco: 3,03 GB para esta conversión MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no está pensado para GPU NVIDIA, aunque la versión GGUF puede ejecutarse con llama.cpp u Ollama en otros entornos.
- Cabe en hardware de consumo: sí, en Macs con 8 GB de RAM o más.
- Opciones de despliegue: `mlx-vlm` (multimodal), `mlx-lm` (solo texto), llama.cpp y Ollama mediante la versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Mini 1.0 (MLX 4 bits) | 4B base (991M en checkpoint 4 bits) | 64K | Sí, formato `qwen3_coder` | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3.5-4B (base) | 4B | no disponible | Parcial (10 % de falsas llamadas según la model card) | Apache 2.0 | Hugging Face |
| Coot Nano 1.0 | menor que Mini (tamaño no especificado) | no disponible | Sí | Apache 2.0 | Hugging Face (familia Coot-AI) |

La comparación con Qwen3.5-4B se basa en las métricas internas del autor: Coot Mini mejora el multi-turno (96,7 frente a 88,2), las herramientas Coot (93,8 frente a 79,9) y los agentes (78,6 frente a 28,6), y elimina las falsas llamadas a herramientas (0 % frente a 10 %). No hay datos de benchmarks públicos que permitan una comparación independiente con otros modelos de 4B.

## Limitaciones y advertencias

- Es un modelo pequeño: puede llamar a la herramienta equivocada, rellenar mal los argumentos o generar texto con seguridad pero incorrecto. Verificar siempre las salidas con consecuencias.
- Los datos de entrenamiento se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- El comportamiento de seguridad se entrenó y midió en una suite interna; no se ha realizado una evaluación externa de red team.
- Cuantizaciones por debajo de Q4 degradan el formato de tool calling: en Coot Nano, Q3 y Q2 redujeron la puntuación de agentes de 78,6 a 50.
- Solo inglés: otros idiomas no han sido evaluados.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, y acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmación.
- Las métricas de la suite interna no son reproducibles de forma independiente y no deben tratarse como una comparación con leaderboards públicos.
- La licencia Apache 2.0 permite uso comercial, pero se requiere atribución a Qwen3.5-4B según el aviso NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-mini-1.0-MLX-4bit
- Versión GGUF: https://huggingface.co/Coot-AI/coot-mini-1.0-GGUF
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Familia Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
