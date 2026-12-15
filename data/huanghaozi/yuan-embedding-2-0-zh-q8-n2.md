# huanghaozi/Yuan-embedding-2.0-zh-Q8-N2

## Resumen

Yuan-embedding-2.0-zh-Q8-N2 es una re-cuantizacion a INT8 del modelo de embeddings chino IEITYuan/Yuan-embedding-2.0-zh, publicada por el usuario huanghaozi y orientada especificamente a servidores Linux ARM64 con extensiones SVE2 (128 bits) e I8MM. No es un modelo generativo: es un modelo de representacion de frases (feature-extraction) que produce vectores de 1024 dimensiones normalizados para busqueda semantica y recuperacion de informacion en chino.

El modelo conserva la arquitectura original (24 capas, 16 cabezas de atencion) y aplica un esquema de cuantizacion estatico/dinamico hibrido: suavizado de canales de entrada, pesos INT8 por canal de salida, activaciones INT8 dinamicas por token, acumulacion INT32 y compensacion del sesgo de redondeo, manteniendo la proyeccion de salida en FP32. Se distribuye en un formato binario propietario (cabecera `YUAN8N24`) que solo carga su motor acompanante, no GGUF ni Transformers.

Su relevancia radica en cubrir un nicho concreto: despliegue de inferencia de embeddings en servidores ARM64 (Neoverse N2) con un gateway HTTP multi-NUMA y soporte de la API de OpenAI, algo poco habitual en el ecosistema de modelos de embeddings abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (24 capas, 16 cabezas de atencion, segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (510 tokens de contenido + [CLS] y [SEP]) |
| Tipos de cuantizacion | INT8 (pesos por canal de salida, activaciones dinamicas por token), FP16 en atencion, FP32 en proyeccion de salida |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propio `yuan.q8` (cabecera `YUAN8N24`), `tokenizer.json`; incompatible con GGUF y Transformers |
| Dimension del embedding | 1024 (unidad, normalizado L2) |
| Pooling | Media sobre posiciones validas de la ultima capa (modo `gguf-mean` por defecto; `projected` opcional) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

El modelo base IEITYuan/Yuan-embedding-2.0-zh es un encoder tipo BERT de 24 capas y 16 cabezas de atencion, entrenado para tareas de similitud de frases y recuperacion en chino. Esta version Q8-N2 no reentrena el modelo: re-cuantiza los pesos originales y los pre-dispone en memoria para instrucciones SVE2 de 128 bits e I8MM de ARM64.

El esquema de cuantizacion combina suavizado de canales de entrada, cuantizacion INT8 por canal de salida para pesos, cuantizacion dinamica INT8 por token para activaciones, acumulacion en INT32 y una compensacion de sesgo de redondeo mediante media. La atencion admite tres rutas: probabilidades de 8 bits, dos multiplicaciones enteras con residuo de redondeo, o FP16. La proyeccion de salida se mantiene en FP32. El pooling por defecto es media sobre posiciones validas de la ultima capa seguida de normalizacion L2; existe un modo `projected` que aplica antes la proyeccion con sesgo del modelo original (primeras 1024 filas). No se dispone de datos sobre el volumen o composicion del dataset de entrenamiento original ni sobre si hubo RLHF/DPO (no aplica a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de frases en chino con vectores de 1024 dimensiones normalizados L2, comparables por producto escalar.
- Recuperacion de informacion y busqueda semantica (retrieval) sobre corpus en chino.
- Similitud de frases (sentence-similarity) para deduplicacion, clustering y ranking.
- Extraccion de caracteristicas (feature-extraction) como tarea principal del pipeline.
- Soporte de pooling configurable (`gguf-mean` por defecto, `projected` opcional) para compatibilidad con bases vectoriales existentes.
- Servidor HTTP con endpoints compatibles con la API de OpenAI (`/v1/embeddings`) y endpoints nativos de llama.cpp (`/embedding`, `/embeddings`).
- Gateway multi-NUMA con afinidad de CPU y memoria (MPOL_BIND) y planificacion compartida entre peticiones individuales y en lote.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones en chino: indexar documentos con `yuan.q8` y consultar con el mismo espacio vectorial; los 1024 dimensiones normalizados permiten usar producto escalar directo en bases como FAISS, Milvus o Qdrant.
- Deduplicacion y clustering de contenidos: agrupar noticias, tickets o productos similares mediante similitud coseno sobre los embeddings generados.
- Sistemas de recomendacion basados en contenido: representar items y usuarios en el mismo espacio vectorial para recuperacion top-k.
- Motor de FAQ o atencion al cliente: emparejar preguntas de usuarios con respuestas predefinidas mediante recuperacion semantica; el limite de 512 tokens cubre consultas tipicas.
- RAG (retrieval-augmented generation) en chino: usar el modelo como retriever en pipelines donde el generador sea otro modelo; el gateway HTTP facilita la integracion con servicios existentes.
- Despliegue en servidores ARM64 (Neoverse N2) con multiples nodos NUMA: el gateway lanza una instancia por nodo y reparte peticiones, aprovechando SVE2 e I8MM para throughput.
- Compatibilidad con clientes existentes de llama.cpp: los endpoints nativos y `--legacy-embedding` permiten sustituir servidores previos sin reescribir clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MTEB, C-MTEB, etc.) en la informacion disponible. La model card solo reporta una verificacion numerica en un dispositivo OnePlus con NEON I8MM y ruta PV8 por defecto:

| Prueba | Resultado |
|---|---|
| Cosine media (gguf-mean, textos sinteticos de longitud completa vs. FP32) | 0.99855 |
| Cosine minima | 0.99819 |
| Recuperacion corta (8 consultas) | 8/8 aciertos |
| Tamano de muestra | 24 textos sinteticos de longitud completa + 8 pares cortos |

La model card advierte explicitamente que esta muestra es de regresion y no representa la calidad de recuperacion en produccion. No hay datos de throughput medidos en hardware N2 real; el autor indica que deben obtenerse con `bash n2.sh tune --node 0` y `bash n2.sh api-bench` en la maquina objetivo.

## Requisitos de hardware

- Entorno obligatorio: Linux ARM64 con SVE2, FP16 e I8MM. En x86-64 o ARM sin estas extensiones el motor no es funcional segun la documentacion.
- Tamano del artefacto: el repo ocupa 0.9 GB; el paquete completo `yuan-n2-q8-1024-gateway.tar.gz` incluye modelo, tokenizer, codigo, motor estatico y datos de prueba.
- VRAM: no aplica; la inferencia es en CPU (el motor usa afinidad de hilos y MPOL_BIND por nodo NUMA). No se especifica RAM minima, aunque el modelo INT8 requiere del orden de 1 GB de memoria para pesos mas el overhead del runtime.
- GPU recomendadas: no disponible (el modelo esta disenado para CPU ARM64).
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: motor propio `n2.sh` (modos `topology`, `serve`, `tune`, `api-bench`), gateway HTTP compatible con OpenAI y llama.cpp; servicio systemd mediante `install-service.sh` en Debian 12 ARM64. No es compatible con vLLM, Ollama, TGI ni llama.cpp para cargar `yuan.q8`.
- Latencia y throughput: no disponibles; deben medirse en el hardware N2 objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| Yuan-embedding-2.0-zh-Q8-N2 (este) | no disponible | 512 tokens | 1024 | Apache-2.0 | Binario `yuan.q8`, motor propio ARM64 | Solo chino; requiere SVE2 e I8MM |
| IEITYuan/Yuan-embedding-2.0-zh (base) | no disponible | 512 tokens | 1024 | Apache-2.0 | Pesos originales (Transformers) | Modelo de referencia sin cuantizar; no optimizado para ARM64 |
| BGE-large-zh-v1.5 | ~326M | 512 tokens | 1024 | MIT | safetensors, GGUF, ONNX | Alternativa popular en chino; ecosistema amplio y multiplataforma |
| M3E-base | ~102M | 512 tokens | 768 | MIT | safetensors, ONNX | Mas ligero, dimension menor; menor calidad esperada en retrieval |

La ventaja diferencial de este modelo es el despliegue optimizado para ARM64 con SVE2/I8MM y gateway multi-NUMA; su desventaja es la falta de compatibilidad con ecosistemas estandar (Transformers, llama.cpp, vLLM) y la ausencia de benchmarks publicados que permitan comparar calidad frente a BGE o M3E.

## Limitaciones y advertencias

- Solo soporta chino; no hay evidencia de rendimiento en otros idiomas.
- Limite estricto de 512 tokens: los textos mas largos se truncan a los primeros 510 tokens de contenido, lo que puede perder informacion relevante.
- La cuantizacion INT8 y las aproximaciones en atencion pueden alterar el orden de candidatos con similitudes muy cercanas, segun advierte la model card.
- Formato de pesos propietario (`YUAN8N24`): no se puede cargar con Transformers, llama.cpp ni GGUF; obliga a usar el motor del autor.
- Dependencia de hardware especifico: requiere Linux ARM64 con SVE2, FP16 e I8MM; no funciona en x86-64 ni en ARM sin esas extensiones.
- Compatibilidad de espacios vectoriales: las consultas y los documentos deben generarse en el mismo espacio (`gguf-mean` o `projected`); mezclar espacios invalida la busqueda. Las bases creadas con v1.0.0 necesitan migracion explicita.
- Sin benchmarks publicados de calidad de recuperacion; la unica validacion es una muestra sintetica de 24 textos y 8 consultas.
- El gateway solo escucha en localhost por defecto; para exposicion externa hay que configurar `YUAN_HOST` y anadir la capa de seguridad correspondiente.
- El autor advierte que una recalibracion de la cuantizacion puede producir pesos distintos a los publicados, por lo que conviene verificar los SHA-256 incluidos en la model card.
- Licencia Apache-2.0: uso comercial permitido con atribucion y conservacion de avisos; revisar las obligaciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huanghaozi/Yuan-embedding-2.0-zh-Q8-N2
- Modelo base: https://huggingface.co/IEITYuan/Yuan-embedding-2.0-zh
- Repositorio de inferencia: https://github.com/huanghaozi/yuan-embedding-n2
- Paquete offline v1.1.0: https://github.com/huanghaozi/yuan-embedding-n2/releases/tag/v1.1.0
- Documentacion de API y parametros: https://github.com/huanghaozi/yuan-embedding-n2/blob/v1.1.0/GATEWAY.md
- Pesos `yuan.q8`: https://huggingface.co/huanghaozi/Yuan-embedding-2.0-zh-Q8-N2/resolve/main/yuan.q8
- Tokenizer: https://huggingface.co/huanghaozi/Yuan-embedding-2.0-zh-Q8-N2/resolve/main/tokenizer.json
- Licencia: https://huggingface.co/huanghaozi/Yuan-embedding-2.0-zh-Q8-N2/blob/main/LICENSE
- Model card original: https://huggingface.co/huanghaozi/Yuan-embedding-2.0-zh-Q8-N2/blob/main/MODEL_CARD.md
- Resumen de origen: https://huggingface.co/huanghaozi/Yuan-embedding-2.0-zh-Q8-N2/blob/main/SOURCE.txt
