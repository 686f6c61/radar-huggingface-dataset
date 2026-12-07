# mangaba-ai/Mangaba-Saude-Suplementar-8B

## Resumen

Mangaba Saúde Suplementar 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-8B, especializado en legislación brasileña de salud suplementaria. El modelo responde en portugués de Brasil sobre planes de salud, ANS (Agencia Nacional de Saúde Suplementar), contratualización con prestadores, rol de procedimientos y SUS, citando el artículo y la norma exacta a partir de fragmentos recuperados mediante búsqueda. Está pensado para operadoras de planes de salud, hospitales, auditores de cuentas médicas y equipos de facturación.

La relevancia del modelo reside en su enfoque RAG (retrieval-augmented generation) combinado con ajuste fino en dos etapas: no pretende memorizar la legislación, sino aprender a responder citando correctamente los fragmentos recuperados de un corpus de normas vigentes. El adaptador ocupa solo 0,4 GB y se aplica sobre Qwen3-8B (8 mil millones de parámetros, licencia Apache-2.0), lo que permite desplegarlo con vLLM sobre GPU de consumo profesional.

El acceso a los pesos está restringido mediante un formulario de registro (gated model) gestionado por Mangaba AI, con campos sobre uso previsto, empresa y consentimiento LGPD. La evaluación reportada por el autor se realizó sobre 60 preguntas fuera del conjunto de entrenamiento, con un juez automático (Mangaba Titan 122B).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3-8B |
| Parámetros totales | 8B (modelo base Qwen3-8B); adaptador LoRA de rango 32 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen3) |
| Idiomas soportados | portugués de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con rango r=32 y alpha=64 aplicado sobre todas las proyecciones lineales del transformer Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, durante 3 épocas, con pares de pregunta y respuesta generados por artículo y recuperación del texto de cada artículo por su número; la segunda, durante 1 época, con la pregunta acompañada de fragmentos recuperados (mezclando el fragmento correcto con fragmentos similares) para enseñar al modelo a responder a partir de los fragmentos y citar la etiqueta exacta del artículo. El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba AI en Brasil.

Las normas cubiertas son el texto vigente del Planalto (recopilado el 19 de octubre de 2026): Lei dos Planos de Saúde (Lei 9.656/1998), Lei da ANS (Lei 9.961/2000), Lei 13.003/2014 (contratualización) y Lei Orgânica da Saúde (Lei 8.080/1990). El sistema de búsqueda asociado usa el corpus `busca/corpus/` con artículos y embeddings bge-m3, más bge-reranker-v2-m3 (BAAI) para el reordenamiento. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en portugués de Brasil especializada en salud suplementaria.
- Respuesta con citación de artículo y norma exacta a partir de fragmentos recuperados (RAG).
- Razonamiento sobre legislación: planes de salud, ANS, contratualización, rol de procedimientos y SUS.
- Integración con pipelines de búsqueda vectorial (bge-m3) y reordenamiento (bge-reranker-v2-m3).
- Soporte de despliegue como módulo LoRA en vLLM (`--enable-lora --max-lora-rank 32`).
- Modo de pensamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del portugués.

## Casos de uso

- Auditoría de cuentas médicas: el modelo puede revisar glosas y facturación contrastando cada ítem con el artículo de la Lei 9.656/1998 o el rol de procedimientos, citando la norma exacta recuperada por búsqueda.
- Atención a operadoras de planes de salud: resolución de consultas internas sobre cobertura, plazos y obligaciones regulatorias, con respuesta trazable al artículo vigente.
- Contratualización con prestadores: apoyo en la redacción y revisión de cláusulas contractuales conforme a la Lei 13.003/2014, recuperando los fragmentos aplicables del corpus.
- Formación y capacitación de equipos de facturación: generación de explicaciones didácticas sobre por qué un procedimiento está cubierto o no, citando la norma.
- Asistencia a equipos jurídicos: primer borrador de memorandos internos sobre salud suplementaria, siempre con revisión humana, dado que no sustituye un dictamen profesional.
- Integración en asistentes RAG de producción: desplegado con vLLM como módulo LoRA sobre Qwen3-8B, sirviendo respuestas citadas a partir del corpus `busca/corpus/` con reranking bge.
- Investigación académica sobre normativa sanitaria brasileña: extracción de referencias cruzadas entre las cuatro leyes cubiertas.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento; juez: Mangaba Titan 122B.

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 53% | 67% |
| Correcta y con el artículo exacto | 0% | 43% | 60% |
| Cita el artículo correcto | 8% | 87% | 87% |
| Cita la norma correcta | 63% | 100% | 98% |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,03 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; requiere cargar además el modelo base Qwen3-8B (aproximadamente 16 GB en fp16, 8-10 GB en cuantización de 8 bits, 5-6 GB en 4 bits).
- GPU recomendadas para el despliegue con vLLM: NVIDIA L40S (usada en el entrenamiento), A100, H100; también viable en RTX 4090 (24 GB) en fp16 con contexto moderado.
- Cabe en GPU de consumo: RTX 4090, RTX 3090 (24 GB) y, con cuantización, en GPUs de 12-16 GB.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules saude=mangaba-ai/Mangaba-Saude-Suplementar-8B`; requiere el corpus de búsqueda `busca/corpus/` con embeddings bge-m3 y reranker bge-reranker-v2-m3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Acceso |
|---|---|---|---|---|---|
| Mangaba Saúde Suplementar 8B | 8B (LoRA sobre Qwen3-8B) | no disponible | Legislación de salud suplementaria brasileña + RAG | Apache-2.0 | Gated (formulario) |
| Qwen3-8B (base) | 8B | no disponible | Propósito general | Apache-2.0 | Abierto |
| Qwen3-8B + búsqueda (sin ajuste) | 8B | no disponible | RAG genérico sobre el mismo corpus | Apache-2.0 | Abierto |

La comparación con otros adaptadores especializados en legislación sanitaria brasileña no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del corpus y del reranker.
- Las normas infralegales y la jurisprudencia no forman parte de la base; solo cubre las cuatro leyes indicadas.
- No sustituye un dictamen profesional; el propio autor lo advierte.
- Solo responde en portugués de Brasil; no se documenta soporte multilingüe.
- El acceso está restringido mediante formulario (gated) y requiere aceptar el tratamiento de datos conforme a la LGPD.
- Riesgo de alucinación en citas si el fragmento recuperado no es el adecuado o si el artículo ha sido modificado tras la recopilación (19/10/2026).
- Sesgos conocidos: no documentados en la información disponible.
- La titularidad del ajuste está registrada a nombre del fundador (Dheiver Santos) hasta la constitución de la empresa; conviene verificar la cesión antes de un uso comercial a gran escala.
- El modelo base Qwen3-8B mantiene su licencia Apache-2.0, pero el adaptador y los pesos resultantes se declaran propiedad intelectual de Mangaba AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Saude-Suplementar-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
