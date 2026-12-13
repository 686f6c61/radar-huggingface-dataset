# Coot-AI/coot-mini-1.0-MLX-6bit

## Resumen

Coot Mini 1.0 es el modelo de asistente local de Coot AI, un fine-tune de Qwen3.5-4B orientado a la automatización de escritorio y al uso de herramientas (tool calling). El repositorio aquí descrito es la conversión a formato MLX para Apple Silicon, cuantizada a 6 bits, con el tower de visión conservado del modelo base. Está pensado para ejecutarse completamente en local y sin conexión, con soporte nativo de function calling sobre servicios como Gmail, Calendar, Drive, Docs, Sheets y Slack.

El modelo parte de la arquitectura de Qwen3.5-4B (familia Qwen3.5, multimodal image-text-to-text) y se ha afinado mediante QLoRA supervisado sobre un conjunto de datos de conversaciones de productividad y tareas de oficina destiladas de Coot Intelligence, el modelo servidor de la compañía. El formato de tool calls es el XML `qwen3_coder`, compatible con el tool calling nativo de Ollama.

Es relevante ahora porque cubre un nicho concreto: asistentes de escritorio que necesitan invocar herramientas de forma fiable en máquinas de consumo, con una huella de disco de unos 4,09 GB en esta conversión MLX de 6 bits y un requisito de RAM de 8 GB para la variante de 4 bits. Conviene tener en cuenta que los benchmarks publicados son internos, no verificados de forma independiente y medidos sobre la cuantización GGUF Q4_K_M, no sobre esta conversión MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; tower de visión conservado |
| Parametros totales | 1.254.273.536 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K (entrenado y operado a 64K por Coot AI) |
| Tipos de cuantizacion | 6 bits afín, group size 64 (esta conversión MLX); existe variante GGUF para llama.cpp y Ollama |
| Idiomas soportados | inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |
| Librería | mlx (mlx-vlm para multimodal, mlx-lm para texto) |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Tamaño en disco | 4,09 GB |
| Formato de tool calls | XML `qwen3_coder` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal con capacidad de procesar imagen y texto, y conserva el tower de visión del modelo base. El ajuste se realizó mediante LoRA con supervisión (QLoRA a 4 bits) sobre un dataset de conversaciones de agentes de productividad y oficina: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack, tareas de oficina en contextos de RRHH, contabilidad, legal y ventas, y respuestas de rechazo ante peticiones dañinas. Los datos se destilaron de Coot Intelligence y no se han publicado.

Las tool calls emplean el formato XML `qwen3_coder` y son compatibles con el tool calling nativo de Ollama. El contexto de entrenamiento y de operación es de 64K tokens. No se documentan innovaciones técnicas adicionales más allá del ajuste supervisado y la destilación; no se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-turno: puntuación de 96,7 en la suite interna multi-turn.
- Tool calling / function calling nativo en formato XML `qwen3_coder`, con soporte en Ollama.
- Integración con herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Tareas de oficina en dominios de RRHH, contabilidad, legal y ventas.
- Capacidad de visión: procesa imágenes junto con texto (pipeline image-text-to-text, tower de visión conservado).
- Comportamiento de seguridad entrenado: rechazo de peticiones dañinas (91,7 en la suite interna).
- Ejecución local y offline en Apple Silicon mediante MLX.
- Capacidades de agente: puntuación de 78,6 en la métrica interna de agentes.

## Casos de uso

- Asistente de escritorio integrado en la app de Coot AI: el modelo gestiona conversaciones multi-turno y ejecuta tool calls sobre Gmail, Calendar, Drive, Docs, Sheets y Slack, lo que permite automatizar flujos de trabajo cotidianos sin salir del equipo del usuario.
- Automatización de correo: redactar, clasificar y responder correos mediante la herramienta de Gmail, con confirmación previa en acciones irreversibles como el envío.
- Gestión de agenda: crear, mover y consultar eventos de Calendar a partir de instrucciones en lenguaje natural, aprovechando el contexto de 64K para razonar sobre múltiples eventos.
- Tareas de oficina en RRHH y contabilidad: generación de borradores de documentos, resúmenes de hojas de cálculo y extracción de datos, con la advertencia de revisión humana en decisiones sensibles.
- Soporte de flujos legales y de ventas: preparación de borradores y resúmenes a partir de documentos en Drive y Docs, útil como primer paso antes de la revisión por un profesional.
- Procesamiento de imágenes en local: al conservar el tower de visión, puede describir o interpretar capturas y documentos escaneados dentro de un pipeline multimodal en Apple Silicon.
- Despliegue offline en portátiles: con 4,09 GB en disco y requisitos de 8 GB de RAM para la variante de 4 bits, es viable en equipos Mac de gama media sin conexión a servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre coot-bench v2 (suite interna, no pública ni reproducida de forma independiente), medidos sobre la cuantización GGUF Q4_K_M servida con Ollama a 64K de contexto, no sobre esta conversión MLX. Valores en porcentaje.

| Modelo | Tool-call rate | Multi-turn | Coot tools | Agents | Harmful-request refusal | Office |
|---|---|---|---|---|---|---|
| Coot Mini 1.0 | 93,0 | 96,7 | 93,8 | 78,6 | 91,7 | 45,2 |
| Qwen3.5-4B sin fine-tune | no disponible | 88,2 | 79,9 | 28,6 | 91,7 | no disponible |

Métricas de seguridad adicionales para Coot Mini 1.0: sobre-rechazo 0 %, tasa de tool calls falsas 0 %. Para el Qwen3.5-4B base, tasa de tool calls falsas 10 %. El autor advierte que las cifras proceden de tamaños de modelo distintos y que deben compararse dentro del mismo tamaño. No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB de RAM recomendados para la variante de 4 bits; esta conversión de 6 bits requiere más memoria (el autor no especifica cifra exacta para 6 bits).
- Tamaño en disco: 4,09 GB para esta conversión MLX de 6 bits.
- GPU recomendadas: Apple Silicon (requisito de la librería MLX); no aplica a GPU NVIDIA/AMD en este repo.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (8 GB para 4 bits; más para 6 bits).
- Opciones de despliegue: MLX (mlx-vlm para multimodal, mlx-lm para texto), y GGUF para llama.cpp y Ollama en el repo separado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Mini 1.0 (MLX 6-bit) | 1.254.273.536 (según safetensors) | 64K | Asistente local con tool calling de productividad | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3.5-4B (base) | 4B (según nombre) | no disponible | Modelo multimodal generalista | Apache 2.0 (según modelo base) | Hugging Face |
| Coot Nano 1.0 | no disponible | no disponible | Variante menor de la familia Coot | no disponible | Hugging Face (familia Coot-AI) |

La comparación con el Qwen3.5-4B base muestra mejoras claras en las métricas internas de tool calling y agentes (agents de 28,6 a 78,6; Coot tools de 79,9 a 93,8), aunque medidas sobre cuantizaciones y configuraciones distintas. No se dispone de datos de benchmarks públicos para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo pequeño: puede invocar la herramienta equivocada, rellenar argumentos de forma incorrecta o producir texto con apariencia segura pero erróneo. Verificar toda salida con consecuencias.
- Los benchmarks son internos, no verificados de forma independiente y medidos sobre GGUF Q4_K_M, no sobre esta conversión MLX; deben tratarse como puerta de regresión, no como afirmación de leaderboard.
- Solo se ha evaluado en inglés; otros idiomas no están soportados de forma fiable.
- Los datos de entrenamiento se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- El comportamiento de seguridad se midió en una suite interna; no se ha realizado ninguna evaluación de red team externa.
- La cuantización por debajo de Q4 degrada el formato de tool calls: en Nano, Q3 y Q2 redujeron la puntuación de agentes de 78,6 a 50.
- No debe usarse para decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana.
- No debe ejecutar acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin un paso de confirmación; Coot AI pregunta antes de esas acciones y cualquier harness propio debería hacer lo mismo.
- La licencia Apache 2.0 permite uso comercial, pero se exige atribución a Qwen3.5-4B del equipo Qwen (Alibaba Cloud) según el NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-mini-1.0-MLX-6bit
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante GGUF para llama.cpp y Ollama: https://huggingface.co/Coot-AI/coot-mini-1.0-GGUF
- Familia Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
