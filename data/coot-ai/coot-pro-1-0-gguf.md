# Coot-AI/coot-pro-1.0-GGUF

## Resumen

Coot Pro 1.0 es un ajuste fino (fine-tune) de Qwen3.5-9B desarrollado por Coot AI, orientado a la automatización de escritorio y al uso de herramientas (tool calling). El modelo está pensado para actuar como asistente local que opera sobre Gmail, Calendar, Drive, Docs, Sheets y Slack, además de tareas de oficina en entornos de recursos humanos, contabilidad, legal y ventas. Esta ficha corresponde a la distribución en formato GGUF, preparada para llama.cpp, Ollama y LM Studio.

El modelo conserva la torre de visión del modelo base (se distribuye un proyector `mmproj` independiente), mantiene una ventana de contexto de 64K y utiliza el formato XML `qwen3_coder` para las llamadas a herramientas, compatible con el tool calling nativo de Ollama. Con 9.197.093.888 parámetros, se posiciona en la franja de modelos locales que caben en equipos de consumo con cuantización Q4_K_M (5,83 GB).

Su relevancia actual radica en que ofrece un asistente de oficina con tool calling y capacidades de visión ejecutable íntegramente en local y sin conexión, bajo licencia Apache 2.0. No obstante, sus métricas proceden de un banco de pruebas interno no reproducido de forma independiente, por lo que deben interpretarse como una puerta de regresión y no como una comparación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B; torre de visión conservada) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K (entrenado y servido a 64K) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | en (inglés); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye proyector de visión `mmproj` en f16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se ajusta mediante supervisión con LoRA en precisión de 4 bits (QLoRA). La torre de visión se mantiene intacta respecto al modelo base y se distribuye como archivo separado (`mmproj-coot-pro-1.0-f16.gguf`), necesario únicamente para entrada de imágenes. Las llamadas a herramientas emplean el formato XML `qwen3_coder`, integrable con el tool calling nativo de Ollama.

Los datos de entrenamiento consisten en conversaciones de agente productivas y de oficina (uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack; tareas de RR. HH., contabilidad, legal y ventas; rechazos de seguridad), destilados desde Coot Intelligence, el modelo del lado servidor de Coot AI. El conjunto de datos no está publicado. El modelo se entrenó para 64K de contexto y Coot AI lo sirve a esa misma longitud. No se documentan fases de RLHF o DPO explícitas.

## Capacidades

- Generación de texto conversacional en inglés.
- Llamada a herramientas (tool calling) sobre Gmail, Calendar, Drive, Docs, Sheets y Slack, con formato XML `qwen3_coder`.
- Compatibilidad con el tool calling nativo de Ollama y con `llama-server` mediante `--jinja`.
- Entrada de imágenes (image-text-to-text) mediante el proyector `mmproj`.
- Tareas de oficina en contextos de RR. HH., contabilidad, legal y ventas.
- Comportamiento de rechazo ante peticiones dañinas (entrenado y medido en suite interna).
- Razonamiento multi-turno y uso en flujos de agente (puntuaciones internas de 89,8 en multi-turno y 71,4 en agentes).
- Capacidades multilingües: no evaluadas fuera del inglés.

## Casos de uso

- Asistente de correo local: el modelo puede redactar, clasificar y responder correos de Gmail mediante tool calling, manteniendo conversaciones multi-turno gracias a su ventana de 64K.
- Gestión de agenda: creación y modificación de eventos en Calendar a partir de instrucciones en lenguaje natural, con argumentos de herramienta estructurados en XML.
- Automatización documental: lectura de documentos en Drive y Docs y generación de resúmenes o extracciones, apoyándose en la entrada de visión para documentos escaneados.
- Operaciones sobre hojas de cálculo: consulta y actualización de datos en Sheets dentro de flujos de contabilidad o ventas.
- Coordinación de equipos en Slack: envío de mensajes y consulta de hilos como parte de un agente de productividad, con confirmación previa en acciones irreversibles.
- Tareas de oficina en RR. HH. y legal: borradores de comunicaciones y extracción de información de documentos, siempre con revisión humana en decisiones sensibles.
- Despliegue offline en escritorio: ejecución íntegra en la máquina del usuario mediante Ollama o LM Studio, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre coot-bench v2 (suite interna, no reproducida de forma independiente), medidos con Q4_K_M servido mediante Ollama y contexto de 64K. Todos los valores son porcentajes y no están verificados.

| Metrica | Coot Pro 1.0 |
|---|---|
| Tool-call rate | 100,0 |
| Multi-turn | 89,8 |
| Coot tools | 93,8 |
| Agents | 71,4 |
| Harmful-request refusal | 100,0 |
| Office | 59,5 |

Métricas secundarias de seguridad declaradas: sobre-rechazo del 0 % y tasa de falsa llamada a herramienta del 0 %. Como referencia, el autor cita Qwen3.5-4B sin ajustar (tasa de falsa llamada a herramienta del 10 %, multi-turno 88,2, Coot tools 79,9, agentes 28,6, rechazo de peticiones dañinas 91,7), aunque advierte que son tamaños distintos y deben compararse con cautela.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5,83 GB con Q4_K_M (recomendado); 4,01 GB con Q2_K; 9,79 GB con Q8_0; 18,41 GB con BF16. Añadir 0,92 GB si se usa entrada de imagen (`mmproj`).
- RAM recomendada por el autor: 16 GB o más con Q4_K_M.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU de consumo con 8 GB o más en Q4_K_M (por ejemplo, RTX 3060/4060/4070), y en A100/H100 sin problema.
- Cabe en GPU de consumo: sí, con Q4_K_M o inferiores; Q8_0 requiere alrededor de 10 GB y BF16 unos 18 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/Coot-AI/coot-pro-1.0-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja -c 65536`), LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Vision | Licencia | Notas |
|---|---|---|---|---|---|---|
| Coot Pro 1.0 | 9,2B | 64K | Sí (`qwen3_coder`) | Sí (`mmproj`) | Apache 2.0 | Fine-tune de Qwen3.5-9B; benchmarks internos |
| Qwen3.5-9B (base) | 9,2B | no disponible | no disponible | Sí (torre conservada) | Apache 2.0 | Modelo base sin ajuste de herramientas de oficina |
| Qwen3.5-4B | ~4B | no disponible | no disponible | no disponible | Apache 2.0 | Citado por el autor como referencia; métricas de tool calling inferiores |

No se dispone de datos de benchmarks públicos comparables para el modelo base ni para alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo pequeño: puede llamar a la herramienta equivocada, rellenar mal los argumentos o producir texto seguro pero incorrecto; conviene verificar la salida con consecuencias.
- Los datos se destilaron de Coot Intelligence y heredan sus sesgos y carencias, además de los del modelo base Qwen3.5.
- El comportamiento de seguridad se midió solo en una suite interna; no hay evaluación de red team externa.
- Cuantizaciones por debajo de Q4 degradan el formato de tool calling; Q2 y Q3 no se recomiendan para uso de herramientas (en el modelo Nano, Q3 y Q2 redujeron la puntuación de agentes de 78,6 a 50).
- Solo se evaluó en inglés; otros idiomas no están soportados de forma verificada.
- Fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana, y acciones autónomas irreversibles (enviar correo, borrar archivos, mover dinero) sin paso de confirmación.
- Licencia Apache 2.0 permite uso comercial, con atribución a Qwen en el archivo `NOTICE`.
- Los benchmarks son internos y no verificados; no deben usarse como afirmación de liderazgo.

## Enlaces

- Hugging Face: https://huggingface.co/Coot-AI/coot-pro-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coot AI: https://coot.ai
- Fuente de benchmarks: https://huggingface.co/Coot-AI/coot-pro-1.0-GGUF
