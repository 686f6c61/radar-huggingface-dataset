# FlagRelease/Xing4.1-Preview-BF16-kunlunxin-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales, de los cuales aproximadamente 17.000 millones se activan por token, y soporta de forma nativa una ventana de contexto de 1 millon de tokens. Esta version concreta, publicada por FlagRelease, es una adaptacion del modelo original para su despliegue sobre aceleradores Kunlunxin (P800) mediante el stack de software FlagOS, lo que amplia las opciones de inferencia fuera del ecosistema Nvidia.

La arquitectura emplea MLA (Multi-head Latent Attention) para una representacion comprimida de KV y DSA (sparse attention) para reducir el coste computacional en contextos largos. El backbone consta de 45 capas Transformer, de las cuales 42 son capas MoE, con 256 expertos enrutados de los que se seleccionan 8 por token, mas 1 experto compartido. El modelo soporta conmutacion de modo de razonamiento (thinking mode), tool calling y salida estructurada, lo que lo orienta a flujos de trabajo de oficina multi-paso, investigacion profunda, generacion de codigo y escenarios empresariales con alta densidad documental.

La relevancia de esta ficha radica en que la serie Xing 4 fue entrenada integramente sobre plataformas de computo domesticas (chinas), y la adaptacion FlagOS demuestra que el modelo puede ejecutarse sobre hardware Kunlunxin con resultados de benchmarks comparables o superiores a la pila nativa Nvidia en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y DSA (sparse attention); 45 capas, 42 de ellas MoE |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token |
| Longitud de contexto | 1M tokens nativo (configurado a 65.536 en el script de despliegue de referencia) |
| Tipos de cuantizacion | BF16 (pesos publicados en bfloat16); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer con 45 capas, de las cuales 42 son capas de tipo Mixture-of-Experts. En cada capa MoE se dispone de 256 expertos enrutados, seleccionandose 8 por token, junto con 1 experto compartido siempre activo. Esta configuracion permite un ratio de activacion de aproximadamente el 6% (17B sobre 285B), lo que reduce el coste de inferencia manteniendo una capacidad de representacion elevada. Para gestionar el contexto de 1M tokens, el modelo incorpora MLA, que comprime la representacion de clave-valor, y DSA (sparse attention), que limita el calculo atencional a un subconjunto relevante de posiciones.

No se detalla en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la serie Xing 4 fue entrenada sobre plataformas de computo domesticas, y que esta adaptacion FlagOS se valida comparando resultados contra la pila nativa Nvidia sobre benchmarks publicos. El modelo expone etiquetas think para el modo de razonamiento, conmutables mediante `chat_template_kwargs` (`enable_thinking`), y el servidor de referencia emplea un parser de razonamiento especifico (`xing4_0`).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento conmutable (thinking mode) mediante etiquetas think.
- Generacion de codigo y resolucion de problemas matematicos, orientado a tareas de programacion de agentes.
- Tool calling y function calling nativos, con parser dedicado (`xing4_0`) y soporte de auto-tool-choice en vLLM.
- Salida estructurada para integracion en pipelines automatizados.
- Soporte de agentes y razonamiento multi-paso para flujos de trabajo de horizonte largo.
- Capacidades multilingues limitadas a chino e ingles.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1M tokens, manteniendo coherencia en interacciones largas y derivando a tool calling para consultas a sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, por lo que puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de build y test de forma autonoma.
- Investigacion profunda (deep research): con 1M de contexto puede ingerir multiples documentos, informes y articulos en una sola sesion y sintetizar conclusiones con razonamiento multi-paso.
- Flujos de oficina multi-paso: automatizacion de tareas administrativas que requieren leer documentos, extraer datos, rellenar formularios y enviar correos, encadenando llamadas a herramientas.
- Analisis documental empresarial: procesamiento de contratos, informes financieros o expedientes extensos donde la ventana de contexto larga evita la fragmentacion y perdida de informacion entre chunks.
- Asistentes de agente autonomo: orquestacion de tareas de horizonte largo con planificacion, ejecucion y verificacion, apoyandose en el modo de razonamiento y en la salida estructurada para decisiones intermedias.
- Despliegue sobre infraestructura no Nvidia: la adaptacion FlagOS permite ejecutar el modelo sobre aceleradores Kunlunxin P800, util en entornos con restricciones de suministro o requisitos de soberania tecnologica.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando la pila nativa Nvidia con la adaptacion Kunlunxin + FlagOS:

| Metrica | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Kunlunxin-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 96,02 |
| GPQA_Diamond | 89,58 | 94,05 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 573 GB (tamano del repo), por lo que la inferencia requiere al menos 8 aceleradores de clase 80 GB en paralelo o hardware equivalente con suficiente memoria agregada.
- GPU de referencia en esta ficha: 8x Kunlunxin P800, con tensor-parallel-size 8 y `gpu-memory-utilization` de 0,88.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16; se requeriria cuantizacion agresiva no publicada en la informacion disponible.
- Opciones de despliegue: vLLM 0.24.0 dentro de la imagen FlagOS (con plugins `fl` y `xing4_0`, FlagGEMS y FlagCX), con `--trust-remote-code` y override de `model_type` a `deepseek_v32`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Parametros de servicio de referencia: `max-model-len` 65.536, `max-num-batched-tokens` 512, `max-num-seqs` 64, cudagraph en modo PIECEWISE con tamanos de captura hasta 64.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (MoE de ~285B con contexto de 1M tokens) para establecer una comparativa con parametros, contexto, rendimiento y licencia. Los unicos datos de referencia son los de la propia pila nativa Nvidia del mismo modelo, ya recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de investigacion profunda y sintesis documental; se recomienda verificacion humana en produccion.
- El contexto nativo es de 1M tokens, pero el script de despliegue de referencia lo limita a 65.536; configurar valores superiores exige validar memoria y latencia en el hardware objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con `custom_code` y requiere `--trust-remote-code`, lo que implica ejecutar codigo del autor; conviene auditar dicho codigo antes de desplegarlo en entornos sensibles.
- La adaptacion esta atada al stack FlagOS y al hardware Kunlunxin P800; el soporte para otras plataformas no esta documentado en esta ficha.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El modelo es de tipo preview, por lo que pueden producirse cambios de comportamiento entre versiones.
- El despliegue de referencia desactiva prefix caching y scheduling asincrono, lo que puede limitar el throughput en cargas con prompts repetidos.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-BF16-kunlunxin-FlagOS
- AnythingLLM (integracion cliente): https://anythingllm.com/
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-kunlunxin001-gems5.4.0-tree0.7.0-cx0.13.0-plugin0.3.0-vllm0.24.0-sglangnone-sglangflnone-cp310-pt29-xrtnone-x64-515.58:202611290338
- No se han encontrado en la informacion disponible enlaces a papers, blogs o repositorios adicionales del modelo original.
