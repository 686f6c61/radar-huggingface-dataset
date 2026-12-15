# mangaba-ai/Mangaba-Juridico-8B

## Resumen

Mangaba Jurídico 8B es un adaptador LoRA sobre Qwen3-8B desarrollado por Mangaba AI, especializado en derecho brasileño (civil, procesal y del consumidor). Cubre el texto vigente de cuatro normas del Planalto: CPC (Lei 13.105/2015), CDC (Lei 8.078/1990), Código Civil (Lei 10.406/2002) y Lei dos Juizados Especiais (Lei 9.099/1995), colectado el 19/10/2026. El modelo responde en portugués de Brasil a partir de fragmentos recuperados por búsqueda, citando artículo y norma.

La propuesta es un pipeline RAG jurídico: el adaptador se entrenó específicamente para responder usando los fragmentos recuperados (dispositivo correcto mezclado con fragmentos similares) y citar la etiqueta exacta. El repositorio incluye el corpus de búsqueda con embeddings bge-m3 en `busca/corpus/`. La versión 5 (diciembre de 2026) se entrenó sobre una base de 9B y se distribuye en la carpeta `v5/`.

El modelo está sujeto a acceso restringido (gated): la descarga requiere registro con datos de contacto y aprobación del equipo de Mangaba AI. El tamaño del repo es de 0,7 GB y el pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA (PEFT); v5 sobre Qwen3.5-9B |
| Parametros totales | 8B (modelo base Qwen3-8B); 9B en v5 (Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugués de Brasil) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B (Apache-2.0). El entrenamiento se realizó en dos etapas: la etapa 1 aplicó LoRA con r=32 y α=64 en todas las proyecciones lineales durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número. La etapa 2 añadió 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), enseñando al modelo a responder a partir de los fragmentos y citar la etiqueta exacta.

La versión 5 se entrenó con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados, sobre GPUs de Mangaba en Brasil. El entrenamiento original empleó 2× NVIDIA L40S. La búsqueda se apoya en bge-m3 y bge-reranker-v2-m3 de BAAI.

## Capacidades

- Generación de texto en portugués de Brasil orientada a consultas jurídicas.
- Respuesta basada en fragmentos recuperados (RAG) con cita de artículo y norma.
- Cita del artículo exacto y de la norma correcta cuando el fragmento relevante está presente en la búsqueda.
- Integración con vLLM mediante `--enable-lora` y `--lora-modules`.
- Modo de pensamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo portugués (pt).

## Casos de uso

- Atención jurídica asistida en derecho del consumidor: el modelo responde consultas sobre CDC citando el artículo aplicable a partir de los fragmentos recuperados por bge-m3, lo que permite construir asistentes de primera línea para despachos.
- Contencioso de masa: con el corpus de CPC y CDC indexado, el adaptador genera respuestas homogéneas y citables para volumen alto de consultas repetitivas, reduciendo la variabilidad entre respuestas.
- Departamentos jurídicos internos: consultas sobre plazos y trámites procesales del CPC y de la Lei dos Juizados Especiais, con cita de norma para verificación posterior por un abogado.
- Sistemas RAG en producción: el adaptador está entrenado para trabajar con fragmentos recuperados y citar la etiqueta exacta, por lo que encaja en pipelines que ya dispongan de un retriever (bge-m3) y un reranker (bge-reranker-v2-m3).
- Evaluación y research: el repositorio incluye el corpus `busca/corpus/` con artículos y embeddings, útil para reproducir la evaluación de 60 preguntas fuera de entrenamiento.
- Formación y docencia jurídica: generación de explicaciones con cita de artículo para materiales de estudio sobre derecho civil y procesal brasileño.
- Clasificación y resumen de consultas: uso del modelo como componente de un flujo mayor para preprocesar consultas legales antes de derivarlas a un especialista.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del entrenamiento, con juiz Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Jurídico 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 77% |
| Correcta y con el artículo exacto | 0% | 23% | 78% |
| Cita el artículo correcto | no disponible | 83% | 83% |
| Cita la norma correcta | 47% | 97% | 97% |
| Nota media de contenido (1–5) | 1,07 | 3,50 | 4,23 |

Evaluación de la versión 5 (mismas 60 preguntas, misma búsqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 de 5):

| Métrica | Base 9B + búsqueda | Mangaba Jurídico 8B + búsqueda | Mangaba Jurídico v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 62% | 75% | 83% |
| Cita el artículo correcto | 88% | 83% | 87% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA ocupa 0,7 GB y se sirve junto al modelo base Qwen3-8B.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia con vLLM se requiere una GPU compatible con el modelo base Qwen3-8B.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules juridico=...`; descarga mediante `hf download mangaba-ai/Mangaba-Juridico-8B --include "v5/*" --local-dir .`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (respuesta correcta, con búsqueda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Jurídico 8B | 8B (LoRA sobre Qwen3-8B) | no disponible | 77% (v5: 83%) | apache-2.0 | gated (registro y aprobación) |
| Qwen3-8B base | 8B | no disponible | 45% | apache-2.0 | abierta |
| Qwen3.5-9B base | 9B | no disponible | 62% | apache-2.0 | abierta |

No se dispone de comparativas con otros adaptadores jurídicos en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del retriever.
- Las normas infralegales y la jurisprudencia no forman parte de la base de búsqueda.
- No sustituye un parecer profesional; el propio autor lo advierte.
- El acceso está restringido (gated): requiere registro con nombre, empresa, cargo, email, WhatsApp, país, uso pretendido y aceptación de condiciones; la aprobación la realiza el equipo de Mangaba AI.
- Los datos del registro se usan conforme a la LGPD (Lei 13.709/2018) para evaluar la solicitud y contactar sobre el uso del modelo.
- La titularidad del ajuste y los pesos está registrada a nombre del fundador (Dheiver Santos) hasta la constitución del CNPJ; el modelo base Qwen/Qwen3-8B mantiene su licencia apache-2.0.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el modelo cita artículos, pero la corrección depende de los fragmentos recuperados.
- Limitación de idioma: solo portugués (pt); no se reporta soporte para otros idiomas.
- Restricciones de licencia para uso comercial: la licencia declarada es apache-2.0, pero el acceso gated y las condiciones de registro pueden imponer restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Juridico-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
