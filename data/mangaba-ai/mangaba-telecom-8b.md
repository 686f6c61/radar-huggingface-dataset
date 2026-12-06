# mangaba-ai/Mangaba-Telecom-8B

## Resumen

Mangaba Telecom 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B, orientado a responder consultas sobre legislación brasileña de telecomunicaciones. El modelo cubre cinco normas concretas: la Lei Geral de Telecomunicações (LGT, Lei 9.472/1997), el Marco Civil da Internet (Lei 12.965/2014), la LGPD (Lei 13.709/2018), la Lei das Antenas (Lei 13.116/2015) y el FUST (Lei 9.998/2000), a partir del texto vigente publicado por el Planalto y recogido el 19 de octubre de 2026.

El adaptador está pensado para operar en un pipeline RAG: el sistema recupera los fragmentos normativos relevantes mediante bge-m3 y bge-reranker-v2-m3, y el modelo genera la respuesta citando el artículo y la norma exactos. No es un modelo autónomo de conocimiento legal, sino un componente de respuesta anclado a los fragmentos recuperados. Responde únicamente en portugués de Brasil.

La relevancia actual reside en su enfoque verticalizado: en lugar de un modelo generalista, Mangaba AI ha entrenado un adaptador de rango 32 sobre todas las proyecciones lineales de Qwen3-8B con dos etapas de ajuste, la segunda diseñada explícitamente para que el modelo distinga el dispositivo correcto entre fragmentos parecidos. El acceso está restringido mediante un formulario de registro con campos de empresa, cargo, uso pretendido y consentimiento LGPD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (el adaptador LoRA se distribuye como pesos PEFT; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues de Brasil (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones lineales de Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, tres épocas con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la segunda, una época con la pregunta acompañada de fragmentos recuperados, mezclando el dispositivo correcto con fragmentos parecidos, con el objetivo de enseñar al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El cómputo se llevó a cabo en dos NVIDIA L40S en servidores de Mangaba AI en Brasil.

La innovación técnica principal es el diseño de la segunda etapa de entrenamiento: al exponer al modelo a fragmentos distractores similares al dispositivo correcto, se busca reducir la confusión entre artículos próximos y forzar la citación precisa. El pipeline de recuperación asociado utiliza bge-m3 para embeddings y bge-reranker-v2-m3 para reordenación, ambos de BAAI. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las cinco normas citadas.

## Capacidades

- Generación de texto en portugués de Brasil sobre legislación de telecomunicaciones.
- Respuesta anclada a fragmentos recuperados (RAG), citando artículo y norma exactos.
- Citación precisa: según la evaluación del autor, cita el artículo correcto en el 93% de los casos y la norma correcta en el 97%.
- Distinción entre dispositivos legales similares gracias a la segunda etapa de entrenamiento.
- Integración con vLLM mediante `--enable-lora` y `--max-lora-rank 32`.
- Modo sin thinking: la model card recomienda `chat_template_kwargs={"enable_thinking": false}`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Atención al cliente de proveedores de internet (ISP): el modelo responde consultas de usuarios sobre derechos y obligaciones derivados del Marco Civil y la LGT, citando el artículo aplicable a partir de los fragmentos recuperados por el pipeline RAG.
- Soporte al equipo jurídico de telecom: resolución de dudas internas sobre la Lei das Antenas y el FUST, con referencia exacta a la norma y el artículo para su posterior verificación por un profesional.
- Centro de operaciones de red (NOC): consulta rápida de obligaciones regulatorias y plazos establecidos en la LGT durante incidencias operativas.
- Formación interna: generación de material de estudio y preguntas de evaluación sobre las cinco normas cubiertas, con respuestas citadas que permiten verificar la fuente.
- Cumplimiento normativo y privacidad: consultas sobre obligaciones de la LGPD aplicadas al sector de telecomunicaciones, con recuperación del artículo correspondiente.
- Asistencia en la redacción de comunicaciones regulatorias: borradores de respuestas a requerimientos de la Anatel fundamentados en el texto vigente de las normas.
- Base para un chatbot de portal público: integración en un asistente web que recupera fragmentos del corpus y genera respuestas citadas, con la salvedad de que no sustituye un dictamen profesional.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento, con un juez denominado Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Telecom 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 78% |
| Correcta y con el artículo exacto | 0% | 35% | 75% |
| Cita el artículo correcto | 2% | 87% | 93% |
| Cita la norma correcta | 18% | 95% | 97% |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio; requiere cargar el modelo base Qwen3-8B completo para la inferencia.
- VRAM estimada: no disponible de forma explícita; para un modelo de 8B en FP16 se necesitan aproximadamente 16 GB de pesos, más overhead de KV cache y del adaptador.
- GPU recomendadas: el autor entrenó con 2× NVIDIA L40S; para inferencia, GPU con al menos 24 GB de VRAM (RTX 4090, L40S, A100) para FP16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en FP16 y en GPUs de 12–16 GB con cuantización, aunque no se documentan cuantizaciones publicadas.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules telecom=mangaba-ai/Mangaba-Telecom-8B`, con `chat_template_kwargs={"enable_thinking": false}`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Telecom 8B | LoRA sobre Qwen3-8B | No disponible | Legislación telecom brasileña + RAG | Apache-2.0 | Acceso restringido por formulario |
| Qwen3-8B (base) | 8B | No disponible en la informacion | Propósito general | Apache-2.0 | Abierto en Hugging Face |
| Qwen3-8B + RAG sin ajuste | 8B | No disponible en la informacion | Legislación telecom vía recuperación | Apache-2.0 | Abierto en Hugging Face |

La comparación directa con otros adaptadores legales brasileños no está disponible en la información proporcionada. La referencia más cercana es el propio Qwen3-8B con búsqueda, que el autor evalúa como línea base y sobre el que el adaptador mejora en todas las métricas reportadas.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho, según advierte el propio autor.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un dictamen profesional; la model card lo indica expresamente.
- Solo responde en portugués de Brasil; no se documenta soporte multilingüe.
- El acceso está restringido: requiere registro con nombre, empresa, cargo, correo, WhatsApp, país, uso pretendido y consentimiento de tratamiento de datos conforme a la LGPD.
- El corpus se recogió el 19 de octubre de 2026; cambios normativos posteriores no están cubiertos.
- La evaluación se basa en 60 preguntas y un juez propio (Mangaba Titan 122B), sin validación externa independiente.
- Riesgo de alucinación no cuantificado fuera del conjunto evaluado; la citación correcta no garantiza que la interpretación sea jurídicamente válida.
- La titularidad del ajuste está registrada a nombre del fundador hasta la constitución del CNPJ de Mangaba AI, según la model card.
- No se documentan sesgos específicos ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Telecom-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
