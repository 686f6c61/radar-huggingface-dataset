# mangaba-ai/Mangaba-Financeiro-8B

## Resumen

Mangaba Financeiro 8B es un adaptador LoRA de la empresa brasileña Mangaba AI, publicado sobre el modelo base Qwen3-8B (Apache-2.0), especializado en regulación financiera brasileña. El adaptador se entrena para responder preguntas sobre el Sistema Financeiro Nacional, arranjos de pagamento, sigilo bancário, PLD/FT (prevención de blanqueo y financiación del terrorismo) y câmbio, citando el artículo y la norma exactos a partir de fragmentos recuperados mediante búsqueda (RAG).

El repositorio incluye además una versión v5 (diciembre de 2026) que cambia el modelo base a una variante de 9B (Qwen3.5-9B) y se entrena con preguntas acompañadas de los fragmentos recuperados por la búsqueda. El adaptador ocupa aproximadamente 0,6 GB y se distribuye en formato safetensors compatible con PEFT, con licencia apache-2.0.

Su relevancia radica en que combina un modelo abierto de 8-9B con un corpus normativo brasileño vigente (texto del Planalto recopilado el 19/10/2026) y un pipeline de búsqueda con embeddings bge-m3 y reranker bge-reranker-v2-m3, orientado a despliegues on-premises en entidades financieras que necesiten soberanía de datos en Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B como base; Qwen3.5-9B en v5), adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA no declara el número de parámetros; el modelo base Qwen3-8B no especifica el dato en la información proporcionada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt / pt-br) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) aplicado sobre todas las proyecciones lineales de la torre de lenguaje del modelo base Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, de 3 épocas, con preguntas y respuestas generadas a partir de cada artículo y recuperación del texto del artículo por su número; la segunda, de 1 época, con cada pregunta acompañada de fragmentos recuperados por la búsqueda (mezclando el dispositivo correcto con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión v5 (diciembre de 2026) se entrena con LoRA r=32/α=64 en proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, sobre una base de 9B (Qwen3.5-9B). El corpus de búsqueda (`busca/corpus/`) contiene artículos y embeddings bge-m3, y el pipeline de recuperación usa bge-m3 y bge-reranker-v2-m3 (BAAI). Las normas cubiertas son: Lei 4.595/1964 (SFN), Lei 12.865/2013 (arranjos de pagamento), LC 105/2001 (sigilo bancário), Lei 9.613/1998 (lavagem de dinheiro) y Lei 14.286/2021 (câmbio), con texto vigente del Planalto recopilado el 19/10/2026.

## Capacidades

- Generación de texto en portugués de Brasil orientada a consultas regulatorias financieras.
- Respuesta fundamentada en fragmentos recuperados (RAG), citando artículo y norma exactos.
- Razonamiento sobre normativa financiera brasileña (SFN, arranjos de pagamento, sigilo bancário, PLD/FT, câmbio).
- Soporte de modo thinking desactivable mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think del modelo base).
- Integración con vLLM mediante `--enable-lora` y `--max-lora-rank 32`.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multimodales en la información disponible.

## Casos de uso

- Atención al cliente en banca y fintechs: el modelo responde consultas de compliance y productos regulados citando el artículo y la norma aplicables, siempre que el pipeline de búsqueda recupere los fragmentos correctos del corpus.
- Asistencia a equipos de compliance y auditoría: consultas sobre obligaciones de PLD/FT (Lei 9.613/1998), sigilo bancário (LC 105/2001) y câmbio (Lei 14.286/2021) con trazabilidad de la cita normativa.
- Generación de borradores de respuestas regulatorias: el modelo produce texto en portugués de Brasil fundamentado en los fragmentos recuperados, útil como punto de partida para revisión humana.
- Sistemas internos de búsqueda documental aumentada: combinado con bge-m3 y bge-reranker-v2-m3 para recuperar artículos y luego redactar la respuesta con la cita exacta.
- Despliegue on-premises en instituciones financieras brasileñas: el adaptador se sirve con vLLM sobre el modelo base, manteniendo los datos dentro de datacenters en Brasil.
- Formación interna y soporte a desarrolladores: consultas sobre arranjos de pagamento (Lei 12.865/2013) y estructura del SFN (Lei 4.595/1964) para equipos de producto y tecnología.
- Evaluación comparativa de pipelines RAG: el repositorio publica métricas con y sin búsqueda, útil como referencia para calibrar sistemas propios de recuperación y generación en el dominio regulatorio.

## Benchmarks y rendimiento

Evaluación con 60 preguntas fuera del entrenamiento y juez Mangaba Titan 122B (versión inicial):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Financeiro 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 67% | 82% |
| Correcta y con el artículo exacto | 0% | 55% | 78% |
| Cita el artículo correcto | 15% | 93% | 92% |
| Cita la norma correcta | 47% | 95% | 95% |
| Nota media de contenido (1–5) | 1,03 | 4,10 | 4,30 |

Evaluación de la versión v5 (mismas 60 preguntas fuera del entrenamiento, todas las configuraciones con la misma búsqueda, juez Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 sobre 5):

| Métrica | Base 9B + búsqueda | Mangaba Financeiro 8B + búsqueda | Mangaba Financeiro v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 73% | 78% | 85% |
| Cita el artículo correcto | 93% | 92% | 90% |

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,6 GB en disco; la VRAM total depende del modelo base Qwen3-8B (o Qwen3.5-9B en v5), cuyo requisito no se detalla en la información disponible.
- Entrenamiento realizado en 2× NVIDIA L40S; no se especifican requisitos mínimos de inferencia.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); dato no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules financeiro=mangaba-ai/Mangaba-Financeiro-8B` (o `./v5` para la versión 5). No se mencionan llama.cpp, Ollama, TGI ni otras opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento (60 preguntas, juez Mangaba Titan) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (sin búsqueda) | Qwen3-8B | No disponible | 0% respuesta correcta (nota 5) | Apache-2.0 | Hugging Face |
| Qwen3-8B + búsqueda | Qwen3-8B | No disponible | 67% respuesta correcta (nota 5) | Apache-2.0 | Hugging Face |
| Base 9B + búsqueda | Qwen3.5-9B | No disponible | 73% respuesta correcta (nota 4-5) | Apache-2.0 | Hugging Face |
| Mangaba Financeiro 8B + búsqueda | Qwen3-8B | No disponible | 82% (nota 5) / 78% (nota 4-5) | Apache-2.0 | Hugging Face |
| Mangaba Financeiro v5 + búsqueda | Qwen3.5-9B | No disponible | 85% (nota 4-5) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos especializados en regulación financiera brasileña en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- El modelo no sustituye un dictamen profesional.
- Solo soporta portugués (pt / pt-br); no se declara cobertura multilingüe.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; las métricas muestran que la cita del artículo correcto es del 90-92% con búsqueda, lo que implica un margen de error en la cita normativa.
- Licencia apache-2.0 para el adaptador y el modelo base; la propiedad intelectual del ajuste corresponde a Mangaba AI (en constitución, titularidad registrada a nombre del fundador Dheiver Santos hasta la apertura del CNPJ).
- No se declara longitud de contexto; para uso en producción conviene verificarla en el modelo base.
- El modo thinking debe desactivarse explícitamente (`enable_thinking: false`) según las instrucciones de uso del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Financeiro-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Colección de especialistas sectoriales 8B: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Todos los modelos y bases de Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web: https://mangaba.ia.br
- Embebidos bge-m3 (BAAI): no disponible en la información proporcionada
- Reranker bge-reranker-v2-m3 (BAAI): no disponible en la información proporcionada
