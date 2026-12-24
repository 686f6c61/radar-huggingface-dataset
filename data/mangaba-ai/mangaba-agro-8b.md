# mangaba-ai/Mangaba-Agro-8B

## Resumen

Mangaba-Agro-8B es un adaptador LoRA sobre Qwen3-8B desarrollado por Mangaba AI, orientado a la legislación agraria y ambiental brasileña. Responde en portugués de Brasil a preguntas sobre el Código Forestal, política agrícola, crédito rural, CPR, Ley do Agro y la ley de agrotóxicos, citando el artículo y la norma concretos a partir de los fragmentos recuperados por un sistema de búsqueda (RAG).

El modelo está diseñado para productores rurales, cooperativas, agrónomos y bancos de crédito rural, y su valor principal reside en la combinación del adaptador con un corpus de búsqueda del texto vigente del Planalto. El nombre "8B" es histórico: el adaptador de la raíz usa Qwen3-8B como base, mientras que la versión v5, en la carpeta `v5/`, usa Qwen3.5-9B.

Es relevante ahora porque demuestra un patrón de especialización sectorial de bajo coste (LoRA de rango 32 sobre un modelo abierto Apache-2.0) que mejora de forma sustancial la precisión en un dominio regulado, pasando de un 0% de respuestas correctas sin búsqueda a un 77% con búsqueda en la evaluación declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-8B (v5: sobre Qwen3.5-9B) |
| Parametros totales | Base de 8B; el adaptador LoRA ocupa 0,6 GB en el repositorio |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve sobre la base en FP16/BF16 o cuantizada, sin variantes publicadas) |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones lineales de la torre de lenguaje de Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, 3 épocas de LoRA sobre todas las proyecciones lineales con preguntas y respuestas generadas a partir del texto de cada artículo y su recuperación por número; la segunda, 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta.

El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba AI en Brasil. La versión v5 (diciembre de 2026) usa LoRA r=32/α=64 en proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados. La base de búsqueda asociada (`busca/corpus/`) contiene artículos y embeddings bge-m3, con bge-reranker-v2-m3 para el reordenamiento. Las normas cubiertas son el Código Forestal (Lei 12.651/2012), la Política Agrícola (Lei 8.171/1991), el Crédito Rural (Lei 4.829/1965), la CPR (Lei 8.929/1994), la Lei do Agro (Lei 13.986/2020) y la Lei dos Agrotóxicos (Lei 14.785/2023), con texto vigente recogido del Planalto el 19/10/2026.

## Capacidades

- Generación de texto en portugués de Brasil con respuestas fundamentadas en fragmentos recuperados.
- Respuesta a preguntas sobre legislación agraria y ambiental brasileña, citando artículo y norma.
- Integración con pipeline RAG: el modelo espera recibir la pregunta junto con los fragmentos recuperados.
- Soporte de `chat_template_kwargs={"enable_thinking": false}` para desactivar el modo de razonamiento de la base Qwen3.
- Capacidad de citar etiquetas exactas de artículos cuando el fragmento correcto está presente en el contexto.
- No se documentan capacidades de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Asistencia a productores rurales: el modelo responde consultas sobre obligaciones del Código Forestal o requisitos de crédito rural citando el artículo aplicable, siempre que la búsqueda recupere el fragmento pertinente.
- Apoyo a cooperativas agrarias: consultas internas sobre la Lei do Agro y CPR para preparar documentación de financiación, con trazabilidad de la norma citada.
- Atención en bancos de crédito rural: verificación de requisitos legales de operaciones de crédito rural antes de la aprobación, usando el adaptador sobre la base Qwen3-8B servida con vLLM.
- Asesoría agronómica documental: consulta sobre la Lei dos Agrotóxicos (Lei 14.785/2023) para identificar restricciones de uso y registro de productos.
- Sistemas de cumplimiento ambiental: comprobación de requisitos del Código Forestal en procesos de regularización de propiedades, con el corpus de búsqueda como fuente de verdad.
- Búsqueda documental en portugués: uso del adaptador en un pipeline RAG con bge-m3 y bge-reranker-v2-m3 para responder preguntas sobre el texto vigente del Planalto.
- Formación interna: generación de respuestas explicativas sobre política agrícola (Lei 8.171/1991) para equipos técnicos, con la cita del artículo como control de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 60 preguntas fuera del entrenamiento, con juez LLM Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Agro 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 77% |
| Correcta y con el artículo exacto | 0% | 35% | 73% |
| Cita el artículo correcto | 5% | 85% | 80% |
| Cita la norma correcta | 28% | 100% | 97% |
| Nota media de contenido (1–5) | 1,03 | 3,50 | 4,27 |

Comparativa de la versión v5 (mismas 60 preguntas, misma búsqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5):

| Métrica | Base 9B + búsqueda | Mangaba Agro 8B + búsqueda | Mangaba Agro v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 53% | 78% | 85% |
| Cita el artículo correcto | 90% | 80% | 82% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre Qwen3-8B, requiere cargar la base completa (8B parámetros) más el adaptador de 0,6 GB. En FP16 la base ocupa aproximadamente 16 GB; en cuantización de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: el autor entrenó con 2× NVIDIA L40S; para inferencia con vLLM se recomienda una GPU con al menos 16-24 GB de VRAM (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con la base en FP16 o cuantizada; en GPUs de 8-12 GB solo con cuantización agresiva de la base.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules agro=mangaba-ai/Mangaba-Agro-8B`; para la v5, `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules agro=./v5`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agro-8B | 8B (base) + LoRA | No disponible | 77% respuesta correcta con búsqueda (60 preguntas, autor) | Apache-2.0 | Hugging Face |
| Qwen3-8B (base) | 8B | No disponible | 50% respuesta correcta con búsqueda; 0% sin búsqueda | Apache-2.0 | Hugging Face |
| Mangaba-Agro v5 | 9B (base) + LoRA | No disponible | 85% respuesta correcta con búsqueda | Apache-2.0 | Hugging Face (carpeta `v5/`) |

No se dispone de datos de otros especialistas sectoriales comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base.
- No sustituye un parecer profesional; las respuestas deben revisarse antes de usarse en decisiones legales o financieras.
- Solo soporta portugués de Brasil; no hay evaluación multilingüe.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- La licencia Apache-2.0 cubre el adaptador y la base Qwen3-8B; la propiedad intelectual del ajuste y los pesos resultantes es de Mangaba AI, con titularidad registrada a nombre del fundador hasta la constitución de la empresa.
- El nombre "8B" es histórico y puede inducir a confusión: la v5 usa una base de 9B.
- Riesgo de alucinación en citas de artículos cuando el contexto recuperado es ambiguo o incompleto.
- No se documentan sesgos específicos más allá de los heredados de la base Qwen3-8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agro-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.5-9B (v5): https://huggingface.co/Qwen/Qwen3.5-9B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset de evaluación: https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web: https://www.mangaba.ia.br
