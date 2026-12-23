# iamaber/banglatok-embed-base

## Resumen

banglatok-embed-base es un modelo de embeddings de frases (sentence-similarity) desarrollado por iamaber, especializado en recuperacion de informacion y busqueda semantica para bangla, banglish (bangla romanizado) e ingles. Se construye sobre una arquitectura RoBERTa con aproximadamente 106,8 millones de parametros y un tokenizador BPE propio de 28.000 tokens (banglatok bn-bpe-28k, version v0.6.3), lo que le permite manejar de forma nativa texto en escritura bengali y texto bangla escrito en alfabeto latino.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos multilingues generalistas: la recuperacion cross-script entre bangla nativo y banglish. Segun los datos declarados por el autor, obtiene un nDCG@10 de 0,774 en recuperacion zero-shot de bengali romanizado, frente a 0,387 de un modelo de referencia, con un tamano 5,3 veces menor que BGE-M3. Ademas, combina bien con busqueda hibrida BM25, lo que lo hace adecuado para pipelines RAG y motores de busqueda en produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer) |
| Parametros totales | 106.783.488 (~107 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el repo; el autor no detalla cuantizaciones) |
| Idiomas soportados | bn, en (incluye bangla romanizado / banglish y texto code-mixed) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de ~107 M de parametros disenado para generar embeddings de frase y pasaje. Utiliza el tokenizador banglatok bn-bpe-28k, un BPE de 28.000 tokens entrenado especificamente para bangla y banglish, lo que explica su capacidad para tratar texto romanizado sin degradar la representacion. Segun las etiquetas de la model card, el entrenamiento incluye destilacion de conocimiento (knowledge-distillation), aunque el autor no detalla la arquitectura del profesor ni el numero exacto de tokens de entrenamiento.

Los datasets citados en la model card incluyen MIRACL, Mr. TYDI, SWIM-IR monolingue, TyDiQA, Dakshina, Belebele e IndicQA, lo que indica un entrenamiento orientado a recuperacion multilingue con enfasis en indico. El modelo esta pensado para funcionar en modo denso y combinarse con BM25 en esquemas hibridos (el autor reporta pesos de mezcla w=0.10 para la parte BM25). No se especifica si hubo etapas de RLHF o DPO, algo habitual en modelos de embeddings.

## Capacidades

- Generacion de embeddings de frase y pasaje para similitud semantica y recuperacion.
- Recuperacion cross-script: consultas en banglish (bangla romanizado) contra documentos en bangla nativo y viceversa.
- Manejo de texto code-mixed bangla-ingles.
- Busqueda semantica densa y combinacion con BM25 para busqueda hibrida.
- Soporte para pipelines RAG y extraccion de caracteristicas (feature-extraction).
- Compatible con text-embeddings-inference y endpoints compatibles.
- Multilingue limitado a bn y en (con variantes romanizadas y code-mixed).

## Casos de uso

- Busqueda semantica en bangla y banglish: el modelo permite indexar documentos en escritura bengali y consultarlos tanto en bangla nativo como en banglish, algo critico para usuarios que escriben bangla con alfabeto latino en buscadores y chats.
- Pipelines RAG para asistentes en bangla: al generar embeddings compactos de 107 M de parametros, puede desplegarse en infraestructura modesta para recuperar pasajes relevantes antes de pasarlos a un LLM generador.
- Busqueda hibrida en comercio electronico: combinado con BM25 (w=0.10), mejora el nDCG@10 en dominios como WANDS-en (64,84 denso frente a 69,85 hibrido), util para catalogo de productos con consultas coloquiales.
- Atencion al cliente automatizada en bengali: recuperacion de respuestas frecuentes en centros de soporte donde los usuarios mezclan bangla, banglish e ingles.
- Deduplicacion y agrupacion de documentos: similitud semantica para clusterizar noticias o tickets en bangla sin depender de modelos multilingues grandes.
- Sistemas de preguntas y respuestas sobre corpus indicos: evaluado en IndicQA-bn y Belebele-bn, adecuado para recuperar pasajes de soporte en asistentes de dominio.
- Filtrado de contenido y moderacion: embeddings para detectar similitud entre mensajes y patrones conocidos en comunidades bangla.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Belebele-bn-Latn (romanizado, zero-shot) | nDCG@10 denso | 77,35 |
| Belebele-bn-Latn (romanizado, zero-shot) | Recall@10 denso | 88,44 |
| Belebele-bn-Latn (romanizado, zero-shot) | MRR@10 denso | 73,80 |
| Belebele-bn (bangla nativo, zero-shot) | nDCG@10 denso | 88,20 |
| Belebele-bn (bangla nativo, zero-shot) | nDCG@10 hibrido BM25 w=0.10 | 90,06 |
| IndicQA-bn-eval (250 docs, zero-shot) | nDCG@10 denso | 83,91 |
| IndicQA-bn-eval (250 docs, zero-shot) | nDCG@10 hibrido BM25 w=0.10 | 90,10 |
| MIRACL-bn-dev (297k docs, in-domain) | nDCG@10 denso | 77,80 |
| MIRACL-bn-dev (297k docs, in-domain) | nDCG@10 hibrido BM25 w=0.10 | 78,70 |
| WANDS-en (e-commerce, zero-shot) | nDCG@10 denso | 64,84 |
| WANDS-en (e-commerce, zero-shot) | nDCG@10 hibrido BM25 w=0.10 | 69,85 |
| BanglaTLit-bn-test (cross-script, in-domain) | nDCG@10 denso | 99,21 |
| BanglaTLit-bn-test (cross-script, in-domain) | Recall@10 denso | 99,56 |
| BanglaTLit-bn-test (cross-script, in-domain) | MRR@10 denso | 99,09 |
| Dakshina-bn-test (cross-script, in-domain) | nDCG@10 denso | 99,71 |
| Dakshina-bn-test (cross-script, in-domain) | Recall@10 denso | 99,88 |
| Dakshina-bn-test (cross-script, in-domain) | MRR@10 denso | 99,66 |

El autor resume en la model card: 0,774 frente a 0,387 nDCG@10 en bengali romanizado zero-shot y 0,833 frente a 0,849 en la media de bangla nativo (denso). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~107 M de parametros, el modelo ocupa aproximadamente 0,4 GB en fp32 y en torno a 0,2 GB en fp16, mas el espacio de activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es suficiente; para cargas de indexacion masiva se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: si, incluso en GPUs de gama baja o en CPU para lotes pequenos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta endpoints_compatible en el Hub), y servidores de embeddings compatibles; no se mencionan GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 bangla romanizado (zero-shot) | nDCG@10 bangla nativo (media densa) | Licencia |
|---|---|---|---|---|---|
| banglatok-embed-base | ~107 M | no disponible | 0,774 | 0,833 | CC-BY-SA-4.0 |
| BGE-M3 | ~568 M (5,3x mayor segun el autor) | no disponible | no disponible | no disponible | MIT (segun el autor del modelo comparado) |
| multilingual-e5-base | no disponible | no disponible | 0,387 (dato citado por el autor) | no disponible | MIT |
| multilingual-e5-large | no disponible | no disponible | no disponible | 0,849 (dato citado por el autor) | MIT |

La comparativa se basa en los datos que el autor incluye en la model card; no se dispone de resultados independientes para el resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- El modelo solo cubre bn y en (incluido banglish); no es un modelo multilingue generalista.
- No se detalla la longitud maxima de contexto, lo que supone un riesgo para pasajes largos en produccion.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir-al-igual: puede ser restrictiva para uso comercial propietario sin revision legal.
- Como modelo de embeddings, no genera texto ni razona: cualquier alucinacion proviene del LLM que consuma los pasajes recuperados.
- No se especifican sesgos conocidos ni evaluaciones de robustez fuera de los datasets citados.
- El modelo tiene pocas descargas y likes en el Hub en el momento de la ficha, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/iamaber/banglatok-embed-base
- Repositorio del proyecto: https://github.com/iamaber/banglatok-embed
- Tokenizador: https://huggingface.co/iamaber/banglatok-bn-bpe-28k
- Repositorio del tokenizador: https://github.com/iamaber/banglatok
- Playground del tokenizador: https://huggingface.co/spaces/iamaber/banglatok-playground
