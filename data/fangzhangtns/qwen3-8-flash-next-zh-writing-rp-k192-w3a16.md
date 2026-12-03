# FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K192-W3A16

## Resumen

Qwen3.8-Flash-Next-ZH-Writing-RP-K192-W3A16 es un ajuste derivado (fine-tune por poda de expertos) del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario FangZhangTNS en Hugging Face. Se trata de una version especializada en escritura creativa en chino y roleplay (RP), obtenida mediante poda de mezcla de expertos (MoE pruning) con la tecnica REAP, reduciendo el numero de expertos enrutados de 512 a 192 manteniendo el top-10 de enrutamiento. El modelo conserva la arquitectura original Qwen4ExpForConditionalGeneration de 48 capas y 76.255.914.131 parametros totales, pero con una fraccion de los expertos originales.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la publicacion de variantes podadas y cuantizadas de modelos grandes para despliegue en hardware modesto. En este caso, el autor combina una cuantizacion W3A16 calibrada por activaciones (uint3b4, group-64, backend Humming) con una representacion NVFP4 del vocabulario PLE/Engram, logrando un peso total de 53.981 GiB y un consumo de VRAM de aproximadamente 27,1 GiB para el tronco en GPU, lo que permite ejecutarlo en una unica GPU de 32 GB o en configuraciones consumer de gama alta con offload.

El modelo esta explicitamente orientado a un nicho: la escritura literaria y el roleplay en chino. El propio autor advierte de una degradacion severa de capacidades fuera de dominio (Pass@1 en codigo del 0,0%, Chinese-SimpleQA del 18,3%, LogiQA2 del 52,4%), por lo que no debe emplearse para programacion, tareas enciclopedicas ni razonamiento general. Su licencia es Qwen Community License 1.0, con restricciones para uso comercial como servicio gestionado (MaaS) y para productos comerciales de asistencia a la programacion u ofimatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (transformer MoE, 48 capas, 192 expertos enrutados, top-10) |
| Parametros totales | 76.255.914.131 |
| Parametros activos | no disponible (top-10 de 192 expertos; el autor no publica el recuento activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A16 (uint3b4, group-64, backend Humming) en expertos; PLE/Engram en NVFP4; capas sensibles en BF16 |
| Idiomas soportados | chino (zh) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (21 shards, 84.604 tensores, 53.981 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados originales. La variante aqui descrita aplica una poda de expertos de 512 a 192 (mascara `v3_M2d`), preservando el top-10 de enrutamiento, e incorpora un parche de "no expertos" procedente de huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2, una version sin censura (abliterated) del modelo base. La tecnica de poda se etiqueta como REAP (probablemente "REAP the Experts", poda basada en la relevancia de activaciones), aunque el autor no detalla el criterio exacto de seleccion de expertos en la informacion disponible.

La innovacion tecnica principal reside en el esquema de cuantizacion. Los expertos se cuantizan a W3A16 (pesos de 3 bits empaquetados como uint3b4, group-64) con calibracion basada en el segundo momento de las activaciones sobre `corpus_v3`, aplicando un recorte de intervalo ancho de 48 puntos en [0,22..1,05] y dos pasos de refinamiento de escalas Lloyd-Max por minimos cuadrados ponderados (WLS). El autor reporta una reduccion del 75,3% del MSE ponderado por activaciones frente a un redondeo RTN simple. Las capas sensibles (lm_head, embed_tokens, model.visual.*, hyper_connection, linear_attn, self_attn, mlp.gate, shared_expert) se mantienen en BF16 byte a byte. El vocabulario PLE/Engram se representa en NVFP4 nativo de vllm 0.34.0 (26,822 GiB) y se descarga a CPU por defecto en Linux (cpu_offload=True). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el autor solo menciona que el modelo se ha ajustado para escritura literaria y RP en chino.

## Capacidades

- Generacion de texto creativo en chino: escritura literaria, narrativa y prosa, con puntuaciones reportadas por el autor de Elo 1626 en escritura china y 6,84 en calidad literaria (evaluacion ciega con la misma mascara que la variante GGUF v1b).
- Roleplay (RP) en chino: Elo 1592 y puntuacion 7,91 en evaluacion ciega de RP, segun el autor.
- Conversacion multi-turno orientada a personajes y narrativa interactiva.
- No soporta de forma fiable generacion de codigo (Pass@1 = 0,0%), conocimiento enciclopedico en chino (Chinese-SimpleQA = 18,3%) ni razonamiento logico (LogiQA2 = 52,4%).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible; las capacidades fuera de dominio estan degradadas.
- Capacidades multilingues: solo chino (zh); el autor indica que las pistas en ingles estan previstas para una V2.
- Decodificacion especulativa: compatible con el modelo MTP512-BF16 independiente mediante configuracion de vllm (metodo mtp, num_speculative_tokens=1).
- Vision: la arquitectura incluye capas `model.visual.*` protegidas en BF16, pero no se documentan capacidades de vision en la model card.

## Casos de uso

- Escritura creativa y literatura en chino: el modelo esta ajustado especificamente para prosa literaria y narrativa, con parametros de muestreo recomendados (temperature=0.7, top_p=0.8, top_k=20, min_p=0.1, repetition_penalty=1.1) que favorecen la variedad estilistica sin deriva excesiva.
- Roleplay y narrativa interactiva: adecuado para motores de personajes conversacionales en chino, con contexto multi-turno, gracias a su ajuste especifico en RP y a las puntuaciones reportadas por el autor.
- Generacion de dialogos para videojuegos o ficcion interactiva: puede producir dialogos de personaje coherentes y estilizados en chino, integrado en pipelines de guion o herramientas de autoria.
- Prototipado de asistentes de escritura locales: al requerir aproximadamente 27,1 GiB de VRAM para el tronco en GPU (mas 7,2 GiB si se usa el MTP512-BF16), puede desplegarse en una unica GPU de 32 GB o en configuraciones con offload, lo que facilita entornos de desarrollo locales sin dependencia de la nube.
- Investigacion sobre poda de MoE y cuantizacion extrema: el modelo sirve como caso de estudio reproducible de poda 512→192 expertos con cuantizacion W3A16 calibrada y verificacion SHA-256 de todos los shards.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor reporta paridad de los primeros 7 tokens en decodificacion greedy con la variante W4A16_NVFP4 Marlin, lo que permite usar este modelo como referencia en estudios de fidelidad de cuantizacion.
- Despliegue en produccion de bajo coste para nichos en chino: con vllm 0.34.0, backend Humming y decodificacion especulativa MTP, el autor reporta 84,73 tok/s en su prueba de validacion, lo que lo hace viable para servicios de generacion de texto en chino con throughput moderado.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la informacion disponible son los siguientes:

| Benchmark | Resultado |
|---|---|
| Escritura china (Elo, evaluacion ciega) | 1626 |
| Calidad literaria (escala, evaluacion ciega) | 6,84 |
| Roleplay chino (Elo, evaluacion ciega) | 1592 |
| Roleplay chino (escala, evaluacion ciega) | 7,91 |
| Codigo Pass@1 | 0,0% |
| Chinese-SimpleQA | 18,3% |
| LogiQA2 | 52,4% |
| Throughput en prueba de validacion (vllm 0.34.0, Humming, MTP512-BF16) | 84,73 tok/s |
| VRAM en prueba de validacion | 8,95 GiB (configuracion de 3 capas) |
| Tiempo de prueba de validacion | 114,5 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de Elo y calidad literaria corresponden a evaluaciones ciegas del autor y no son directamente comparables con otros modelos sin conocer la metodologia completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27,1 GiB para el tronco en GPU con el vocabulario PLE descargado a CPU (cpu_offload=True por defecto en Linux). Si se anade el modelo MTP512-BF16 para decodificacion especulativa, se suman 7,2 GiB adicionales.
- GPU recomendadas: una GPU unica de 32 GB (por ejemplo, A100 40 GB, L40S 48 GB o RTX 5090 de 32 GB) es suficiente para el tronco con PLE en CPU. En GPUs de 24 GB seria necesario offload adicional o reducir la parte en GPU.
- Cabe en GPU consumer: si, en tarjetas de 32 GB (RTX 5090) con PLE en CPU; en tarjetas de 24 GB (RTX 4090) requeriria ajustes de offload no documentados en la informacion disponible.
- Opciones de despliegue: vllm 0.34.0 con backend Humming (obligatorio segun el autor), transformers>=5.22.2, compressed-tensors>=0.17.0, humming-kernels>=0.1.19. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta 84,73 tok/s en una prueba de validacion con 3 capas y 8,95 GiB de VRAM; no se publican cifras para el modelo completo en produccion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ZH-Writing-RP-K192-W3A16 | 76.255.914.131 | no disponible | Qwen Community License 1.0 | Hugging Face, ModelScope | Especializado en escritura y RP en chino; poda 512→192 expertos; cuantizacion W3A16 + NVFP4 |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face | Modelo original sin poda ni cuantizacion; capacidades generales superiores fuera de dominio |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2 | no disponible | no disponible | no disponible | Hugging Face | Variante sin censura del modelo base; aporta el parche de capas no expertas |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Degradacion severa fuera de dominio: el autor reporta Pass@1 en codigo del 0,0%, Chinese-SimpleQA del 18,3% y LogiQA2 del 52,4%; no debe usarse para programacion, conocimiento enciclopedico ni razonamiento logico.
- Solo chino: el modelo esta entrenado y evaluado unicamente en chino; no se garantiza un rendimiento aceptable en otros idiomas.
- Riesgo de alucinacion: al ser un modelo especializado en ficcion y roleplay, es probable que genere contenido factual inventado; no es adecuado para tareas que requieran precision factual.
- Sesgos: al derivar de una variante "abliterated" (sin censura), el modelo puede producir contenido sin los filtros de seguridad del modelo original; el usuario debe aplicar sus propias salvaguardas.
- Restricciones de licencia: la Qwen Community License 1.0 permite uso personal y local, modificacion y redistribucion con atribucion, pero requiere autorizacion adicional de Qwen para uso comercial como servicio gestionado (MaaS) y para productos comerciales de asistencia a la programacion u ofimatica.
- Dependencia de versiones concretas: requiere vllm 0.34.0, transformers>=5.22.2, compressed-tensors>=0.17.0 y humming-kernels>=0.1.19; otras versiones pueden no funcionar.
- Contexto no documentado: no se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con conversaciones largas.
- Verificacion limitada: la prueba de validacion del autor se realizo con una configuracion de 3 capas, no con el modelo completo; el rendimiento en produccion a escala completa no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K192-W3A16
- GitHub del proyecto: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- README tecnico en ingles: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP/blob/main/README_EN.md
- ModelScope (espejo para China): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-K192-W3A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante abliterated usada como parche: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2
