# mangaba-ai/Mangaba-Trabalhista-8B

## Resumen

Mangaba Trabalhista 8B es un adaptador LoRA especializado en derecho laboral brasileño, desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-8B (y, en su versión v5, sobre Qwen/Qwen3.5-9B). El modelo está diseñado para profesionales de recursos humanos, departamento personal y abogados laborales que necesitan respuestas fundamentadas en la legislación vigente de Brasil: CLT (Decreto-Lei 5.452/1943), Lei 6.019/1974 (trabajo temporal y subcontratación) y Lei do FGTS (Lei 8.036/1990).

El adaptador se entrena para trabajar en un pipeline de generación aumentada por recuperación (RAG): dado un conjunto de fragmentos recuperados de la base normativa, el modelo responde en portugués de Brasil citando el artículo y la norma exactos. La propuesta es un especialista sectorial que reduce alucinaciones legales apoyándose en el texto recuperado, no un modelo de propósito general.

La relevancia actual radica en su enfoque de especialización vertical con LoRA sobre bases abiertas (Apache-2.0), entrenado en GPUs en Brasil, y en la publicación de una evaluación con juez automático que compara el modelo con la base sin ajuste y con la base más búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-8B; v5 sobre Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (adaptador LoRA; el repo pesa 0.6 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre el transformer Qwen3-8B. En la versión v5 el adaptador se entrena sobre Qwen3.5-9B con rango r=32 y alpha=64 en las proyecciones de atención y MLP de la torre de lenguaje, durante 2 épocas y con aproximadamente 4.000 ejemplos que incluyen fragmentos recuperados por búsqueda. La versión anterior (en la raíz del repositorio) se entrenó en dos etapas: primero LoRA r=32/alpha=64 en todas las proyecciones lineales durante 3 épocas con preguntas y respuestas generadas por artículo; después 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta.

El entrenamiento se realizó en 2× NVIDIA L40S en servidores de Mangaba AI en Brasil. La base de búsqueda asociada (`busca/corpus/`) contiene artículos y embeddings generados con bge-m3, y se recomienda usar bge-reranker-v2-m3 (BAAI) para el reordenamiento. El modelo está pensado para ejecutarse con el modo de razonamiento desactivado (`enable_thinking: false` en el chat template).

## Capacidades

- Generación de texto en portugués de Brasil orientada a consultas de derecho laboral.
- Respuestas fundamentadas en fragmentos recuperados (RAG), citando artículo y norma.
- Cobertura normativa: CLT, Lei 6.019/1974 y Lei do FGTS (texto vigente del Planalto, recopilado el 19/10/2026).
- Especialización sectorial para RRHH, departamento personal y abogacía laboral.
- Integración con servidores de inferencia compatibles con LoRA (vLLM con `--enable-lora`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Consultas de RRHH sobre derechos y obligaciones de la CLT: el modelo responde citando el artículo exacto a partir de los fragmentos recuperados de la base normativa, lo que facilita la verificación por parte del equipo legal.
- Atención a empleados en portugués de Brasil: gestión de preguntas frecuentes sobre vacaciones, FGTS, jornada y terminación de contrato con respuestas respaldadas por la norma vigente.
- Apoyo a abogados laborales en la redacción de borradores: el modelo aporta la cita normativa exacta y el fundamento textual, que el profesional revisa antes de incorporarlo a un escrito.
- Sistemas internos de compliance laboral: integración en un pipeline RAG con bge-m3 y bge-reranker-v2-m3 para consultar la normativa vigente desde un portal corporativo.
- Formación y onboarding de personal de departamento personal: generación de explicaciones didácticas sobre la CLT con referencia al artículo correspondiente.
- Clasificación y resumen de consultas legales: el modelo puede resumir casos y señalar la norma aplicable dentro de los límites de las tres leyes cubiertas.
- Despliegue on-premises en Brasil: al ser un adaptador LoRA sobre una base Apache-2.0, puede servirse en infraestructura propia con vLLM y GPUs locales, lo que encaja con el enfoque de soberanía de datos del autor.

## Benchmarks y rendimiento

Evaluación con 60 preguntas fuera del conjunto de entrenamiento y juez automático Mangaba Titan 122B (versión inicial):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Trabalhista 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 78% |
| Correcta y con el artículo exacto | 0% | 40% | 80% |
| Cita el artículo correcto | 0% | 90% | 93% |
| Cita la norma correcta | 5% | 100% | 100% |
| Nota media de contenido (1–5) | 1,03 | 3,33 | 4,30 |

Evaluación de la versión v5 (mismas 60 preguntas, misma búsqueda, juez Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 sobre 5):

| Métrica | Base 9B + búsqueda | Mangaba Trabalhista 8B + búsqueda | Mangaba Trabalhista v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 63% | 80% | 90% |
| Cita el artículo correcto | 97% | 93% | 95% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre Qwen3-8B (v5 sobre Qwen3.5-9B), los requisitos son los de la base más el adaptador.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se recomienda una GPU con capacidad suficiente para servir la base de 8B/9B con LoRA.
- Cabe en GPU de consumo: no disponible; depende de la cuantización elegida para el modelo base.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules trabalhista=<ruta>` y `chat_template_kwargs={"enable_thinking": false}`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Trabalhista 8B (este modelo) | Adaptador LoRA sobre 8B/9B | No disponible | Derecho laboral brasileño con RAG | Apache-2.0 | Hugging Face (mangaba-ai) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Propósito general | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base v5) | 9B | No disponible en esta ficha | Propósito general | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros especialistas legales comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el rendimiento depende críticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye el parecer de un profesional; las respuestas deben revisarse antes de usarse en contextos legales reales.
- Cobertura limitada a tres normas (CLT, Lei 6.019/1974 y Lei do FGTS) y al texto vigente en la fecha de recopilación (19/10/2026).
- El modelo responde únicamente en portugués de Brasil; no se documenta soporte multilingüe.
- Riesgo de alucinación en citas si los fragmentos recuperados son ambiguos o incompletos.
- La titularidad de la propiedad intelectual está registrada a nombre del fundador hasta la constitución del CNPJ de Mangaba AI.
- La versión v5 requiere el modelo base Qwen3.5-9B y el adaptador de la carpeta `v5/`; la versión anterior permanece en la raíz del repositorio.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-8B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
