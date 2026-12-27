# mangaba-ai/Mangaba-Tributario-8B

## Resumen
Mangaba-Tributario-8B es un adaptador LoRA en portugués de Brasil especializado en legislación tributaria brasileña, desarrollado por Mangaba AI sobre la base Qwen/Qwen3-8B (Apache-2.0). Cubre la Reforma Tributaria del consumo (IBS, CBS e Imposto Seletivo), el CTN, el ICMS (LC 87/1996) y el Simples Nacional (LC 123/2006), a partir del texto vigente del portal Planalto. Está pensado para contadores, abogados tributaristas y analistas fiscales que necesitan respuestas fundamentadas en la norma con cita de artículo.

El modelo se diseña para funcionar junto a una base de búsqueda (`busca/corpus/`, con embeddings bge-m3 de BAAI) que recupera los artículos relevantes; el adaptador aprende a responder a partir de esos fragmentos y a citar el identificador exacto. Una versión posterior, denominada v5 (diciembre de 2026), se aloja en la carpeta `v5/` del mismo repositorio y se entrena sobre Qwen/Qwen3.5-9B con ejemplos que incluyen fragmentos recuperados.

El tamaño del repositorio es de 0,6 GB, coherente con un adaptador LoRA y no con un conjunto completo de pesos. En la evaluación declarada por el autor sobre 60 preguntas fuera de entrenamiento con búsqueda activa, el modelo alcanza un 78 % de respuestas correctas y un 95 % de citas del artículo correcto, frente al 38 % y 88 % de la base Qwen3-8B en las mismas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA; PEFT |
| Parametros totales | 8B en el modelo base Qwen3-8B (adaptador LoRA adicional) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | Apache-2.0 (modelo base Qwen3-8B Apache-2.0) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA r=32/α=64 montado sobre Qwen3-8B (transformer denso con 8 mil millones de parámetros). El entrenamiento se realizó en dos etapas sobre 2× NVIDIA L40S en servidores de Mangaba en Brasil: la etapa 1 usa 3 épocas de preguntas y respuestas generadas por artículo junto a la recuperación del texto del artículo por su número; la etapa 2 usa 1 época con la pregunta acompañada de fragmentos recuperados (mezclando el dispositivo correcto con fragmentos similares), para enseñar al modelo a responder a partir de los fragmentos y citar la etiqueta exacta. En total, la versión v5 emplea 2 épocas y unos 4 mil ejemplos con fragmentos recuperados, con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje.

La base de conocimiento son los textos vigentes recogidos del Planalto el 19/10/2026: EC 132/2023, LC 214/2025, CTN (Ley 5.172/1966), LC 87/1996 (Ley Kandir) y LC 123/2006 (Simples Nacional). La recuperación se apoya en bge-m3 y bge-reranker-v2-m3 de BAAI, con los artículos y embeddings almacenados en `busca/corpus/`. El uso está planteado con `chat_template_kwargs={"enable_thinking": false}` para desactivar las etiquetas think del modelo base.

## Capacidades
- Generación de texto conversacional en portugués de Brasil con foco en derecho tributario.
- Respuesta fundamentada en fragmentos recuperados por RAG, citando artículo y norma exacta.
- Cobertura de la Reforma Tributaria del consumo (IBS, CBS, Imposto Seletivo), CTN, ICMS y Simples Nacional.
- Soporte de integración con pipelines de búsqueda (bge-m3 y bge-reranker-v2-m3) como parte del patrón de uso recomendado.
- Despliegue mediante adaptadores LoRA sobre Qwen3-8B con vLLM (`--enable-lora`).
- Capacidad de desactivar el modo de razonamiento mediante `enable_thinking: false`.
- No se declaran capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Asistencia a contadores: consultas sobre IBS/CBS y el Impuesto Selectivo respondiendo con el artículo de la LC 214/2025 y los fragmentos recuperados, lo que facilita la trazabilidad normativa.
- Análisis de dudas sobre Simples Nacional combinando la búsqueda en la LC 123/2006 con el adaptador para obtener citas exactas del artículo.
- Soporte a bufetes tributaristas en consultas internas sobre el CTN, con un 95 % de citas del artículo correcto en la evaluación del autor.
- Generación de borradores de respuestas fiscales en portugués de Brasil para revisión humana en departamentos de contabilidad.
- Integración en herramientas RAG sectoriales de Mangaba sobre la base `busca/corpus/` para consultas sobre normativa vigente del Planalto.
- Evaluación comparativa de sistemas RAG: el modelo sirve como caso de estudio por la mejora declarada frente a Qwen3-8B con la misma búsqueda (78 % frente a 38 % de respuestas correctas).
- Asistencia en formación de analistas fiscales al citar artículos concretos y normativas de forma repetible.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (sin verificación independiente).

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Tributario 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 38 % | 78 % |
| Correcta y con el articulo exacto | no disponible | 32 % | 75 % |
| Cita el articulo correcto | 3 % | 88 % | 95 % |
| Cita la norma correcta | 5 % | 97 % | 100 % |
| Nota media de contenido (1-5) | 1,00 | 3,10 | 4,30 |

Comparativa de la versión v5 (mismas 60 preguntas fuera de entrenamiento, juiz Mangaba Titan 122B):

| Metrica | Base 9B + busqueda | Mangaba Tributario 8B + busqueda | Mangaba Tributario v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 50 % | 72 % | 78 % |
| Cita el articulo correcto | 95 % | 95 % | 93 % |

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada para inferencia cuantizada; el modelo base Qwen3-8B se ejecuta típicamente en GPUs de 16 GB o superiores, pero este dato no se declara.
- GPU de entrenamiento: el autor usó 2× NVIDIA L40S en servidores de Mangaba en Brasil.
- Despliegue recomendado: vLLM con soporte de LoRA (`--enable-lora --max-lora-rank 32 --lora-modules tributario=...`), y para la v5 servir Qwen/Qwen3.5-9B con `--max-lora-rank 32`.
- También es posible servir el adaptador sobre Qwen3-8B con `vllm serve Qwen/Qwen3-8B --enable-lora`.
- No se informan latencias ni throughput medidos.
- Se recomienda `chat_template_kwargs={"enable_thinking": false}` al servir el modelo.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento declarado | Licencia | Notas |
|---|---|---|---|---|---|
| Mangaba-Tributario-8B | Qwen3-8B | no disponible | 78 % respuesta correcta, 95 % cita artículo (con búsqueda) | Apache-2.0 | Adaptador LoRA especializado en derecho tributario brasileño |
| Qwen3-8B + búsqueda | Qwen3-8B | no disponible | 38 % respuesta correcta, 88 % cita artículo | Apache-2.0 | Referencia sin ajuste sectorial |
| Mangaba Tributario v5 | Qwen3.5-9B | no disponible | 78 % respuesta correcta, 93 % cita artículo | Apache-2.0 | Versión posterior en `v5/`, LoRA r=32/α=64 |

## Limitaciones y advertencias
- Sin el fragmento adecuado en la búsqueda, la calidad cae de forma significativa: el modelo está diseñado para operar con RAG.
- No incluye normas infralegales ni jurisprudencia; la base se limita al texto vigente del Planalto recogido el 19/10/2026.
- El modelo emite respuestas orientativas; no sustituye un dictamen profesional.
- Solo se declara soporte para portugués de Brasil; no ofrece cobertura multilingüe.
- Los benchmarks del model-index tienen `verified: false`: son resultados declarados por el autor y evaluados con un juez LLM propio (Mangaba Titan 122B).
- Riesgo de alucinación en cuestiones no cubiertas por los textos de la base o cuando la recuperación falla.
- La versión v5 cambia a una base distinta (Qwen3.5-9B) y se distribuye en `v5/`; es necesario especificar la carpeta y la base correcta en cada despliegue.
- La licencia Apache-2.0 permite uso comercial, pero el autor reivindica la propiedad intelectual del ajuste y los pesos resultantes; se recomienda revisar los términos de atribución.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Tributario-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base v5: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao
- Colección de Especialistas Sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Perfil de la organización: https://huggingface.co/mangaba-ai
- Web del autor: https://mangaba.ia.br
- Space del README: https://huggingface.co/spaces/mangaba-ai/README
- Búsqueda (bge-m3, BAAI): https://huggingface.co/BAAI/bge-m3
- Reranker (bge-reranker-v2-m3, BAAI): https://huggingface.co/BAAI/bge-reranker-v2-m3
