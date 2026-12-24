# mangaba-ai/Mangaba-Saude-Suplementar-8B

## Resumen

Mangaba-Saude-Suplementar-8B es un adaptador LoRA de la empresa brasileña Mangaba AI especializado en legislación de salud suplementaria de Brasil: planes de salud, ANS, contratación con prestadores, rol de procedimientos y SUS. Se construye sobre Qwen/Qwen3-8B (y una versión v5 sobre Qwen3.5-9B) y está diseñado para funcionar en un pipeline de generación aumentada por recuperación (RAG): el modelo responde en portugués de Brasil a partir de fragmentos normativos recuperados, citando el artículo y la norma exactos.

El modelo resuelve un problema concreto del sector: operadoras de planes de salud, hospitales y auditores de facturación médica necesitan respuestas trazables sobre normativa vigente, no respuestas genéricas. Para ello, el adaptador se entrenó específicamente para leer fragmentos recuperados y citar la etiqueta exacta del artículo, lo que mejora la precisión de la cita frente al modelo base con la misma búsqueda (87 % de citas correctas frente a 8 % sin búsqueda en el modelo base).

Es relevante ahora porque muestra un patrón de especialización sectorial de bajo coste (un adaptador LoRA de 0,6 GB sobre una base abierta Apache-2.0) que se puede desplegar on-premises con vLLM y una base de búsqueda local, sin depender de APIs externas. La versión v5 (diciembre de 2026) eleva la tasa de respuesta correcta del 60 % al 78 % sobre la misma evaluación de 60 preguntas fuera de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-8B; v5 sobre Qwen/Qwen3.5-9B) |
| Parámetros totales | No disponible (el adaptador LoRA se distribuye como pesos PEFT; el tamaño del repo es 0,6 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de la base Qwen3-8B; no se especifica en la model card) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués de Brasil (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) aplicado sobre las proyecciones lineales de la torre de lenguaje de Qwen3-8B. En la versión v5, el adaptador se entrena sobre Qwen3.5-9B con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje.

El entrenamiento se realizó en dos etapas sobre 2× NVIDIA L40S en servidores de Mangaba en Brasil. La etapa 1 consistió en 3 épocas de LoRA sobre pares pregunta-respuesta generados por artículo, con recuperación del texto de cada artículo por su número. La etapa 2 fue 1 época con la pregunta acompañada de fragmentos recuperados (mezclando el dispositivo correcto con fragmentos parecidos), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. La v5 se entrenó con 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados.

La base de búsqueda asociada (`busca/corpus/`) contiene artículos y embeddings bge-m3, con reranker bge-reranker-v2-m3 (BAAI), y cubre el texto vigente del Planalto recogido el 19/10/2026: Lei 9.656/1998 (planes de salud), Lei 9.961/2000 (ANS), Lei 13.003/2014 (contratación) y Lei 8.080/1990 (Ley Orgánica de la Salud).

## Capacidades

- Generación de texto en portugués de Brasil con enfoque en legislación de salud suplementaria.
- Respuesta aumentada por recuperación (RAG): el modelo está entrenado para responder a partir de fragmentos recuperados y citar la norma y el artículo.
- Citación explícita de artículo y norma (etiqueta exacta) en las respuestas.
- Razonamiento sobre normativa: interpretación de disposiciones legales a partir de texto vigente.
- Modo de pensamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think de la base Qwen3).
- Integración con vLLM mediante `--enable-lora` y `--lora-modules`.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente de operadoras de planes de salud: el modelo responde consultas de beneficiarios sobre cobertura, plazos y obligaciones de la operadora citando el artículo de la Lei 9.656/1998 o la Lei 9.961/2000, con la búsqueda aportando el texto vigente.
- Auditoría de cuentas médicas: el auditor consulta si un procedimiento está incluido en el rol de procedimientos y el modelo devuelve la respuesta con la norma y el artículo exactos, lo que facilita la trazabilidad de la negativa o aprobación.
- Facturación y contratación con prestadores: interpretación de cláusulas de contratualización (Lei 13.003/2014) a partir de fragmentos recuperados del contrato y de la norma.
- Asistencia a equipos jurídicos internos: primera respuesta documentada sobre dudas de salud suplementaria que después revisa un abogado, reduciendo el tiempo de búsqueda manual en el texto del Planalto.
- Soporte a la relación con la ANS: consultas sobre obligaciones regulatorias y plazos a partir de la Lei 9.961/2000 y la Lei 8.080/1990.
- Despliegue on-premises en datacenter brasileño: al ser un adaptador LoRA sobre una base Apache-2.0, se puede servir con vLLM en GPUs locales sin enviar datos de pacientes o contratos a APIs externas.
- Formación interna: generación de respuestas de referencia con cita normativa para capacitar a equipos de atención y facturación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 60 preguntas fuera de entrenamiento, con juez LLM Mangaba Titan 122B. La evaluación con búsqueda usa la misma configuración de recuperación para todas las variantes.

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 53 % | 67 % |
| Correcta y con el artículo exacto | 0 % | 43 % | 60 % |
| Cita el artículo correcto | 8 % | 87 % | 87 % |
| Cita la norma correcta | 63 % | 100 % | 98 % |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,03 |

Versión v5 (diciembre de 2026), mismas 60 preguntas fuera de entrenamiento, todas las configuraciones con la misma búsqueda, juez Mangaba Titan. Respuesta correcta = nota de contenido 4 o 5 sobre 5.

| Métrica | Base 9B + búsqueda | Mangaba Saúde Suplementar 8B + búsqueda | Mangaba Saúde Suplementar v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 58 % | 60 % | 78 % |
| Cita el artículo correcto | 90 % | 87 % | 85 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,6 GB en disco y se suma a los pesos de la base Qwen3-8B (o Qwen3.5-9B en v5).
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S. Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible (depende de la cuantización de la base Qwen3-8B, que no se documenta).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules saude=mangaba-ai/Mangaba-Saude-Suplementar-8B` y `chat_template_kwargs={"enable_thinking": false}`. Para la v5: `hf download mangaba-ai/Mangaba-Saude-Suplementar-8B --include "v5/*" --local-dir .` y `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules saude=./v5`.
- Latencia y throughput estimados: no disponible.
- Base de búsqueda: requiere `busca/corpus/` (artículos y embeddings bge-m3) y reranker bge-reranker-v2-m3.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|---|
| Mangaba-Saude-Suplementar-8B | Qwen3-8B | Adaptador LoRA (base 8B) | No disponible | Apache-2.0 | Legislación de salud suplementaria de Brasil (pt-br) |
| Qwen3-8B (base) | — | 8B | No disponible | Apache-2.0 | Generalista multilingüe |
| Mangaba-Saude-Suplementar v5 | Qwen3.5-9B | Adaptador LoRA (base 9B) | No disponible | Apache-2.0 | Misma especialización, base 9B, 78 % de respuesta correcta |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los del propio Qwen3-8B y Qwen3.5-9B reportados en las tablas de evaluación del autor.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo depende críticamente del pipeline de recuperación.
- Las normas infralegales y la jurisprudencia no forman parte de la base de búsqueda.
- No sustituye un dictamen profesional; las respuestas deben revisarse antes de usarse en decisiones legales o clínicas.
- Solo cubre portugués de Brasil y cuatro normas federales (Lei 9.656/1998, Lei 9.961/2000, Lei 13.003/2014 y Lei 8.080/1990); no cubre normativa estatal ni municipal.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El nombre "8B" es histórico: la raíz usa Qwen3-8B y la carpeta `v5/` usa Qwen3.5-9B, lo que puede generar confusión al desplegar.
- Riesgo de alucinación en citas si el fragmento recuperado no contiene el artículo correcto; el modelo cita con un 87 % de acierto en artículo en la versión raíz y un 85 % en la v5.
- La titularidad de la propiedad intelectual está registrada a nombre del fundador hasta la apertura del CNPJ de Mangaba AI; la licencia del adaptador es Apache-2.0 y la de la base es la de Qwen.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Saude-Suplementar-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.5-9B (v5): https://huggingface.co/Qwen/Qwen3.5-9B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset de evaluación: https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Repositorio de modelos de Mangaba AI: https://huggingface.co/mangaba-ai
