# mangaba-ai/Mangaba-Juridico-8B

## Resumen

Mangaba-Juridico-8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3-8B, especializado en legislación brasileña de derecho civil, procesal y del consumidor. Está orientado a abogados, despachos de litigación en masa y departamentos jurídicos que necesitan respuestas en portugués de Brasil citando el artículo y la norma exactos a partir de fragmentos recuperados por un sistema de búsqueda (RAG).

El adaptador se entrenó sobre los textos vigentes del Planalto (CPC, CDC, Código Civil y Lei dos Juizados Especiais, recolectados el 19/10/2026) y una base de búsqueda incluida en el repositorio con artículos y embeddings bge-m3. Es relevante porque combina un modelo abierto de 8B con un corpus normativo acotado y una evaluación propia con juez LLM, y porque existe una versión posterior (v5) sobre Qwen3.5-9B que eleva la tasa de respuesta correcta.

El repositorio ocupa 0,7 GB, la licencia declarada es Apache-2.0 y el idioma soportado según la model card es portugués de Brasil. El sufijo "8B" es histórico: la raíz usa Qwen3-8B y la carpeta `v5/` usa Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (r=32, α=64 en todas las proyecciones lineales) sobre Qwen3-8B; v5: LoRA r=32/α=64 en atencion y MLP sobre Qwen3.5-9B |
| Parametros totales | 8B en el base (Qwen3-8B); v5 sobre base de 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugues de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un transformer decoder-only Qwen3-8B (Apache-2.0). El entrenamiento se realizó en dos etapas: la etapa 1 aplicó LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número. La etapa 2 añadió 1 época con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil.

La versión 5 (diciembre de 2026) cambia la base a Qwen3.5-9B y se entrena con preguntas acompañadas de los fragmentos recuperados: LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4.000 ejemplos con fragmentos recuperados. La búsqueda asociada usa bge-m3 y bge-reranker-v2-m3 de BAAI. No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, orientada a preguntas jurídicas sobre legislación.
- Respuesta fundamentada en fragmentos recuperados (RAG), con cita del artículo y la norma.
- Identificación de la etiqueta exacta del artículo dentro de los fragmentos proporcionados.
- Cobertura normativa de CPC (Lei 13.105/2015), CDC (Lei 8.078/1990), Código Civil (Lei 10.406/2002) y Lei dos Juizados Especiais (Lei 9.099/1995).
- Ejecución con el boilerplate de Qwen3: la model card recomienda `chat_template_kwargs={"enable_thinking": false}` (etiquetas think desactivadas).
- No se documentan capacidades de tool calling, agentes multietapa, visión ni audio.

## Casos de uso

- Respuesta a consultas de derecho del consumidor: con el corpus `busca/corpus/` cargado, el modelo recupera los artículos del CDC relevantes y responde citando el artículo y la norma, lo que pasa la evaluación de 60 preguntas fuera de entrenamiento con un 77 % de respuestas correctas.
- Asistencia a despachos de litigación en masa: el adaptador puede procesar lotes de preguntas sobre procedimiento civil y juizados especiales manteniendo la cita del artículo, reduciendo el tiempo de localización manual de la norma.
- Construcción de un asistente jurídico interno con RAG: se integra con un pipeline de búsqueda bge-m3 y bge-reranker-v2-m3 y se sirve con vLLM mediante `--enable-lora`, con el adaptador como módulo `juridico`.
- Primera línea de soporte en departamentos jurídicos: el modelo aclara dudas sobre plazos y trámites de los juizados especiales a partir de los artículos vigentes, derivando a un abogado cuando la recuperación no aporta el fragmento adecuado.
- Generación de borradores de citas normativas: dado un conjunto de fragmentos recuperados, el modelo produce párrafos con la cita exacta del artículo, útil para memorandos internos.
- Evaluación y auditoría de respuestas jurídicas: la base `mangaba-ai/mangaba-especialistas-legislacao` y la rúbrica con juez LLM permiten usar el modelo como referencia de dominio en estudios comparativos.
- Prototipos on-premise en Brasil: con la versión v5 sobre Qwen3.5-9B, el despliegue se hace con vLLM y adaptador LoRA, encajando en la propuesta de Mangaba AI de infraestructura soberana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la raíz del repositorio (60 preguntas fuera de entrenamiento; juiz: Mangaba Titan 122B):

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Juridico 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 45 % | 77 % |
| Correcta y con el articulo exacto | 0 % | 23 % | 78 % |
| Cita el articulo correcto | 0 % | 83 % | 83 % |
| Cita la norma correcta | 47 % | 97 % | 97 % |
| Nota media de contenido (1-5) | 1,07 | 3,50 | 4,23 |

Resultados de la version v5 sobre Qwen3.5-9B (mismas 60 preguntas, todas las configuraciones con la misma búsqueda; respuesta correcta = nota de contenido 4 o 5):

| Metrica | Base 9B + busqueda | Mangaba Juridico 8B + busqueda | Mangaba Juridico v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 62 % | 75 % | 83 % |
| Cita el articulo correcto | 88 % | 83 % | 87 % |

Los valores no están verificados (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia práctica, la base Qwen3-8B en FP16 ronda los 16 GB de pesos más overhead de vLLM; el adaptador LoRA añade poco peso.
- GPU recomendadas: no documentadas. El autor entrenó con 2× NVIDIA L40S.
- GPU de consumo: no hay datos de compatibilidad ni de rendimiento en GPU de consumo.
- Despliegue: vLLM con LoRA habilitado (`vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules juridico=mangaba-ai/Mangaba-Juridico-8B`); para v5, `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules juridico=./v5`. No se documentan cargas con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Juridico-8B (raiz) | LoRA sobre Qwen3-8B | no disponible | 77 % respuesta correcta con busqueda (60 preguntas, juez LLM) | Apache-2.0 | Hugging Face |
| Mangaba-Juridico v5 | LoRA sobre Qwen3.5-9B | no disponible | 83 % respuesta correcta con busqueda | Apache-2.0 | Hugging Face (`v5/`) |
| Qwen3-8B (base, sin adaptador) | 8B | no disponible | 45 % respuesta correcta con busqueda; 97 % cita la norma correcta | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base, sin adaptador) | 9B | no disponible | 62 % respuesta correcta con busqueda; 88 % cita el articulo correcto | Apache-2.0 | Hugging Face |

No hay datos de modelos jurídicos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de la búsqueda: sin el fragmento correcto en la recuperación, la calidad cae mucho; el modelo está entrenado para responder a partir de los fragmentos aportados.
- Cobertura normativa acotada: solo cubre CPC, CDC, Código Civil y Lei dos Juizados Especiais. Quedan fuera las normas infralegales y la jurisprudencia.
- No sustituye un dictamen profesional; la model card lo declara explícitamente.
- Idioma: solo portugués de Brasil; no se documenta soporte de otros idiomas.
- Riesgo de alucinación en citas: aunque el autor reporta un 83 % de acierto en cita del artículo correcto, un 17 % de respuestas puede citar el artículo equivocado; en producción conviene verificación contra el texto vigente.
- Evaluación no verificada: los resultados son declarados por el autor y no han sido validados con `verified: true`.
- Licencia: Apache-2.0 sobre el adaptador y sobre el modelo base; la model card aclara que la titularidad de la adaptación figura a nombre del fundador hasta la constitución del CNPJ.
- La versión v5 exige la base Qwen3.5-9B y la carpeta `v5/`, no la base Qwen3-8B; no mezclar rutas en despliegue.
- Recomendación de desactivar las etiquetas think (`enable_thinking: false`) al servir el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Juridico-8B
- Colección de especialistas sectoriales de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.5-9B (v5): https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluación: mangaba-ai/mangaba-especialistas-legislacao
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
