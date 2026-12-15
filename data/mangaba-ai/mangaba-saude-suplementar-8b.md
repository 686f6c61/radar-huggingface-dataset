# mangaba-ai/Mangaba-Saude-Suplementar-8B

## Resumen

Mangaba Saúde Suplementar 8B es un adaptador LoRA sobre Qwen3-8B desarrollado por Mangaba AI (Brasil) y especializado en legislación brasileña de salud suplementaria: planes de salud, ANS, contratualización con prestadores, rol de procedimientos y SUS. El modelo está diseñado para responder en portugués de Brasil a partir de fragmentos recuperados mediante RAG, citando el artículo y la norma exactos. La versión v5, publicada en diciembre de 2026, se entrena sobre una base de 9B (Qwen3.5-9B) y con preguntas acompañadas de fragmentos recuperados por búsqueda.

El adaptador cubre el texto vigente de la Lei 9.656/1998 (planes de salud), Lei 9.961/2000 (ANS), Lei 13.003/2014 (contratualización) y Lei 8.080/1990 (Lei Orgánica da Saúde), recopilado del Planalto el 19/10/2026. Su relevancia radica en que combina un modelo base de propósito general con un ajuste específico de dominio y una base de búsqueda (bge-m3 + bge-reranker-v2-m3), lo que permite que operadoras, hospitales y auditores obtengan respuestas con cita normativa verificable.

El repositorio tiene un tamaño de 0,6 GB (solo pesos del adaptador LoRA, no el modelo base completo), está bajo licencia Apache-2.0 y requiere registro previo (gated) para acceder a los archivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B / Qwen3.5-9B en v5) con adaptador LoRA |
| Parámetros totales | No disponible (adaptador LoRA sobre base de 8B; v5 sobre base de 9B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen3-8B, con rango r=32 y alpha=64 aplicado a las proyecciones de atención y MLP de la torre de lenguaje. El entrenamiento se realizó en dos etapas: la primera, con LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, usando preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la segunda, durante 1 época, con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y citar la etiqueta exacta.

El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil. La versión v5 se entrenó con ~4.000 ejemplos con fragmentos recuperados, 2 épocas, LoRA r=32/α=64 en atención y MLP. La base de búsqueda usa embeddings bge-m3 y reranker bge-reranker-v2-m3 de BAAI. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en portugués de Brasil especializada en legislación de salud suplementaria.
- Respuesta basada en fragmentos recuperados por RAG, citando artículo y norma.
- Cita del artículo exacto y de la norma correcta (según la evaluación del autor).
- Integración con búsqueda vectorial (bge-m3) y reranking (bge-reranker-v2-m3).
- Modo thinking desactivable mediante `chat_template_kwargs={"enable_thinking": false}`.
- No se mencionan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Atención al cliente en operadoras de planes de salud: el modelo puede responder consultas sobre cobertura, plazos y obligaciones normativas citando el artículo de la Lei 9.656/1998 o la Lei 9.961/2000, siempre que la búsqueda recupere el fragmento correcto.
- Auditoría de cuentas médicas: apoyo a auditores para verificar si un procedimiento está cubierto según el rol de procedimientos de la ANS, con cita normativa que respalda la decisión.
- Facturación hospitalaria: consulta de reglas de contratualización (Lei 13.003/2014) para validar glosas y requisitos contractuales con prestadores.
- Asistencia jurídica interna: redacción de borradores de respuestas a notificaciones o recursos administrativos ante la ANS, con referencia al artículo aplicable.
- Formación de equipos: explicación de conceptos normativos (SUS, rol, contratualización) a personal administrativo y comercial, con respaldo textual.
- Sistemas de RAG en producción: integración en pipelines de recuperación aumentada donde el modelo actúa como generador final que cita la fuente, reduciendo alucinaciones cuando la búsqueda funciona correctamente.
- Análisis de cumplimiento: verificación de que políticas internas de una operadora se alinean con la legislación vigente, citando los artículos relevantes.

## Benchmarks y rendimiento

Evaluación del autor con 60 preguntas fuera del entrenamiento, juez Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 53% | 67% |
| Correcta y con el artículo exacto | 0% | 43% | 60% |
| Cita el artículo correcto | 8% | 87% | 87% |
| Cita la norma correcta | 63% | 100% | 98% |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,03 |

Evaluación de la versión v5 (mismas 60 preguntas, misma búsqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5):

| Métrica | Base 9B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda | Mangaba Saúde Suplementar v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 58% | 60% | 78% |
| Cita el artículo correcto | 90% | 87% | 85% |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre Qwen3-8B (o Qwen3.5-9B en v5), los requisitos de VRAM dependen del modelo base y de la cuantización elegida, no del adaptador (0,6 GB).
- GPU recomendadas: el autor entrenó en 2× NVIDIA L40S. Para inferencia se indica despliegue con vLLM sobre GPU, sin especificar modelo concreto de GPU.
- GPU de consumo: no se especifica compatibilidad con GPU de consumo en la información disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules saude=...` y `chat_template_kwargs={"enable_thinking": false}`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es frente al modelo base Qwen3-8B (sin ajuste) y a la base 9B (v5), recogida en la sección de benchmarks. No se han identificado alternativas especializadas en legislación brasileña de salud suplementaria en la información disponible.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho (según el propio autor).
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- El modelo no sustituye un parecer profesional; su uso debe acompañarse de revisión humana.
- Repositorio con acceso restringido (gated): requiere registro y aprobación del equipo de Mangaba AI.
- Idioma limitado a portugués; no se declara soporte multilingüe.
- Riesgo de alucinación cuando la búsqueda no recupera el dispositivo correcto; la evaluación muestra que la cita del artículo correcto es del 85–87%, no del 100%.
- La propiedad intelectual del ajuste y los pesos es de Mangaba AI, aunque la licencia declarada es Apache-2.0; conviene verificar las condiciones de uso comercial del adaptador.
- La licencia Apache-2.0 del modelo base Qwen3-8B corresponde a sus autores originales.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Saude-Suplementar-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
