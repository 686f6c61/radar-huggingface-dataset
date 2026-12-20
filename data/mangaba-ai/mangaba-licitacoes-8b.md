# mangaba-ai/Mangaba-Licitacoes-8B

## Resumen

Mangaba Licitações 8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen3-8B, especializado en legislación brasileña de licitaciones y contratos públicos. Está orientado a pregoeiros, agentes de contratación, proveedores del Estado y abogados públicos que necesitan respuestas en portugués de Brasil fundamentadas en el texto vigente de las normas, citando artículo y ley.

El adaptador se entrenó sobre cuatro normas: Lei 14.133/2021 (Licitações e Contratos), Lei 13.303/2016 (Estatais), Lei 8.987/1995 (Concessões) y Lei 11.079/2004 (PPPs), con el texto vigente recogido del portal Planalto el 19/10/2026. El flujo de uso previsto es RAG: el modelo responde a partir de fragmentos recuperados de una base de búsqueda incluida en el repositorio (`busca/corpus/`, con embeddings bge-m3).

El repositorio publica dos versiones del adaptador: la original en la raíz (sobre Qwen3-8B) y una v5 en la carpeta `v5/` (sobre una base de 9B, que la model card identifica como Qwen3.5-9B). La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B; v5 sobre base de 9B (Qwen3.5-9B) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-8B tiene 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a la torre de lenguaje de Qwen3-8B. La configuración declarada es r=32 y α=64 aplicada a las proyecciones lineales de atención y MLP. El entrenamiento se realizó en dos etapas: la primera, 3 épocas con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la segunda, 1 época con la pregunta acompañada de fragmentos recuperados (el fragmento correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El cómputo se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión v5 se entrenó con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, en GPUs de Mangaba en Brasil. El uso recomendado desactiva el modo de razonamiento mediante `chat_template_kwargs={"enable_thinking": false}`.

## Capacidades

- Generación de texto en portugués de Brasil con respuestas fundamentadas en fragmentos recuperados.
- Cita explícita de artículo y norma (Lei 14.133/2021, Lei 13.303/2016, Lei 8.987/1995, Lei 11.079/2004).
- Integración con pipelines RAG: la base de búsqueda del repositorio (`busca/corpus/`) contiene artículos y embeddings bge-m3; la model card menciona además bge-reranker-v2-m3 (BAAI).
- Modo de razonamiento configurable del modelo base Qwen3 (etiquetas think), que el autor recomienda desactivar en inferencia.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- No se declaran capacidades de visión, audio, tool calling ni uso de agentes en la información proporcionada.

## Casos de uso

- Asistencia a pregoeiros: consulta sobre requisitos de habilitación, modalidades y plazos de la Lei 14.133/2021, con respuesta anclada en el artículo recuperado por búsqueda.
- Redacción de fundamentación jurídica en expedientes de contratación: el modelo cita norma y artículo exactos a partir de los fragmentos proporcionados, lo que reduce el riesgo de referencias inventadas.
- Soporte a proveedores del Estado: resolución de dudas sobre participación, impugnaciones y recursos en procedimientos de licitación.
- Contratación de empresas estatales: consultas sobre el régimen de la Lei 13.303/2016 para equipos jurídicos y de compras de empresas públicas.
- Concesiones y PPPs: apoyo a equipos de estructuración de proyectos en la interpretación de la Lei 8.987/1995 y la Lei 11.079/2004.
- Base de conocimiento interna para despachos de abogacía pública: despliegue on-premises con vLLM y el adaptador LoRA, usando la búsqueda local sobre el corpus normativo.
- Evaluación de licitaciones en pipelines automatizados: generación de borradores de análisis con citas verificables contra el corpus recuperado.

## Benchmarks y rendimiento

Evaluación declarada por el autor con 60 preguntas fuera del conjunto de entrenamiento y juicio de Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Licitações 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 52% | 73% |
| Correcta y con el artículo exacto | 0% | 35% | 72% |
| Cita el artículo correcto | 7% | 92% | 87% |
| Cita la norma correcta | 35% | 97% | 95% |
| Nota media de contenido (1–5) | 1,07 | 3,53 | 4,13 |

Comparativa de la versión v5 (mismas 60 preguntas, misma búsqueda, juez Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 sobre 5):

| Métrica | Base 9B + búsqueda | Mangaba Licitações 8B + búsqueda | Mangaba Licitações v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 57% | 73% | 82% |
| Cita el artículo correcto | 95% | 87% | 88% |

## Requisitos de hardware

- El adaptador ocupa 0,6 GB en el repositorio; la VRAM necesaria la determina el modelo base Qwen3-8B (o la base de 9B para la v5), no el adaptador.
- El autor entrenó en 2× NVIDIA L40S; no se publican requisitos de inferencia medidos.
- Despliegue recomendado por el autor con vLLM: `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules licitacoes=mangaba-ai/Mangaba-Licitacoes-8B` y, para la v5, `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules licitacoes=./v5`.
- Descarga de la v5 con `hf download mangaba-ai/Mangaba-Licitacoes-8B --include "v5/*" --local-dir .`.
- Latencia y throughput no disponibles en la información proporcionada.
- Compatibilidad con GPUs de consumo, llama.cpp u Ollama no confirmada en la información proporcionada (el formato PEFT/LoRA requiere fusión o soporte de adaptadores).

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Licitações 8B | Qwen3-8B (LoRA) | No disponible | 73% respuesta correcta con búsqueda; 82% en v5 | Apache-2.0 | HF, 104 descargas |
| Qwen3-8B + búsqueda (sin adaptador) | Qwen3-8B | No disponible | 52% respuesta correcta | Apache-2.0 | HF |
| Base 9B + búsqueda (sin adaptador) | Qwen3.5-9B | No disponible | 57% respuesta correcta | Apache-2.0 | HF |

No se dispone de datos de otros especialistas sectoriales comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo está diseñado para funcionar en modo RAG, no como fuente autónoma de derecho.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un dictamen profesional.
- El corpus se recogió el 19/10/2026; cambios normativos posteriores no están cubiertos.
- Solo portugués de Brasil; no se declara soporte multilingüe.
- Riesgo de alucinación en citas si el contexto recuperado es ambiguo o incompleto, aunque el entrenamiento en la etapa 2 busca mitigarlo.
- La titularidad del ajuste está registrada a nombre del fundador (Dheiver Santos) hasta la constitución del CNPJ de Mangaba AI; el modelo base Qwen3-8B sigue la licencia Apache-2.0 de sus autores.
- La model card no documenta sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Licitacoes-8B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
- Web alternativa: https://mangaba.ia.br
