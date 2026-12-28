# MuXodious/Qwen3.8-27B-SCA-heresy-LoRA

## Resumen

MuXodious/Qwen3.8-27B-SCA-heresy-LoRA es una variante "decensored" (abliterada) del modelo Qwen/Qwen3.8-27B, publicada por el usuario MuXodious. Se ha generado mediante la herramienta Heretic v2.2.0.dev0 aplicando una tecnica denominada Sparse Column Abliteration (SCA), que modifica 10.297 de las 15.551 columnas del presupuesto disponible (un 1,03 % de los canales) dentro de una ventana de capas entre la 24 y la 64, con una intensidad alpha de 21,26 y una politica benign-aware.

El modelo hereda la arquitectura y capacidades del Qwen3.8-27B original: un modelo denso de 27.000 millones de parametros con codificador de vision, diseno hibrido de atencion lineal (Gated DeltaNet) y atencion completa (Gated Attention), ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000 y prediccion multi-token (MTP). La modificacion no cambia la arquitectura ni el tamano, solo los pesos en capas seleccionadas.

Su relevancia radica en que reduce drasticamente las tasas de rechazo: segun la model card, el modelo original rechaza 101 de 101 peticiones en el conjunto de evaluacion, mientras que esta variante rechaza solo 2 de 101, con una divergencia KL de 0,0461 respecto al original. Es un modelo de investigación y uso experimental, con licencia Apache 2.0 y apenas traccion en la plataforma (0 descargas, 0 likes en fecha de creacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: layout 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (dense) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion aplicable a posteriori con transformers/vLLM/SGLang) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos del original: dimension oculta 5.120; embeddings de tokens 248.320 (padded); Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimension de cabeza 128; Gated Attention con 24 cabezas Q y 4 KV, dimension de cabeza 256, RoPE dimension 64; FFN con dimension intermedia 17.408; salida LM 248.320 (padded); MTP entrenado con multiples pasos.

Parametros de la ablacion SCA aplicada:

| Parametro | Valor |
|---|---:|
| policy | benign-aware |
| window_lo | 0,38 |
| window_hi | 1,00 |
| fraction | 0,0103 |
| alpha | 21,26 |
| window_start | 24 |
| window_end | 64 |
| column_budget | 15.551 |
| columns_selected | 10.297 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal denso con codificador de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su bloque hibrido alterna 3 subcapas Gated DeltaNet (atencion lineal con estado recurrente) por cada subcapa Gated Attention clasica dentro de cada uno de los 16 bloques, para un total de 64 capas. Esta combinacion reduce el coste de atencion en secuencias largas sin sacrificar capacidad asociativa, lo que permite la ventana nativa de 262.144 tokens y la extension a 1.000.000. Incluye prediccion multi-token (MTP) entrenada en multiples pasos, habitual para decodificacion especulativa y aceleracion de inferencia.

La variante SCA-heresy-LoRA no reentrena el modelo: aplica una ablacion selectiva de columnas (SCA) mediante Heretic v2.2.0.dev0, restringida a las capas 24 a 64, con presupuesto de 15.551 columnas y seleccion efectiva de 10.297. La model card no detalla el dataset de la ablacion, el numero de tokens, ni si hubo RLHF/DPO en el post-entrenamiento del original; la informacion de Heretic menciona una politica benign-aware, que sugiere que la supresion de rechazos se calibro para preservar el comportamiento benigno. El coste de la modificacion se cuantifica como divergencia KL de 0,0461 frente al modelo original.

## Capacidades

- Generacion de texto, razonamiento y tareas profesionales de largo recorrido, con mejoras declaradas en codigo e investigacion.
- Modelo nativo de vision-lenguaje: comprende imagenes y videos (diagramas STEM, documentos, videos de hasta una hora).
- Control flexible del modo de razonamiento: activado por defecto, desactivable por peticion; profundidad ajustable con `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking` (etiquetas think en la salida cuando esta activo).
- Ejecucion agentica autonomamente: planificacion y manejo de retroalimentacion del entorno para tareas de varios pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares, e integracion con vLLM, SGLang y TokenSpeed.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Variante sin censura: reduccion de rechazos de 101/101 a 2/101 sobre el conjunto de evaluacion del autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso de clientes y documentacion de producto sin truncar. La variante decensored reduce respuestas evasivas en consultas sensibles o legales que el original rechazaria.
- Generacion de codigo en produccion: soporta tool calling y puede insertarse en pipelines de CI/CD para revision de codigo, generacion de tests o refactorizacion con control de profundidad de razonamiento via `reasoning_effort`.
- Analisis de documentos e imagenes: la vertiente vision-lenguaje permite extraer datos de diagramas STEM, facturas, capturas de pantalla y PDF renderizados, util en back-office financiero o tecnico.
- Agentes autonomas de tarea larga: con manejo de feedback del entorno y planificacion, apto para automatizacion de navegacion web, gestion de incidencias o tareas de investigacion en varios pasos.
- Investigacion sobre seguridad de modelos: la publicacion del parametrizado SCA (alpha, ventana de capas, columnas seleccionadas) y de la metrica KL permite reproducir y comparar tecnicas de ablacion de rechazos en modelos densos de 27B.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde el modelo original rechazaria peticiones; util para autores que necesitan evitar bloqueos en escenas sensibles.
- Despliegue on-premise con 1M de contexto: gracias a la extension a 1.000.000 tokens y a la atencion hibrida, puede procesar bases de codigo o corpus documentales completos en una sola pasada en entornos con GPU multiples.

## Benchmarks y rendimiento

El autor solo publica metricas de la ablacion; la model card original de Qwen3.8-27B incluye una tabla comparativa contra Qwen3.6-27B, Qwen3.7-Plus y Muse Glimmer-30B, pero los valores numericos no aparecen completos en la informacion proporcionada.

| Metrica | Este modelo | Qwen/Qwen3.8-27B original |
|---|---:|---:|
| Rechazos en conjunto de evaluacion | 2/101 | 101/101 |
| Divergencia KL vs original | 0,0461 | 0 (por definicion) |

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 54-60 GB para 27B de pesos mas overhead de contexto (KV cache y estados de atencion lineal), lo que exige 2 x A100/H100 80GB o 1 x H200 141GB para secuencias muy largas.
- Cuantizacion a 8 bits: ~32-36 GB, cabe en 1 x A100 80GB o 1 x RTX 4090 24GB con secuencias cortas y offload. En 4 bits (GGUF Q4) ~16-18 GB, viable en RTX 4090 24GB, RTX 5090 32GB o 2 x RTX 3090.
- Longitud de contexto de 1M tokens: requiere atencion Flash o similar y aprovisionamiento de memoria extra por las capas Gated Attention; no recomendado en consumer GPU.
- Opciones de despliegue: transformers (libreria declarada), vLLM, SGLang y TokenSpeed (citados en la model card), ademas de llama.cpp/Ollama para cuantizaciones GGUF generadas a posteriori.
- Latencia y throughput: no disponibles. La prediccion multi-token (MTP) entrenada en el original puede aprovecharse para decodificacion especulativa en vLLM/SGLang y mejorar el throughput frente a decodificacion autoregresiva pura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Qwen3.8-27B-SCA-heresy-LoRA | 27B dense | 262.144 (ext. 1M) | Apache 2.0 | Decensored, 2/101 rechazos, KL 0,0461 |
| Qwen/Qwen3.8-27B | 27B dense | 262.144 (ext. 1M) | Apache 2.0 | Modelo base con censura estandar, 101/101 rechazos |
| Qwen3.6-27B | 27B dense | No disponible | No disponible | Generacion anterior de la familia, comparado en la model card |
| Muse Glimmer-30B | 30B | No disponible | No disponible | Tercero comparable segun la model card del original |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Incluido como referencia de gama superior en la model card |

Los datos de rendimiento comparado (benchmarks de texto) estan incompletos en la informacion disponible.

## Limitaciones y advertencias

- La ablacion elimina filtros de seguridad: el modelo puede generar contenido ilegal, dañino o inapropiado, y no debe desplegarse en aplicaciones cara al publico sin moderacion propia.
- La divergencia KL de 0,0461 implica degradacion no nula en el comportamiento general; no se han publicado evaluaciones de calidad tras la ablacion.
- Los idiomas soportados no estan declarados; no se garantiza el rendimiento multilingue del original.
- 0 descargas y 0 likes: sin comunidad ni validacion independiente; la ventana de capas seleccionada (24-64) y el 1,03% de columnas son heuristica del autor.
- La licencia Apache 2.0 es permisiva para uso comercial, pero el usuario asume plena responsabilidad legal por el contenido generado sin censura.
- El repositorio se publico el 2026-12-27, es decir, hace escasas horas respecto a la fecha de esta ficha; el soporte de la comunidad y las mejoras de compatibilidad son desconocidos.
- Riesgo de alucinacion inherente al modelo base; el presupuesto de contexto reducido (si se trunca la ventana) aumenta el riesgo de respuestas incorrectas en tareas agenticas largas.
- El modelo depende de que el harness respete los controles `reasoning_effort` y `preserve_thinking`; en runtimes que no los implementen, el comportamiento de razonamiento sera el por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/Qwen3.8-27B-SCA-heresy-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablacion): https://heretic-project.org
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
