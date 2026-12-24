# LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q

## Resumen

DeepSeek-V4.1-Flash-1214-PIMP-Q es una cuantizacion GGUF de 4 shards del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer MoE de 748.494.643.824 parametros con 384 expertos enrutados y una tabla Per-Layer Engram de 196,61B parametros. La cuantizacion la firma LogicBombaklot bajo el formato propietario PIMP-Q (Procrustean Isomorphic Manifold Programming), que reduce la memoria activa del backbone de MoE a 139,97 GB (130,36 GiB) a 2,03 bpw, con 2,13x de compresion frente al checkpoint oficial MXFP8/MXFP4.

El modelo resuelve el problema de desplegar un MoE de tres cuartos de billon de parametros en memoria acotada sin perder fidelidad: segun la model card retiene el 100% de los 384 expertos, el 98,60% de coincidencia top-5 en tokens held-out y un 96,88% de retencion de perplejidad (PPL 3,889 frente a 3,768 del profesor), con la tabla Engram de 103,0 GiB streameada de forma perezosa desde NVMe a 0 GB de VRAM cableada. Incluye la plantilla de chat de 1214 fusionada en el GGUF, de modo que no hacen falta LoRAs ni sidecars externos, y se distribuye con licencia MIT.

Es relevante ahora porque el repo se ha actualizado el 23 de diciembre de 2026, acumula 1056 descargas en diez dias y ofrece un camino practico para servir un modelo de contexto largo y razonamiento en llama.cpp con presupuesto de RAM/VRAM muy inferior al del release oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion CSA2 (Cross-Layer Latent Attention), 384 expertos enrutados (top-6) y tabla Per-Layer Engram |
| Parametros totales | 748.494.643.824 (748,49B): 551,88B de backbone MoE + 196,61B de Engram |
| Parametros activos | 16B por token en decodificacion; 8B en prefill |
| Longitud de contexto | no disponible (el tag indica long-context, sin cifra concreta) |
| Tipos de cuantizacion | GGUF PIMP-Q a 2,03 bpw de media en el backbone activo: tronco activo en F32/Q8_0/Q6_K, banco de expertos en IQ3_XXS, IQ2_XS, IQ2_XXS e IQ1_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF, 4 shards, 260,1 GB de tamano total de repo |

## Arquitectura y entrenamiento

El backbone es una Mixture-of-Experts de 551,88B parametros con 384 expertos enrutados, de los que 6 se activan por token, mas expertos compartidos siempre activos. Sobre esa base se montan modulos CSA2 de atencion latente entre capas, un router de 384 vias, un mezclador de hiperconexiones mHC Sinkhorn de 4 flujos y una tabla Per-Layer Engram de 196,61B parametros en MXFP8. El checkpoint oficial del que deriva el PIMP-Q pesa 501,53 GB (298,77 GB de backbone activo + 202,76 GB de Engram) y usa cuantizacion MXFP8/MXFP4. La model card no detalla el corpus de preentrenamiento ni si hubo RLHF, DPO o post-entrenamiento por refuerzo; solo se menciona la plantilla de chat 1214 embebida en el GGUF.

La innovacion de esta release no esta en la arquitectura del modelo base, sino en el esquema PIMP-Q. Por un lado, el tronco activo (el ~1,5% de los pesos que se usa en cada token) se mantiene a alta precision (6,56-32,0 bpw) mientras el 98,5% restante, los expertos dispersos, se comprime con granularidad sensible: 24 matrices de expertos promovidas a IQ3_XXS/IQ2_XS/IQ2_XXS en bloques de routing temprano y en la capa 20 (pivote de transicion de fase, con 29,68 dB de Val-SQNR y 0,99950 de similitud de coseno de salida), y el resto a 1,75 bpw en IQ1_M. Por otro lado, la calibracion se hace en bucle cerrado contra el flujo de activaciones ya cuantizado, lo que evita la deriva acumulada que provoca el desalineado de router gates en MoE profundos. La model card evalua la fidelidad sobre un split de validacion tecnica multi-dominio disjunto a nivel de fichero (8.176 predicciones de siguiente token, 16 x 512, en prosa tecnica, papers, Python, CUDA, Prolog y Markdown).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat 1214 embebida en el GGUF.
- Razonamiento y modo de pensamiento mediante etiquetas think, segun el tag de reasoning y la naturaleza de la release.
- Generacion de codigo en Python, CUDA y Prolog, dominios presentes en el split de validacion declarado por el autor.
- Escritura tecnica y documentacion en Markdown, validada en el mismo split.
- Funcionamiento en contexto largo (tag long-context) con soporte de streaming perezoso de la tabla Engram desde disco.
- Soporte multilingue para ingles y chino.
- Integracion con endpoints compatibles (tag endpoints_compatible) y ejecucion con llama.cpp (tag llama.cpp, libreria gguf).
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.

## Casos de uso

- Servido de codigo en produccion: el modelo cubre Python y CUDA y puede servir como backend de un asistente de autocompletado o revision en llama.cpp, con 140 GB de memoria activa en lugar de los 298,77 GB del backbone original.
- Generacion de documentacion tecnica: el objetivo de entrenamiento y validacion incluye Markdown y prosa tecnica, por lo que es adecuado para generar README, manuales y comentarios de API en pipelines de documentacion.
- Razonamiento asistido sobre papers e investigacion: el split declarado incluye articulos de investigacion y prosa tecnica; un investigador puede consultar y resumir literatura en contextos largos con salida bilingue en y zh.
- Despliegue en nodos con NVMe y VRAM limitada: con el modo -lzm on la tabla Engram de 103,0 GiB se streamea desde disco a 0 GB de VRAM cableada, lo que permite servir la familia 1214 en estaciones de trabajo con 160-192 GB de RAM o en GPUs de gama alta sin el requisito de 188,83 GiB del checkpoint oficial.
- Evaluacion de tecnicas de cuantizacion sub-2-bit: el repo documenta fidelidad top-5, PPL, KL y solapamiento de router, por lo que sirve como referencia reproducible para investigadores que comparan estrategias de compresion en MoE.
- Asistencia conversacional bilingue en y zh: la combinacion de Microsoft? No: la combinacion de licencia MIT, plantilla 1214 embebida y soporte de endpoints compatibles lo hace desplegable en un servicio conversacional restringido a esos dos idiomas.
- Enrutamiento de cargas de prefill masivo: el modelo activa solo 8B parametros en prefill frente a 16B en decodificacion, util si el patron de uso se concentra en peticiones largas con poca generacion.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad frente al profesor oficial (MXFP8/MXFP4), no resultados de tareas estandar como MMLU o HumanEval. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Metrica | Oficial 1214 (profesor) | PIMP-Q (140GB) |
|---|---|---|
| Parametros retenidos | 748,49B (384 expertos) | 748,49B (100% de los 384 expertos) |
| Memoria del backbone activo | 298,77 GB / 278,25 GiB (4,33 bpw) | 139,97 GB / 130,36 GiB (2,03 bpw) |
| Tabla Engram (196,61B params) | 202,76 GB / 188,83 GiB (MXFP8) | 0 GB de VRAM cableada (103,0 GiB lazy NVMe con -lzm on) |
| Compresion del backbone activo | 1,00x | 2,13x frente al oficial (3,58x en RAM cableada con -lzm on) |
| Coincidencia top-5 held-out | 100,0% | 98,60% (KL = 0,10455 nats/token) |
| Coincidencia exacta top-1 | 100,0% | 89,75% |
| Perplejidad held-out | 3,768 | 3,889 (+0,121, retencion 96,88%) |
| Solapamiento medio de router top-6 en 40 capas | 100,0% | 83,62% (hasta 96,87% en bloques tempranos) |

## Requisitos de hardware

- VRAM/RAM para el backbone activo: 139,97 GB (130,36 GiB) segun la model card; el repo completo ocupa 260,1 GB en disco.
- Tabla Engram: 103,0 GiB que con -lzm on se streamean desde NVMe y no consumen VRAM cableada; sin ese modo habria que residenciarla en memoria.
- GPU recomendadas: no disponibles como lista oficial del autor. Por presupuesto de memoria, el backbone activo exige configuraciones de 140 GB o mas entre GPUs (por ejemplo, varias GPU de 48-80 GB) o bien un nodo con RAM suficiente para offload parcial.
- En consumer GPU: no cabe en una unica RTX 4090 (24 GB); seria necesaria una configuracion multi-GPU o descarga parcial en CPU, con el rendimiento correspondiente, y no hay cifras publicadas.
- Opciones de despliegue: llama.cpp es el destino declarado (tag llama.cpp, GGUF de 4 shards, plantilla fusionada); la release es compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que se activan 16B parametros por token en decodificacion y 8B en prefill.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-PIMP-Q | 748,49B (16B activos) | no disponible | MIT | GGUF, 4 shards, 260,1 GB de repo |
| DeepSeek-V4.1-Flash-1214 (oficial) | 748,49B (16B activos) | no disponible | no disponible en esta ficha | MXFP8/MXFP4, 501,53 GB de checkpoint de texto |
| GGUF 4-bit estandar (estimacion analitica) | 748,49B | no disponible | no disponible | ~334 GB MoE + ~111 GB Engram, solo estimacion de tamano |

No se dispone de datos de benchmark de tareas para comparar el rendimiento funcional con alternativas de la misma categoria; la comparativa se limita a los datos de tamano, fidelidad y licencia publicados en la model card.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Alucinacion: el modelo es un modelo de lenguaje sin datos de tasas de alucinacion en la model card; la perdida de fidelidad frente al profesor (96,88% de retencion de perplejidad, 89,75% de coincidencia top-1) implica que en tareas sensibles a un token concreto puede divergir del original.
- Cuantizacion agresiva: el 96,25% de las matrices de expertos se comprime a 1,75 bpw (IQ1_M); pese a la retencion reportada, las tareas fuera del split de validacion declarado (dominios no cubiertos) no estan medidas.
- Idiomas: el modelo solo declara ingles y chino; el castellano no figura como idioma soportado, por lo que la calidad en espanol no esta garantizada ni medida.
- Contexto: el tag indica long-context pero no se publica la longitud maxima; la operacion correcta del streaming de Engram depende de un NVMe con latencia y ancho de banda adecuados.
- Licencia MIT: permite uso comercial, pero los terminos del modelo base oficial deepseek-ai/DeepSeek-V4.1-Flash-1214 no se detallan en esta ficha y conviene verificarlos antes de produccion.
- El identificador del repo incluye la etiqueta PIMP-Q y el autor LogicBombaklot, no el laboratorio DeepSeek; se trata de una cuantizacion comunitaria, sin garantia de soporte ni de actualizaciones.
- Dependencia de flags especificos (por ejemplo -lzm on) y de 4 shards coherentes; un shard corrupto o ausente impide cargar el modelo.
- Fecha de revision muy reciente (23 de diciembre de 2026) y solo 1056 descargas: poca validacion independiente acumulada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen de compresion y retencion referenciada en la model card: ./assets/pimpq_1214_compression_retention.png (relativa al repo)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
