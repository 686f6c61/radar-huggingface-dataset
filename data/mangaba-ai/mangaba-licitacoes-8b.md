# mangaba-ai/Mangaba-Licitacoes-8B

## Resumen

Mangaba Licitações 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B, especializado en la legislación brasileña de licitaciones y contratos públicos. El modelo responde en portugués de Brasil a preguntas sobre la Nova Lei de Licitações (Lei 14.133/2021), la Lei das Estatais (Lei 13.303/2016), la Lei de Concessões (Lei 8.987/1995) y la Lei das PPPs (Lei 11.079/2004), citando el artículo y la norma exactos a partir de fragmentos recuperados mediante búsqueda (RAG).

El adaptador está diseñado para trabajar de forma conjunta con una base de recuperación que contiene el texto vigente de las normas y embeddings generados con bge-m3. La propuesta es que el modelo no responda solo con su conocimiento paramétrico, sino que se apoye en los fragmentos recuperados para fundamentar la respuesta, una estrategia habitual en dominios jurídicos donde la trazabilidad de la cita es crítica.

Con 8B parámetros en el modelo base y un adaptador LoRA de rango 32, el modelo es relevante para equipos que necesitan un asistente especializado en contratación pública brasileña con despliegue relativamente contenido. El acceso está condicionado a registro previo aprobado por el equipo de Mangaba AI, y la licencia del adaptador es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA |
| Parámetros totales | 8B (modelo base); el adaptador LoRA añade un conjunto reducido de pesos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B, un transformer decoder-only de 8B parámetros. El adaptador se aplica sobre todas las proyecciones lineales con rango r=32 y alpha=64. El entrenamiento se realizó en dos etapas: la primera, durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la segunda, durante 1 época, con la pregunta acompañada de fragmentos recuperados, incluyendo el dispositivo correcto mezclado con fragmentos similares, para enseñar al modelo a responder a partir de los fragmentos y citar la etiqueta exacta.

El entrenamiento se llevó a cabo en 2 GPUs NVIDIA L40S en servidores de Mangaba AI en Brasil. La base de recuperación utiliza embeddings bge-m3 y reranking con bge-reranker-v2-m3 de BAAI. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las normas cubiertas.

## Capacidades

- Generación de texto en portugués de Brasil orientada a consultas sobre legislación de licitaciones y contratos públicos.
- Respuesta fundamentada en fragmentos recuperados (RAG), citando artículo y norma.
- Citación del artículo exacto y de la norma correcta cuando el fragmento recuperado está presente.
- Soporte de despliegue como módulo LoRA en vLLM con `--enable-lora`.
- Modo de razonamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Asistencia a pregoeiros y agentes de contratación: el modelo responde consultas sobre plazos, modalidades y requisitos de la Lei 14.133/2021 apoyándose en los fragmentos recuperados de la base, citando el artículo aplicable.
- Apoyo a fornecedores do governo: resolución de dudas sobre habilitación, impugnaciones y recursos en procesos de licitación, con referencia normativa trazable.
- Consulta para advogados públicos: recuperación y citación de dispositivos de la Lei das Estatais o de la Lei de Concessões para fundamentar informes internos, siempre con revisión profesional posterior.
- Formación interna: generación de material didáctico y respuestas de referencia para equipos que se inician en contratación pública, a partir de la base normativa vigente.
- Integración en pipelines RAG: el adaptador se sirve en vLLM junto con la base `busca/corpus/` para construir asistentes conversacionales especializados en un portal interno.
- Verificación de citas: el modelo permite comprobar si una respuesta cita correctamente el artículo y la norma, útil en revisiones de calidad documental.
- Atención al ciudadano: respuestas en portugués de Brasil sobre trámites de licitación, con la salvedad de que no sustituye un parecer profesional.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento, con juicio realizado por Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Licitações 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 52% | 73% |
| Correcta y con el artículo exacto | 0% | 35% | 72% |
| Cita el artículo correcto | 7% | 92% | 87% |
| Cita la norma correcta | 35% | 97% | 95% |
| Nota media de contenido (1–5) | 1,07 | 3,53 | 4,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 8B en precisión completa se requiere aproximadamente 16 GB, y en cuantizaciones de 4 bits puede reducirse a unos 6-8 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: el autor entrenó en 2× NVIDIA L40S; para inferencia, una GPU con al menos 16-24 GB de VRAM es adecuada para el modelo base en FP16/BF16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 o superiores con cuantización, aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules licitacoes=mangaba-ai/Mangaba-Licitacoes-8B`; el adaptador es PEFT y podría cargarse también con otras librerías compatibles, aunque solo vLLM se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Licitações 8B | 8B + LoRA | No disponible | Licitaciones brasileñas (RAG) | Apache-2.0 | Acceso condicionado a registro |
| Qwen3-8B (base) | 8B | No disponible | Generalista | Apache-2.0 | Pública en Hugging Face |
| Modelos jurídicos en portugués | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores jurídicos en portugués en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la base de búsqueda, la calidad de las respuestas cae de forma significativa, según indica el propio autor.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- El modelo no sustituye un parecer profesional; así lo advierte explícitamente el autor.
- El acceso a los pesos está condicionado a un registro previo aprobado por el equipo de Mangaba AI, lo que limita su uso inmediato.
- Solo soporta portugués de Brasil; no se documentan capacidades multilingües.
- Riesgo de alucinación en citas cuando el fragmento recuperado no está presente o es ambiguo.
- La licencia Apache-2.0 aplica al adaptador; el modelo base Qwen3-8B mantiene su propia licencia Apache-2.0.
- La titularidad del ajuste está registrada provisionalmente a nombre del fundador hasta la constitución de la empresa, según indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Licitacoes-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
