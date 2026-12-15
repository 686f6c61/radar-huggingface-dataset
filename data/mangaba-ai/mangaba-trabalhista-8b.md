# mangaba-ai/Mangaba-Trabalhista-8B

## Resumen

Mangaba Trabalhista 8B es un adaptador LoRA en portugués brasileño especializado en derecho laboral brasileño, desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-8B (y en su versión v5 sobre Qwen3.5-9B). El modelo está orientado a profesionales de recursos humanos, departamento personal y abogados laborales, y responde citando artículo y norma a partir de fragmentos recuperados mediante búsqueda (RAG) sobre el texto vigente de la CLT, la Lei 6.019/1974 y la Lei do FGTS.

El adaptador se entrenó con preguntas acompañadas de fragmentos recuperados por búsqueda, de modo que aprende a responder a partir de los pasajes y a citar la etiqueta exacta del artículo. La evaluación publicada por el autor, con 60 preguntas fuera de entrenamiento y un juez externo (Mangaba Titan 122B), reporta una tasa de respuesta correcta del 78% en la versión inicial y del 90% en la v5, frente al 45% y 63% de los modelos base con la misma búsqueda.

Es relevante ahora porque muestra un patrón de adaptación vertical de bajo coste (LoRA sobre modelos abiertos de 8-9B) para dominios regulados, con acceso restringido mediante solicitud y licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B (v5 sobre Qwen3.5-9B) |
| Parametros totales | No disponible (adaptador de 0,6 GB; el modelo base Qwen3-8B tiene ~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B (v5 sobre Qwen3.5-9B). El entrenamiento de la versión inicial se dividió en dos etapas: la primera con LoRA r=32/α=64 en todas las proyecciones lineales, 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la segunda con 1 época adicional usando la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), para enseñar al modelo a responder a partir de los pasajes y citar la etiqueta exacta.

La versión v5 se entrenó con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, en GPUs de Mangaba en Brasil. El entrenamiento de la versión inicial se realizó en 2× NVIDIA L40S. La búsqueda asociada utiliza el corpus de artículos y embeddings bge-m3, con bge-reranker-v2-m3 de BAAI. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en portugués brasileño.
- Respuesta especializada en derecho laboral brasileño: CLT (Decreto-Lei 5.452/1943), Lei 6.019/1974 (trabajo temporal y tercerización) y Lei do FGTS (Lei 8.036/1990).
- Respuesta basada en recuperación (RAG): el modelo responde a partir de los fragmentos recuperados y cita el artículo y la norma.
- Citación de artículo y norma con etiqueta exacta.
- Capacidad de razonamiento y generación de código heredada del modelo base Qwen3-8B (no evaluada específicamente en la model card).
- No se documenta soporte de tool calling, function calling ni modo agente específico para este adaptador.
- No se documenta capacidad de visión, audio ni modo thinking específico; la model card indica usar `enable_thinking: false` en el chat template.

## Casos de uso

- Atención a profesionales de RRHH: el modelo responde consultas sobre derechos y obligaciones laborales citando el artículo de la CLT correspondiente, siempre que la búsqueda recupere el fragmento correcto.
- Asistencia a abogados laborales: apoyo en la localización y cita de normas (CLT, Lei 6.019/1974, Lei do FGTS) durante la preparación de escritos, con trazabilidad al artículo citado.
- Departamento personal: consultas sobre tercerización, trabajo temporal y FGTS, integradas en un pipeline RAG con el corpus `busca/corpus/` del repositorio.
- Sistemas de preguntas y respuestas sobre legislación laboral: construcción de un asistente RAG en portugués brasileño sobre el texto vigente de las normas cubiertas.
- Formación y enseñanza: material de apoyo para estudiantes de derecho laboral con respuestas citadas y verificables contra el texto legal.
- Evaluación de pipelines RAG: el adaptador sirve como referencia para medir el impacto del ajuste supervisado con fragmentos recuperados frente al modelo base con la misma búsqueda.
- Uso interno en empresas: consultas internas de cumplimiento laboral, sujetas a la solicitud de acceso y a la advertencia de que no sustituye un parecer profesional.

## Benchmarks y rendimiento

Evaluación de la versión inicial (60 preguntas fuera de entrenamiento; juez: Mangaba Titan 122B):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Trabalhista 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 78% |
| Correcta y con el artículo exacto | 0% | 40% | 80% |
| Cita el artículo correcto | 0% | 90% | 93% |
| Cita la norma correcta | 5% | 100% | 100% |
| Nota media de contenido (1-5) | 1,03 | 3,33 | 4,30 |

Evaluación de la versión v5 (mismas 60 preguntas fuera de entrenamiento, misma búsqueda, juez Mangaba Titan; respuesta correcta = nota de contenido 4 o 5):

| Métrica | Base 9B + búsqueda | Mangaba Trabalhista 8B + búsqueda | Mangaba Trabalhista v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 63% | 80% | 90% |
| Cita el artículo correcto | 97% | 93% | 95% |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en el repositorio; el modelo base Qwen3-8B (o Qwen3.5-9B en v5) requiere VRAM adicional según cuantización.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del modelo base.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se propone `vllm serve` con `--enable-lora --max-lora-rank 32`, lo que requiere una GPU compatible con vLLM.
- No se confirma si cabe en GPU de consumo (RTX 4090 y similares); no disponible.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules trabalhista=mangaba-ai/Mangaba-Trabalhista-8B`), con `chat_template_kwargs={"enable_thinking": false}`. Para la v5: `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules trabalhista=./v5`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Trabalhista 8B | LoRA sobre Qwen3-8B (~8B base) | No disponible | 78% respuesta correcta con búsqueda (v5: 90%) | Apache-2.0 | Acceso restringido con solicitud |
| Qwen3-8B (base) | ~8B | No disponible | 45% respuesta correcta con búsqueda (base 9B: 63%) | Apache-2.0 | Público |
| Qwen3.5-9B (base v5) | ~9B | No disponible | 63% respuesta correcta con búsqueda | Apache-2.0 | Público |

No se dispone de datos de otros modelos especializados en derecho laboral brasileño para comparar en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de búsqueda.
- El modelo no sustituye un parecer profesional; la propia model card lo advierte.
- El acceso está restringido: requiere registro (nombre, empresa, cargo, correo, WhatsApp, país, uso pretendido) y aprobación del equipo de Mangaba AI.
- El modelo está entrenado y evaluado únicamente en portugués brasileño; no se documenta soporte multilingüe.
- Las evaluaciones provienen del propio autor y usan un juez propio (Mangaba Titan 122B), con 60 preguntas; no hay evaluación independiente publicada.
- La titularidad del ajuste y los pesos corresponde a Mangaba AI (en constitución, registrada a nombre del fundador Dheiver Santos); el modelo base mantiene la licencia Apache-2.0 de sus autores.
- No se documentan sesgos conocidos ni tasas de alucinación fuera del conjunto de evaluación.
- El modelo base recomendado cambia entre versiones (Qwen3-8B para la versión raíz y Qwen3.5-9B para la v5), lo que exige atención al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-8B
- Model card base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Corpus de búsqueda y embeddings: carpeta `busca/corpus/` del repositorio (bge-m3 y bge-reranker-v2-m3 de BAAI)
