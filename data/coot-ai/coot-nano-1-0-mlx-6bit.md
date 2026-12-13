# Coot-AI/coot-nano-1.0-MLX-6bit

## Resumen

Coot Nano 1.0 es un ajuste fino (fine-tune) del modelo Qwen3.5-2B desarrollado por Coot-AI (Codeacious) como asistente local para su aplicación de escritorio. El modelo está especializado en tool calling y automatización de tareas de productividad y oficina, cubriendo herramientas como Gmail, Calendar, Drive, Docs, Sheets y Slack. Esta ficha concreta corresponde a la conversión MLX en cuantización de 6 bits, pensada para ejecutarse en Apple Silicon.

Con 2.213 millones de parámetros y un peso en disco de 2,19 GB, el modelo mantiene la torre de visión del modelo base, por lo que su pipeline es image-text-to-text. Se entrenó con SFT mediante LoRA (QLoRA de 4 bits) sobre conversaciones de agente destiladas de Coot Intelligence, el modelo del lado servidor de la compañía, y está configurado para una ventana de contexto de 64K tokens.

Su relevancia actual radica en que ofrece tool calling nativo en local y sin conexión sobre hardware de consumo, con un formato de herramientas XML compatible con el tool calling nativo de Ollama. La licencia Apache 2.0, idéntica a la del modelo base, facilita su reutilización comercial, aunque el modelo solo está evaluado en inglés y sus benchmarks son internos y no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-2B, con torre de visión) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y ejecutado a 64K) |
| Tipos de cuantizacion | 6 bits afín, group size 64; existe versión GGUF (Q4_K_M y otras) |
| Idiomas soportados | Inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal con torre de visión, que se conserva intacta en este ajuste fino. El entrenamiento consistió en SFT con LoRA en configuración QLoRA de 4 bits. Los datos de entrenamiento son conversaciones de agente de productividad y oficina (uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack; tareas de RR. HH., contabilidad, legal y ventas; y rechazos de seguridad), destiladas de Coot Intelligence. El dataset no se ha publicado.

Las llamadas a herramientas utilizan el formato XML `qwen3_coder` y son compatibles con el tool calling nativo de Ollama. La conversión MLX aplica cuantización afín de 6 bits con group size 64 y mantiene la torre de visión. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; el valor técnico del modelo reside en la especialización del ajuste fino y en el formato de tool calling.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling nativo en formato XML `qwen3_coder`, con integración en Ollama.
- Automatización de herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Razonamiento multi-turno y comportamiento de agente en varios pasos.
- Tareas de oficina en contextos de RR. HH., contabilidad, legal y ventas.
- Capacidad de visión (image-text-to-text) heredada del modelo base.
- Rechazo entrenado de peticiones dañinas (safety refusals).
- Ejecución local y offline en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de escritorio integrado: el modelo puede gestionar conversaciones multi-turno y ejecutar acciones sobre Gmail, Calendar o Drive dentro de la aplicación Coot AI, gracias a su tool calling nativo y a la ventana de 64K tokens.
- Automatización de correo: redactar, clasificar y responder correos mediante la herramienta de Gmail, con un paso de confirmación antes de enviar, dado que el modelo puede fallar en la selección de herramienta o en los argumentos.
- Gestión de agenda: crear, mover y consultar eventos de Calendar a partir de instrucciones en lenguaje natural, aprovechando el formato XML de herramientas compatible con Ollama.
- Tareas de oficina en RR. HH. y contabilidad: extracción y resumen de información de documentos de Docs y hojas de cálculo de Sheets, con revisión humana en decisiones sensibles.
- Soporte a equipos legales y de ventas: consulta y organización de documentos y comunicación en Slack, siempre con verificación de la salida por tratarse de un modelo pequeño.
- Asistente local offline en Mac: despliegue en Apple Silicon con MLX para entornos con requisitos de privacidad, sin envío de datos a la nube.
- Procesamiento de imágenes con texto: descripción o interpretación de imágenes en flujos de trabajo de escritorio, gracias a la torre de visión conservada.

## Benchmarks y rendimiento

Resultados declarados por el autor en coot-bench v2 (suite interna, no pública ni reproducida de forma independiente), medidos sobre la cuantización GGUF Q4_K_M servida con Ollama y contexto de 64K:

| Modelo | Tool-call rate | Multi-turn | Coot tools | Agents | Harmful-request refusal | Office |
|---|---|---|---|---|---|---|
| Coot Nano 1.0 | 98,5 | 90,0 | 77,5 | 78,6 | 83,3 | 23,8 |

Métricas de seguridad adicionales del autor: sobre-rechazo del 12,5 % y tasa de falsas llamadas a herramientas del 5 %.

Como referencia, el autor cita Qwen3.5-4B sin ajuste fino: tasa de falsas llamadas a herramientas del 10 %, multi-turn 88,2, Coot tools 79,9, agents 28,6 y rechazo de peticiones dañinas 91,7. Se trata de tamaños distintos, por lo que la comparación no es homogénea. Todos los valores son porcentajes sobre una suite interna; no deben interpretarse como resultados de un leaderboard público.

## Requisitos de hardware

- VRAM/RAM estimada: unos 4 GB de RAM para la variante de 4 bits; la conversión MLX de 6 bits ocupa 2,19 GB en disco y requiere más memoria que la de 4 bits.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; para GGUF, GPU de consumo con suficiente VRAM o CPU.
- Cabe en GPU de consumo: sí, por su tamaño de 2B parámetros; también en Mac con memoria unificada.
- Opciones de despliegue: mlx-vlm (multimodal), mlx-lm (solo texto), llama.cpp y Ollama mediante la versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Nano 1.0 | 2,2B | 64K | Tool calling y oficina (fine-tune de Qwen3.5-2B) | Apache 2.0 | MLX 6 bits y GGUF |
| Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (referencia del autor) | 4B | No disponible | Modelo generalista, sin ajuste | Apache 2.0 | Hugging Face |

La comparación con Qwen3.5-2B es la más directa por compartir base y tamaño, pero no se dispone de resultados de ese modelo en coot-bench v2. Los datos de Qwen3.5-4B proceden del propio autor y corresponden a un tamaño superior.

## Limitaciones y advertencias

- Es un modelo pequeño: puede llamar a la herramienta equivocada, rellenar mal los argumentos o generar texto con seguridad pero incorrecto; conviene verificar toda salida con consecuencias.
- Los datos se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- El comportamiento de seguridad se entrenó y midió en una suite interna; no hay evaluación externa de red team. El sobre-rechazo de peticiones benignas es del 12,5 %.
- Solo está evaluado en inglés; otros idiomas no se han evaluado.
- Cuantizaciones por debajo de Q4 degradan el formato de tool calling: en Nano, Q3 y Q2 reducen la puntuación de agents de 78,6 a 50.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana, y acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmación.
- Los benchmarks son internos, no verificados y no reproducidos de forma independiente; deben tratarse como puerta de regresión, no como afirmación comparativa pública.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-nano-1.0-MLX-6bit
- Versión GGUF: https://huggingface.co/Coot-AI/coot-nano-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Organización Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
