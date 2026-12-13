# Coot-AI/coot-mini-1.0-MLX-8bit

## Resumen

Coot Mini 1.0 es un ajuste fino de Qwen3.5-4B desarrollado por Coot AI (Codeacious) para actuar como asistente local de escritorio con capacidades de tool calling y automatización de tareas de productividad. El modelo se distribuye aquí en formato MLX cuantizado a 8 bits, pensado para ejecutarse en Apple Silicon, y conserva la torre de visión del modelo base, por lo que acepta entradas de imagen y texto.

El problema que aborda es concreto: un asistente que opere de forma fiable sobre herramientas ofimáticas y de comunicación (Gmail, Calendar, Drive, Docs, Sheets y Slack) en local, sin depender de la nube. Para ello se entrenó mediante QLoRA supervisado sobre conversaciones de agente y tareas de oficina destiladas del modelo propietario de Coot, con un formato de tool calling XML (`qwen3_coder`) compatible con el tool calling nativo de Ollama.

La relevancia actual reside en su tamaño reducido y su despliegue offline: el repo MLX ocupa 5,14 GB en disco y el autor recomienda 8 GB de RAM para la variante de 4 bits. La longitud de contexto declarada es de 64K tokens. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-4B: torre de visión más modelo de lenguaje) |
| Parametros totales | 1.517.072.896 (según safetensors del repo MLX 8-bit); el modelo base es Qwen3.5-4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens (entrenado y operado a 64K según el autor) |
| Tipos de cuantizacion | 8-bit affine con group size 64 (este repo); GGUF disponible aparte, con Q4_K_M como referencia de benchmark; el autor advierte que por debajo de Q4 se degrada el formato de tool calling |
| Idiomas soportados | Inglés (en); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con torre de visión, y se ajusta mediante LoRA con supervisión (QLoRA a 4 bits). La torre de visión se conserva intacta del modelo base, de modo que las capacidades image-text-to-text se mantienen. El entrenamiento se centró en conversaciones de agente y productividad: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack, tareas de oficina en contextos de RRHH, contabilidad, legal y ventas, y ejemplos de rechazo de peticiones dañinas. Los datos se destilaron del modelo servidor de Coot (Coot Intelligence) y el dataset no se ha publicado.

La innovación principal no es arquitectónica sino de formato y especialización: el modelo emite tool calls en el formato XML `qwen3_coder`, que encaja con el tool calling nativo de Ollama, y está entrenado explícitamente para conversaciones multi-turno con herramientas. El contexto de entrenamiento y operación es de 64K tokens. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a asistencia de escritorio.
- Tool calling nativo en formato XML `qwen3_coder`, compatible con Ollama.
- Integración con herramientas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack.
- Razonamiento multi-turno con herramientas (puntuación interna de 96,7 en multi-turn).
- Ejecución de tareas de oficina en dominios de RRHH, contabilidad, legal y ventas.
- Capacidades de visión: entrada image-text-to-text con la torre visual del modelo base.
- Comportamiento de rechazo ante peticiones dañinas (entrenado y medido en suite interna).
- Uso offline y local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de escritorio local: el modelo puede gestionar conversaciones multi-turno con contexto de 64K y ejecutar tool calls sobre Gmail, Calendar y Drive sin salir de la máquina, lo que encaja con el flujo de la app de Coot AI.
- Automatización de correo: redactar, clasificar y responder correos mediante la herramienta de Gmail, con confirmación humana antes de envíos, dado que el autor desaconseja acciones irreversibles sin paso de confirmación.
- Gestión de agenda: crear, mover y consultar eventos en Calendar a partir de instrucciones en lenguaje natural, aprovechando el formato de tool calling entrenado.
- Trabajo documental: consultar y generar contenido en Docs y Sheets como parte de tareas de oficina, un escenario para el que el modelo fue ajustado específicamente.
- Soporte a tareas de RRHH, contabilidad, legal y ventas: el entrenamiento incluye tareas de oficina en estos dominios, por lo que puede asistir en borradores, resúmenes y consultas internas con revisión humana.
- Coordinación en Slack: enviar mensajes y consultar canales mediante tool calling dentro de un flujo de agente multi-paso.
- Procesamiento de imágenes en local: al conservar la torre de visión, puede describir o interpretar imágenes en un pipeline image-text-to-text sobre Apple Silicon.
- Despliegue offline en portátiles: con 8 GB de RAM recomendados para 4 bits, sirve para prototipos y uso personal sin conexión.

## Benchmarks y rendimiento

Resultados declarados por el autor en coot-bench v2, suite interna no verificada ni reproducida de forma independiente. Medidos sobre la cuantización GGUF Q4_K_M servida con Ollama (no sobre esta conversión MLX) y con contexto de 64K.

| Métrica | Coot Mini 1.0 | Qwen3.5-4B sin ajustar |
|---|---|---|
| Tool-call rate | 93,0 | no disponible |
| Multi-turn | 96,7 | 88,2 |
| Coot tools | 93,8 | 79,9 |
| Agents | 78,6 | 28,6 |
| Harmful-request refusal | 91,7 | 91,7 |
| Office | 45,2 | no disponible |

Métricas de seguridad adicionales declaradas: sobre-rechazo 0 % y tasa de tool calls falsos 0 % (frente al 10 % del Qwen3.5-4B sin ajustar). El autor advierte que las cifras proceden de tamaños de modelo distintos y deben compararse dentro del mismo tamaño.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB de RAM recomendados para la variante de 4 bits; este repo de 8 bits ocupa 5,14 GB en disco y requiere más memoria que la de 4 bits.
- GPU recomendadas: Apple Silicon (MLX); el autor no detalla chips concretos.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte CUDA para este repo.
- Opciones de despliegue: `mlx-vlm` para multimodal y `mlx-lm` para uso solo de texto; GGUF para llama.cpp y Ollama en el repo separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Mini 1.0 (MLX 8-bit) | 1,52 B en safetensors (base Qwen3.5-4B) | 64K | Sí, formato `qwen3_coder` | Apache 2.0 | Hugging Face, MLX y GGUF |
| Qwen3.5-4B (base) | 4 B | no disponible en la información | Parcial: 10 % de tool calls falsos según el autor | Apache 2.0 | Hugging Face |
| Coot Nano 1.0 | no disponible | no disponible | Sí | no disponible | Hugging Face (Coot AI) |

El autor menciona Coot Nano 1.0 como variante menor, con 12,5 % de sobre-rechazo en la suite interna y caída de la puntuación de agentes de 78,6 a 50 al cuantizar a Q3/Q2. No se aportan datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Modelo pequeño: puede invocar la herramienta equivocada, rellenar mal los argumentos o producir texto seguro pero incorrecto; hay que verificar la salida con consecuencias.
- Sesgos heredados: los datos se destilaron de Coot Intelligence y el modelo base Qwen3.5, por lo que arrastra sus sesgos y lagunas.
- Idiomas: solo se evaluó inglés; otros idiomas no están soportados de forma fiable.
- Benchmark interno: coot-bench v2 no es público ni ha sido reproducido de forma independiente; úsese como puerta de regresión, no como ranking.
- Cuantización: por debajo de Q4 se degrada el formato de tool calling (en Nano, Q3/Q2 bajaron agentes de 78,6 a 50).
- Seguridad: el rechazo de peticiones dañinas se midió solo en suite interna, sin red-team externo; tamaños menores rechazan con menos fiabilidad.
- Uso fuera de alcance: decisiones médicas, legales, financieras o críticas para la seguridad sin revisión humana; acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmación.
- Licencia Apache 2.0 permite uso comercial, con atribución a Qwen3.5-4B en el NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-mini-1.0-MLX-8bit
- Versión GGUF: https://huggingface.co/Coot-AI/coot-mini-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Organización Coot AI en Hugging Face: https://huggingface.co/Coot-AI
- Sitio de Coot AI: https://coot.ai
