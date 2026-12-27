# mangaba-ai/Mangaba-Licitacoes-8B

## Resumen

Mangaba-Licitacoes-8B es un adaptador LoRA de la línea de especialistas sectoriales de Mangaba AI, orientado a la legislación brasileña de licitaciones y contratos públicos. No es un modelo entrenado desde cero: se monta sobre el modelo base Qwen3-8B (Apache-2.0) y se distribuye en formato PEFT, por lo que requiere cargar el base para funcionar.

El adaptador está entrenado sobre el texto vigente de la Ley 14.133/2021 (Licitaciones y Contratos), la Ley de Empresas Estatales (13.303/2016), la Ley de Concesiones (8.987/1995) y la Ley de APP (11.079/2004), y está pensado para funcionar junto a un pipeline de recuperación (RAG) sobre un corpus propio con embeddings bge-m3. Su propósito es que los agentes de contratación, proveedores del Estado y abogados públicos obtengan respuestas en portugués de Brasil que citen el artículo y la norma exactos.

La relevancia actual radica en que el autor publica una evaluación con 60 preguntas fuera de entrenamiento: el adaptador con búsqueda eleva la "respuesta correcta" al 73 % frente al 52 % del Qwen3-8B con la misma búsqueda, y cita el artículo correcto en el 87 % de los casos. En diciembre de 2026 se añadió una v5 en la subcarpeta `v5/` sobre Qwen3.5-9B, con un 82 % de respuesta correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; v5 sobre Qwen3.5-9B |
| Parametros totales | 8B en el modelo base; adaptador LoRA r=32/α=64 (tamaño del repo: 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Portugués (pt / pt-br, según tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); requiere el modelo base Qwen/Qwen3-8B (v5: Qwen3.5-9B) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA en dos etapas sobre Qwen3-8B. La primera etapa usa rango 32 y alfa 64 en todas las proyecciones lineales, durante 3 épocas, con preguntas y respuestas generadas a partir de los artículos y con recuperación del texto de cada artículo por su número. La segunda etapa añade 1 época con la pregunta acompañada de los fragmentos recuperados por la búsqueda (mezclando la disposición correcta con fragmentos similares), de modo que el modelo aprende a responder a partir de los fragmentos y a citar la etiqueta exacta.

El entrenamiento se realizó con 2× NVIDIA L40S en servidores de Mangaba AI en Brasil. La v5 (diciembre de 2026) se entrena igualmente con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y unos 4.000 ejemplos con fragmentos recuperados. El sistema se apoya en una base de búsqueda (`busca/corpus/`, artículos y embeddings bge-m3, con bge-reranker-v2-m3 de BAAI) para recuperar los fragmentos que acompañan a la pregunta.

## Capacidades

- Generación de texto y respuesta a preguntas en portugués de Brasil sobre normativa de licitaciones y contratos públicos.
- Citado explícito de artículo y norma a partir de los fragmentos recuperados (etiquetas exactas).
- Funcionamiento en modo RAG: la respuesta se construye sobre el texto recuperado, no solo sobre el conocimiento paramétrico.
- Integración con `chat_template_kwargs={"enable_thinking": false}` según la model card (etiquetas think del base desactivadas en generación).
- Capacidad del base Qwen3-8B en razonamiento, código y matemáticas, aunque el adaptador no la evalúa ni la refuerza.
- No se ha publicado soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Asistencia a agentes de contratación pública: consulta por procedimiento (dispensa, pregão, concurso) y devolución del artículo aplicable de la Ley 14.133/2021, siempre con el corpus de búsqueda montado junto al adaptador para que la cita sea fiable.
- Apoyo a proveedores del Estado: interpretación de requisitos de habilitación, plazos y modalidades, cruzando la pregunta con los artículos recuperados del texto vigente.
- Revisión documental en gabinetes jurídicos públicos: localización de la base legal de una cláusula contractual concreta, comparando la respuesta del adaptador con el texto original del Planalto.
- Formación interna: generación de preguntas y respuestas de estudio sobre licitaciones para equipos de organismos públicos, con la garantía de citar el artículo exacto.
- Punto de partida para RAG empresarial sectorial: reutilizar el adaptador junto con embeddings bge-m3 en un pipeline propio si la organización ya trabaja con Qwen3-8B.
- Evaluación de arquitecturas RAG: el repositorio incluye base de búsqueda y métricas, lo que permite reproducir la comparativa entre el base sin búsqueda, el base con búsqueda y el adaptador con búsqueda.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (evaluación con 60 preguntas fuera de entrenamiento, juez Mangaba Titan 122B; las cifras del model-index no están verificadas de forma independiente):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Licitações 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota de contenido 5 de 5) | 0 % | 52 % | 73 % |
| Correcta y con el artículo exacto | 0 % | 35 % | 72 % |
| Cita el artículo correcto | 7 % | 92 % | 87 % |
| Cita la norma correcta | 35 % | 97 % | 95 % |
| Nota media de contenido (1–5) | 1,07 | 3,53 | 4,13 |

La v5 se evalúa sobre la misma regla de 60 preguntas (respuesta correcta = nota de contenido 4 o 5):

| Métrica | Base 9B + búsqueda | Mangaba Licitações 8B + búsqueda | Mangaba Licitações v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 57 % | 73 % | 82 % |
| Cita el artículo correcto | 95 % | 87 % | 88 % |

Observación: el adaptador de la raíz empeora la cita del artículo correcto frente al base + búsqueda (87 % frente a 92 %), aunque mejora claramente la respuesta correcta (73 % frente a 52 %).

## Requisitos de hardware

- El adaptador ocupa 0,6 GB; el requisito real lo marca el modelo base Qwen3-8B (v5: Qwen3.5-9B).
- Inferencia con Qwen3-8B en precisión bf16: aproximadamente 16–18 GB de VRAM solo para el base; con cuantización de 4 bits baja a unos 5–6 GB (estimación general, no publicada por el autor).
- GPU recomendadas para el tamaño del base: NVIDIA L40S (las usadas en el entrenamiento), A100, H100; en consumidor, RTX 4090 o RTX 3090 en cuantizado.
- Despliegue: `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules licitacoes=mangaba-ai/Mangaba-Licitacoes-8B`; la v5 se sirve sobre `Qwen/Qwen3.5-9B` con `--max-lora-rank 32` apuntando a `./v5`. Para la búsqueda se usan bge-m3 y bge-reranker-v2-m3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Licitacoes-8B (+ búsqueda) | 8B + LoRA | No disponible | 73 % respuesta correcta, 87 % cita artículo | Apache-2.0 | Hugging Face (128 descargas) |
| Qwen3-8B + búsqueda (mismo base, sin adaptador) | 8B | No disponible | 52 % respuesta correcta, 92 % cita artículo | Apache-2.0 | Hugging Face |
| Base 9B (Qwen3.5-9B) + búsqueda | 9B | No disponible | 57 % respuesta correcta, 95 % cita artículo | Apache-2.0 | Hugging Face |
| Mangaba-Licitacoes v5 (+ búsqueda) | 9B + LoRA | No disponible | 82 % respuesta correcta, 88 % cita artículo | Apache-2.0 | Subcarpeta `v5/` del mismo repo |

No se han identificado en la información proporcionada otros modelos especializados en legislación brasileña de licitaciones para comparar.

## Limitaciones y advertencias

- Dependencia crítica de la búsqueda: sin el fragmento correcto recuperado, la calidad cae mucho según la propia model card.
- Cobertura normativa acotada a cuatro leyes (14.133/2021, 13.303/2016, 8.987/1995 y 11.079/2004); normas infralegales y jurisprudencia no están en la base.
- Riesgo de alucinación en citas si el fragmento recuperado no contiene el artículo correcto o si la recuperación mezcla disposiciones parecidas.
- Idioma único (portugués de Brasil); no hay datos de rendimiento en otros idiomas ni de longitud de contexto.
- No sustituye el parecer profesional; cualquier uso en producción requiere validación humana de la cita legal.
- Licencia Apache-2.0 en el adaptador y en los modelos base, sin restricción comercial explícita; la propiedad intelectual del ajuste se atribuye a Mangaba AI (operada por Mangaba AI Tecnologia Ltda), con la titularidad registrada a nombre del fundador según la model card.
- El nombre "8B" es histórico de la línea; la v5 usa Qwen3.5-9B, por lo que la versión desplegada debe comprobarse en la subcarpeta correspondiente.
- Métricas declaradas por el autor y no verificadas de forma independiente (`verified: false` en el model-index).

## Enlaces

- [Hugging Face: mangaba-ai/Mangaba-Licitacoes-8B](https://huggingface.co/mangaba-ai/Mangaba-Licitacoes-8B)
- [Colección Especialistas sectoriales 8B](https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a)
- [Modelo base Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Modelo base v5 Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Dataset: mangaba-ai/mangaba-especialistas-legislacao](https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao)
- [Mangaba AI](https://mangaba.ia.br)
- [Cuenta de mangaba-ai en Hugging Face](https://huggingface.co/mangaba-ai)
