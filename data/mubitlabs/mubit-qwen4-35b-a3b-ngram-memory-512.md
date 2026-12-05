# MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512

## Resumen

Mubit-Qwen4-35B-A3B-NGram-Memory-512 es un checkpoint experimental publicado por MubitLabs sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de Qwen. Su proposito no es ofrecer un modelo conversacional nuevo, sino demostrar una tecnica de edicion quirurgica de memoria: inyectar hechos nuevos en una tabla de lookup de n-gramas (bigramas/trigramas) de la capa 2 del modelo sin degradar las capacidades originales ni provocar olvido catastrofico.

El checkpoint incorpora 512 hechos sinteticos de tipo CVE/politica empresarial, codificados en solo 6.144 filas de una tabla de 160.003.584 filas (un 0,00384 % del total), mas un pequeno readout de 4 capas (36 a 39) de expertos compartidos. Segun la model card, alcanza un 100 % de recall canonico sobre esos 512 hechos y un 90,5 % de recall sobre reformulaciones no vistas, manteniendo intactas seis pruebas de retencion de capacidades.

La relevancia actual reside en el metodo: propone una alternativa a la edicion de pesos por stacking lineal, que en sus pruebas colapsaba el rendimiento (68,4 % de recall canonico, fallo en 4 de 6 pruebas de retencion) y requeria unas 94.000 veces mas tiempo para desaprender. El modelo se publica bajo licencia Apache 2.0, con pesos BF16 estandar y carga nativa con `trust_remote_code=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla de lookup de n-gramas en capa 2 y readout de 4 capas de expertos compartidos |
| Parametros totales | 56.823.261.843 (57B) |
| Parametros activos | 35B (segun nomenclatura A3B del modelo base; no confirmado en detalle) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards) + parche disperso `mubit_ngram_512_sparse_patch.safetensors` (9,74 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de Qwen. La innovacion de MubitLabs consiste en tratar una tabla de lookup de bigramas/trigramas de la capa 2 (160.003.584 filas x 128 dimensiones, unos 20.480 millones de parametros) como memoria direccionable por hash disperso. Cada hecho nuevo se asocia a trigramas de entidad concretos, de modo que solo se modifican las filas correspondientes: los 512 hechos tocan 6.144 filas, con cero colisiones medidas sobre 64 prompts fuera de tema y 62 canarios de retencion, a k = 32, 128 y 512.

Se distinguen dos modos. El modo puro (Arm 1) modifica unicamente la tabla de n-gramas (1,58 MB de parche) y logra un recall canonico del 92 % a k = 512 con diferencia logit y KL literalmente nulas (0,000000) en prompts fuera de tema. El modo horneado (Arm 2) anade el readout de 4 capas (delta neto de 2,22 MB) y alcanza el 100 % de recall canonico y el 90,5 % en reformulaciones, a costa de una desviacion logit maxima de 3,425 y una KL fuera de tema de mediana 0,00475 y p95 0,0313. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; el ajuste descrito es de edicion de memoria supervisada sobre hechos sinteticos, no un post-entrenamiento conversacional convencional.

## Capacidades

- Generacion de texto y conversacion heredadas del modelo base Qwen4-35B-A3B.
- Recuperacion exacta de 512 hechos sinteticos inyectados (CVE y politicas empresariales): 100 % de recall canonico en modo horneado.
- Generalizacion a reformulaciones no vistas de esos hechos: 90,5 % en modo horneado, 53 % en modo puro.
- Desaprendizaje selectivo de hechos en 0,25 ms (modo horneado) o 0,31 ms (modo puro), con 0 % de acierto sobre los hechos borrados y sin deriva medible sobre los retenidos.
- Preservacion de capacidades del modelo base: MMLU/GPQA, coding, IFEval, CUAD y safety al 100 % de retencion en las pruebas del autor.
- Capacidad multimodal image-text-to-text segun los tags del repositorio (heredada del base; sin detalle adicional).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Gestion de base de conocimiento corporativa: inyectar identificadores de CVE, politicas internas o referencias de producto en la memoria del modelo sin reentrenar, aprovechando que solo se tocan unas pocas filas de la tabla de n-gramas.
- Cumplimiento y retirada de datos: desaprender hechos concretos en menos de un milisegundo permite responder a solicitudes de borrado (por ejemplo, derecho al olvido) sin recompilar el checkpoint completo.
- Investigacion en edicion de conocimiento: sirve como banco de pruebas reproducible para comparar edicion dispersa por hash frente a stacking lineal de pesos, con metricas de colision, KL y retencion ya publicadas.
- Auditoria de olvido catastrofico: los seis canarios de retencion (MMLU, GPQA, coding, IFEval, CUAD, safety) permiten validar que una actualizacion de memoria no degrada el modelo en produccion.
- Actualizacion de modelos desplegados en sistemas de ticketing o soporte tecnico: sustituir el parche de 9,74 MB para reflejar nuevos procedimientos sin redistribuir los 113,7 GB del checkpoint completo.
- Experimentacion con memoria externa frente a RAG: evaluar si la inyeccion en la tabla de n-gramas ofrece ventajas de latencia o consistencia frente a recuperacion aumentada en dominios con entidades muy especificas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1x NVIDIA H200 en BF16, con Qwen/Qwen4-35B-A3B como base:

| Metodo | k | Recall canonico | Reformulacion no vista | Max logit diff fuera de tema | KL mediana / p95 | Retencion | Tamano parche (KB) |
|---|---:|---:|---:|---:|---|:---:|---:|
| Base Qwen4-35B-A3B | 512 | 0,0 % | 0,0 % | 0,000000 | 0,00000 / 0,00000 | 6/6 | 0,0 |
| N-grama puro (Arm 1) | 32 | 81,2 % | 48,4 % | 0,000000 | 0,00000 / 0,00000 | 6/6 | 99,0 |
| N-grama puro (Arm 1) | 128 | 86,7 % | 48,4 % | 0,000000 | 0,00000 / 0,00000 | 6/6 | 396,0 |
| N-grama puro (Arm 1) | 512 | 92,0 % | 53,0 % | 0,000000 | 0,00000 / 0,00000 | 6/6 | 1.584,0 |
| Horneado (Arm 2) | 32 | 100,0 % | 82,8 % | 4,375 | 0,00131 / 0,0463 | 6/6 | 739,0 |
| Horneado (Arm 2) | 128 | 100,0 % | 85,2 % | 3,531 | 0,00266 / 0,0263 | 6/6 | 1.036,0 |
| Horneado (Arm 2) | 512 | 100,0 % | 90,5 % | 3,425 | 0,00475 / 0,0313 | 6/6 | 2.224,0 |
| Stacking lineal estandar | 512 | 68,4 % | 25,4 % | 27,625 | 0,05920 / 1,1800 | 2/6 | 1.280,0 |

Desaprendizaje exacto de 50 hechos partiendo de k = 512:

| Metodo | Latencia | Precision en borrados (n=50) | Precision en retenidos (n=462) | Deriva en retenidos |
|---|---:|---:|---:|---:|
| N-grama puro (Arm 1) | 0,31 ms | 0,0 % | 93,1 % | 0,000000 |
| Horneado (Arm 2) | 0,25 ms | 0,0 % | 100,0 % | 0,000000 |
| Stacking lineal estandar | 94.107,8 ms | 2,0 % | 57,4 % | 21,531 |

Retencion del modo horneado a k = 512 segun el autor: MMLU/GPQA 100 %, coding 100 %, IFEval 91,7 %, CUAD 100 %, safety 100 %, con 0,0 % de caida en todas las pruebas.

## Requisitos de hardware

- Inferencia en BF16: el checkpoint completo ocupa 113,7 GB en disco; en memoria se necesita aproximadamente esa cifra mas overhead (del orden de 120-130 GB de VRAM o memoria unificada). El autor valido con 1x NVIDIA H200.
- GPU recomendadas para BF16: H200 (141 GB) o H100 (80 GB) en configuracion multi-GPU con `device_map="auto"`; A100 80 GB requiere al menos dos unidades.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en BF16. Con cuantizacion de 4 bits el peso rondaria los 28-30 GB, todavia por encima de una sola GPU de consumo; no se han publicado pesos GGUF ni cuantizaciones oficiales.
- Despliegue: transformers >= 5.27 con `trust_remote_code=False`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; solo se publica la latencia de desaprendizaje (0,25-0,31 ms por operacion de 50 hechos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Recall en hechos inyectados |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-NGram-Memory-512 | 57B totales (35B activos) | no disponible | Edicion de memoria en tabla de n-gramas | Apache 2.0 | 100 % (512 hechos) |
| Qwen/Qwen4-35B-A3B (base) | 35B activos | no disponible | MoE generalista | Apache 2.0 | 0 % (sin inyeccion) |
| Stacking lineal protegido (baseline del autor) | 57B totales | no disponible | Edicion de pesos por stacking | no disponible | 68,4 % (512 hechos) |

No se dispone de datos publicados que permitan comparar con otros modelos de edicion de conocimiento o con alternativas MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Los 512 hechos memorizados son sinteticos (identificadores CVE y politicas empresariales) y estan disenados como demostracion; no constituyen conocimiento real utilizable en produccion.
- El modo puro (Arm 1) exige que el prompt contenga el trigrama de entidad exacto para activar las filas dispersas; sin esa coincidencia, la recuperacion falla.
- El modo horneado introduce una desviacion no nula en prompts fuera de tema (max logit diff 3,425; KL p95 0,0313), mayor que el modo puro, que es literalmente identico al base fuera de tema.
- La generalizacion a reformulaciones es imperfecta: 90,5 % en el mejor caso, con un 9,5 % de fallos en parafrasis no vistas.
- No se documentan sesgos, comportamiento multilingue ni riesgo de alucinacion especifico; deben evaluarse sobre el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint hereda las condiciones del modelo base Qwen4-35B-A3B; conviene verificar la licencia del base antes de desplegar.
- El autor no publica datos de contexto maximo, cuantizaciones oficiales ni rendimiento en tareas generales mas alla de las pruebas de retencion; el checkpoint no debe tratarse como un modelo conversacional validado.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
