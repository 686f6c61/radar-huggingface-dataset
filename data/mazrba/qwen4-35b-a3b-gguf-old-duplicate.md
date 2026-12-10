# mazrba/Qwen4-35B-A3B-GGUF-old-Duplicate

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo mixtura de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 35B parametros totales y solo 3B activos por token, esta disenado para ofrecer un equilibrio entre capacidad y eficiencia computacional, aceptando entradas de imagen y video ademas de texto. Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo situa en la categoria de modelos de contexto ultralargo.

La ficha que nos ocupa corresponde a una republicacion no oficial en formato GGUF realizada por el usuario `mazrba`, que empaqueta cuantizaciones del checkpoint base `Qwen/Qwen4-35B-A3B`. El repositorio incluye variantes BF16, Q8_0, Q6_K y Q4_K_M, ademas del codificador visual (mmproj) y cabezas opcionales de decodificacion especulativa multi-token (MTP). La licencia declarada es Apache 2.0.

El interes de esta publicacion reside en la disponibilidad de cuantizaciones calibradas con imatrix que permiten ejecutar un modelo de 35B (con una tabla de embeddings n-gram de 20B adicionales) en equipos de consumo: Q4_K_M corre en un Mac de 32 GB, Q6_K en uno de 48 GB y Q8_0 en uno de 64 GB, gracias a la carga bajo demanda de la tabla de embeddings por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated DeltaNet y capas Qwen Sparse Attention (QSA), 40 capas |
| Parametros totales | 55.518.065.792 (incluye tabla de embeddings n-gram de 20B); 35B segun model card |
| Parametros activos | 3B (MoE: 256 expertos enrutados, 8 activos + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (calibrada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 40 capas que alterna 3 capas de atencion lineal Gated DeltaNet con 1 capa de Qwen Sparse Attention (QSA). La componente MoE cuenta con 256 expertos enrutados de los que se activan 8 por token, mas 1 experto compartido. Incorpora residuales de hiper-conexion de 4 ramas y una tabla de embeddings n-gram por capas de 20B parametros situada en la capa 2, que en las cuantizaciones GGUF se mantiene en disco y se lee bajo demanda con el modo `--lazy-mode auto` de llama.cpp.

El repositorio incluye una cabeza opcional de decodificacion especulativa multi-token (MTP) de 1 capa, empaquetada como sidecar independiente en BF16, Q8_0 y Q4_K_M, que se activa con `--spec-type draft-mtp --spec-draft-n-max 3`. Las cuantizaciones conservan en BF16 los pesos de hiper-conexion (`hc_*`), las proyecciones de compuerta de atencion lineal (`ssm_beta`, `ssm_alpha`) y la convolucion depthwise PLE (`ple_conv1d`), lo que reduce la divergencia KL entre un 25% y un 29% con menos del 1% de sobrecoste de tamano. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con profundidad configurable mediante `reasoning_effort` (`off`, `low`, `high`, `xhigh`).
- Entrada multimodal de imagen y video (pipeline `image-text-to-text`).
- Procesamiento de contexto ultralargo de hasta 1M tokens.
- Decodificacion especulativa multi-token opcional mediante cabeza MTP.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: la ventana de 1M tokens permite ingerir libros completos, expedientes o bases de codigo y formular preguntas sobre ellos sin fragmentacion, algo especialmente util en revision legal o auditoria tecnica.
- Procesamiento de video de larga duracion: al aceptar entrada de video, puede resumir o extraer eventos de grabaciones extensas en tareas de vigilancia, analisis deportivo o revision de reuniones.
- Asistente de soporte con historial largo: la combinacion de contexto de 1M y modo conversacional permite mantener sesiones de atencion al cliente con memoria completa de la interaccion.
- Despliegue en estaciones de trabajo de consumo: las cuantizaciones Q4_K_M y Q6_K permiten ejecutar el modelo en Macs de 32 y 48 GB respectivamente, habilitando prototipado local sin infraestructura de GPU dedicada.
- Generacion aumentada por recuperacion (RAG) sobre corpus masivos: el contexto de 1M reduce la necesidad de tecnicas de chunking agresivas, simplificando la arquitectura del pipeline.
- Inferencia de baja latencia en produccion: con solo 3B parametros activos y decodificacion especulativa MTP, el throughput por token es sustancialmente menor en coste que un modelo denso de 35B equivalente.
- Analisis de imagenes tecnicas: diagramas, capturas de pantalla o documentacion escaneada pueden procesarse junto a texto en tareas de extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos de rendimiento son las metricas de divergencia KL frente al modelo BF16 (20 x 512 tokens):

| Cuantizacion | Divergencia KL | Coincidencia top token | Tamano | RAM residente |
|---|---|---|---|---|
| Q8_0 | 0.0359 | 94,0% | 59,4 GB | 37,6 GB |
| Q6_K | 0.0479 | 92,9% | 51,0 GB | 29,2 GB |
| Q4_K_M | 0.1252 | 87,9% | 36,0 GB | 21,9 GB |

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 21,9 GB residentes (36,0 GB en disco); Q6_K 29,2 GB (51,0 GB); Q8_0 37,6 GB (59,4 GB); BF16 70,1 GB (111,1 GB).
- La tabla de embeddings n-gram (14,1 GB en Q4_K_M; 21,8 GB en Q6_K/Q8_0) permanece en disco y se lee bajo demanda, por lo que no computa contra la RAM residente.
- Cabe en equipos de consumo: Q4_K_M en Mac de 32 GB, Q6_K en Mac de 48 GB, Q8_0 en Mac de 64 GB.
- GPU dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: llama.cpp mediante `llama serve`; compatible con endpoints. Soporte de vLLM, TGI u Ollama: no disponible.
- Decodificacion especulativa MTP opcional con `--spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Republicacion no oficial: el repositorio pertenece a `mazrba`, no al equipo Qwen, y cuenta con 0 descargas y 0 likes en el momento del registro; no debe tratarse como fuente canonica.
- El nombre del repositorio incluye el sufijo `old-Duplicate`, lo que sugiere que puede tratarse de una copia obsoleta o duplicada; verificar contra el repositorio oficial antes de usarlo en produccion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; como modelo generativo, persiste el riesgo habitual.
- Idiomas soportados no declarados, lo que impide garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene verificar la licencia del checkpoint base.
- La tabla de embeddings n-gram leida desde disco puede introducir latencia adicional en el primer acceso; el modo `--lazy-mode auto` es dependiente de llama.cpp.
- El uso de la cabeza MTP requiere descarga adicional y flags especificos; sin ella se pierde la ventaja de decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mazrba/Qwen4-35B-A3B-GGUF-old-Duplicate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de ejecucion: https://llama.app
- Matriz de calibracion imatrix: imatrix-Qwen4-35B-A3B.gguf (referenciada en el repositorio)
