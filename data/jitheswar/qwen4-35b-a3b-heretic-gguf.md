# Jitheswar/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una cuantizacion GGUF de una modificacion del modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con capacidades de vision-lenguaje desarrollado por Alibaba Qwen. La modificacion la firma el usuario Jitheswar mediante la tecnica Heretic, un metodo de ablacion de pesos en espacio de parametros (arbitrary-rank ablation, ARA) que elimina el comportamiento de rechazo sin reentrenamiento supervisado ni datos daninos. El resultado es un modelo "abliterated" que conserva las capacidades del original pero responde a practicamente cualquier peticion.

El interes de esta ficha reside en dos frentes. Por un lado, documenta una tecnica de "decensura" reproducible y crecientemente popular en la comunidad open source, que modifica el comportamiento de seguridad de un modelo sin tocar sus pesos de conocimiento. Por otro, ofrece una via de despliegue local de un MoE de 35.000 millones de parametros totales con solo 3.000 millones activos por token, lo que lo hace apto para hardware de consumo mediante cuantizaciones agresivas (hasta IQ1_M).

La model card no aporta resultados de benchmarks numericos ni detalles completos de la arquitectura del modelo base, por lo que buena parte de las especificaciones se marcan como no disponibles. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capacidades vision-lenguaje (segun tags de la model card) |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ2_M, IQ2_XXS, IQ1_M |
| Idiomas soportados | Ingles, telugu, hindi, chino, espanol y frances (citados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); checkpoint intermedio en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La model card indica ademas que el modelo es vision-lenguaje (pipeline image-text-to-text), por lo que integra un codificador visual junto al decodificador de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

La modificacion Heretic parte de los pesos BF16 originales sin cuantizar de Qwen/Qwen4-35B-A3B y aplica PASTE (Heretic training-free arbitrary-rank ablation) con busqueda multiobjetivo Optuna TPE. Se ejecutaron 200 trials que co-minimizan la tasa de rechazo y la divergencia KL respecto al modelo original, con ajustes ARA de `preserve_row_magnitudes=true`, `lora_rank=64`, `n_optimization_steps=8`, `max_iter=25` y semilla 42. El mejor checkpoint del frente de Pareto se exporto fusionado en BF16 y, posteriormente, se generaron las cuantizaciones GGUF de forma independiente usando un corpus de calibracion imatrix que cubre razonamiento, codigo y cinco idiomas. No hubo fine-tuning con datos daninos: la modificacion es puramente en espacio de pesos.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base.
- Generacion de codigo y resolucion de problemas de programacion.
- Capacidades de vision-lenguaje: procesamiento de imagenes junto a texto (pipeline image-text-to-text).
- Soporte multilingue en ingles, telugu, hindi, chino, espanol y frances, segun la evaluacion de preservacion de capacidades del autor.
- Comportamiento "abliterated": la tasa de rechazo se reduce drasticamente frente al modelo original, manteniendo la divergencia KL baja respecto a los pesos base.
- Generacion MoE: el autor verifica que el enrutamiento del MoE sigue funcionando tras la ablacion.
- No se especifica soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE de gran tamano: gracias a las cuantizaciones IQ2/IQ3 y a los 3B parametros activos, puede ejecutarse en estaciones de trabajo con GPU de consumo, algo inviable con un modelo denso de 35B.
- Investigacion sobre alineacion y seguridad: permite estudiar empiricamente el efecto de la ablacion de rechazo comparando respuestas con el modelo original, util para laboratorios que analizan mecanismos de refusal.
- Generacion de codigo en pipelines internos: el modelo conserva capacidades de programacion y puede integrarse en entornos de desarrollo controlados donde el contenido generado se revisa antes de su uso.
- Procesamiento de documentos con imagenes: al ser vision-lenguaje, puede extraer y resumir informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Atencion multilingue en mercados especificos: el soporte de telugu, hindi y chino lo hace util para prototipos de traduccion o asistencia en esos idiomas.
- Analisis de contenido sensible para moderacion: un modelo sin rechazo puede emplearse como clasificador o generador de casos de prueba en sistemas de moderacion que necesitan cubrir escenarios que un modelo alineado rechazaria.
- Experimentacion creativa sin restricciones editoriales: escritura de ficcion o guiones donde el modelo alineado bloquearia tematicas adultas o violentas, siempre con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Benchmarks pending" y remite a un fichero `benchmarks/capability_benchmark.json` con salidas por prompt, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 35B en Q4_K_M ocupa aproximadamente 20-21 GB; en Q8_0, unos 37 GB; en IQ2_XXS, alrededor de 9-10 GB; en IQ1_M, en torno a 7-8 GB. Estas cifras son estimaciones por tamano de pesos, no datos publicados por el autor.
- GPU recomendadas: para Q8_0 o Q6_K, A100 40GB, H100 o RTX 6000 Ada; para Q4_K_M, RTX 4090 (24 GB) o RTX 3090; para IQ3_M e inferiores, GPU de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M e inferiores. Las variantes IQ2/IQ1 permiten incluso GPUs de 8-12 GB, con perdida de calidad notable.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el checkpoint BF16 original. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, el throughput por token deberia ser sustancialmente mayor que un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Version abliterated, sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineacion de seguridad intacta |
| Modelos densos de ~30-35B (genericos) | ~30-35B | variable | variable | safetensors, GGUF | Mayor coste de inferencia por token al no ser MoE |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion Heretic elimina el comportamiento de rechazo: el modelo puede generar contenido inseguro, ofensivo o ilegal segun el contexto. No debe exponerse directamente a usuarios finales sin filtros externos.
- Riesgo de alucinacion: no hay evaluacion publicada de fidelidad factual; al ser una modificacion de pesos, el riesgo es comparable al del modelo base, pero sin datos que lo confirmen.
- Ausencia de benchmarks: no se puede verificar la preservacion real de capacidades mas alla de la evaluacion cualitativa del autor.
- La cuantizacion IQ1_M e IQ2_XXS degrada notablemente la calidad; solo recomendables cuando la VRAM es el factor limitante absoluto.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated en produccion puede contravenir politicas de plataformas o normativa sectorial; conviene revision legal.
- El modelo base Qwen4-35B-A3B es reciente y su contexto maximo no se documenta aqui; verificar en la model card original antes de disenar flujos con ventanas largas.
- El soporte multilingue se limita a los seis idiomas citados; no hay garantia para otros.
- La model card menciona el fallecimiento del creador original de Heretic y la existencia de un fork comunitario; la trazabilidad del metodo depende de ese fork, lo que anade un riesgo de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jitheswar/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic (fork comunitario): https://github.com/Vinay-Umrethe/heretic
- Repositorio Heretic original: https://github.com/p-e-w/heretic
