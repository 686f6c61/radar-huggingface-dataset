# mangaba-ai/Mangaba-Saude-Suplementar-8B

## Resumen

Mangaba Saúde Suplementar 8B es un adaptador LoRA sobre Qwen3-8B (y, en su versión v5, sobre Qwen3.5-9B) desarrollado por Mangaba AI para el sector de salud suplementaria en Brasil. Resuelve un problema concreto: responder preguntas sobre legislación sanitaria brasileña (planes de salud, ANS, contratualización con prestadores, rol de procedimientos y SUS) citando el artículo y la norma exactos, a partir de fragmentos recuperados por un sistema de búsqueda RAG.

El modelo está entrenado específicamente para trabajar con contexto recuperado: la etapa 2 del entrenamiento introduce fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares) para enseñar al modelo a responder a partir de esos fragmentos y citar la etiqueta exacta. La versión v5 (diciembre de 2026) mejora la tasa de respuesta correcta del 60% al 78% sobre las mismas 60 preguntas fuera del conjunto de entrenamiento. Es relevante ahora porque demuestra un patrón de especialización sectorial mediante LoRA sobre un modelo abierto de 8-9B, con un coste de entrenamiento bajo (2 GPU L40S) y despliegue on-premises en Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (Qwen3-8B; v5 sobre Qwen3.5-9B) |
| Parametros totales | 8B (modelo base Qwen3-8B); v5: 9B (Qwen3.5-9B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador LoRA se sirve sobre el modelo base en precisión completa o cuantizada según el motor de inferencia) |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) aplicado sobre las proyecciones de atención y MLP de la torre de lenguaje de Qwen3-8B. El entrenamiento se realizó en dos etapas: la etapa 1 usa LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la etapa 2 añade 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. La versión v5 se entrenó con LoRA r=32/α=64 en atención y MLP, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, sobre 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La base de búsqueda asociada (`busca/corpus/`) contiene artículos y embeddings bge-m3, con bge-reranker-v2-m3 (BAAI) para el reordenamiento. Las normas cubiertas son el texto vigente del Planalto (colectado el 19/10/2026): Lei dos Planos de Saúde (Lei 9.656/1998), Lei da ANS (Lei 9.961/2000), Lei 13.003/2014 (contratualización) y Lei Orgânica da Saúde (Lei 8.080/1990).

## Capacidades

- Generación de texto en portugués de Brasil con razonamiento jurídico sectorial.
- Respuesta fundamentada en fragmentos recuperados (RAG): cita artículo y norma exactos cuando el fragmento está presente.
- Citación estructurada de etiquetas de artículo y norma.
- Modo sin razonamiento explícito mediante `chat_template_kwargs={"enable_thinking": false}`.
- Integración con pipelines de búsqueda vectorial (bge-m3) y reranking (bge-reranker-v2-m3).
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Atención al cliente de operadoras de planes de salud: el modelo responde consultas sobre cobertura, plazos y obligaciones citando el artículo de la Lei 9.656/1998 o la Lei 9.961/2000, siempre que el sistema RAG recupere el fragmento correspondiente.
- Auditoría de cuentas médicas y facturación: verificación de procedimientos frente al rol de procedimientos y a la normativa de contratualización (Lei 13.003/2014), con cita de la norma aplicable.
- Asistencia jurídica interna para operadoras y hospitales: redacción de borradores de respuesta a reclamaciones administrativas con fundamento normativo explícito.
- Sistemas de consulta normativa con RAG: integración en un pipeline que recupera fragmentos con bge-m3, reordena con bge-reranker-v2-m3 y pasa la pregunta y los fragmentos al adaptador servido con vLLM.
- Formación y soporte a equipos de contratualización: resolución de dudas sobre obligaciones contractuales con prestadores citando la norma vigente.
- Despliegue on-premises en datacenters brasileños: servicio de consulta normativa soberano, sin salida de datos a terceros, sobre GPUs locales.
- Evaluación comparativa de sistemas RAG: el modelo sirve como referencia especializada frente al modelo base con y sin búsqueda en las mismas 60 preguntas de evaluación.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento; juez: Mangaba Titan 122B.

Versión raíz (sobre Qwen3-8B):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 53% | 67% |
| Correcta y con el artículo exacto | 0% | 43% | 60% |
| Cita el artículo correcto | 8% | 87% | 87% |
| Cita la norma correcta | 63% | 100% | 98% |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,03 |

Versión v5 (sobre Qwen3.5-9B; respuesta correcta = nota de contenido 4 o 5 de 5):

| Métrica | Base 9B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda | Mangaba Saúde Suplementar v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 58% | 60% | 78% |
| Cita el artículo correcto | 90% | 87% | 85% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base (Qwen3-8B o Qwen3.5-9B) y de la cuantización empleada.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se documenta vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32`).
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en GPUs consumer.
- Opciones de despliegue: vLLM con `--enable-lora` y `--lora-modules`; el adaptador es PEFT y puede cargarse sobre el modelo base con la librería PEFT. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Saúde Suplementar 8B (raíz) | 8B (LoRA sobre Qwen3-8B) | No disponible | 67% respuesta correcta con búsqueda | Apache-2.0 | Hugging Face, repo de 0,6 GB |
| Mangaba Saúde Suplementar v5 | 9B (LoRA sobre Qwen3.5-9B) | No disponible | 78% respuesta correcta con búsqueda | Apache-2.0 | Carpeta `v5/` del mismo repo |
| Qwen3-8B base + búsqueda | 8B | No disponible | 53% respuesta correcta con búsqueda | Apache-2.0 | Hugging Face |
| Qwen3.5-9B base + búsqueda | 9B | No disponible | 58% respuesta correcta con búsqueda | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos especializados en legislación sanitaria brasileña.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del sistema RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un dictamen profesional; debe usarse como apoyo a expertos.
- Solo soporta portugués de Brasil; no se documenta multilingüismo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: existe cuando el contexto recuperado no contiene el dispositivo aplicable; el modelo puede citar normas incorrectas.
- Restricciones de licencia: Apache-2.0 para el modelo base y el adaptador; la propiedad intelectual del ajuste corresponde a Mangaba AI (registrada a nombre del fundador, Dheiver Santos, hasta la apertura del CNPJ).
- Caveat para producción: el modelo debe servirse con `enable_thinking: false` según la documentación del autor; la versión v5 requiere el modelo base Qwen3.5-9B, no Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Saude-Suplementar-8B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://mangaba.ia.br
