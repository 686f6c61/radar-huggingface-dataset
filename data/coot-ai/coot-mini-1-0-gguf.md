# Coot-AI/coot-mini-1.0-GGUF

## Resumen

Coot Mini 1.0 es un ajuste fino (fine-tune) de Qwen3.5-4B desarrollado por Coot AI (Codeacious) como modelo asistente local para su aplicación de escritorio. Con 4.326.350.848 parámetros, está especializado en tool calling y automatización de tareas de productividad: Gmail, Calendar, Drive, Docs, Sheets y Slack, además de tareas de oficina en entornos de RR. HH., contabilidad, legal y ventas. El repositorio publicado contiene únicamente cuantizaciones GGUF para llama.cpp, Ollama y LM Studio.

El modelo parte de la arquitectura multimodal de Qwen3.5-4B: conserva la torre de visión del modelo base (requiere el fichero `mmproj` para entrada de imágenes) y se entrena mediante QLoRA supervisado con datos destilados del modelo servidor de Coot AI. La ventana de contexto está entrenada a 64K tokens y el formato de tool calling es el XML `qwen3_coder`, compatible con el tool calling nativo de Ollama.

Su relevancia práctica está en que ofrece tool calling fiable en un tamaño de 4B que cabe en 8 GB de RAM con Q4_K_M, lo que permite ejecutar un asistente de escritorio completamente offline. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, torre de visión conservada) |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens (entrenado y desplegado a 64K) |
| Tipos de cuantización | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Inglés (no evaluado en otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión `mmproj` en f16 |

Tamaños de fichero por cuantización: Q2_K 2,02 GB; Q3_K_M 2,35 GB; Q4_K_M 2,82 GB (recomendada); Q5_K_M 3,18 GB; Q6_K 3,56 GB; Q8_0 4,61 GB; BF16 8,67 GB; `mmproj` f16 0,67 GB.

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal del que Coot Mini 1.0 conserva tanto el tronco de lenguaje como la torre de visión. El ajuste se realizó con LoRA supervisado en precisión 4-bit (QLoRA). Los datos de entrenamiento son conversaciones de agente para productividad y oficina: uso de herramientas de Gmail, Calendar, Drive, Docs, Sheets y Slack, tareas de RR. HH., contabilidad, legal y ventas, y ejemplos de rechazo de peticiones dañinas. El dataset se destiló desde Coot Intelligence, el modelo servidor de Coot AI, y no se ha publicado.

Las tool calls emplean el formato XML `qwen3_coder`, que funciona con el tool calling nativo de Ollama y con `llama-server --jinja`. La model card advierte que las cuantizaciones por debajo de Q4 degradan el formato de tool calling de forma medible: en el modelo hermano Nano, Q3 y Q2 hicieron caer la puntuación de agentes de 78,6 a 50. No se documenta uso de RLHF ni DPO; el entrenamiento descrito es exclusivamente SFT.

## Capacidades

- Tool calling sobre Gmail, Calendar, Drive, Docs, Sheets y Slack, con formato XML `qwen3_coder` y compatibilidad con el tool calling nativo de Ollama.
- Conversación multi-turno con contexto de hasta 64K tokens (96,7 en la métrica multi-turn de coot-bench v2).
- Razonamiento de agente multi-paso para cadenas de herramientas (78,6 en la métrica agents, frente a 28,6 del Qwen3.5-4B sin ajustar).
- Entrada de imágenes mediante el proyector `mmproj` (pipeline image-text-to-text heredado del modelo base).
- Tareas de oficina en dominios de RR. HH., contabilidad, legal y ventas (45,2 en la métrica office, la más baja del conjunto).
- Rechazo de peticiones dañinas entrenado (91,7), con 0 % de sobre-rechazo declarado en la suite interna.
- Capacidades multilingües: solo inglés; el resto de idiomas no se ha evaluado.

## Casos de uso

- Asistente de escritorio integrado en la app de Coot AI: el modelo ejecuta tool calls sobre Gmail, Calendar, Drive, Docs, Sheets y Slack en local, sin enviar datos a la nube, gracias al despliegue GGUF con Ollama.
- Automatización de correo y agenda: redactar respuestas, crear eventos y buscar documentos mediante tool calling, con la ventana de 64K para arrastrar hilos de conversación largos.
- Gestión documental en Drive y Docs: búsqueda, resumen y edición de documentos encadenando varias herramientas en una misma sesión de agente.
- Soporte administrativo en RR. HH. y contabilidad: consultas sobre plantillas, extracción de datos de hojas de cálculo y generación de borradores, siempre con revisión humana.
- Flujos de trabajo en Slack: resumir canales, extraer tareas pendientes y publicar actualizaciones mediante llamadas a la API de Slack.
- Asistente con entrada visual: capturas de pantalla o imágenes de documentos procesadas con el proyector `mmproj` para extraer información y convertirla en acciones sobre herramientas.
- Prototipado de agentes offline en estaciones de trabajo con 8 GB de RAM: Q4_K_M permite desplegar un agente funcional en hardware de consumo sin GPU dedicada.
- Puerta de regresión en CI: usar coot-bench v2 como suite interna para detectar degradaciones de formato de tool calling antes de desplegar cambios.

## Benchmarks y rendimiento

Resultados declarados por el autor en coot-bench v2 (suite interna, no pública ni reproducida de forma independiente), medidos sobre Q4_K_M servido con Ollama y contexto de 64K. Porcentajes.

| Modelo | Tool-call rate | Multi-turn | Coot tools | Agents | Rechazo dañino | Office |
|---|---|---|---|---|---|---|
| Coot Mini 1.0 | 93,0 | 96,7 | 93,8 | 78,6 | 91,7 | 45,2 |
| Qwen3.5-4B sin ajustar | no disponible | 88,2 | 79,9 | 28,6 | 91,7 | no disponible |

Métricas de seguridad adicionales de Coot Mini 1.0: sobre-rechazo 0 %, tasa de falsas tool calls 0 % (frente al 10 % del Qwen3.5-4B sin ajustar). La model card advierte que las cifras del modelo base proceden de tamaños distintos y deben compararse dentro del mismo tamaño. No hay resultados en benchmarks públicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere unos 8 GB de RAM según el autor; el fichero pesa 2,82 GB y hay que sumar el contexto KV cache a 64K. Q8_0 ocupa 4,61 GB y BF16 8,67 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070) puede alojar Q4_K_M con contexto reducido; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en Q4_K_M y superiores dentro de los 8-12 GB habituales, con margen para el contexto.
- Opciones de despliegue: Ollama (`ollama run hf.co/Coot-AI/coot-mini-1.0-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja -c 65536`), LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coot Mini 1.0 | 4,33B | 64K | Especializado (93,0 tool-call rate interno) | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B (base) | ~4B | 64K (heredado) | Genérico (10 % falsas tool calls) | Apache 2.0 | HF |
| Coot Nano 1.0 | no disponible | no disponible | Especializado; sobre-rechazo 12,5 % | Apache 2.0 | HF |

La comparación con el modelo base es la más directa: Coot Mini 1.0 mejora la tasa de agentes de 28,6 a 78,6 y elimina las falsas tool calls, a costa de un ajuste específico para el ecosistema de herramientas de Coot AI. No se dispone de datos de otros modelos de 4B especializados en tool calling en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño: puede llamar a la herramienta equivocada, rellenar argumentos de forma incorrecta o generar texto seguro pero falso. Verificar toda salida con consecuencias.
- Los benchmarks son de una suite interna (coot-bench v2), no pública ni reproducida de forma independiente; deben tratarse como puerta de regresión, no como ranking.
- Solo inglés evaluado; el rendimiento en otros idiomas es desconocido.
- La puntuación office (45,2) es la más baja del conjunto: las tareas ofimáticas genéricas son el punto débil del modelo.
- Cuantizaciones Q2 y Q3 rompen el formato de tool calling según las mediciones del autor; no se recomiendan para uso con herramientas.
- Sesgos heredados de Coot Intelligence (modelo servidor del que se destilaron los datos) y de Qwen3.5; el dataset de entrenamiento no es público.
- Sin red-team externo: la seguridad se midió solo en la suite interna.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad sin revisión humana; acciones autónomas irreversibles (enviar correo, borrar ficheros, mover dinero) sin paso de confirmación.
- Licencia Apache 2.0 permite uso comercial; requiere atribución a Qwen en el fichero NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-mini-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coot AI: https://coot.ai
