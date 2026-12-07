# axsapronov/FRIDA-Embeddings-V2-2B-Legal

## Resumen

FRIDA-Embeddings-V2-2B-Legal es un fine-tune por LoRA de la modelo de embeddings ai-forever/FRIDA-Embeddings-V2-2B, especializado en recuperación semántica (retrieval) sobre legislación rusa y jurisprudencia. Lo desarrolla el usuario axsapronov y está pensado como pieza de recuperación de un asistente RAG jurídico en producción («Усидчивый Юрист» / LawIQ). Su relevancia radica en que adapta un modelo denso de 2.213 millones de parámetros al dominio legal ruso manteniendo intacta la compatibilidad con el stack de sentence-transformers y con las dimensiones Matryoshka de la base.

El modelo parte del backbone Qwen3.5-2B de FRIDA V2, conserva la arquitectura de embeddings densos con pooling de último token y añade una rama multivector (token-level) heredada sin modificar. La adaptación se realizó sobre la rama densa con LoRA (r=32, incluyendo embed_tokens), con ventana de 1024 tokens y aproximadamente 50.000 pares consulta-documento extraídos de 2,1 millones de fragmentos de datos legales rusos abiertos.

Es una sustitución directa (drop-in) de Roflmax/bge-m3-russian-legal: mismos vectores de 1024 dimensiones, mismo stack de bases de datos vectoriales y misma interfaz de inferencia. Se distribuye con licencia MIT, en ruso e inglés, y con variantes cuantizadas AWQ W4A16 para vLLM y GGUF Q8_0 para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5-2B) con pooling de último token y rama multivector heredada; fine-tune LoRA sobre la rama densa |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento del fine-tune) |
| Tipos de cuantizacion | bf16 (repo principal), AWQ W4A16 (repo separado), GGUF Q8_0 (repo separado) |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal); AWQ y GGUF en repositorios separados |
| Dimensiones de embedding | 2048 nativas, Matryoshka 1024/512; rama multivector 128 con MRL 64/32 |
| Libreria / pipeline | sentence-transformers / feature-extraction |
| Modelo base | ai-forever/FRIDA-Embeddings-V2-2B |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso construido sobre el backbone Qwen3.5-2B de FRIDA V2. La representación principal se obtiene mediante pooling del último token (dense), con dimensiones nativas de 2048 y truncamiento Matryoshka a 1024 y 512. Adicionalmente conserva una rama multivector a nivel de token (128 dimensiones, con MRL 64/32) que se mantuvo congelada durante el entrenamiento y que no fue reevaluada en esta adaptación. La combinación de ambas ramas permite un esquema de dos etapas: recuperación densa seguida de reranking MaxSim.

El entrenamiento consistió en un fine-tune LoRA con rango 32 aplicado a la rama densa, incluyendo los embeddings de tokens (embed_tokens), con una longitud de contexto de 1024 tokens. El conjunto de datos se compone de aproximadamente 50.000 pares consulta-documento construidos a partir de 2,1 millones de fragmentos de datos legales rusos abiertos, incluyendo los datasets RusLawOD, resoluciones de tribunales federales, actos del pleno del Tribunal Supremo ruso y un benchmark de contradicciones legales. No se especifica en la información disponible si hubo fases de RLHF o DPO; el procedimiento descrito es un ajuste supervisado de pares de recuperación.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de documentos (retrieval).
- Representaciones densas con soporte Matryoshka (2048/1024/512) para truncado eficiente del vector.
- Rama multivector a nivel de token (128/64/32) heredada para reranking tipo MaxSim.
- Especialización en dominio legal ruso: legislación, jurisprudencia y actos del Tribunal Supremo.
- Soporte bilingüe ruso-inglés.
- Compatible con sentence-transformers, vLLM y llama.cpp.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso ni generación de texto; su función es exclusivamente feature-extraction.

## Casos de uso

- Recuperación en asistentes RAG jurídicos: el modelo indexa fragmentos de legislación y jurisprudencia rusa y devuelve los pasajes más relevantes para una consulta, con vectores de 1024 dimensiones compatibles con bases vectoriales existentes.
- Sustitución directa de Roflmax/bge-m3-russian-legal: al compartir dimensión y stack, permite migrar un pipeline de recuperación legal sin reindexar ni cambiar la infraestructura.
- Búsqueda de precedentes judiciales: recuperación de resoluciones del Tribunal Supremo y plenos relevantes para un caso concreto mediante similitud semántica.
- Verificación de contradicciones normativas: usando el dataset de contradicciones legales, el modelo ayuda a localizar normas potencialmente conflictivas en corpus extensos.
- Reranking en dos etapas: la rama densa recupera candidatos y la rama multivector (MaxSim) refina el orden, útil en pipelines de alta precisión legal.
- Despliegue con cuantización en producción: las variantes AWQ (1,73 GB) y GGUF Q8_0 (1,9 GB) permiten servir el modelo en infraestructura con memoria limitada manteniendo el dominio legal.
- Indexación multilingüe ru-en para despachos o plataformas que operan con documentación en ambos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) para recuperación legal rusa:

| Dataset | Recall@5 | nDCG@10 |
|---|---|---|
| plenum | 42,1 | 35,5 |
| parlorsky | 1,2 | 79,3 |
| MIRACL-ru | 6,1 | 12,4 |
| norm-precision | 68,6 | 59,3 |
| RusLawOD | 51,8 | 65,1 |

El autor indica que plenum Recall@5 de 42,1 supone +11,8 respecto al baseline de producción bge-m3 y +1,9 respecto a FRIDA out-of-box, y que MIRACL-ru nDCG@10 de 12,4 supera el 11,2 de la modelo base. Estos datos proceden del model-index de la model card y no han sido verificados de forma externa.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4,2 GB de pesos más overhead de activaciones para secuencias de hasta 1024 tokens.
- VRAM estimada con AWQ W4A16: alrededor de 1,73 GB de pesos, apto para GPUs de gama media.
- VRAM estimada con GGUF Q8_0: alrededor de 1,9 GB de pesos.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput en bf16; RTX 4090 y GPUs consumer con 8 GB o más para bf16; GPUs con 4-6 GB para las variantes cuantizadas.
- Cabe en GPU consumer: sí, tanto en bf16 (8 GB o más) como en las variantes AWQ y GGUF.
- Opciones de despliegue: sentence-transformers, vLLM (con la variante AWQ), llama.cpp (con la variante GGUF), y stacks compatibles con feature-extraction.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-Legal | 2,21 B | 1024 | 2048 / MRL 1024-512 | MIT | Legal ruso (fine-tune LoRA) |
| ai-forever/FRIDA-Embeddings-V2-2B | 2,21 B | no disponible | 2048 / MRL 1024-512 | MIT | Embeddings generales ru/en |
| Roflmax/bge-m3-russian-legal | no disponible | no disponible | 1024 | no disponible | Legal ruso |

El modelo se posiciona como alternativa especializada frente a la FRIDA base (misma arquitectura, pero sin adaptación legal) y como sustituto directo de bge-m3-russian-legal por compatibilidad de dimensión y stack. Los datos de rendimiento comparado solo están disponibles frente a estos dos referentes según lo declarado por el autor.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento; solo genera embeddings.
- La rama multivector no fue reevaluada en esta adaptación, por lo que su comportamiento en el dominio legal no está validado de forma específica.
- Contexto limitado a 1024 tokens: documentos legales largos deben fragmentarse.
- El rendimiento en parlorsky (Recall@5 de 1,2) es muy bajo, lo que sugiere un comportamiento desigual según el subconjunto del dominio.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de sesgo derivado de los corpus legales rusos utilizados en el entrenamiento; la cobertura se limita a las fuentes incluidas.
- Aunque la licencia es MIT, conviene revisar las condiciones de los datasets de origen para usos comerciales concretos.
- El soporte multilingüe se limita a ruso e inglés; no se garantiza rendimiento en otros idiomas.
- Para producción, validar el comportamiento en el subdominio legal específico antes de sustituir modelos ya desplegados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal
- Variante AWQ W4A16 (vLLM): https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ
- Variante GGUF Q8_0 (llama.cpp): https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF
- Modelo base: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- Repositorio FRIDA en GitHub: https://github.com/ai-forever/FRIDA
- Artículo sobre FRIDA V2 (RU): https://habr.com/ru/companies/sberbank/articles/1112312/
- Asistente jurídico LawIQ: https://lawiq.ru/
- Documentación de sentence-transformers: https://www.sbert.net/
