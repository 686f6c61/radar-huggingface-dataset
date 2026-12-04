# FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Desarrollado sobre plataformas de computo de fabricacion nacional, el modelo cuenta con 285.000 millones de parametros totales y aproximadamente 17.000 millones activados por token, con una ventana de contexto nativa de 1 millon de tokens. Esta ficha concreta, publicada por FlagRelease, es una adaptacion del modelo original para el stack FlagOS sobre hardware MThreads (GPU MTT S5000), con pesos cuantizados en W8A8 (FP8).

La relevancia de esta version radica en que amplia las opciones de despliegue del modelo mas alla del ecosistema NVIDIA, permitiendo su inferencia sobre aceleradores nacionales mediante el runtime MThreads y los frameworks vLLM y SGLang adaptados. El modelo incorpora mecanismos de atencion eficiente (MLA y DSA) que resultan criticos para manejar contextos de hasta 1M de tokens sin un coste de memoria prohibitivo.

La arquitectura combina un backbone Transformer de 45 capas, de las cuales 42 son capas MoE, con 256 expertos enrutados y 1 experto compartido, seleccionando 8 expertos por token. Soporta alternancia de modo de razonamiento (thinking mode), tool calling y salida estructurada, lo que lo orienta a flujos de trabajo de oficina multi-paso, investigacion profunda, generacion de codigo y escenarios empresariales intensivos en documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention) y DSA (sparse attention); 45 capas, 42 de ellas MoE |
| Parametros totales | 286.548.019.456 (285B) |
| Parametros activos | ~17B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens (nativa); en la configuracion de despliegue de esta ficha se arranca con 65.536 tokens de contexto y 98.304 tokens totales maximos |
| Tipos de cuantizacion | W8A8 (FP8); el repositorio incluye pesos en safetensors con tag fp8 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code); tamano del repo 294,5 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer de 45 capas, de las cuales 42 son capas de tipo Mixture of Experts. Para cada token se activan 8 expertos enrutados de un total de 256, mas un experto compartido, lo que resulta en aproximadamente 17B parametros activos sobre un total de 285B. La representacion de clave-valor se comprime mediante MLA (Multi-head Latent Attention), y la atencion dispersa DSA reduce el coste computacional en contextos largos. Esta combinacion permite sostener una ventana nativa de 1M de tokens con un uso de memoria mas contenido que un mecanismo de atencion densa equivalente.

El entrenamiento se realizo sobre plataformas de computo de fabricacion nacional, segun indica la model card. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La adaptacion FlagOS anade una capa de portabilidad: los pesos originales se han reempaquetado para su ejecucion sobre el runtime MThreads y los frameworks vLLM 0.10.1 y SGLang 0.5.18 adaptados, con soporte de operadores FlagGEMS y el backend de comunicacion FlagCX. La model card reporta una validacion de consistencia frente al stack nativo NVIDIA en los benchmarks Math-500 y GPQA_Diamond.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento (thinking mode) conmutable mediante el parametro `enable_thinking`.
- Generacion de codigo y resolucion de problemas matematicos, orientada a tareas de programacion de agentes.
- Tool calling y function calling, con soporte de salida estructurada.
- Razonamiento agentico multi-paso para tareas de horizonte largo.
- Procesamiento de contextos extensos (hasta 1M de tokens de forma nativa) para documentos densos y flujos de trabajo prolongados.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de atencion dispersa DSA con backend `flashmla_sparse` para decodificacion eficiente en contextos largos.
- Compatibilidad con el parser de razonamiento `deepseek-v3` en el servidor SGLang para separar el contenido de razonamiento de la respuesta final.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana nativa de 1M de tokens, manteniendo coherencia en interacciones prolongadas sin truncar el contexto.
- Generacion de codigo en produccion: su soporte de tool calling y salida estructurada permite integrarlo en pipelines de CI/CD para generar parches, revisar cambios o invocar herramientas externas de compilacion y test.
- Flujos de oficina multi-paso: puede orquestar tareas que combinan lectura de documentos, extraccion de datos y generacion de informes, aprovechando el razonamiento agentico y el contexto largo para mantener el estado entre pasos.
- Investigacion profunda y sintesis documental: con 1M de tokens de contexto, es adecuado para ingerir grandes volumenes de documentacion y producir resumenes o respuestas fundamentadas en el material completo.
- Procesamiento de documentos empresariales intensivos: analisis de contratos, informes financieros o expedientes extensos donde la ventana estandar resulta insuficiente.
- Asistentes de desarrollo con acceso a herramientas: el modelo puede encadenar llamadas a APIs, ejecutar consultas y razonar sobre los resultados dentro de un bucle agentico, gracias a su soporte de function calling.
- Despliegue sobre infraestructura nacional: esta adaptacion FlagOS permite ejecutar el modelo en clusters con GPU MThreads MTT S5000, relevante en entornos con requisitos de soberania tecnologica.

## Benchmarks y rendimiento

La model card reporta una comparacion entre el stack nativo NVIDIA y la adaptacion MThreads-FlagOS en dos benchmarks:

| Benchmark | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Mthreads-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 95,20 |
| GPQA_Diamond | 89,58 | 87,37 |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: los pesos en W8A8 (FP8) suman aproximadamente 294,5 GB en el repositorio; la inferencia requiere agregar memoria para KV cache y activaciones, por lo que se necesita un nodo multi-GPU de alta capacidad.
- GPU recomendadas: la configuracion de referencia de esta ficha usa 8 GPU MThreads MTT S5000 con tensor parallelism 8. Para el stack NVIDIA original se requeriria un nodo equivalente de 8 GPU de clase A100/H100.
- GPU de consumo: no cabe en GPU de consumo individual (RTX 4090, etc.) dado el tamano del modelo y el requisito de 8 aceleradores en paralelo.
- Opciones de despliegue: SGLang 0.5.18 con plugins FlagOS (`sglang_fl`), backend de atencion `dsa` con `flashmla_sparse`, y vLLM 0.10.1 dentro de la imagen FlagOS-Mthreads. La model card proporciona una imagen Docker preconfigurada para despliegue en minutos.
- Parametros de arranque relevantes: `--tp 8`, `--dtype bfloat16`, `--context-length 65536`, `--max-total-tokens 98304`, `--max-running-requests 4`, `--chunked-prefill-size 4096`, `--mem-fraction-static 0.90`.
- Latencia y throughput: no se han publicado cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE de ~285B con contexto de 1M) para establecer una comparativa con cifras verificables. Se indica "no disponible".

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en tareas de investigacion profunda o sintesis documental.
- Sesgos: no se documentan en la model card los sesgos conocidos del modelo; se recomienda evaluacion propia antes de uso en produccion.
- Contexto en despliegue: aunque el modelo soporta 1M de tokens de forma nativa, la configuracion de arranque de esta ficha limita el contexto a 65.536 tokens y 98.304 tokens totales, por lo que el contexto completo requiere ajustar los parametros del servidor y disponer de memoria suficiente.
- Dependencia de hardware especifico: esta adaptacion esta pensada para GPU MThreads MTT S5000 con el runtime MThreads; no es portable directamente a otros aceleradores sin reempaquetado.
- Licencia: Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las dependencias del stack FlagOS y de los frameworks subyacentes.
- Madurez: se trata de una version "Preview" con pocas descargas (31) y sin likes, lo que sugiere un ecosistema de validacion limitado; conviene realizar pruebas exhaustivas antes de adoptarla en produccion.
- Modelo de codigo personalizado: requiere `trust-remote-code`, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS
- Repositorio de pesos FP8 referenciado en la model card: https://huggingface.co/FlagRelease/Xing4.1-Preview-FP8-mthreads-FlagOS
- Imagen Docker FlagOS-Mthreads: harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-mthreads001-gems5.3.0-tree0.6.1-cx0.13.0-pluginnone-vllm0.10.1-sglang0.5.18-sglangfl0.1.0-cp310-pt29-musa43-x64-3.3.5-server:202611291120
- Repositorio de modelos en ModelScope: https://modelscope.cn (comando `modelscope download --model FlagRelease/Xing4.1-Preview-FP8-mthreads-FlagOS`)
