# mangaba-ai/Mangaba-Tributario-8B

## Resumen

Mangaba Tributario 8B es un adaptador LoRA sobre Qwen3-8B desarrollado por Mangaba AI, especializado en derecho tributario brasileño. El modelo responde en portugués de Brasil a preguntas sobre la Reforma Tributaria del consumo (IBS, CBS e Imposto Seletivo), el Código Tributario Nacional (CTN), el ICMS (Lei Kandir) y el Simples Nacional, citando el artículo y la norma exactos a partir de los fragmentos recuperados por un sistema de búsqueda (RAG) incluido en el repositorio.

El adaptador se entrenó en dos etapas con LoRA r=32/α=64 sobre las proyecciones lineales de Qwen3-8B, utilizando preguntas y respuestas generadas a partir del texto vigente de las normas del Planalto, más una segunda etapa con fragmentos recuperados mezclados con fragmentos similares para enseñar al modelo a responder únicamente a partir de la evidencia y citar la etiqueta exacta. El modelo base tiene 8B parámetros y una ventana de contexto de 32 768 tokens (según Qwen3-8B).

La relevancia del modelo radica en su enfoque híbrido: no pretende memorizar la legislación, sino combinar un adaptador especializado con una base de búsqueda (`busca/corpus/`) para reducir alucinaciones y mejorar la precisión de las citas. En la evaluación publicada por el autor, el modelo con búsqueda alcanza un 78 % de respuestas correctas frente al 38 % de Qwen3-8B con la misma búsqueda. Existe una versión 5 (diciembre de 2026) entrenada sobre Qwen3.5-9B, disponible en la carpeta `v5/` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8B (modelo base Qwen3-8B); el adaptador LoRA es de rango 32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); el modelo base Qwen3-8B se descarga por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) aplicado sobre las proyecciones lineales de Qwen3-8B, un transformer decoder-only de 8B parámetros con ventana de contexto de 32 768 tokens. El entrenamiento se realizó en dos etapas: la primera, 3 épocas con LoRA en todas las proyecciones lineales, usando preguntas y respuestas generadas por artículo y recuperando el texto de cada artículo por su número; la segunda, 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), para enseñar al modelo a responder a partir de los fragmentos y citar la etiqueta exacta. El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión 5 (diciembre de 2026) se entrenó sobre Qwen3.5-9B con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4 000 ejemplos con fragmentos recuperados. El sistema de búsqueda asociado utiliza el corpus `busca/corpus/` con embeddings bge-m3 y reranker bge-reranker-v2-m3 de BAAI. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto en portugués de Brasil especializada en derecho tributario.
- Respuesta a preguntas sobre la Reforma Tributaria del consumo (IBS, CBS e Imposto Seletivo), CTN, ICMS (Lei Kandir) y Simples Nacional.
- Citación de artículo y norma exactos a partir de los fragmentos recuperados por el sistema de búsqueda.
- Funcionamiento en modo RAG: el modelo espera recibir los fragmentos recuperados junto con la pregunta.
- Compatibilidad con el modo de razonamiento de Qwen3 mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think desactivadas en el uso recomendado).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del portugués.

## Casos de uso

- Asistencia a contadores y analistas fiscales: el modelo responde consultas sobre IBS, CBS, Imposto Seletivo, CTN, ICMS y Simples Nacional citando el artículo y la norma exactos, siempre que el sistema de búsqueda recupere los fragmentos relevantes del corpus.
- Revisión de citas legales en documentos tributarios: dado que el modelo cita artículo y norma con un 95 % de acierto en la evaluación publicada, puede utilizarse para verificar referencias normativas en borradores de dictámenes o informes.
- Atención al cliente especializada en materia tributaria: integrado en un pipeline RAG con bge-m3 y bge-reranker-v2-m3, puede gestionar consultas multi-turno sobre obligaciones fiscales en portugués de Brasil.
- Formación y docencia: el modelo puede explicar conceptos de la Reforma Tributaria y del Simples Nacional a partir del texto vigente de las normas, con citas verificables.
- Búsqueda normativa asistida: combinado con el corpus `busca/corpus/`, permite localizar y resumir artículos concretos de las normas cubiertas (EC 132/2023, LC 214/2025, CTN, LC 87/1996, LC 123/2006).
- Prototipado de asistentes legales internos: al ser un adaptador LoRA sobre Qwen3-8B con licencia Apache-2.0, puede desplegarse con vLLM y `--enable-lora` en infraestructura propia para uso interno de despachos o empresas.
- Evaluación comparativa de sistemas RAG: el repositorio incluye una base de búsqueda y un conjunto de evaluación de 60 preguntas fuera de entrenamiento, útil para medir el impacto del adaptador frente al modelo base con la misma búsqueda.

## Benchmarks y rendimiento

Evaluación publicada por el autor con 60 preguntas fuera de entrenamiento y juez Mangaba Titan 122B (versión en la raíz del repositorio):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Tributario 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 38 % | 78 % |
| Correcta y con el artículo exacto | 0 % | 32 % | 75 % |
| Cita el artículo correcto | 3 % | 88 % | 95 % |
| Cita la norma correcta | 5 % | 97 % | 100 % |
| Nota media de contenido (1–5) | 1,00 | 3,10 | 4,30 |

Evaluación de la versión 5 (mismas 60 preguntas, misma búsqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 de 5):

| Métrica | Base 9B + búsqueda | Mangaba Tributario 8B + búsqueda | Mangaba Tributario v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 50 % | 72 % | 78 % |
| Cita el artículo correcto | 95 % | 95 % | 93 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 8B en precisión FP16 se requieren aproximadamente 16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia con vLLM se recomienda una GPU con al menos 16 GB de VRAM (L40S, A100, H100 o similar).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; un modelo de 8B en cuantización de 4 bits podría caber en GPUs de consumo con 8-12 GB de VRAM, pero el autor no lo especifica.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules tributario=...`; el autor recomienda `chat_template_kwargs={"enable_thinking": false}`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Tributario 8B | 8B (LoRA sobre Qwen3-8B) | 32 768 tokens | 78 % respuestas correctas con búsqueda (evaluación del autor) | Apache-2.0 | Hugging Face con acceso restringido (gated) |
| Qwen3-8B (base) | 8B | 32 768 tokens | 38 % respuestas correctas con búsqueda (misma evaluación) | Apache-2.0 | Hugging Face, acceso abierto |
| Mangaba Tributario v5 | 9B (LoRA sobre Qwen3.5-9B) | No disponible | 78 % respuestas correctas con búsqueda (evaluación del autor) | Apache-2.0 | Carpeta `v5/` del mismo repositorio, acceso restringido |

No se dispone de información sobre otros modelos especializados en derecho tributario brasileño para una comparativa más amplia.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del sistema RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de búsqueda.
- El modelo no sustituye un parecer profesional; el autor lo advierte explícitamente.
- El acceso al repositorio está restringido (gated): requiere registro con nombre, empresa, cargo, correo, WhatsApp, país y uso pretendido, con consentimiento para el tratamiento de datos conforme a la LGPD.
- La evaluación se realizó con un juez automático (Mangaba Titan 122B) sobre 60 preguntas; no hay benchmarks estándar independientes publicados.
- El modelo está entrenado únicamente en portugués de Brasil y para un dominio muy específico (derecho tributario brasileño); su uso fuera de ese ámbito no está validado.
- La versión 5 se entrenó sobre Qwen3.5-9B, no sobre Qwen3-8B; el repositorio contiene ambas versiones y es necesario seleccionar la carpeta correcta.
- La titularidad del modelo está registrada a nombre del fundador (Dheiver Santos) hasta la constitución de la empresa; el modelo base Qwen3-8B mantiene su licencia Apache-2.0.
- Riesgo de alucinación en citas normativas si los fragmentos recuperados son incorrectos o incompletos; el autor reporta un 93-95 % de acierto en la cita del artículo correcto, lo que implica un margen de error no despreciable.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Tributario-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Repositorio de búsqueda: carpeta `busca/corpus/` dentro del repositorio de Hugging Face (artículos y embeddings bge-m3)
- Embeddings bge-m3 (BAAI): no se proporciona enlace directo en la información disponible
- Reranker bge-reranker-v2-m3 (BAAI): no se proporciona enlace directo en la información disponible
