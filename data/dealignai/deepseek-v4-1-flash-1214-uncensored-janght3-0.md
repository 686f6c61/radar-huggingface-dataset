# dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0 es una cuantizacion mixta JANGHT de tipo 2.951 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214-UNCENSORED, publicada por dealignai. Se trata de un modelo multimodal vision-lenguaje con backbone MoE de 552B parametros (384 expertos enrutados con top-6 mas 1 experto compartido, 40 capas, atencion dispersa CSA2 y Hyper-Connections), contexto nativo de 1M tokens, soporte de tool calling y modo de razonamiento con niveles off/low/high/max.

La relevancia de esta release radica en que reduce el peso residente del modelo base FP8+MXFP4 (~287 GiB) a 194.50 GiB (208.84 GB), permitiendo ejecutarlo en una sola maquina Apple Silicon de 256 GB (M5 Ultra / M3 Ultra) o en dos DGX Spark (256 GB), con un coste de calidad medido de KL 0.0275 y 93.87% top-1% frente al modelo de referencia. Incluye la torre de vision cuantizada con GPTQ de Hessian completa, el borrador especulativo DSpark MTP de 3 etapas (4.71 GiB) y las tablas de memoria condicional Engram en FP8 sin modificar, transmitidas desde SSD.

El modelo deriva de la familia DeepSeek V4.1 Flash, pero esta version ha sido sometida a un proceso de "abliteration" y "uncensoring" por parte de dealignai, lo que elimina las capas de rechazo del modelo original y modifica su comportamiento en dominios sensibles. La licencia es dealignai-community-v0.3, no la licencia original de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atencion dispersa CSA2, Hyper-Connections, vision-language y MTP especulativo (DSpark) |
| Parametros totales | 552B (backbone MoE: 384 expertos enrutados top-6 + 1 compartido, 40 capas) |
| Parametros activos | no disponible (top-6 de 384 expertos; cifra exacta no publicada en la informacion disponible) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | JANGHT mixto 2.951 bpw: JANGT trellis (jt3, jt2.5, jt2, jt1.5, jt1) + JANGH Hadamard-32 codebook (jh4, jh3, jh2); MXFP8 bit-exact en trunk; q8/g64 en embeddings y LM head; vision q6/g64 y aligner q6/g64 |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | safetensors (MLX), 52 shards principales + dspark/ + engram/ |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de 552B parametros con 40 capas, 384 expertos enrutados con seleccion top-6 y un experto compartido adicional. Emplea atencion dispersa CSA2 (atencion dispersa de contexto) y Hyper-Connections, ademas de un modulo de memoria condicional Engram en FP8 que se mantiene sin modificar respecto al modelo base y se transmite desde SSD en lugar de residir en RAM. La torre de vision y el aligner se cuantizan con GPTQ de Hessian completa en q6/g64 (patch embed, normas y sesgos en BF16). Los embeddings y el LM head usan cuantizacion afin calibrada q8/g64, con GPTQ de Hessian completa para el LM head.

La cuantizacion JANGHT combina dos esquemas: JANGT (trellis) para las proyecciones gate/up (40/40 capas: jt3 x14, jt2.5 x21, jt2 x2, jt1.5 x3) y JANGH (Hadamard-32 codebook) para las proyecciones down (28/40 capas: jh4 x22, jh3 x5, jh2 x1; mas 12/40 JANGT). El trunk no experto (atencion, indexer, shared expert, proyecciones Engram) se mantiene en MXFP8 bit-exacto con max_abs_diff = 0.0. Se incluye un borrador especulativo DSpark MTP de 3 etapas (4.71 GiB) con JANGT gu=2.5 / dn=2.5 y trunk MXFP8, que conserva el 99.5% de la aceptacion del original (tau = 3.080) y permite mas de 100 tok/s en tareas de codigo.

La calibracion cubrio ciberseguridad, programacion multilingue, tool calling agentico y de terminal, matematicas y razonamiento profundos (niveles off/low/high/max), flujos de contexto largo, prosa multilingue y entradas de vision-lenguaje. El modelo base fue sometido a un proceso de abliteration/uncensoring por dealignai antes de la cuantizacion.

## Capacidades

- Generacion de texto, razonamiento profundo con niveles de esfuerzo configurables (off, low, high, max) mediante etiquetas think.
- Generacion de codigo multilingue y tareas de programacion agentica.
- Vision-lenguaje: procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling nativos.
- Razonamiento agentico multi-paso y uso de terminal.
- Contexto largo nativo de 1M tokens para documentos extensos y flujos de trabajo prolongados.
- Multilingue en en, zh, es, fr, ru, th.
- Decodificacion especulativa integrada mediante DSpark MTP de 3 etapas.
- Memoria condicional Engram transmitida desde SSD para ampliar la capacidad efectiva sin ocupar RAM.
- Comportamiento sin censura (abliterated) en dominios que el modelo original rechazaria.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su contexto de 1M tokens, manteniendo coherencia en sesiones prolongadas y usando tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y razonamiento agentico, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores con acceso a herramientas externas.
- Agentes de terminal y automatizacion de sistemas: la calibracion incluye tool calling de terminal, lo que permite construir agentes que ejecutan comandos, interpretan salidas y encadenan pasos de forma autonoma.
- Analisis de documentos extensos con vision: al combinar contexto de 1M tokens y torre de vision, puede procesar informes con imagenes, tablas y texto largo en una sola pasada, util en legal, auditoria o investigacion.
- Asistente de investigacion matematica: los niveles de razonamiento high y max permiten tareas de matematicas y razonamiento profundo con presupuesto de computo ajustable segun la dificultad.
- Despliegue local en Apple Silicon o DGX Spark: al caber en 256 GB unificados, es adecuado para inferencia privada sin conexion en estaciones de trabajo M5 Ultra/M3 Ultra o en dos DGX Spark, con datos que no salen del entorno.
- Generacion de prosa multilingue: cubre seis idiomas (en, zh, es, fr, ru, th) para traduccion, redaccion y atencion multilingue en un unico modelo.
- Evaluacion de seguridad y red teaming: al estar abliterated, puede usarse en entornos controlados para estudiar comportamiento de modelos sin capas de rechazo, siempre con las advertencias de licencia correspondientes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se reportan metricas de fidelidad de la cuantizacion frente al modelo base:

| Metrica | Valor |
|---|---|
| Held-out Asst KL (vs. modelo base) | 0.0275 |
| Top-1% coincidencia | 93.87% |
| Top-5% coincidencia | 99.97% |
| Aceptacion del drafter DSpark | 99.5% (tau = 3.080) |
| Throughput en codigo (con DSpark) | >100 tok/s |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM residente: 194.50 GiB (208.84 GB) en memoria unificada, incluyendo backbone, vision y DSpark. Las tablas Engram (189.13 GiB) se transmiten desde SSD y no cuentan en el residente.
- GPU/equipos recomendados: 1x Apple Silicon de 256 GB (M5 Ultra o M3 Ultra) o 2x DGX Spark (256 GB). El modelo base sin cuantizar requiere 4x B300, 8x H200 o 512 GB.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) ni en configuraciones de 128 GB; para 128 GB existe la variante JANGHT1.4 (94.57 GiB residentes, 1x M5 Max 128 GB o 1x DGX Spark).
- Opciones de despliegue: libreria MLX (Apple Silicon) y DGX Spark; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Almacenamiento: el repo ocupa 411.9 GB, incluyendo las tablas Engram en SSD; se recomienda SSD rapido para el streaming de Engram.
- Latencia y throughput: mas de 100 tok/s en tareas de codigo con el drafter DSpark activado; no se publican cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Residente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED (base FP8+MXFP4) | 552B MoE | 1M | ~287 GiB | dealignai-community | Hugging Face |
| JANGHT3.0 (este) | 552B MoE | 1M | 194.50 GiB | dealignai-community-v0.3 | Hugging Face |
| JANGHT1.4 | 552B MoE | 1M | 94.57 GiB | dealignai-community | Hugging Face |
| DeepSeek-V4.1-Flash-UNCENSORED-FP8 | 763B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes de la misma familia publicadas por dealignai; no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: se han eliminado las capas de rechazo del modelo original, por lo que puede generar contenido que el modelo base bloquearia. Requiere politicas de moderacion adicionales en produccion.
- Riesgo de alucinacion: como cualquier LLM de gran escala, puede inventar hechos, citas o resultados; la cuantizacion introduce ademas una perdida medible (KL 0.0275, 6.13% de perdida en top-1%).
- Licencia dealignai-community-v0.3: no es la licencia original de DeepSeek; es necesario revisar el archivo LICENSE para restricciones de uso comercial y obligaciones de atribucion. La model card solicita credito a DealignAI y enlace a los repositorios al alojar, servir, evaluar o derivar.
- Dependencia de hardware especifico: el formato MLX y el diseno para memoria unificada de Apple Silicon o DGX Spark limitan el despliegue a esas plataformas; no se documenta soporte para CUDA/vLLM.
- Streaming desde SSD: las tablas Engram (189.13 GiB) se leen de disco, lo que exige SSD de alta velocidad y puede afectar la latencia en contextos largos.
- Idiomas: solo se declaran en, zh, es, fr, ru y th; el rendimiento en otros idiomas no esta garantizado.
- Contexto de 1M tokens: aunque es nativo, el rendimiento efectivo en ventanas muy largas depende del hardware y del streaming de Engram; no se publican evaluaciones especificas de long-context.
- Sin benchmarks estandar publicados: no hay datos de MMLU, HumanEval o GSM8K en la informacion disponible, por lo que la evaluacion de calidad debe hacerse con pruebas propias.
- Repositorio de 411.9 GB: requiere espacio de almacenamiento considerable y descarga prolongada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Variante JANGHT1.4: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4
- DeepSeek-V4.1-Flash-UNCENSORED-FP8: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Perfil de dealignai en Hugging Face: https://huggingface.co/dealignai
- Spaces de dealignai: https://huggingface.co/dealignai/spaces
- Sitio web: https://dealign.ai/
- X (Twitter): https://x.com/dealignai
- Ficha en Numes: https://numes.ai/models/dealignai
