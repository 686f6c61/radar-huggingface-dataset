# mangaba-ai/Mangaba-Trabalhista-8B

## Resumen
Mangaba-Trabalhista-8B es un adaptador LoRA especializado en derecho laboral brasileño, desarrollado por Mangaba AI sobre el modelo base Qwen3-8B. Está orientado a profesionales de recursos humanos, departamento personal y abogados laborales que necesitan respuestas fundamentadas en la legislación vigente de Brasil (CLT, Ley 6.019/1974 y Ley 8.036/1990 del FGTS). El modelo está diseñado para funcionar en combinación con un sistema de recuperación (RAG) basado en bge-m3 y bge-reranker-v2-m3, respondiendo en portugués de Brasil a partir de los fragmentos recuperados y citando artículo y norma.

La relevancia del modelo radica en su enfoque de especialización sectorial con entrenamiento en dos etapas: primero sobre preguntas y respuestas generadas por artículo, y después con preguntas acompañadas de fragmentos recuperados para enseñar al modelo a responder a partir del contexto recuperado y citar la etiqueta exacta. En la evaluación publicada, mejora sustancialmente el rendimiento del modelo base con búsqueda (78% de respuestas correctas frente al 45% de Qwen3-8B con búsqueda). El repositorio incluye una versión v5 sobre Qwen3.5-9B y el corpus de búsqueda con embeddings.

El modelo se distribuye como adaptador PEFT (safetensors) y requiere el modelo base Qwen3-8B para su uso. Está disponible en Hugging Face bajo licencia Apache-2.0 con 109 descargas y 0 likes desde su creación en octubre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-8B (v5: sobre Qwen3.5-9B) |
| Parametros totales | No disponible (modelo base Qwen3-8B; rango LoRA r=32, α=64) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (PEFT) montado sobre Qwen3-8B. La arquitectura base es un transformer denso con atención estándar y torre de lenguaje (sin especificar detalles adicionales en la model card). El adaptador de la raíz fue entrenado en dos etapas: una primera etapa con LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, usando preguntas y respuestas generadas a partir de artículos y recuperación del texto de cada artículo por número; una segunda etapa de 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y citar la etiqueta exacta. El entrenamiento se realizó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión v5 (diciembre de 2026) utiliza Qwen3.5-9B como base y fue entrenada con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, también en GPUs de Mangaba en Brasil. No se reportan datos de RLHF o DPO. La decisión de usar RAG como componente central implica que el modelo no almacena todo el conocimiento legal en sus pesos, sino que depende de la recuperación en tiempo de inferencia.

## Capacidades
- Generación de texto en portugués de Brasil con enfoque en derecho laboral brasileño.
- Respuesta a preguntas sobre CLT, Ley 6.019/1974 y Ley 8.036/1990 (FGTS) a partir de fragmentos recuperados.
- Cita explícita del artículo y la norma correspondiente.
- Integración con pipeline RAG mediante el corpus incluido en `busca/corpus/` (artículos y embeddings bge-m3).
- Uso con `chat_template_kwargs={"enable_thinking": false}` para desactivar el modo de razonamiento de la plantilla de chat.
- No se reportan capacidades de tool calling, agentes, visión o audio en la información disponible.

## Casos de uso
- Atención de consultas laborales en RR. HH.: el modelo puede responder preguntas sobre derechos, plazos y obligaciones contractuales a partir de los artículos recuperados, citando la norma exacta. Es adecuado porque su evaluación con búsqueda muestra un 93% de acierto en la cita del artículo correcto.
- Asistencia a abogados laborales: redacción de borradores de opiniones legales o memorandos internos usando la citación de artículos como base para la revisión profesional.
- Base de conocimiento para departamento personal: integración en un chatbot interno que recupera la CLT y el FGTS y responde con referencia normativa, reduciendo consultas manuales a la legislación.
- Generación de resúmenes de derechos por puesto: dado un fragmento de la CLT sobre una categoría profesional, el modelo puede resumir obligaciones patronales y derechos del trabajador con cita del artículo.
- Validación documental asistida: comprobación de cláusulas contractuales frente a la legislación recuperada, señalando posibles discrepancias con los artículos citados.
- Educación y formación interna: soporte en cursos para equipos de RR. HH. con respuestas justificadas por artículo, aprovechando el formato de citación exacta.
- Pipelines RAG sectoriales: sustitución del LLM genérico en un sistema existente de recuperación documental para mejorar la fidelidad en el dominio laboral sin cambiar la arquitectura de recuperación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por Hugging Face):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B con búsqueda | Mangaba-Trabalhista-8B con búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 78% |
| Correcta y con el artículo exacto | 0% | 40% | 80% |
| Cita el artículo correcto | 0% | 90% | 93% |
| Cita la norma correcta | 5% | 100% | 100% |
| Nota media de contenido (1–5) | 1,03 | 3,33 | 4,30 |

Version 5 (sobre Qwen3.5-9B), declarada por el autor:

| Métrica | Base 9B con búsqueda | Mangaba-Trabalhista-8B con búsqueda | Mangaba-Trabalhista v5 con búsqueda |
|---|---|---|---|
| Respuesta correcta | 63% | 80% | 90% |
| Cita el artículo correcto | 97% | 93% | 95% |

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento, con juez LLM Mangaba Titan 122B. "Respuesta correcta" en v5 corresponde a nota de contenido 4 o 5 de 5.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El adaptador (0,6 GB) se suma al modelo base Qwen3-8B, que en fp16 requiere aproximadamente 16 GB de VRAM para inferencia.
- GPU recomendadas: NVIDIA L40S (usadas en el entrenamiento), A100, H100; en consumer, RTX 4090 puede alojar el modelo base en cuantización 8 bits o 4 bits.
- No se reportan latencia ni throughput estimados.
- Despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32 --lora-modules trabalhista=...`); el framework PEFT permite cargar el adaptador sobre Qwen3-8B. No se menciona compatibilidad con llama.cpp, Ollama o TGI en la información disponible.
- La búsqueda requiere infraestructura adicional para el corpus `busca/corpus/` y los modelos bge-m3 y bge-reranker-v2-m3.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Trabalhista-8B | Qwen3-8B | No disponible | 78% respuesta correcta (con búsqueda, eval. propio) | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-8B | — | No disponible | 45% respuesta correcta (con búsqueda, misma eval.) | Apache-2.0 | Hugging Face |
| Mangaba-Trabalhista v5 | Qwen3.5-9B | No disponible | 90% respuesta correcta (con búsqueda, eval. propio) | Apache-2.0 | Hugging Face (carpeta v5/) |
| Base 9B (Qwen3.5-9B) | — | No disponible | 63% respuesta correcta (con búsqueda, misma eval.) | Apache-2.0 | Hugging Face |

No se han identificado otros modelos especializados en derecho laboral brasileño comparables en la información disponible.

## Limitaciones y advertencias
- Dependencia crítica de la recuperación: sin el fragmento correcto en la búsqueda, la calidad cae drásticamente según la propia model card.
- Cobertura limitada: solo CLT, Ley 6.019/1974 y Ley 8.036/1990; no incluye normas infralegales ni jurisprudencia.
- No sustituye el parecer de un profesional habilitado; es una herramienta de asistencia.
- Riesgo de alucinación en citas cuando el contexto recuperado es ambiguo o incompleto (la segunda etapa de entrenamiento intenta mitigarlo pero no lo elimina).
- Solo soporta portugués; no se reporta evaluación multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero la propiedad intelectual del ajuste corresponde a Mangaba AI (en constitución; titularidad registrada a nombre del fundador Dheiver Santos hasta la apertura del CNPJ).
- El nombre "8B" es histórico: la v5 usa una base de 9B, lo que puede generar confusión en despliegues.
- Requiere desactivar el modo de razonamiento (`enable_thinking: false`); no se especifica el comportamiento con el modo activado.
- Datos de benchmark no verificados (`verified: false` en model-index); deben interpretarse como declaraciones del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base v5 Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluación: https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
