# manoletre/LFM3-1.7B-QAD-Embed-Q5_K-GGUF

## Resumen

LFM3-1.7B-QAD-Embed-Q5_K-GGUF es una re-cuantizacion del checkpoint LFM3-1.7B-QAD-Q4_0 de Liquid AI, publicada por el usuario manoletre. El cambio respecto al original es acotado y quirurgico: se re-cuantiza de Q6_K a Q5_K el tensor `token_embd.weight` (la cabeza de embedding/salida, que esta atada a los pesos de embedding), mientras que el resto de tensores mantienen los mismos bytes que el checkpoint fuente. El resultado es un GGUF de 1.014.799.680 bytes (aproximadamente 1 GB) que reduce ligeramente el peso del modelo a costa de una perdida de precision en la capa de embedding.

El modelo subyacente, LFM3-1.7B, es un modelo de generacion de texto de Liquid AI con 1.728.801.600 parametros (1,73 mil millones) y arquitectura propia de la familia LFM (Liquid Foundation Models). Esta variante QAD (quantization-aware distillation) parte de un checkpoint ya entrenado para tolerar cuantizacion agresiva, lo que hace que la re-cuantizacion adicional del embedding tenga un impacto controlado en calidad.

Es relevante para quienes despliegan LFM3-1.7B en entornos con restricciones de memoria muy estrictas (movil, edge, contenedores pequenos) y quieren exprimir unos megabytes adicionales, o para quienes necesitan un checkpoint reproducible con hash verificado. No es un modelo nuevo ni un fine-tuning: es una variante de empaquetado con una receta de cuantizacion documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia LFM3 (Liquid AI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0 con embedding re-cuantizado a Q5_K (resto de tensores identicos al Q4_0 fuente) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 1.014.799.680 bytes |
| SHA-256 | a253dcef586eec6fdf290908049beced890d645f26746c7013bf279405978c57 |
| Modelo base | LiquidAI/LFM3-1.7B-GGUF (LFM3-1.7B-QAD-Q4_0.gguf) |
| Herramienta de cuantizacion | llama.cpp b12359 (llama-quantize) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base LFM3-1.7B de Liquid AI, un transformer de 1,73 mil millones de parametros. La informacion disponible no detalla la composicion interna (numero de capas, dimension oculta, tipo de atencion) ni los datos de entrenamiento del modelo original. Lo que si se documenta es el proceso de cuantizacion: el checkpoint fuente es un QAD (quantization-aware distillation) en Q4_0, disenado por Liquid AI para mantener calidad bajo cuantizacion de 4 bits.

La modificacion de esta ficha es una re-cuantizacion parcial. Mediante `llama-quantize --allow-requantize --token-embedding-type q5_k` sobre el Q4_0 fuente con tipo de salida Q4_0 y 8 hilos, se cambia unicamente el tensor `token_embd.weight` de Q6_K a Q5_K. El resto de payloads de tensores son byte-identicos al original. El autor referencia un estudio de compresion (QAD-COMPRESSION.md) con la receta y evaluacion, aunque los resultados numericos no se reproducen en la model card. No se documenta RLHF, DPO ni innovaciones de decodificacion especulativa para esta variante.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Ejecutable en llama.cpp y, por extension, en el ecosistema GGUF (Ollama, servidores compatibles con llama.cpp).
- Capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Aplicaciones moviles y edge con presupuesto de memoria muy ajustado: el fichero de ~1 GB y la reduccion del embedding a Q5_K permiten incluir el modelo en apps iOS/Android; de hecho, el autor lo selecciono para el PR #20 de su proyecto A Word A Day.
- Prototipado local en portatiles sin GPU dedicada: al ser GGUF Q4_0 ejecutable con llama.cpp, se puede correr en CPU con RAM modesta para pruebas de generacion de texto.
- Generacion de texto conversacional en asistentes ligeros: el tag conversational sugiere uso en dialogos de un solo turno o multi-turno corto, aunque el contexto maximo no esta documentado.
- Despliegue en contenedores pequenos o funciones serverless con limite de memoria: el tamano de 1 GB facilita empaquetar el modelo junto al runtime sin superar cuotas estrictas.
- Reproducibilidad y auditoria de artefactos: el SHA-256 publicado y la receta exacta de `llama-quantize` permiten verificar la cadena de custodia del checkpoint en pipelines de CI.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de bajar el embedding de Q6_K a Q5_K frente al Q4_0 original en tareas de generacion, usando la misma infraestructura llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un estudio de compresion enlazado (QAD-COMPRESSION.md) con receta y evaluacion, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 1,0-1,2 GB para el fichero de pesos; con overhead de contexto y runtime de llama.cpp, prever aproximadamente 1,5-2,5 GB de memoria total, dependiendo de la longitud de contexto configurada (no documentada).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes. A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (version b12359 o compatible), Ollama, servidores de inferencia basados en llama.cpp y cualquier runtime que acepte GGUF. vLLM y TGI no soportan GGUF de forma nativa en configuracion estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-QAD-Embed-Q5_K (esta ficha) | 1,73 B | no disponible | Q4_0 + embedding Q5_K | LFM Open License v1.0 | Re-cuantizacion parcial de 1 GB, hash verificado |
| LiquidAI/LFM3-1.7B-GGUF (QAD-Q4_0) | 1,73 B | no disponible | Q4_0 con embedding Q6_K | LFM Open License v1.0 | Checkpoint fuente; ligeramente mayor |
| Otros modelos ~1,5-2 B en GGUF | ~1,5-2 B | variable | Q4_0 / Q4_K_M | variable | Comparativa generica; no se dispone de datos de rendimiento de esta variante |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La re-cuantizacion del embedding de Q6_K a Q5_K puede degradar ligeramente la calidad en tareas sensibles a la representacion de tokens (vocabulario raro, multilingue, codigo con identificadores inusuales); no se aportan metricas que cuantifiquen esa perdida.
- No es un modelo nuevo ni un fine-tuning: hereda todas las limitaciones, sesgos y riesgos de alucinacion del LFM3-1.7B original, que no estan documentados en la informacion disponible.
- Longitud de contexto e idiomas soportados no documentados; no asumir capacidades multilingues ni ventanas largas sin verificar contra el modelo base.
- Licencia LFM Open License v1.0: es una licencia "other" con terminos propios; es imprescindible revisar el fichero LICENSE antes de uso comercial, ya que puede imponer restricciones de atribucion o de uso.
- El autor es un tercero (manoletre), no Liquid AI; para produccion conviene validar el checkpoint contra el original y verificar el SHA-256 publicado.
- Requiere una version de llama.cpp compatible con la re-cuantizacion de embeddings (referencia b12359); versiones antiguas pueden no cargar el fichero correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/manoletre/LFM3-1.7B-QAD-Embed-Q5_K-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Checkpoint fuente Q4_0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/blob/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LFM3-1.7B-QAD-Q4_0.gguf
- PR de seleccion del checkpoint: https://github.com/manoletre/awordaday-ios/pull/20
- Estudio de compresion: https://github.com/manoletre/awordaday-ios/blob/devin/1795828545-qad-compression/bench/QAD-COMPRESSION.md
- llama.cpp (build b12359): https://github.com/ggml-org/llama.cpp/tree/b12359
