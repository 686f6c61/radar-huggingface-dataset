# ggufvault/all-MiniLM-L6-v2-GGUF

## Resumen

`ggufvault/all-MiniLM-L6-v2-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, publicado por el usuario ggufvault. No es un modelo nuevo: es una redistribucion cuantizada del MiniLM-L6-v2 original de Sentence Transformers, pensada para su uso en motores basados en llama.cpp (Ollama, LM Studio, Jan, Open WebUI) como generador de embeddings para pipelines de RAG y busqueda semantica local.

El modelo base es un transformer tipo BERT (BertModel) de 22.565.376 parametros y 6 capas, con una ventana de contexto maxima de 512 tokens y salida de embeddings de 384 dimensiones. Su relevancia actual radica en que permite ejecutar recuperacion semantica completamente en local con un consumo de memoria minimo (el fichero Q4_K_M ocupa 0,02 GB y requiere aproximadamente 0,6 GB de RAM/VRAM), lo que lo hace apto para entornos con recursos muy limitados.

El repositorio ofrece cinco niveles de cuantizacion (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) bajo licencia Apache 2.0, con soporte exclusivo para ingles. Al ser una cuantizacion de un modelo de embeddings y no un modelo generativo, sus capacidades se limitan a extraccion de caracteristicas y similitud entre frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel (transformer encoder, 6 capas, 384 dimensiones de embedding) |
| Parametros totales | 22.565.376 (aproximadamente 23M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en PyTorch, TF, ONNX, OpenVINO y Rust) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `nreimers/MiniLM-L6-H384-uncased`, con 6 capas, 384 dimensiones ocultas y 22,5 millones de parametros. Produce embeddings de frase de 384 dimensiones mediante pooling (la model card sugiere `--pooling mean` en llama-server). No es un modelo autoregresivo ni generativo: su salida es un vector de representacion, no texto.

Los datos de entrenamiento del modelo base incluyen los conjuntos `s2orc`, `flax-sentence-embeddings/stackexchange_xml`, `ms_marco`, `gooaq`, `yahoo_answers_topics` y `code_search_net`, orientados a pares de frases y recuperacion de informacion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo de embeddings no son aplicables de forma estandar). La cuantizacion se realizo con llama.cpp mediante cuantizacion directa de precision (K-quants) y la model card indica que esta ajustada para similitud coseno en RAG.

## Capacidades

- Generacion de embeddings de frase de 384 dimensiones para similitud semantica.
- Extraccion de caracteristicas (`feature-extraction`) y similitud entre frases (`sentence-similarity`).
- Recuperacion semantica y busqueda vectorial para pipelines de RAG.
- Procesamiento de textos en ingles de hasta 512 tokens.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode) ni capacidades de audio.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Recuperacion semantica en RAG local: el modelo genera embeddings de fragmentos de documentos y consultas en ingles para un indice vectorial; su tamano de 0,02 GB en Q4_K_M permite ejecutarlo en la misma maquina que el modelo generativo sin competir por VRAM.
- Busqueda semantica en bases de conocimiento internas: con 512 tokens de contexto por fragmento, es adecuado para indexar articulos, FAQs o documentacion tecnica en ingles y recuperar los pasajes mas relevantes por similitud coseno.
- Deduplicacion y agrupacion de textos: calcular embeddings de registros o tickets y agrupar por distancia coseno para detectar duplicados o clusters tematicos en conjuntos de datos en ingles.
- Clasificacion de texto por similitud a prototipos: comparar la representacion de una consulta con embeddings de etiquetas predefinidas para enrutar tickets o correos a categorias, sin necesidad de entrenar un clasificador.
- Filtrado previo en pipelines de atencion al cliente: usar el modelo como primera etapa de recuperacion (retriever) para seleccionar los documentos candidatos que luego se pasan a un LLM generativo.
- Despliegue en entornos con recursos muy limitados: con aproximadamente 0,6 GB de RAM/VRAM minimos, puede ejecutarse en contenedores pequenos, dispositivos edge o portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Moderacion y similitud de contenido: comparar mensajes entrantes con una lista de textos de referencia para detectar contenido cercano a patrones conocidos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,6 GB minimos segun la model card, para todas las cuantizaciones (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M).
- Tamano de los ficheros: F16 0,04 GB; Q8_0 0,03 GB; Q6_K 0,02 GB; Q5_K_M 0,02 GB; Q4_K_M 0,02 GB.
- GPU recomendadas: no se especifican modelos concretos; por el tamano del modelo cabe en cualquier GPU consumer, incluida una RTX 4090, y tambien en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 0,6 GB de VRAM disponible (incluidas GPU integradas y portatiles).
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean`), Ollama (`ollama run hf.co/ggufvault/all-MiniLM-L6-v2-GGUF:Q4_K_M`), LM Studio, Jan y Open WebUI. El modelo base tambien esta disponible en PyTorch, TensorFlow, ONNX, OpenVINO y Rust.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Recomendacion de la model card: Q4_K_M como opcion por defecto (equilibrio precision/velocidad, aproximadamente 4,85 bpw); Q8_0 como maxima calidad GGUF; F16 como referencia maestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ggufvault/all-MiniLM-L6-v2-GGUF | 22,5M | 512 | en | apache-2.0 | GGUF | Cuantizacion del MiniLM-L6-v2 para llama.cpp |
| sentence-transformers/all-MiniLM-L6-v2 | 22,5M | 512 | en | apache-2.0 | PyTorch, TF, ONNX, OpenVINO | Modelo base original, sin cuantizar |
| nreimers/MiniLM-L6-H384-uncased | no disponible | no disponible | en | no disponible | no disponible | Linea upstream del modelo base |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni validado para otros idiomas.
- Ventana de contexto limitada a 512 tokens: los textos mas largos deben fragmentarse antes de generar embeddings.
- Es un modelo de embeddings, no un generador: no produce texto, codigo ni respuestas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la similitud coseno puede producir recuperaciones erroneas si los fragmentos son ambiguos o el dominio esta fuera de la distribucion de entrenamiento.
- La model card no documenta sesgos especificos del modelo base ni evaluaciones de robustez.
- La cuantizacion introduce perdida de precision respecto al modelo original; la model card no publica metricas de degradacion por nivel de cuantizacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar las condiciones del modelo base upstream.
- El repositorio tiene 857 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada; no hay evidencia publicada de validacion en produccion.
- La model card menciona soporte para Ollama, LM Studio, Jan y Open WebUI, pero no detalla versiones minimas de estas herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Linea upstream: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q4_K_M.gguf
- Fichero F16: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-F16.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF/resolve/main/all-MiniLM-L6-v2-Q5_K_M.gguf
