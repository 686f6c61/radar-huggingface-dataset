# axiomorph-research/Axiomorph-Qwen3-Reranker-0.6B-v1

## Resumen

Axiomorph-Qwen3-Reranker-0.6B-v1 es un reranker cross-encoder compacto derivado de `Qwen/Qwen3-Reranker-0.6B`, publicado por axiomorph-research bajo licencia Apache 2.0. Con 595.776.512 parámetros (aproximadamente 0,60B) y una ventana de contexto de 32.768 tokens, está diseñado para reordenar candidatos recuperados en pipelines de RAG y búsqueda de información, puntuando cada par consulta-documento mediante la probabilidad logarítmica de los tokens `yes`/`no`.

El modelo conserva exactamente la arquitectura `Qwen3ForCausalLM`, el tokenizador, el formato de prompt (`<Instruct>` / `<Query>` / `<Document>`) y las formas de tensor del modelo base, por lo que funciona como sustituto directo (*drop-in*) sin cambios en el código de inferencia. Su propuesta de valor es doble: por un lado, mejora ligeramente al base en `nDCG@10` y `Global AP` en los cuatro benchmarks oficiales evaluados (MTEB y BEIR); por otro, mantiene una deriva de logits menor bajo cuantización 4-bit, lo que lo hace adecuado para despliegues en CPU, dispositivos móviles y entornos edge con presupuesto de memoria muy reducido.

Es relevante ahora porque los pipelines RAG en producción necesitan una etapa de reranking de baja latencia que quepa junto al modelo generador y al modelo de embeddings en el mismo equipo. Con un peso de aproximadamente 0,35 GB en 4-bit, este modelo puede convivir con un LLM local en pilas de 8-16 GB de VRAM o memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (`Qwen3ForCausalLM`), 28 capas, `hidden_size=1024`, FFN intermedio 3.072, GQA con 16 cabezas de consulta y 8 de KV (`head_dim=128`) |
| Parametros totales | 595.776.512 (~0,60B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16/FP16, INT8, 4-bit affine group quantization (`group_size=64`) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; los benchmarks publicados son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`trust_remote_code=False`) |
| Pipeline | `text-ranking` (reranker cross-encoder) |
| Modelo base | `Qwen/Qwen3-Reranker-0.6B` |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del reranker Qwen3 de 0,6B, que a su vez deriva de la familia Qwen3. La arquitectura es un transformer decoder-only causal con 28 capas, dimensión oculta de 1.024, anchura intermedia de 3.072 en la FFN y atención con *grouped-query attention* (16 cabezas de consulta, 8 de clave/valor, `head_dim=128`). No se emplea mezcla de expertos: todos los parámetros están activos en cada paso.

El mecanismo de puntuación es el propio de un reranker generativo: se construye un prompt con las etiquetas `<Instruct>`, `<Query>` y `<Document>` y se calcula la probabilidad logarítmica relativa de los tokens `yes` y `no` en la posición de respuesta, usando etiquetas think vacías en el formato de chat. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. Sí se documentan dos propiedades técnicas: la paridad bit a bit con el tokenizador y el vocabulario del base, y una menor deriva de logits entre `bfloat16` y 4-bit, lo que se traduce en una degradación menor de la precisión de ranking al cuantizar.

## Capacidades

- Reranking de pares consulta-documento mediante puntuación `yes`/`no` por probabilidad logarítmica.
- Integración directa en pipelines de recuperación de información de dos etapas (recuperador léxico o denso seguido de reranker).
- Evaluación y uso sobre benchmarks MTEB y BEIR (AskUbuntuDupQuestions, SciFact, NFCorpus, TREC-COVID).
- Compatibilidad bit a bit con el modelo base: mismo tokenizador, vocabulario, tokens especiales, formas de tensor y latencia de inferencia.
- Robustez documental declarada frente a relleno de palabras clave fuera de tema, artefactos de formato con etiquetas de control y pasajes inflados estilísticamente.
- Estabilidad bajo cuantización 4-bit con `group_size=64`.
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un modelo especializado exclusivamente en ranking.

## Casos de uso

- RAG en producción con latencia ajustada: el modelo reordena los 20-50 candidatos devueltos por un recuperador vectorial o BM25 antes de pasarlos al LLM generador. Su contexto de 32.768 tokens permite incluir documentos largos completos sin truncar, y su tamaño de 0,6B mantiene la latencia por par en el orden de milisegundos en GPU y decenas de milisegundos en CPU.
- Búsqueda empresarial en dispositivos edge: con pesos de aproximadamente 0,35 GB en 4-bit, puede ejecutarse en portátiles, dispositivos móviles o placas SBC junto a un índice local, ofreciendo reranking de calidad sin depender de la nube.
- Atención al cliente sobre base de conocimiento: el reranker selecciona los fragmentos de documentación más relevantes para cada consulta entrante antes de que el modelo generador redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Búsqueda científica y biomédica: los resultados publicados en SciFact, NFCorpus y TREC-COVID (con `nDCG@10` de 73,82, 33,92 y 60,70 en `bfloat16`) lo hacen adecuado para reordenar resúmenes y artículos en herramientas de revisión de literatura.
- Filtrado de candidatos en sistemas de recomendación de contenido: dado un texto de consulta o perfil de usuario, puntuar y ordenar un conjunto de documentos o descripciones para presentar los más relevantes.
- Pipelines de cumplimiento y revisión documental: reordenar cláusulas o pasajes contractuales recuperados por un buscador para priorizar los que responden a una consulta de auditoría, aprovechando la robustez declarada frente a pasajes con relleno estilístico.
- Evaluación offline de sistemas de recuperación: usar el modelo como juez de relevancia en experimentos de ablation sobre estrategias de chunking, embeddings o recuperadores híbridos.

## Benchmarks y rendimiento

Evaluación emparejada en el mismo entorno (`transformers`, `bfloat16` y cuantización 4-bit affine con `group_size=64`) sobre el 100% de los splits de test oficiales (28.410 pares consulta-documento en total).

**bfloat16:**

| Modelo (`bfloat16`) | AskUbuntu (`nDCG@10` / `MAP`) | SciFact (`nDCG@10` / `GAP`) | NFCorpus (`nDCG@10` / `GAP`) | TREC-COVID (`nDCG@10` / `GAP`) | Media `nDCG@10` / `Global AP` |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Reranker-0.6B` (base) | 70,61 / 65,03 | 73,58 / 63,71 | 34,05 / 50,84 | 60,11 / 84,80 | 59,59 / 63,39 |
| Axiomorph-Qwen3-Reranker-0.6B-v1 | 70,36 / 64,88 | 73,82 / 65,36 | 33,92 / 51,30 | 60,70 / 83,87 | 59,70 (+0,11) / 63,50 (+0,11) |

**4-bit affine group quantization (`group_size=64`):**

| Modelo (`4-bit affine g64`) | AskUbuntu (`nDCG@10` / `MAP`) | SciFact (`nDCG@10` / `GAP`) | NFCorpus (`nDCG@10` / `GAP`) | TREC-COVID (`nDCG@10` / `GAP`) | Media `nDCG@10` / `Global AP` |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Reranker-0.6B` (base) | 67,64 / 61,69 | 71,59 / 59,66 | 33,86 / 49,92 | 59,41 / 83,13 | 58,12 / 60,81 |
| Axiomorph-Qwen3-Reranker-0.6B-v1 | 68,55 / 62,72 | 72,94 / 61,78 | 33,97 / 48,96 | 58,29 / 82,48 | 58,44 (+0,32) / 61,12 (+0,31) |

Las ganancias más destacadas en 4-bit son +1,35 puntos de `nDCG@10` y +2,12 de `Global AP` en SciFact, y +0,91 de `nDCG@10` y +1,03 de `MAP` en AskUbuntuDupQuestions. En `bfloat16` las diferencias son marginales y con signos mixtos según el benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16/FP16, 0,6 GB en INT8 y 0,35 GB en 4-bit (`group_size=64`), según las estimaciones arquitectónicas de la model card (no verificadas en hardware).
- GPU recomendadas: no se especifican modelos concretos; el autor indica como objetivos indicativos CPU de portátil y sobremesa, dispositivos edge, sistemas móviles y placas SBC en 4-bit, así como pilas de 8-16 GB de GPU o memoria unificada Apple Silicon compartidas con embeddings y LLM locales.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU con 4 GB o más de VRAM en 4-bit, y en 2 GB o más en BF16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); también en Apple Silicon con memoria unificada.
- Opciones de despliegue: `transformers >= 4.51.0` con `AutoModelForCausalLM` y `AutoTokenizer` (`trust_remote_code=False`); el formato safetensors permite integración con servidores de inferencia compatibles; la model card no menciona recetas específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras medidas; el autor afirma paridad de latencia con el modelo base y recomienda `logits_to_keep=1` para evitar materializar los logits completos del vocabulario y reducir el pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media `nDCG@10` bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-Reranker-0.6B-v1 | 0,60B | 32.768 | 59,70 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 0,60B | 32.768 | 59,59 | Apache 2.0 | Hugging Face |
| Axiomorph-Qwen3-Reranker-4B-v1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo hermano citado por el autor) |

El competidor directo es el modelo base, del que este es un fine-tuning con ganancias marginales en precisión media y ventajas más claras bajo cuantización 4-bit. El autor menciona un hermano de mayor capacidad, Axiomorph-Qwen3-Reranker-4B-v1, para cargas que requieran más precisión, y un modelo de embeddings complementario, Axiomorph-Qwen3-Embedding-8B-v1, pero no se dispone de sus especificaciones ni resultados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3 y evaluarse solo en inglés, es previsible que herede los sesgos del modelo base, aunque no hay datos publicados al respecto.
- Riesgo de alucinación: bajo en la tarea de ranking, ya que el modelo solo emite una puntuación de relevancia, pero la puntuación puede ser poco fiable en dominios muy alejados de los datos de entrenamiento.
- Limitaciones de contexto e idioma: la lista de idiomas soportados no está disponible; todos los benchmarks publicados son en inglés y las evaluaciones se limitan a cuatro conjuntos (AskUbuntuDupQuestions, SciFact, NFCorpus, TREC-COVID), por lo que la generalización a otros dominios o idiomas no está verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: las cifras de huella de memoria son estimaciones arquitectónicas del autor, no mediciones en hardware; las ganancias medias en `bfloat16` (+0,11 puntos) están dentro del margen de variación esperable y no deben interpretarse como una mejora sustancial; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- La integración requiere `transformers >= 4.51.0` y respetar exactamente el formato de prompt del base (`<Instruct>`, `<Query>`, `<Document>` con etiquetas think vacías); desviarse de ese formato degrada la puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-0.6B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo hermano de 4B: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1
- Modelo de embeddings complementario: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1
