# mangaba-ai/Mangaba-Tributario-8B

## Resumen

Mangaba Tributario 8B es un adaptador LoRA de la empresa brasileña Mangaba AI especializado en derecho tributario de Brasil. Se construye sobre el modelo base Qwen/Qwen3-8B y se orienta a contadores, abogados tributaristas y analistas fiscales que necesitan respuestas en portugués de Brasil citando el artículo y la norma exactos. El modelo cubre la Reforma Tributaria del consumo (IBS, CBS e Impuesto Selectivo), el CTN, el ICMS y el Simples Nacional, y se ha entrenado para responder a partir de fragmentos recuperados mediante búsqueda (RAG) sobre el texto vigente de las normas del portal Planalto.

La propuesta es un especialista sectorial de despliegue ligero: el adaptador pesa 0,6 GB y se sirve con vLLM sobre el modelo base, por lo que no requiere una GPU de gran memoria. La evaluación publicada con 60 preguntas fuera de entrenamiento muestra que, con búsqueda, la versión 8B pasa de un 0 % de respuestas correctas del modelo base sin búsqueda a un 78 % de respuestas correctas y un 95 % de citas del artículo correcto.

En diciembre de 2026 se publicó una versión 5 del adaptador, entrenada sobre una base de 9B (Qwen3.5-9B) y con ejemplos que incluyen los fragmentos recuperados por la búsqueda, que alcanza el 78 % de respuestas correctas frente al 72 % de la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-8B; v5 sobre Qwen3.5-9B) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT (tamano del repo: 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors como adaptador PEFT) |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-8B, con rango r=32 y alpha=64 aplicado a todas las proyecciones lineales en la primera etapa. El entrenamiento se realizó en dos etapas: la primera, con 3 épocas de preguntas y respuestas generadas por artículo y con recuperación del texto de cada artículo por su número; la segunda, con 1 época en la que la pregunta se acompaña de fragmentos recuperados (el fragmento correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión 5 (diciembre de 2026) se entrenó sobre una base de 9B con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados. El adaptador v5 se distribuye en la carpeta `v5/` del repositorio, mientras que la versión anterior permanece en la raíz. La búsqueda asociada utiliza bge-m3 para los embeddings y bge-reranker-v2-m3 (BAAI) para el reordenamiento, con el corpus de artículos en `busca/corpus/`.

## Capacidades

- Generación de texto en portugués de Brasil orientada a consultas de derecho tributario.
- Respuesta fundamentada en fragmentos recuperados por búsqueda (RAG), citando el artículo y la norma exactos.
- Cobertura de normas concretas: EC 132/2023, LC 214/2025, CTN (Lei 5.172/1966), LC 87/1996 (Lei Kandir) y LC 123/2006 (Simples Nacional).
- Modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Integración con vLLM mediante `--enable-lora` y `--max-lora-rank 32`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Consulta de la Reforma Tributaria del consumo: el modelo responde preguntas sobre IBS, CBS e Impuesto Selectivo citando el artículo de la EC 132/2023 o de la LC 214/2025 recuperado por la búsqueda, lo que permite a contadores verificar la base normativa de cada respuesta.
- Asistencia a abogados tributaristas en la redacción de borradores: con el fragmento correcto en el contexto, el modelo cita la norma y el artículo con un 95 % de acierto en la evaluación publicada, lo que reduce el tiempo de localización de la base legal.
- Atención a analistas fiscales en el cálculo del Simples Nacional: el adaptador cubre la LC 123/2006 y puede integrarse en un flujo RAG interno que recupere los artículos aplicables antes de responder.
- Clasificación y explicación de operaciones de ICMS: el modelo conoce la LC 87/1996 (Lei Kandir) y puede explicar el tratamiento de operaciones concretas a partir de los artículos recuperados.
- Integración en asistentes internos de despachos y departamentos fiscales: el adaptador de 0,6 GB se sirve con vLLM junto al modelo base, por lo que se puede desplegar on-premises en servidores brasileños con GPUs de gama media como la L40S.
- Evaluación y auditoría de respuestas fiscales: la salida cita artículo y norma, lo que facilita la revisión humana y la trazabilidad de cada afirmación en un proceso de compliance.
- Formación interna: el modelo puede usarse como tutor para explicar conceptos del CTN y de la reforma a partir de los textos vigentes del Planalto.

## Benchmarks y rendimiento

Evaluación de la versión 8B con 60 preguntas fuera de entrenamiento y juez Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Tributario 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 38 % | 78 % |
| Correcta y con el artículo exacto | 0 % | 32 % | 75 % |
| Cita el artículo correcto | 3 % | 88 % | 95 % |
| Cita la norma correcta | 5 % | 97 % | 100 % |
| Nota media de contenido (1–5) | 1,00 | 3,10 | 4,30 |

Evaluación de la versión 5 (diciembre de 2026) con las mismas 60 preguntas y la misma búsqueda; respuesta correcta = nota de contenido 4 o 5 sobre 5:

| Métrica | Base 9B + búsqueda | Mangaba Tributario 8B + búsqueda | Mangaba Tributario v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta | 50 % | 72 % | 78 % |
| Cita el artículo correcto | 95 % | 95 % | 93 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA pesa 0,6 GB y se suma a la memoria del modelo base Qwen3-8B (o Qwen3.5-9B en la v5), que requiere una GPU con capacidad suficiente para un modelo de 8-9B en precisión completa o cuantizada.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se puede usar cualquier GPU con VRAM suficiente para el modelo base de 8-9B.
- Cabe en GPU de consumo: no disponible en la información proporcionada; depende de la cuantización del modelo base.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules tributario=mangaba-ai/Mangaba-Tributario-8B` y `chat_template_kwargs={"enable_thinking": false}`. Para la v5: `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules tributario=./v5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Tributario 8B + búsqueda | 8B (LoRA sobre Qwen3-8B) | no disponible | 78 % respuestas correctas, 95 % cita de artículo | Apache-2.0 | Hugging Face (mangaba-ai) |
| Qwen3-8B + búsqueda | 8B | no disponible | 38 % respuestas correctas, 88 % cita de artículo | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3-8B sin búsqueda | 8B | no disponible | 0 % respuestas correctas, 3 % cita de artículo | Apache-2.0 | Hugging Face (Qwen) |
| Base 9B + búsqueda (v5) | 9B (Qwen3.5-9B) | no disponible | 50 % respuestas correctas, 95 % cita de artículo | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de comparativas frente a otros especialistas tributarios de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el modelo está diseñado para funcionar en un flujo RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un dictamen profesional.
- El modelo responde únicamente en portugués de Brasil; no se documenta soporte de otros idiomas.
- La base normativa se recopiló del portal Planalto el 19/10/2026; cambios posteriores en la legislación no estarán reflejados.
- La versión 5 tiene un 93 % de citas del artículo correcto frente al 95 % de la versión 8B, aunque mejora en respuestas correctas.
- La propiedad intelectual del ajuste y los pesos pertenece a Mangaba AI; la empresa está en constitución y la titularidad está registrada a nombre del fundador, Dheiver Santos, hasta la apertura del CNPJ. El modelo base Qwen/Qwen3-8B sigue la licencia Apache-2.0 de sus autores.
- Riesgo de alucinación en citas normativas si la búsqueda devuelve fragmentos incorrectos; se recomienda verificación humana en contextos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Tributario-8B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Sitio web alternativo: https://mangaba.ia.br
