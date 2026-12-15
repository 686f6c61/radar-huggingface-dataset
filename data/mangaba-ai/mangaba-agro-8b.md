# mangaba-ai/Mangaba-Agro-8B

## Resumen

Mangaba Agro 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B (y, en su version v5, sobre Qwen3.5-9B), especializado en derecho agrario y ambiental brasileno. El modelo responde en portugues de Brasil a preguntas sobre legislacion agropecuaria, citando el articulo y la norma exactos, y esta disenado para funcionar en un pipeline RAG que recupera los fragmentos normativos antes de la generacion.

El adaptador cubre seis normas del Planalto (Codigo Forestal, Politica Agricola, Credito Rural, CPR, Ley do Agro y Ley de Agrotoxicos) y se entrena en dos etapas: primero con preguntas y respuestas generadas por articulo, y despues con preguntas acompanadas de fragmentos recuperados por busqueda, ensenando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. La version v5 (diciembre de 2026) mejora la tasa de respuesta correcta del 78% al 85% en la evaluacion interna de 60 preguntas fuera de entrenamiento.

Su relevancia radica en que demuestra un caso de uso vertical muy concreto: adaptar un modelo generalista de 8-9B a un dominio regulatorio con LoRA de rango 32 y un corpus de ~4.000 ejemplos, obteniendo mejoras sustanciales en exactitud de citas normativas frente al modelo base con la misma busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3-8B; v5 sobre Qwen3.5-9B) |
| Parametros totales | ~8B en el modelo base Qwen3-8B; ~9B en la base de la v5 (el adaptador LoRA anade un porcentaje pequeno no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=64) aplicado sobre las proyecciones lineales del modelo base. En la version original se entrenaron todas las proyecciones lineales durante 3 epocas en una primera etapa (preguntas y respuestas generadas por articulo, con recuperacion del texto de cada articulo por su numero), seguida de 1 epoca adicional en una segunda etapa con la pregunta acompanada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), ensenando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se realizo en 2x NVIDIA L40S en servidores de Mangaba AI en Brasil.

La version v5 (diciembre de 2026) se entrena sobre una base de 9B (Qwen3.5-9B) con LoRA r=32/alpha=64 en las proyecciones de atencion y MLP de la torre de lenguaje, 2 epocas y aproximadamente 4.000 ejemplos con fragmentos recuperados. La inferencia se recomienda con `enable_thinking` desactivado via `chat_template_kwargs`. El pipeline RAG asociado utiliza embeddings bge-m3 y reranker bge-reranker-v2-m3 de BAAI sobre un corpus de articulos y embeddings incluido en `busca/corpus/`.

## Capacidades

- Generacion de texto en portugues de Brasil orientada a consultas sobre legislacion agraria y ambiental.
- Respuesta fundamentada en fragmentos recuperados (RAG), con citacion del articulo y la norma exactos.
- Razonamiento sobre texto normativo: identificacion del dispositivo aplicable, interpretacion del articulo y sintesis de la respuesta.
- Capacidad conversacional multi-turno (pipeline `text-generation` con tag `conversational`).
- Integracion con pipelines de recuperacion (bge-m3 + bge-reranker-v2-m3) para grounding de respuestas.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistencia a productores rurales: el modelo responde consultas sobre obligaciones del Codigo Forestal o requisitos de credito rural citando el articulo exacto, siempre que el pipeline RAG recupere el fragmento correspondiente.
- Soporte a cooperativas agrarias: atencion de dudas recurrentes sobre Politica Agricola y Ley do Agro en portugues de Brasil, con trazabilidad de la norma citada para revision interna.
- Herramienta para agronomos: consulta rapida de dispositivos sobre agrotoxicos (Ley 14.785/2023) y CPR (Ley 8.929/1994) durante la elaboracion de informes tecnicos.
- Analisis de credito rural en bancos: apoyo a analistas en la verificacion de requisitos legales de operaciones de credito rural, con citas verificables del articulo aplicable.
- Formacion y ensenanza: material de apoyo para cursos de derecho agrario, ya que el modelo cita norma y articulo y permite contrastar la respuesta con el texto vigente.
- Integracion en pipelines RAG documentales: como generador final en un sistema que indexa normativa del Planalto y recupera fragmentos con bge-m3 antes de la generacion.
- Evaluacion de cumplimiento normativo: borradores de respuestas fundamentadas que un profesional revisa antes de emitir un parecer, reduciendo el tiempo de busqueda en el texto legal.

## Benchmarks y rendimiento

Evaluacion interna de 60 preguntas fuera de entrenamiento, con juiz Mangaba Titan 122B. En la version original (base Qwen3-8B):

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Agro 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 77% |
| Correcta y con el articulo exacto | 0% | 35% | 73% |
| Cita el articulo correcto | 5% | 85% | 80% |
| Cita la norma correcta | 28% | 100% | 97% |
| Nota media de contenido (1-5) | 1,03 | 3,50 | 4,27 |

Evaluacion de la version v5 (mismas 60 preguntas, misma busqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 de 5):

| Metrica | Base 9B + busqueda | Mangaba Agro 8B + busqueda | Mangaba Agro v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 53% | 78% | 85% |
| Cita el articulo correcto | 90% | 80% | 82% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre Qwen3-8B (o Qwen3.5-9B en v5), los requisitos son los del modelo base mas el adaptador, que ocupa ~0,6 GB en el repositorio.
- GPU recomendadas: el autor entreno en 2x NVIDIA L40S; para inferencia se indica despliegue con vLLM en GPU.
- Cabe en GPU consumer: no se especifica; un modelo de 8-9B en cuantizacion reducida puede caber en GPUs consumer de gama alta, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules agro=...`; descarga del adaptador con `hf download mangaba-ai/Mangaba-Agro-8B --include "v5/*" --local-dir .`. El pipeline RAG requiere ademas bge-m3 y bge-reranker-v2-m3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Agro 8B (v5) | ~9B base + LoRA | no disponible | 85% respuesta correcta con busqueda (evaluacion interna) | apache-2.0 | Hugging Face con acceso restringido (gated) |
| Qwen3-8B + busqueda | ~8B | no disponible | 50% respuesta correcta con busqueda (evaluacion interna) | apache-2.0 | Publico en Hugging Face |
| Qwen3.5-9B + busqueda | ~9B | no disponible | 53% respuesta correcta con busqueda (evaluacion interna) | apache-2.0 | Publico en Hugging Face |

No se dispone de comparativas con otros modelos especializados en legislacion agraria brasilena en la informacion proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la busqueda, la calidad cae mucho: el modelo depende criticamente del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un parecer profesional; el propio autor lo advierte en la model card.
- Acceso restringido (gated): requiere registro con datos personales (nombre, empresa, cargo, email, WhatsApp, pais, uso pretendido) y aprobacion manual de Mangaba AI.
- Licencia apache-2.0 en el modelo base y el adaptador, pero la model card declara propiedad intelectual de Mangaba AI sobre el ajuste y los pesos resultantes; conviene revisar las condiciones antes de uso comercial.
- El modelo solo soporta portugues de Brasil; no hay soporte multilingue documentado.
- La evaluacion se basa en 60 preguntas y un juiz automatico (Mangaba Titan 122B), sin validacion humana independiente documentada.
- La titularidad del modelo esta registrada a nombre del fundador hasta la constitucion del CNPJ de Mangaba AI, lo que puede afectar a la seguridad juridica de licencias en produccion.
- La version v5 requiere Qwen3.5-9B como base, distinto del Qwen3-8B de la version raiz; hay que seleccionar la carpeta correcta (`v5/`) y el modelo base correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agro-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Repositorio de embeddings bge-m3 (BAAI): no disponible en la informacion proporcionada
- Repositorio de reranker bge-reranker-v2-m3 (BAAI): no disponible en la informacion proporcionada
