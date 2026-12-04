# Kta-jpn/llm2026-qenc-ruri-c154

## Resumen

llm2026-qenc-ruri-c154 es un modelo de codificación de consultas (query encoder) desarrollado por el usuario Kta-jpn en el contexto de un pipeline de competición de recuperación de información. Se trata de un fine-tuning del modelo japonés cl-nagoya/ruri-v3-310m, que a su vez es una adaptación de ModernBERT al japonés orientada a tareas de embedding y recuperación. El modelo se distribuye como pesos fusionados independientes (standalone merged weights), sin adaptador LoRA, lo que facilita su despliegue directo con la arquitectura original.

Su función concreta es actuar como torre de consulta congelada dentro de un esquema InfoNCE de índice congelado (frozen-index InfoNCE), es decir, se entrena para proyectar consultas a un espacio vectorial alineado con un índice documental precomputado. No es un modelo generativo: no produce texto libre, sino representaciones vectoriales densas de la consulta de entrada.

Con 314,6 millones de parámetros y un repositorio de 0,6 GB en formato safetensors, es un modelo compacto y ligero, pensado para inferencia de baja latencia en sistemas de búsqueda semántica en japonés. Su relevancia radica en el uso de ModernBERT (atención eficiente con contexto extendido) aplicado a retrieval japonés, un nicho con menos modelos disponibles que el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de ruri-v3-310m; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (el modelo base es de proposito general japones) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base cl-nagoya/ruri-v3-310m (revision 18b60fb8c2b9df296fb4212bb7d23ef94e579cd3). ModernBERT es un encoder transformer bidireccional que incorpora rotatory positional embeddings, atención con alternancia entre capas locales y globales, y un mecanismo de atención eficiente que permite ventanas de contexto más largas que BERT clásico con menor coste computacional. Los pesos se publican fusionados, sin adapter_config.json, lo que indica que el ajuste se integró en los pesos del modelo base.

El entrenamiento se realizó con un objetivo InfoNCE sobre índice congelado (frozen-index InfoNCE), donde esta torre de consulta se optimiza contra un índice documental fijo. Los datos de entrenamiento provienen de fuentes japonesas y multilingües: NIILC QA, cl-nagoya/auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA, fragmentos distribuidos de Wikipedia japonesa (bumbuboon/llm-course-final-2026) y datos sintéticos autogenerados con Qwen/Qwen3.5-0.8B y derivados. Todas las fuentes están filtradas y reformateadas para el pipeline de entrenamiento. No se especifican el número de tokens, la composición exacta ni si hubo etapas de RLHF o DPO (en un encoder de retrieval no serían el mecanismo habitual).

## Capacidades

- Codificación de consultas en representaciones vectoriales densas para búsqueda semántica.
- Recuperación de información (retrieval) en japonés, alineada con un índice documental precomputado.
- Aplicable a tareas de question answering extractivo sobre corpus japoneses, dado el origen de sus datos de entrenamiento (JSQuAD, JaQuAD, NIILC QA, JEMHopQA).
- Soporte multilingüe parcial por la inclusión de TyDi QA, aunque el foco es el japonés.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus japoneses: el modelo convierte la consulta del usuario en un vector que se compara por similitud coseno contra un índice de documentos precomputado, adecuado para motores de búsqueda internos o bases de conocimiento.
- Recuperación aumentada por generación (RAG) en japonés: actúa como recuperador de primer nivel para alimentar un LLM generativo con pasajes relevantes, reduciendo coste frente a un cross-encoder.
- Atención al cliente en japonés: permite enrutar consultas de usuarios hacia artículos de FAQ o documentación mediante similitud semántica en lugar de coincidencia de palabras clave.
- Sistemas de pregunta-respuesta sobre documentación técnica: combinado con un lector extractivo, sirve para localizar pasajes candidatos en manuales y bases documentales niponas.
- Deduplicación y agrupación de consultas: los embeddings permiten agrupar consultas semánticamente equivalentes para analítica de logs de búsqueda.
- Filtrado de candidatos en pipelines de competición o evaluación de retrieval: al ser una torre de consulta congelada, se integra en pipelines de evaluación tipo BEIR/JGLUE sin reentrenamiento del índice.
- Clasificación y clustering de textos cortos en japonés mediante embeddings: útil para moderación o etiquetado temático de tickets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 y alrededor de 1,3 GB en fp32 para los pesos; el pico real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para lotes pequeños; A100, H100, L4 o RTX 4090 para alto throughput.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), ONNX Runtime, sentence-transformers y servidores de embedding compatibles con arquitectura ModernBERT. vLLM y llama.cpp no son adecuados para un encoder de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| llm2026-qenc-ruri-c154 | 314,6 M | no disponible | CC BY-SA 4.0 | Query encoder japonés (ModernBERT) |
| cl-nagoya/ruri-v3-310m | ~310 M | no disponible | no disponible | Embedding japonés general (modelo base) |
| intfloat/multilingual-e5-base | ~278 M | 512 tokens | MIT | Embedding multilingüe general |
| BAAI/bge-m3 | ~568 M | 8192 tokens | MIT | Embedding multilingüe denso y disperso |

La comparativa con e5-base y bge-m3 se ofrece como referencia de categoría; no se dispone de resultados de benchmarks de este modelo que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un encoder de retrieval, no un modelo generativo: no responde preguntas por sí mismo, solo produce embeddings.
- El entrenamiento está fuertemente orientado al japonés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de sesgo heredado de los corpus de entrenamiento (Wikipedia japonesa, QA académicos) y de los datos sintéticos generados con Qwen3.5-0.8B.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- No se documentan la longitud de contexto efectiva, el pooling utilizado ni la normalización de embeddings; conviene verificarlo empíricamente antes de producción.
- Al ser una torre de consulta congelada, está acoplada a un índice concreto; su rendimiento puede degradarse si se usa con índices construidos por otro modelo.
- No se han publicado métricas de evaluación, por lo que la calidad real en retrieval no puede validarse a partir de la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-qenc-ruri-c154
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
- NIILC QA: https://github.com/mynlp/niilc-qa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de competición: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
