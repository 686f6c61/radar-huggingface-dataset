# mangaba-ai/Mangaba-Juridico-8B

## Resumen

Mangaba Jurídico 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B, especializado en legislación brasileña de derecho civil, procesal y del consumidor. Cubre el texto vigente de cuatro normas: el Código de Proceso Civil (Ley 13.105/2015), el Código de Defensa del Consumidor (Ley 8.078/1990), el Código Civil (Ley 10.406/2002) y la Ley de los Juizados Especiais (Ley 9.099/1995). El modelo está diseñado para funcionar en un pipeline RAG: recibe fragmentos recuperados del corpus normativo y responde en portugués de Brasil citando el artículo y la norma exactos.

El repositorio incluye una versión 5 (diciembre de 2026) construida sobre una base de 9B (Qwen3.5-9B), entrenada con preguntas acompañadas de fragmentos recuperados por búsqueda. El adaptador v5 se encuentra en la carpeta `v5/` del repositorio, mientras que la versión anterior permanece en la raíz. El tamaño del repositorio es de 0,7 GB y la librería declarada es PEFT.

La relevancia del modelo radica en su enfoque sectorial: en lugar de un modelo generalista, ofrece un especialista entrenado para citar con precisión artículos de normas brasileñas concretas, con métricas de evaluación publicadas por el autor sobre 60 preguntas fuera del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-8B (transformer decoder-only); v5 sobre Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) aplicado sobre las proyecciones lineales de Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, con LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, usando preguntas y respuestas generadas por artículo más la recuperación del texto de cada artículo por su número. La segunda etapa, de 1 época, introduce la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se llevó a cabo en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión 5 se entrenó con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, también en GPUs de Mangaba en Brasil. La búsqueda asociada utiliza el corpus `busca/corpus/` con artículos y embeddings bge-m3, junto con bge-reranker-v2-m3 de BAAI.

## Capacidades

- Generación de texto en portugués de Brasil con citación de artículo y norma.
- Respuesta condicionada a fragmentos recuperados (RAG): el modelo responde a partir de los trechos proporcionados.
- Especialización en derecho civil, procesal y del consumidor brasileño.
- Citación precisa de artículos y normas (CPC, CDC, Código Civil, Ley de Juizados Especiais).
- Modo de pensamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- No se declaran capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistencia a abogados en consultas sobre derecho civil y del consumidor: el modelo responde citando el artículo y la norma exactos a partir de fragmentos recuperados del corpus normativo, lo que reduce el riesgo de citas erróneas.
- Atención al cliente en departamentos jurídicos: gestión de consultas sobre derechos del consumidor (CDC) con respuestas fundamentadas en el texto vigente de la norma.
- Contencioso de masa: clasificación y redacción de respuestas iniciales en procesos repetitivos, apoyándose en la citación automática de artículos del CPC y del Código Civil.
- Generación de borradores de escritos con fundamentación normativa: el modelo produce texto en portugués de Brasil citando las normas aplicables, que el abogado revisa y completa.
- Sistemas RAG jurídicos internos: integración con el corpus `busca/corpus/` (embeddings bge-m3) para responder preguntas sobre legislación vigente en un pipeline de búsqueda más generación.
- Formación y consulta interna en juizados especiais: respuestas sobre el procedimiento de la Ley 9.099/1995 para equipos no juristas.
- Evaluación de citas normativas: verificación de que un texto cita correctamente el artículo y la norma, usando el modelo como comprobador con los fragmentos recuperados.

## Benchmarks y rendimiento

Evaluación del autor sobre 60 preguntas fuera del entrenamiento, con juez Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Jurídico 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 77% |
| Correcta y con el artículo exacto | 0% | 23% | 78% |
| Cita el artículo correcto | No disponible | 83% | 83% |
| Cita la norma correcta | 47% | 97% | 97% |
| Nota media de contenido (1–5) | 1,07 | 3,50 | 4,23 |

Evaluación de la versión 5 (mismas 60 preguntas, misma búsqueda, juez Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 de 5):

| Métrica | Base 9B + búsqueda | Mangaba Jurídico 8B + búsqueda | Mangaba Jurídico v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 62% | 75% | 83% |
| Cita el artículo correcto | 88% | 83% | 87% |

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,7 GB), pero requiere cargar el modelo base Qwen3-8B (o Qwen3.5-9B para la v5) en VRAM.
- El entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se recomienda una GPU con VRAM suficiente para el modelo base en la cuantización elegida.
- No se dispone de datos específicos de VRAM estimada para inferencia en la información proporcionada.
- Despliegue recomendado por el autor: `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules juridico=mangaba-ai/Mangaba-Juridico-8B`, con `chat_template_kwargs={"enable_thinking": false}`. Para la v5: `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules juridico=./v5`.
- No se declaran latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (respuesta correcta, 60 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Jurídico 8B + búsqueda | Adaptador LoRA sobre 8B | No disponible | 77% (v5: 83%) | Apache-2.0 | Hugging Face |
| Qwen3-8B + búsqueda | 8B | No disponible | 45% | Apache-2.0 | Hugging Face |
| Base 9B + búsqueda (v5) | 9B | No disponible | 62% | Apache-2.0 | No disponible |

No se dispone de datos de otros modelos especializados en legislación brasileña en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- El modelo no sustituye un parecer profesional.
- Solo soporta portugués de Brasil; no se declaran otros idiomas.
- La evaluación se realizó con un juez propio (Mangaba Titan 122B) y sobre 60 preguntas, una muestra pequeña.
- La propiedad intelectual del ajuste y los pesos resultantes es de Mangaba AI; la empresa está en constitución y la titularidad está registrada a nombre del fundador, Dheiver Santos.
- El modelo base Qwen/Qwen3-8B pertenece a sus autores y sigue su licencia Apache-2.0.
- No se declaran sesgos conocidos ni riesgos de alucinación específicos más allá de la dependencia del RAG.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Juridico-8B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Todos los modelos y bases: https://huggingface.co/mangaba-ai
