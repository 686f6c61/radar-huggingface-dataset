# mangaba-ai/Mangaba-Licitacoes-8B

## Resumen

Mangaba Licitações 8B es un adaptador LoRA en portugués de Brasil desarrollado por Mangaba AI sobre el modelo base Qwen3-8B (y, en su versión v5, sobre Qwen3.5-9B). Está especializado en legislación brasileña de licitaciones y contratos públicos: Lei 14.133/2021 (Nova Lei de Licitações), Lei das Estatais (13.303/2016), Lei de Concessões (8.987/1995) y Lei das PPPs (11.079/2004). El modelo responde en portugués citando artículo y norma a partir de fragmentos recuperados mediante búsqueda (RAG) sobre el texto vigente del Planalto.

El problema que resuelve es la consulta normativa precisa en el dominio de contratación pública brasileña, donde los modelos generalistas fallan al citar artículos exactos. La propuesta combina recuperación (bge-m3 y bge-reranker-v2-m3 de BAAI) con un adaptador LoRA entrenado para responder a partir de los fragmentos recuperados y citar la etiqueta exacta del artículo. La versión v5 (diciembre de 2026) incorpora ~4.000 ejemplos con fragmentos recuperados y mejora la tasa de respuesta correcta del 73% al 82% en la evaluación interna de 60 preguntas fuera de entrenamiento.

Es relevante ahora porque demuestra un patrón práctico de especialización vertical con LoRA sobre modelos abiertos de 8-9B, desplegable con vLLM y `--enable-lora`, con un coste de entrenamiento reducido (2× NVIDIA L40S) y licencia Apache-2.0 heredada del modelo base, aunque el acceso a los archivos está sujeto a solicitud aprobada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-8B; v5 sobre Qwen3.5-9B) |
| Parametros totales | ~8B en el modelo base (Qwen3-8B); ~9B en la base de v5 (Qwen3.5-9B); el adaptador LoRA es de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugués de Brasil (pt / pt-br) |
| Licencia | Apache-2.0 (heredada del modelo base; el ajuste se declara propiedad intelectual de Mangaba AI) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; librería `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) sobre Qwen3-8B, aplicado a las proyecciones de atención y MLP de la torre de lenguaje. El entrenamiento se realizó en dos etapas: la primera, 3 épocas con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por número; la segunda, 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), enseñando al modelo a responder a partir de los fragmentos y citar la etiqueta exacta. El cómputo se ejecutó en 2× NVIDIA L40S en servidores de Mangaba AI en Brasil.

La versión v5 (diciembre de 2026) se entrenó sobre Qwen3.5-9B con LoRA r=32/α=64 en atención y MLP, 2 épocas y ~4.000 ejemplos con fragmentos recuperados. El adaptador v5 se distribuye en la carpeta `v5/` del repositorio, mientras la versión anterior permanece en la raíz. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre pares pregunta-respuesta con contexto recuperado.

## Capacidades

- Generación de texto en portugués de Brasil con citación de artículo y norma.
- Respuesta fundamentada en fragmentos recuperados por búsqueda (RAG): el modelo está entrenado para responder a partir de los fragmentos y citar la etiqueta exacta.
- Cobertura normativa: Lei 14.133/2021, Lei 13.303/2016, Lei 8.987/1995 y Lei 11.079/2004 (texto vigente del Planalto, recogido el 19/10/2026).
- Modo conversacional (`pipeline_tag: text-generation`, tags `conversational`).
- Compatible con el modo thinking de Qwen3 mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think desactivables en despliegue).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Consulta normativa para pregoeiros y agentes de contratación: el modelo responde a preguntas sobre la Lei 14.133/2021 citando artículo y norma, con el pipeline RAG sobre `busca/corpus/` para recuperar los fragmentos relevantes antes de la generación.
- Asistencia a proveedores del gobierno: interpretación de requisitos de habilitación, prazos y criterios de adjudicación a partir del texto vigente, reduciendo el tiempo de búsqueda manual en el Planalto.
- Apoyo a abogados públicos: borradores de pareceres con referencia exacta al dispositivo legal, usando la métrica de citación correcta del artículo (88% en v5) como indicador de fiabilidad.
- Sistemas de preguntas y respuestas sobre concesiones y PPPs: consultas sobre la Lei 8.987/1995 y la Lei 11.079/2004 en portugués, con recuperación previa de fragmentos.
- Formación y enseñanza: material de estudio interactivo para opositores y equipos de contratación, con respuestas citadas y verificables contra el texto legal.
- Integración en pipelines internos de compliance: verificación de cláusulas contractuales contra la normativa, desplegando el adaptador con vLLM (`--enable-lora --max-lora-rank 32`) junto al modelo base.
- Evaluación comparativa de RAG jurídico: el modelo sirve como referencia para medir el efecto de la recuperación (52% con búsqueda en Qwen3-8B frente al 73% del adaptador en la versión anterior).

## Benchmarks y rendimiento

Evaluación interna sobre 60 preguntas fuera de entrenamiento, con juez Mangaba Titan 122B y la misma búsqueda en todas las configuraciones.

Versión anterior (raíz del repositorio):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Licitações 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 52% | 73% |
| Correcta y con el artículo exacto | 0% | 35% | 72% |
| Cita el artículo correcto | 7% | 92% | 87% |
| Cita la norma correcta | 35% | 97% | 95% |
| Nota media de contenido (1-5) | 1,07 | 3,53 | 4,13 |

Versión v5 (diciembre de 2026, base Qwen3.5-9B; respuesta correcta = nota de contenido 4 o 5 de 5):

| Métrica | Base 9B + búsqueda | Mangaba Licitações 8B + búsqueda | Mangaba Licitações v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 57% | 73% | 82% |
| Cita el artículo correcto | 95% | 87% | 88% |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,6 GB en el repositorio; la VRAM real la determina el modelo base (Qwen3-8B o Qwen3.5-9B).
- Inferencia con el modelo base en precisión completa (BF16): ~16-18 GB de VRAM para 8-9B; cuantizado en 4 bits, ~5-6 GB.
- GPU recomendadas: NVIDIA L40S (usadas en el entrenamiento), A100, H100 para producción; en consumer, una RTX 4090 (24 GB) puede alojar el modelo base en BF16 o cuantizado.
- Despliegue documentado: `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules licitacoes=mangaba-ai/Mangaba-Licitacoes-8B` con `chat_template_kwargs={"enable_thinking": false}`. Para v5: `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules licitacoes=./v5`.
- Descarga de v5: `hf download mangaba-ai/Mangaba-Licitacoes-8B --include "v5/*" --local-dir .`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Licitações 8B | LoRA sobre Qwen3-8B (~8B) | no disponible | 73% respuesta correcta; 82% en v5 | Apache-2.0 (acceso con aprobación) | Hugging Face, gated |
| Qwen3-8B + búsqueda | ~8B | no disponible | 52% respuesta correcta | Apache-2.0 | Hugging Face, abierto |
| Qwen3.5-9B + búsqueda (base de v5) | ~9B | no disponible | 57% respuesta correcta | Apache-2.0 | Hugging Face, abierto |
| Mangaba Licitações 8B v5 | LoRA sobre Qwen3.5-9B (~9B) | no disponible | 82% respuesta correcta | Apache-2.0 (acceso con aprobación) | Hugging Face, gated |

No se dispone de comparativas con otros modelos especializados en legislación brasileña de licitaciones en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho según el propio autor; el modelo depende críticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- El modelo no sustituye un parecer profesional; el autor exige aceptar esta condición en el formulario de acceso.
- El acceso a los archivos está restringido (gated): requiere registro con nombre, empresa, cargo, correo, WhatsApp, país y uso pretendido, aprobado por Mangaba AI.
- La licencia Apache-2.0 proviene del modelo base, pero el card declara el ajuste y los pesos resultantes como propiedad intelectual de Mangaba AI (titularidad provisional en nombre del fundador, Dheiver Santos, hasta la constitución del CNPJ); conviene revisar las condiciones de uso comercial.
- Solo soporta portugués de Brasil; no hay datos sobre otros idiomas.
- No se documentan sesgos específicos ni tasas de alucinación fuera de la evaluación interna de 60 preguntas.
- La evaluación se realizó con un juez propio (Mangaba Titan 122B) sobre una muestra pequeña (60 preguntas), lo que limita la generalización de las cifras.
- El repositorio mezcla dos versiones (raíz y `v5/`) con modelos base distintos (Qwen3-8B y Qwen3.5-9B); hay que seleccionar la carpeta correcta en el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Licitacoes-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
