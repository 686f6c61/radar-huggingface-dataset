# mangaba-ai/Mangaba-Licitacoes-8B

## Resumen

Mangaba-Licitacoes-8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3-8B, especializado en legislación brasileña de licitaciones y contratos públicos. Cubre la Nova Lei de Licitações (Lei 14.133/2021), la Lei das Estatais (Lei 13.303/2016), la Lei de Concessões (Lei 8.987/1995) y la Lei das PPPs (Lei 11.079/2004), y está diseñado para funcionar junto a una base de recuperación (RAG) que aporta los fragmentos normativos relevantes.

El modelo responde en portugués de Brasil citando el artículo y la norma exactos a partir de los fragmentos recuperados. El repositorio incluye una versión v5 (diciembre de 2026) en la carpeta `v5/`, entrenada sobre Qwen/Qwen3.5-9B con preguntas acompañadas de fragmentos recuperados. La versión de la raíz usa Qwen3-8B y el nombre "8B" es histórico de la línea.

Es relevante porque demuestra un patrón de especialización sectorial con LoRA de bajo rango (r=32, α=64) sobre modelos abiertos de 8-9B, con evaluación explícita frente al modelo base sin ajuste y con búsqueda, lo que permite medir la ganancia real del adaptador en tareas de question answering normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B; v5 sobre Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | 8B en la base (Qwen3-8B); el adaptador LoRA es de rango bajo (r=32, α=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; librería peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B (y en v5 sobre Qwen3.5-9B). El entrenamiento se hizo en dos etapas: la etapa 1 aplica LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número. La etapa 2 entrena 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se realizó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión v5 (diciembre de 2026) usa LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, también en GPUs de Mangaba en Brasil. El sistema completo incluye una base de búsqueda en `busca/corpus/` con artículos y embeddings bge-m3, y reranking con bge-reranker-v2-m3 (BAAI). El uso recomendado desactiva el modo thinking mediante `chat_template_kwargs={"enable_thinking": false}`.

## Capacidades

- Generación de texto y question answering sobre legislación brasileña de licitaciones y contratos públicos.
- Respuesta fundamentada en fragmentos recuperados (RAG), citando artículo y norma.
- Cobertura de cuatro normas: Lei 14.133/2021, Lei 13.303/2016, Lei 8.987/1995 y Lei 11.079/2004.
- Conversación en portugués de Brasil.
- Integración con pipeline de búsqueda bge-m3 y reranker bge-reranker-v2-m3.
- Soporte de despliegue como adaptador LoRA en vLLM (`--enable-lora --max-lora-rank 32`).
- Modo thinking desactivable mediante `chat_template_kwargs`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención a preguntas de pregoeiros y agentes de contratación: el modelo responde consultas sobre procedimientos de licitación citando el artículo y la norma, siempre que el pipeline de búsqueda aporte los fragmentos correctos del texto vigente.
- Asistencia a proveedores del gobierno: permite consultar requisitos, plazos y condiciones de participación en licitaciones a partir de la normativa recuperada, reduciendo la necesidad de revisar manualmente el texto legal.
- Apoyo a abogados públicos: acelera la localización de la base legal aplicable a un caso concreto, con cita explícita del artículo para su posterior verificación profesional.
- Sistemas RAG internos de entidades públicas: el adaptador se integra en un pipeline con bge-m3 y bge-reranker-v2-m3 para responder sobre el corpus normativo vigente recolectado del Planalto.
- Formación y onboarding de equipos de contratación: sirve como asistente conversacional para explicar conceptos de la Nova Lei de Licitações con referencia normativa.
- Despliegue on-premises en datacenters brasileños: al ser un LoRA sobre un modelo de 8-9B con licencia Apache-2.0, puede servirse con vLLM en GPUs L40S o similares, manteniendo los datos dentro de la infraestructura de la organización.
- Evaluación comparativa de adaptadores sectoriales: el repositorio publica métricas frente al base sin ajuste y con búsqueda, útil como referencia para equipos que diseñan especializaciones LoRA similares.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 60 preguntas fuera de entrenamiento, con juiz Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Licitações 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 52% | 73% |
| Correcta y con el artículo exacto | 0% | 35% | 72% |
| Cita el artículo correcto | 7% | 92% | 87% |
| Cita la norma correcta | 35% | 97% | 95% |
| Nota media de contenido (1–5) | 1,07 | 3,53 | 4,13 |

Versión v5 (mismas 60 preguntas, misma búsqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 de 5):

| Métrica | Base 9B + búsqueda | Mangaba Licitações 8B + búsqueda | Mangaba Licitações v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 57% | 73% | 82% |
| Cita el artículo correcto | 95% | 87% | 88% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un LoRA sobre Qwen3-8B (y Qwen3.5-9B en v5), la VRAM depende de la cuantización del modelo base, no detallada en la ficha.
- GPUs empleadas en entrenamiento: 2× NVIDIA L40S.
- GPU recomendadas para inferencia: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules licitacoes=...`; descarga del adaptador v5 con `hf download mangaba-ai/Mangaba-Licitacoes-8B --include "v5/*" --local-dir .`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Licitacoes-8B | Qwen3-8B (raíz) / Qwen3.5-9B (v5) | 8B / 9B + LoRA | no disponible | apache-2.0 | Hugging Face (mangaba-ai) |
| Qwen3-8B sin ajuste | — | 8B | no disponible | apache-2.0 | Hugging Face (Qwen) |
| Qwen3.5-9B sin ajuste (base de v5) | — | 9B | no disponible | apache-2.0 | Hugging Face (Qwen) |

En la evaluación del autor, el adaptador mejora la respuesta correcta frente al base con búsqueda (73% frente a 52% en la versión de la raíz; 82% frente a 57% en v5). No se dispone de comparativas con otros adaptadores sectoriales en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho, según el propio autor.
- Las normas infralegales y la jurisprudencia no forman parte de la base.
- No sustituye un parecer profesional.
- El modelo responde únicamente en portugués de Brasil; no hay soporte multilingüe declarado.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- La evaluación se realizó con un juiz LLM (Mangaba Titan 122B) sobre 60 preguntas, una muestra reducida.
- La titularidad del ajuste y los pesos está registrada a nombre del fundador de Mangaba AI hasta la apertura del CNPJ; el modelo base Qwen sigue la licencia Apache-2.0 de sus autores.
- El nombre "8B" es histórico: la versión v5 usa una base de 9B (Qwen3.5-9B).
- Riesgo de alucinación en citas normativas si el pipeline de recuperación no aporta el texto vigente correcto.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Licitacoes-8B
- Modelo base (raíz): https://huggingface.co/Qwen/Qwen3-8B
- Modelo base (v5): https://huggingface.co/Qwen/Qwen3.5-9B
- Colección Especialistas setoriales 8B: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset: https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web: https://www.mangaba.ia.br
