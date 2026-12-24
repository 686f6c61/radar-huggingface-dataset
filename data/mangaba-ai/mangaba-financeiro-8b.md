# mangaba-ai/Mangaba-Financeiro-8B

## Resumen

Mangaba-Financeiro-8B es un adaptador LoRA de la familia Mangaba AI, desarrollado por mangaba-ai, que especializa el modelo base Qwen/Qwen3-8B en la normativa brasileña que regula el sistema financiero. El adaptador se ha entrenado sobre el texto vigente de cinco normas clave (Ley 4.595/1964, Ley 12.865/2013, Ley Complementaria 105/2001, Ley 9.613/1998 y Ley 14.286/2021), cubriendo el Sistema Financiero Nacional, los arreglos de pago, el sigilo bancario, la prevención de lavado de dinero y el régimen de cambio. Responde en portugués de Brasil a partir de fragmentos recuperados por búsqueda, citando el artículo y la norma correspondientes.

El modelo está pensado para su uso junto a un pipeline de RAG: la model card distribuye el corpus de búsqueda (artículos y embeddings bge-m3) en la carpeta `busca/corpus/`, y la inferencia se realiza sobre Qwen3-8B con el adaptador cargado mediante PEFT y un servidor vLLM. El repositorio, de 0,6 GB, también incluye en la subcarpeta `v5/` una versión de diciembre de 2026 montada sobre Qwen3.5-9B, entrenada con preguntas acompañadas de los fragmentos recuperados.

Su relevancia ahora es sectorial y muy concreta: ofrece a bancos, fintechs, instituciones de pago y equipos de compliance brasileños un asistente normativo afinado sobre el texto legal vigente, con métricas declaradas por el autor (82 % de respuestas correctas con búsqueda y 92 % de citas del artículo correcto en el conjunto de evaluación de 60 preguntas del dominio). El modelo base Qwen3-8B tiene una ventana de contexto amplia, aunque la model card no especifica su longitud exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Qwen3-8B; la v5 usa Qwen3.5-9B |
| Parametros totales | 8B en la base (Qwen3-8B); 9B en la base de la v5; los parametros del adaptador no se especifican (r=32, α=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no indica la longitud exacta de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; no se publican variantes GGUF ni AWQ) |
| Idiomas soportados | Portugues (pt / pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); la base Qwen3-8B/Qwen3.5-9B en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y α=64 aplicado sobre las proyecciones lineales del modelo base Qwen3-8B, restringido a la torre de lenguaje. El entrenamiento se realizó en dos etapas: una primera etapa de 3 épocas con preguntas y respuestas generadas artículo a artículo, recuperando el texto de cada artículo por su número, y una segunda etapa de 1 época con preguntas acompañadas de fragmentos recuperados, mezclando el artículo correcto con fragmentos similares para enseñar al adaptador a responder a partir del contexto inyectado y a citar la etiqueta exacta del artículo. El cómputo se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión v5, publicada en diciembre de 2026 en la subcarpeta `v5/`, cambia la base a Qwen3.5-9B y se entrena con LoRA r=32/α=64 en atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados. No se mencionan RLHF, DPO ni otra fase de preferencia. La model card no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal; recomienda desactivar el modo de razonamiento con la etiqueta think (parámetro `enable_thinking: false`) en la plantilla de chat.

## Capacidades

- Generación de texto y respuesta a preguntas en portugués de Brasil sobre normativa financiera brasileña.
- Respuesta anclada a fragmentos recuperados (pipeline RAG) con citación del artículo y de la norma exactos.
- Cobertura de cinco normas: Ley 4.595/1964 (SFN), Ley 12.865/2013 (arreglos de pago), LC 105/2001 (sigilo bancario), Ley 9.613/1998 (lavado de dinero) y Ley 14.286/2021 (cambio).
- Modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Hereda las capacidades del base Qwen3-8B (razonamiento y tool calling citados en la documentación del fabricante); la model card del adaptador no documenta capacidades de visión, audio, uso de herramientas ni razonamiento multi-paso propias.
- La v5 añade el apoyo a la plantilla de chat con `enable_thinking: false` y el despliegue mediante LoRA nombrado en vLLM.

## Casos de uso

- Soporte normativo para equipos de compliance de bancos y fintechs: el modelo responde a consultas internas sobre sigilo bancario, PLD/FT o régimen de cambio citando el artículo y la ley aplicable, usando los fragmentos recuperados del corpus `busca/corpus/` como contexto.
- Asistente para análisis de arreglos de pago: responde preguntas sobre la Ley 12.865/2013 y la Ley 4.595/1964 en conversaciones multi-turno dentro de un portal de normativa, reduciendo la carga de consulta a los departamentos jurídicos.
- Revisión documental asistida: dado un fragmento de un contrato o de un procedimiento interno, el modelo identifica la norma financiera relevante y propone la referencia legal correcta.
- Formación y onboarding de empleados: integra preguntas y respuestas sobre el sistema financiero nacional para un chatbot de formación interna, con las citas exactas que respaldan cada respuesta.
- Clasificación y enrutado de consultas regulatorias: como componente de un asistente con tool calling (heredado del base Qwen3-8B) que deriva cada pregunta al área correspondiente (pagos, cambio, sigilo, PLD/FT).
- Documentación de auditoría: genera borradores de respuesta a requerimientos regulatorios con la referencia normativa explícita, revisables por un analista antes de su envío.
- Asistencia a fintechs sin corpus interno: el repositorio incluye el índice de búsqueda (artículos y embeddings bge-m3), lo que permite desplegar un servicio RAG completo con el adaptador cargado en vLLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados externamente). Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento, con juiz LLM Mangaba Titan 122B y búsqueda activada:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Financeiro 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 67 % | 82 % |
| Correcta y con el artículo exacto | 0 % | 55 % | 78 % |
| Cita el artículo correcto | 15 % | 93 % | 92 % |
| Cita la norma correcta | 47 % | 95 % | 95 % |
| Nota media de contenido (1–5) | 1,03 | 4,10 | 4,30 |

Resultados de la v5 con la misma búsqueda y el mismo juez (respuesta correcta = nota de contenido 4 o 5 sobre 5):

| Métrica | Base 9B + búsqueda | Mangaba Financeiro 8B + búsqueda | Mangaba Financeiro v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 73 % | 78 % | 85 % |
| Cita el artículo correcto | 93 % | 92 % | 90 % |

No hay benchmarks adicionales de MMLU, HumanEval, GSM8K ni de otras tareas generales en la información disponible.

## Requisitos de hardware

- VRAM estimada del adaptador: no disponible (el repo ocupa 0,6 GB, pero los pesos del adaptador LoRA no se detallan); la inferencia requiere cargar la base Qwen3-8B (o Qwen3.5-9B en la v5).
- Para la base Qwen3-8B en precisión completa: entorno de 16 GB de VRAM; en cuantización de 8 bits, en torno a 8–10 GB; en 4 bits, alrededor de 5–6 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: NVIDIA L40S, H100 o A100 según la model card y el entrenamiento (2× L40S); cabe en GPU de consumo (RTX 4090, RTX 3090) si se cuantiza la base a 4–8 bits.
- Despliegue en GPU: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules financeiro=mangaba-ai/Mangaba-Financeiro-8B` sobre `Qwen/Qwen3-8B` (o `Qwen/Qwen3.5-9B` con el adaptador de `v5/`); plantilla de chat con `enable_thinking: false`.
- Búsqueda: embeddings bge-m3 y reranker bge-reranker-v2-m3 (BAAI) disponibles en el repositorio para el pipeline RAG.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Financeiro-8B | Qwen3-8B + LoRA (8B) | No disponible | Apache-2.0 | Hugging Face (mangaba-ai), 123 descargas |
| Qwen/Qwen3-8B | Qwen3-8B (8B) | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | Qwen3.5-9B (9B) | No disponible | Apache-2.0 | Hugging Face, base de la v5 |
| Mangaba-Financeiro v5 | Qwen3.5-9B + LoRA | No disponible | Apache-2.0 | Hugging Face (subcarpeta `v5/`) |

No se dispone de modelos comparables de la misma categoría (especialistas sectoriales en legislación financiera brasileña) en la información proporcionada; el propio autor compara el modelo con su base sin adaptador y con la base + búsqueda, que aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Sin el fragmento correcto en el índice de búsqueda, la calidad cae mucho: el modelo está entrenado para responder a partir de los pasajes recuperados, no de memoria.
- La base de conocimiento cubre solo cinco normas federales; las normas infralegales (resoluciones de Banco Central, CVM, etc.) y la jurisprudencia no forman parte del corpus.
- Idioma restringido al portugués de Brasil; no se documenta soporte multilingüe ni calidad en otros idiomas.
- Riesgo de alucinación en artículos o en redacciones legales no presentes en los fragmentos recuperados; las métricas del autor muestran 92 % de citas del artículo correcto, es decir, un 8 % de citas incorrectas en el conjunto de evaluación.
- No sustituye un dictamen profesional: la propia model card remite a revisión humana y a asesoría jurídica.
- Licencia Apache-2.0 en el adaptador y en el base; no hay restricciones comerciales declaradas más allá de las condiciones del base Qwen3-8B, pero la titularidad del ajuste está registrada a nombre del fundador de Mangaba AI hasta la constitución del CNPJ.
- El nombre "8B" es histórico: la versión de la raíz usa base Qwen3-8B y la v5, base Qwen3.5-9B, lo que puede generar confusión en pipelines que apunten a la raíz.
- Descargas muy bajas (123) y 0 likes; el modelo no tiene validación externa verificada (el model-index marca los resultados como no verificados).
- La evaluación se hace con un juez LLM del mismo fabricante (Mangaba Titan 122B), con 60 preguntas, y no se ha validado con jueces independientes.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Financeiro-8B
- Colección Especialistas setoriais 8B: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base v5 Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
- Dataset de especialistas con legislación: mangaba-ai/mangaba-especialistas-legislacao
