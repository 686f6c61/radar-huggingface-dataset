# DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf

## Resumen

`gemma-4-31B-it-ik-IQ4_NT.gguf` es una cuantizacion en formato GGUF del modelo `google/gemma-4-31B-it` de Google, publicada por el usuario DZgas en Hugging Face. El archivo pesa 18 GB y esta generado con la herramienta `ik_llama.cpp` (version 25.12.2026) empleando cuantizacion mixta por capas: `IQ5_K` para los embeddings de tokens, `IQ6_K` para todas las capas de atencion y `IQ4_NT` para las capas feed-forward. El proceso de cuantizacion requirio 33 293 742,51 ms (aproximadamente 9 horas y 15 minutos).

El modelo subyacente es una variante instruct (`-it`) de la familia Gemma 4 con 31B de parametros y licencia Apache 2.0 segun los metadatos del repositorio. Esta cuantizacion concreta esta disenada para ejecutar el modelo en hardware con recursos limitados (CPU o GPU con VRAM moderada), priorizando la retencion de calidad en contexto largo e idiomas no ingleses, que segun el autor son los aspectos mas penalizados por las cuantizaciones agresivas Q3-Q4.

El repositorio complementario del mismo autor incluye variantes a 22 GB (`IQ5_K`) y 13 GB (`IQ3_NT`), lo que permite elegir el equilibrio entre tamano y calidad. Es relevante ahora porque el autor documenta systematicamente el orden de sensibilidad por capas de Gemma 4 31B y advierte de que la atencion global es el componente mas fragil del modelo, algo que no suele detallarse en cuantizaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-4-31B-it) |
| Parametros totales | 31B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por capas: token_embd IQ5_K, attn IQ6_K, ffn IQ4_NT; generada con `estimate-imatrix` de ik_llama.cpp |
| Idiomas soportados | no disponible en los metadatos; el autor indica que `estimate-imatrix` no sesga hacia el ingles y es seguro para idiomas no ingleses |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (18 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer de 31 000 millones de parametros en variante instruct. En esta ficha no se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; esos datos pertenecen a la model card original de Google y no estan incluidos en la informacion proporcionada.

La cuantizacion aplica un esquema de precision variable por tipo de tensor disenado a partir de pruebas empiricas del autor sobre cientos de variantes. Segun la documentacion del repositorio, la atencion global es la parte mas sensible del modelo, seguida de la atencion local y de `token_embd`, mientras que `ffn_down`, `ffn_up` y `ffn_gate` presentan sensibilidades similares entre si. Por eso se mantienen las capas de atencion en `IQ6_K` (no se bajan a IQ5_K ni a Q3) y el embedding en `IQ5_K`. El autor advierte explicitamente de que no debe reducirse la atencion global o local a Q3 ni inferior, ni `token_embd` por debajo de Q4, porque el modelo dejaria de reconocer palabras. Tambien senala que la cuantizacion del KV cache y los contextos muy largos son los escenarios que peor toleran Q3-Q4, y recomienda usar f16 para el contexto.

## Capacidades

- Generacion de texto general e instruct en castellano y otros idiomas, con la advertencia del autor de que los idiomas no ingleses se degradan mas que el ingles bajo cuantizacion Q3-Q4.
- Razonamiento de multiples pasos y conversacion multi-turno (capacidades heredadas del modelo base instruct; no se detallan en la informacion disponible).
- Soporte de contexto largo (segun el autor, la atencion global y el contexto largo son las areas mas sensibles a la cuantizacion, lo que implica que la cuantizacion esta optimizada para preservarlas).
- Capacidades de codigo, matematicas y tool calling: no disponibles de forma explicita en la documentacion proporcionada.
- Capacidades de vision: no disponibles.
- Etiquetas think y modo de razonamiento: no disponible en la informacion proporcionada.
- Ejecucion en CPU y en GPU via ik_llama.cpp, con soporte de OpenMP, AVX512, AVX512-VNNI y AVX512-BF16 en builds personalizadas.

## Casos de uso

- Despliegue en CPU de alto rendimiento: con 18 GB de pesos y soporte de ik_llama.cpp con `GGML_OPENMP`, `GGML_NATIVE`, AVX512 y AVX512-VNNI, el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada (el autor lo prueba en un Ryzen 5 7600). Es adecuado cuando se busca maxima calidad por byte en CPU.
- Equipos de desarrollo con GPU consumer de 24 GB (RTX 4090, RTX 3090): la variante IQ4_NT de 18 GB deja margen para el KV cache en f16 y un contexto razonable, respetando la recomendacion del autor de no cuantizar el cache.
- Asistentes de atencion al cliente multilingues: el autor senala que `estimate-imatrix` no introduce sesgo hacia el ingles, lo que hace esta cuantizacion apta para atender usuarios en castellano y otros idiomas con menor perdida de calidad.
- Analisis de documentos largos con ventanas de contexto extensas: la preservacion de atencion global en IQ6_K esta orientada precisamente a mantener calidad en contexto largo, donde otras cuantizaciones Q4 fallan.
- Experimentacion en investigacion: el formato GGUF y el soporte de ik_llama.cpp permiten comparar experimentalmente la variante IQ4_NT (18 GB), IQ5_K (22 GB) e IQ3_NT (13 GB) en la misma pipeline y medir el impacto de la cuantizacion por capa.
- Pipelines de generacion de codigo y razonamiento en entornos con VRAM limitada: al ser una variante `-it`, es apta para asistencia de programacion, siempre que se acepte la perdida de calidad inherente a IQ4_NT en tareas sensibles.
- Reproducibilidad de cuantizaciones: el repositorio documenta comandos de compilacion concretos (`cmake` con Ninja, `-DGGML_AVX512=ON`, etc.) que permiten reproducir el entorno de ejecucion en Windows via msys2-ucrt64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion del repositorio no incluye metricas numericas de MMLU, HumanEval, GSM8K ni otras evaluaciones comparativas; solo incluye observaciones cualitativas del autor sobre la degradacion observada al bajar precision en cada tipo de capa.

## Requisitos de hardware

- VRAM estimada para inferencia: 18 GB solo para los pesos en IQ4_NT. A esto hay que sumar el KV cache, que segun el autor debe mantenerse en f16 para contexto, lo que incrementa el requisito total.
- GPU recomendadas: GPUs con 24 GB o mas de VRAM (RTX 4090, RTX 3090, A6000, A100 40 GB/80 GB, H100) para poder mantener el KV cache en f16 con contexto amplio.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas de VRAM (RTX 3090, RTX 4090, RTX 5090). En GPUs de 16 GB no cabe en esta cuantizacion; la alternativa del mismo autor es la variante IQ3_NT de 13 GB, aunque el propio autor advierte contra bajar atencion o embeddings a Q3.
- Opciones de despliegue: exclusivamente `ik_llama.cpp` (fork de llama.cpp con soporte de cuantizaciones IQ y `estimate-imatrix`). El autor indica que es necesario compilarlo manualmente, con ejemplo de build para Windows via msys2-ucrt64 y flags `GGML_OPENMP=ON`, `GGML_NATIVE=ON`, `GGML_AVX512=ON`, `GGML_AVX512_VNNI=ON`, `GGML_AVX512_BF16=ON`. No se menciona compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible. El autor menciona un Ryzen 5 7600 como plataforma de build CPU-only, pero no publica cifras de tokens por segundo.
- Tiempo de cuantizacion: 33 293 742,51 ms (9h 15m) con la configuracion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-ik-IQ4_NT (este) | 31B | GGUF | 18 GB | apache-2.0 | atencion IQ6_K, embed IQ5_K, ffn IQ4_NT |
| gemma-4-31B-it-ik-IQ5_K | 31B | GGUF | 22 GB | apache-2.0 | misma familia, mayor fidelidad |
| gemma-4-31B-it-ik-IQ3_NT | 31B | GGUF | 13 GB | apache-2.0 | misma familia, menor tamano y calidad |
| google/gemma-4-31B-it (original) | 31B | safetensors (presumiblemente) | no disponible | no disponible en esta ficha | modelo base de referencia |

No se dispone de datos de benchmarks ni de otras alternativas de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las tres variantes de cuantizacion publicadas por el mismo autor.

## Limitaciones y advertencias

- Las cuantizaciones Q3-Q4 degradan notablemente el rendimiento en contexto largo y en idiomas distintos del ingles, segun el propio autor.
- No debe cuantizarse el KV cache; el autor recomienda usar f16 para el contexto.
- La atencion global es la parte mas fragil del modelo: bajarla a IQ5_K o inferior produce perdida de calidad perceptible. Bajar atencion global/local a Q3 o inferior deja el modelo inutilizable.
- `token_embd` por debajo de Q4 provoca que el modelo deje de reconocer palabras en general.
- El modelo requiere compilar `ik_llama.cpp` manualmente; no funciona con implementaciones estandar de llama.cpp sin el soporte de cuantizaciones IQ/`estimate-imatrix`.
- El repositorio registra 0 descargas y 0 likes, y fue creado el 29 de diciembre de 2026: no hay validacion comunitaria ni evidencia independiente de la calidad de esta cuantizacion concreta.
- Licencia apache-2.0 segun los metadatos, lo que permite uso comercial, pero debe verificarse contra la licencia original de `google/gemma-4-31B-it`, que no figura en la informacion proporcionada.
- No se proporcionan datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf
- Variante IQ5_K (22 GB): https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ5_K.gguf
- Variante IQ3_NT (13 GB): https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf
- Modelo base: google/gemma-4-31B-it (sin enlace en la informacion proporcionada)
