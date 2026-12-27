# mangaba-ai/Mangaba-Agro-8B

## Resumen

Mangaba-Agro-8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen3-8B (Apache-2.0), orientado a consultas sobre legislación agraria y ambiental brasileña. El modelo está diseñado para productores rurales, cooperativas, agrónomos y bancos de crédito rural que necesitan respuestas fundamentadas en el texto vigente de las normas, citando artículo y ley. La especialización cubre el Código Forestal (Lei 12.651/2012), la Política Agrícola (Lei 8.171/1991), el Crédito Rural (Lei 4.829/1965), la CPR (Lei 8.929/1994), la Lei do Agro (Lei 13.986/2020) y la Lei dos Agrotóxicos (Lei 14.785/2023), con texto recogido del portal Planalto el 19/10/2026.

El adaptador se ha entrenado en dos etapas (LoRA r=32/α=64) sobre 2× NVIDIA L40S, combinando preguntas generadas por artículo con preguntas acompañadas de fragmentos recuperados por búsqueda (bge-m3 y bge-reranker-v2-m3), de modo que el modelo aprende a responder a partir de los fragmentos y a citar la etiqueta exacta. El repositorio incluye además un corpus de búsqueda en `busca/corpus/` (artículos y embeddings) y una versión v5 en la carpeta `v5/` que cambia la base a Qwen3.5-9B. Su relevancia radica en que, con el pipeline de recuperación activado, mejora sustancialmente sobre el Qwen3-8B sin ajuste en preguntas sobre legislación brasileña fuera del conjunto de entrenamiento (77% de respuesta correcta frente a 0% sin búsqueda).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B; la v5 usa Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA sobre base de ~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) sobre las proyecciones lineales de la torre de lenguaje de Qwen3-8B. El entrenamiento se realizó en dos etapas: una primera etapa de 3 épocas con LoRA en todas las proyecciones lineales, usando preguntas y respuestas generadas a partir de cada artículo y recuperando el texto del artículo por su número; y una segunda etapa de 1 época en la que la pregunta se acompaña de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El cómputo se ejecutó en 2× NVIDIA L40S, en servidores de Mangaba AI en Brasil.

La versión v5 (diciembre de 2026), ubicada en la carpeta `v5/`, parte de Qwen3.5-9B y aplica LoRA r=32/α=64 sobre las proyecciones de atención y MLP de la torre de lenguaje, con 2 épocas y aproximadamente 4.000 ejemplos que incluyen fragmentos recuperados. En ambos casos el modelo debe usarse junto con un pipeline RAG: el corpus de búsqueda (`busca/corpus/`, con artículos y embeddings bge-m3) alimenta los fragmentos que acompañan a la pregunta. No se declara información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF/DPO.

## Capacidades

- Generación de texto en portugués de Brasil, orientada a consultas legales del ámbito agropecuario.
- Comprensión y respuesta a partir de fragmentos recuperados por búsqueda (RAG), citando el artículo y la norma exactos.
- Cobertura de seis normas concretas del derecho agrario y ambiental brasileño: Código Forestal, Política Agrícola, Crédito Rural, CPR, Lei do Agro y Lei dos Agrotóxicos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la configuración recomendada desactiva el pensamiento (`enable_thinking: false`).
- Capacidades multilingües: limitadas al portugués de Brasil según los idiomas declarados.
- Capacidad especial: modo de respuesta fundamentada en citas, que vincula la respuesta a un artículo concreto cuando la búsqueda proporciona el fragmento adecuado.

## Casos de uso

- Atención a productores rurales: responder dudas sobre obligaciones en el Código Forestal (reserva legal, áreas de preservación permanente) citando el artículo; el modelo parte de los fragmentos del portal Planalto y puede integrarse en un chat con la normativa vigente.
- Asistencia a cooperativas y agrónomos: consultas sobre requisitos de la Lei dos Agrotóxicos y de la Política Agrícola; el modelo cita la norma y el artículo, lo que facilita la trazabilidad de la respuesta.
- Análisis de crédito rural en bancos: verificar condiciones de la Lei 4.829/1965 y la Lei do Agro para estructurar operaciones, con el modelo como apoyo documental fundamentado en texto vigente.
- Gestión de CPR y títulos agrarios: consultas sobre la Lei 8.929/1994 para operaciones financieras del sector, usando el adaptador sobre el corpus de búsqueda para localizar los artículos relevantes.
- Elaboración de materiales de formación: redactar guías y preguntas frecuentes para asociaciones rurales citando las fuentes normativas, con salida en portugués de Brasil.
- Soporte a sistemas internos de cumplimiento: pipeline de búsqueda + inferencia con vLLM y LoRA que permite responder consultas legales controladas, con citas exactas, en infraestructura on-premise en Brasil.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero). Evaluación sobre 60 preguntas fuera de entrenamiento del conjunto `mangaba-ai/mangaba-especialistas-legislacao` (split test), con juez LLM (Mangaba Titan 122B):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Agro 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 77% |
| Correcta y con el artículo exacto | no disponible | no disponible | 73% |
| Cita el artículo correcto | 5% | 85% | 80% |
| Cita la norma correcta | 28% | 100% | 97% |
| Nota media de contenido (1-5) | 1,03 | 3,50 | 4,27 |

Versión v5 (diciembre de 2026), mismas 60 preguntas fuera de entrenamiento, con la misma búsqueda en todas las configuraciones y juez Mangaba Titan (respuesta correcta = nota de contenido 4 o 5):

| Métrica | Base 9B + búsqueda | Mangaba Agro 8B + búsqueda | Mangaba Agro v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 53% | 78% | 85% |
| Cita el artículo correcto | 90% | 80% | 82% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base (Qwen3-8B o Qwen3.5-9B en v5) y del tipo de cuantización, no declarado.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; no se indican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no se especifica; el tamaño del adaptador LoRA es de 0,6 GB en el repositorio, pero la inferencia requiere cargar el modelo base completo.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules agro=mangaba-ai/Mangaba-Agro-8B`), con `chat_template_kwargs={"enable_thinking": false}`. Para la v5: descargar `v5/*` y usar `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules agro=./v5`.
- Latencia y throughput estimados: no disponibles.
- Base de búsqueda: `busca/corpus/` con embeddings bge-m3 y reranker bge-reranker-v2-m3 (BAAI), necesarios para el pipeline RAG.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Resultado declarado | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agro-8B | Qwen3-8B (LoRA) | No disponible | Apache-2.0 | 77% respuesta correcta con búsqueda | Hugging Face, público |
| Mangaba Agro v5 | Qwen3.5-9B (LoRA) | No disponible | Apache-2.0 | 85% respuesta correcta con búsqueda | Hugging Face, carpeta v5 |
| Qwen3-8B (base) | - | No disponible | Apache-2.0 | 50% con búsqueda; 0% sin búsqueda | Hugging Face, público |
| Qwen3.5-9B (base) | - | No disponible | Apache-2.0 | 53% con búsqueda | Hugging Face, público |

No se dispone de resultados de benchmarks del modelo frente a otras alternativas especializadas en legislación brasileña en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de la búsqueda: sin el fragmento correcto recuperado, la calidad cae mucho; el rendimiento declarado asume el pipeline RAG activo.
- Cobertura limitada a seis normas concretas; las normas infralegales y la jurisprudencia no forman parte de la base.
- No sustituye un dictamen profesional.
- Riesgo de alucinación: aunque el modelo cita artículo y norma en un 97% de los casos, solo el 73% de las respuestas son correctas con el artículo exacto, lo que deja margen de error en la cita.
- Idioma: únicamente portugués de Brasil.
- Sesgos: no se declaran sesgos conocidos en la información disponible.
- Licencia: el adaptador, los pesos resultantes y la model card son propiedad intelectual de Mangaba AI; el modelo base Qwen3-8B y Qwen3.5-9B siguen Apache-2.0. Conviene revisar los términos de uso comercial del adaptador con el propietario.
- En la v5, activar el razonamiento (`enable_thinking`) no está recomendado en la configuración de uso indicada.
- Los resultados de benchmark son declarados por el autor y figuran como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agro-8B
- Base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección Especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Dataset: mangaba-ai/mangaba-especialistas-legislacao (referenciado en la model card)
- Web: https://www.mangaba.ia.br
- Space de la cabecera: https://huggingface.co/spaces/mangaba-ai/README
