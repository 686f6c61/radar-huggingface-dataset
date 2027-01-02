# mradermacher/XORTRON-AWAKE-2027-i1-GGUF

## Resumen

XORTRON-AWAKE-2027-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base darkc0de/XORTRON-AWAKE-2027. Se trata de un modelo de aproximadamente 27.850 millones de parametros (unos 27,9 B) orientado a tareas conversacionales, distribuido en formato GGUF para su uso con motores de inferencia local como llama.cpp u Ollama.

El repositorio agrupa variantes cuantizadas con metodo imatrix (importancia ponderada), lo que permite reducir el peso del modelo desde los ~55,7 GB en precision completa (FP16) hasta rangos de 7-30 GB segun el nivel de cuantizacion. La creacion del repo data del 1 de enero de 2027, con actualizacion al dia siguiente, y acumula 0 descargas y 0 likes en el momento de la consulta.

Por su tamano (27,9 B) y su enfoque conversacional, el modelo se situa en la categoria de modelos densos de gama alta para despliegue en hardware de consumo con cuantizaciones agresivas (Q4, Q5) o en GPUs profesionales para precisiones mayores. La ficha no dispone de datos sobre arquitectura, entrenamiento, benchmarks ni licencia, que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado, con imatrix); modelo base en safetensors presumiblemente como origen, no confirmado |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, integracion de MoE, SSM, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica disponible en el repo es que las cuantizaciones se generaron con metodo imatrix/weighted (calculando importancias por tensor) a partir de darkc0de/XORTRON-AWAKE-2027, y que el tipo de conversion es "hf" segun los metadatos de la model card.

El repo agrupa variantes con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica un proceso de cuantizacion estandar de llama.cpp con la seguna generacion del pipeline. No consta informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa nativa, context scaling, etc.).

## Capacidades

- Generacion de texto en contexto conversacional (etiqueta "conversational" en el repo).
- Etiqueta "endpoints_compatible": el repo declara compatibilidad con los endpoints de Hugging Face, lo que sugiere un formato de chat estandar exportable.
- No consta soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.
- No consta soporte de vision, audio ni multimodalidad.
- No se especifican capacidades de razonamiento, codigo o matematicas mas alla de lo implicito en un modelo conversacional de 27,9 B.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional en local: con cuantizaciones Q4_K_M o Q5_K_M (aprox. 16-20 GB) puede ejecutarse en una GPU de 24 GB como la RTX 4090, adecuado para prototipos de chatbot desplegados por el usuario sin depender de API externa.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes Q3_K_M, Q3_K_L e IQ4_XS reducen el peso a 12-15 GB, encajando en tarjetas de 16 GB como la RTX 4080 o 4060 Ti 16 GB.
- Fine-tuning de bajo rango sobre el modelo base no aplica al GGUF, pero las cuantizaciones pueden servir como punto de partida para LoRA in situ en llama.cpp para adaptacion de dominio.
- Evaluacion y comparacion de estrategias de cuantizacion: el repo ofrece mas de 20 variantes (desde IQ1_S hasta Q6_K), util para estudiar el trade-off entre calidad y memoria en modelos de 27,9 B.
- Inferencia en entornos con CPU o Apple Silicon (Metal): las variantes Q2_K y Q2_K_S permiten ejecutar el modelo en equipos sin GPU dedicada, aunque con perdida notable de calidad.
- Integracion en pipelines de generacion conversacional por lotes: los motores compatibles con GGUF (llama.cpp, Ollama, LM Studio) permiten serializar y desplegar el modelo detras de una API HTTP local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): Q2_K ~8-10 GB; Q3_K_M ~12-14 GB; Q4_K_M ~16-18 GB; Q5_K_M ~20-22 GB; Q6_K ~24 GB; cuantizaciones de 1 bit (IQ1_S) ~5-7 GB. La cache KV anadira memoria segun contexto, no disponible.
- GPU recomendadas: H100 80 GB, A100 80 GB o L40S 48 GB para precisiones altas (Q6_K, Q5_K_M) con contexto largo; RTX 4090 24 GB o RTX 3090 para Q4_K_M/Q5_K_S; RTX 4080 16 GB, 4070 Ti Super 16 GB o 4060 Ti 16 GB para Q3_K_M/IQ4_XS.
- GPU de consumo: si cabe en RTX 4090, 3090 y tarjetas de 16 GB o mas con cuantizaciones Q4 o Q3. En tarjetas de 12 GB solo entran variantes de 2 bits (con calidad degradada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, y cualquier runtime que consuma GGUF con soporte imatrix. Compatible con endpoints OpenAI-style si se sirve con Ollama o llama-server.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XORTRON-AWAKE-2027-i1-GGUF | 27,9 B | no disponible | no disponible | GGUF cuantizado | 24+ cuantizaciones imatrix, sin benchmarks |
| Modelos densos de 27-32 B comparables (p. ej. familia Qwen, Gemma o Mistral de ese rango) | 27-32 B | 32K-128K (segun modelo) | Apache 2.0 / Gemma license | safetensors + GGUF | tienen benchmarks publicados y contextos documentados |
| Modelos MoE de activacion pequena (~3-8 B activos) | 30-47 B totales | 32K-128K | MIT / Apache 2.0 | safetensors + GGUF | menor coste de inferencia por token, mayor velocidad |

Los modelos comparables no se especifican en la informacion disponible. El autor (mradermacher) es conocido por cuantizar modelos publicos sin desarrollar el modelo original, por lo que no consta que exista una familia propietaria de la que derive este XORTRON.

## Limitaciones y advertencias

- La licencia no esta declarada en el repo. No es posible determinar si se permite uso comercial. Se debe consultar el modelo base (darkc0de/XORTRON-AWAKE-2027) antes de cualquier despliegue en produccion.
- No se han publicado benchmarks ni evaluaciones de calidad. Existe riesgo de comportamiento impredecible o degradado, especialmente en cuantizaciones agresivas (IQ1_S, IQ2_XXS, Q2_K).
- La longitud de contexto no esta documentada, por lo que no es posible garantizar el rendimiento en conversaciones largas o en tareas de razonamiento que dependan de ventanas extensas.
- No se especifican idiomas soportados; no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion inherente a modelos conversacionales sin benchmarks que lo acoten.
- El modelo tiene 0 descargas y 0 likes y fue creado en enero de 2027; no existe historial de uso ni validacion de la comunidad.
- Las etiquetas de chat y modo conversacional sugeridas en la model card no detallan nunca parametros como temperatura, top_p ni plantilla de prompt.
- Las cuantizaciones de 1 bit y 2 bits pueden producir perdida significativa de capacidades (codigo, matematicas, instrucciones) comparadas con las variantes Q4 o superiores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/XORTRON-AWAKE-2027-i1-GGUF
- Modelo base: https://huggingface.co/darkc0de/XORTRON-AWAKE-2027
