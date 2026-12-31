# ggufvault/bge-m3-GGUF

## Resumen
`ggufvault/bge-m3-GGUF` es la version cuantizada en formato GGUF del modelo de embeddings `BAAI/bge-m3`, publicada por el usuario ggufvault el 14 de diciembre de 2026. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a la generacion de embeddings densos para busqueda semantica y recuperacion aumentada por generacion (RAG). La cuantizacion la realiza ggufvault a partir del modelo base de BAAI usando llama.cpp, y el repositorio ofrece cinco variantes de precision: F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo base emplea la arquitectura XLM-RoBERTa (XLMRobertaModel) con 566.703.104 parametros y una ventana de contexto maxima de 8.194 tokens. Al estar cuantizado en GGUF, puede ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de GPU de gran capacidad, lo que lo convierte en una pieza practica para pipelines de RAG y busqueda semantica autoalojados. La licencia es MIT, igual que la del modelo original.

Su relevancia actual radica en que permite desplegar un modelo de embeddings multilingue de referencia en hardware modesto (a partir de ~1,1 GB de VRAM/RAM con Q4_K_M) manteniendo un equilibrio razonable entre calidad y huella de memoria. El repositorio acumula 5.027 descargas al cierre de 2026, lo que indica una adopcion moderada dentro del ecosistema de herramientas compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaModel (xlm-roberta) |
| Parametros totales | 566.703.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.194 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizacion estatica K-quant), con variantes PyTorch y ONNX disponibles en el modelo base |

Adicionalmente, los tamanos de archivo publicados en la model card son: F16 (0,92 GB), Q8_0 (0,63 GB), Q6_K (0,56 GB), Q5_K_M (0,53 GB) y Q4_K_M (0,50 GB). El tamano total del repositorio es de 3,1 GB.

## Arquitectura y entrenamiento
El modelo base, `BAAI/bge-m3`, se construye sobre la arquitectura XLMRobertaModel de 566 millones de parametros, un transformer encoder de tipo encoder-only orientado a generar representaciones vectoriales de texto. El modelo esta disenado para producir embeddings densos utilizables en tareas de sentence-similarity y busqueda semantica, con una ventana de contexto de 8.194 tokens.

El repositorio `ggufvault/bge-m3-GGUF` no modifica la arquitectura ni el entrenamiento originales: su aporte es la conversion del modelo a formato GGUF mediante llama.cpp con cuantizacion estatica K-quant de precision directa (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M). La model card indica que las cuantizaciones estan ajustadas para similitud coseno en RAG y que se soporta pooling de tipo media (`--pooling mean`) en el servidor de embeddings de llama.cpp. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades
- Generacion de embeddings densos para texto, orientada a similitud semantica y recuperacion de informacion.
- Tareas de sentence-similarity y feature-extraction.
- Uso en pipelines de RAG (recuperacion aumentada por generacion).
- Soporte de busqueda semantica por similitud coseno.
- Ejecucion en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con servidores de embeddings de llama.cpp (`llama-server --embeddings --pooling mean`).
- Soporte de cuantizacion multinivel para ajustar calidad frente a memoria.
- El modelo base incluye soporte multilingue (por su base XLM-RoBERTa), aunque la informacion proporcionada no detalla el listado concreto de idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Busqueda semantica en documentacion interna: el modelo genera embeddings de fragmentos con una ventana de 8.194 tokens y permite recuperar pasajes relevantes por similitud coseno, lo que es adecuado para corpus grandes donde se necesita precision de recuperacion.
- RAG autoalojado en infraestructura propia: con la variante Q4_K_M (0,50 GB) el modelo cabe en memoria pequena y puede servir como retriever en pipelines RAG sin depender de APIs externas.
- Sistemas de recomendacion basados en contenido: los embeddings permiten medir similitud entre articulos, noticias o productos y ordenar recomendaciones; la licencia MIT simplifica la integracion comercial.
- Deduplicacion y agrupamiento de documentos: al convertir textos en vectores densos se pueden agrupar documentos casi identicos o duplicados en bases de datos de conocimiento.
- Clasificacion de intenciones y enrutamiento de consultas: los embeddings producidos pueden alimentar clasificadores ligeros para redirigir consultas a distintos flujos de atencion.
- Deteccion de anomalias en textos: comparando embeddings de nuevos documentos frente a un corpus de referencia se pueden senalar contenidos fuera de distribucion.
- Complemento a motores de busqueda hibrida: combinado con busqueda por palabras clave, el modelo aporta la parte semantica a rankings hibridos (BM25 + vectorial).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y referencias a analisis de cuantizacion de terceros, pero no incluye tablas con metricas concretas (MMLU, HumanEval, GSM8K u otras) comparables.

## Requisitos de hardware
- VRAM/RAM estimada por variante, segun la model card: F16 ~1,5 GB; Q8_0 ~1,2 GB; Q6_K ~1,2 GB; Q5_K_M ~1,1 GB; Q4_K_M ~1,1 GB (incluye 1-2 GB de margen para KV-cache).
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por el tamano, cualquier GPU consumer con al menos 2 GB de VRAM libre puede alojar la variante cuantizada, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, las variantes Q4_K_M a Q8_0 son compatibles con GPU de gama baja y media; no se detalla una lista concreta de modelos (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien soporta ejecucion con sentence-transformers, PyTorch y ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/bge-m3-GGUF | 566.703.104 | 8.194 tokens | MIT | GGUF (F16 a Q4_K_M) | Cuantizacion del modelo base de BAAI para ejecucion local |
| BAAI/bge-m3 (modelo base) | 566.703.104 | 8.194 tokens | MIT | PyTorch / ONNX | Version original; requiere entorno sentence-transformers o equivalencia |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se han facilitado modelos comparables adicionales en la informacion proporcionada |

## Limitaciones y advertencias
- No se detallan sesgos conocidos en la informacion proporcionada; al ser un modelo derivado de XLM-RoBERTa, es previsible que herede sesgos del corpus de entrenamiento original, pero no se documentan.
- Riesgo de alucinacion: se trata de un modelo de embeddings, no de generacion de texto; no produce texto libre, aunque la calidad de la recuperacion depende de los documentos indexados.
- La lista de idiomas soportados no esta disponible; el modelo base es multilingue, pero no se concreta en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantias; debe conservarse el aviso de copyright.
- Es una cuantizacion de tercera parte (ggufvault), no la publicacion oficial de BAAI; conviene validar la calidad de la recuperacion en el dominio concreto antes de usarla en produccion.
- La precision se degrada con cuantizaciones mas agresivas (Q4_K_M es la mas agresiva disponible aqui); para tareas de alta sensibilidad semantica puede ser preferible Q8_0 o F16.
- La ventana de 8.194 tokens limita el tamano de cada fragmento indexado; documentos mas largos deben trocearse.
- No se ofrecen datos de latencia ni throughput; deben medirse en el entorno de despliegue.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/bge-m3-GGUF
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/bge-m3-GGUF/resolve/main/bge-m3-Q4_K_M.gguf
