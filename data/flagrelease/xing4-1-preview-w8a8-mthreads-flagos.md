# FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales y aproximadamente 17.000 millones activados por token, y soporta de forma nativa una ventana de contexto de 1 millon de tokens. Emplea atencion MLA (Multi-head Latent Attention) para comprimir la representacion KV y atencion dispersa DSA (DeepSeek Sparse Attention), sobre un backbone Transformer de 45 capas, 42 de las cuales son capas MoE.

El modelo se entrena sobre plataformas de computo de fabricacion nacional (no NVIDIA), y esta version concreta es una adaptacion de FlagRelease para el stack FlagOS con aceleradores MThreads (GPU MTT S5000). Se distribuye en cuantizacion W8A8 (pesos y activaciones en 8 bits) en formato safetensors, con un repositorio de 294,5 GB. La relevancia actual radica en que demuestra la viabilidad de desplegar un modelo MoE de 285B con contexto de 1M sobre hardware no convencional, ampliando las opciones de inferencia mas alla del ecosistema CUDA.

La ficha describe tanto las capacidades del modelo base Xing4.1-Preview como las particularidades de esta adaptacion FlagOS, orientada a despliegues en contenedores con SGLang sobre el runtime MThreads.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention) y DSA (atencion dispersa); 45 capas, 42 de ellas MoE |
| Parametros totales | 286.548.019.456 (285B) |
| Parametros activos | Aproximadamente 17B por token |
| Longitud de contexto | 1M tokens nativo (en el ejemplo de despliegue se configura 65.536) |
| Tipos de cuantizacion | W8A8 (FP8/8 bits en pesos y activaciones) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |
| Enrutamiento MoE | 8 expertos enrutados de 256 + 1 experto compartido por token |
| Hardware de referencia | MTT S5000 x8 (MThreads), driver/SDK 3.3.5-server |
| Stack de inferencia | SGLang 0.5.18 con plugin FlagOS, runtime MUSA, FlagGEMS |
| Tamano del repositorio | 294,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un Transformer de 45 capas, de las cuales 42 son capas MoE. El modelo utiliza MLA (Multi-head Latent Attention) para comprimir la representacion de claves y valores, lo que reduce el coste de memoria del KV cache en contextos largos, y DSA (atencion dispersa) para manejar eficientemente la ventana de 1 millon de tokens. En cada capa MoE se seleccionan 8 expertos enrutados de un total de 256, junto con 1 experto compartido, lo que resulta en aproximadamente 17B parametros activos por token sobre un total de 285B.

El modelo fue entrenado sobre plataformas de computo completamente domesticas (no NVIDIA), segun indica la model card. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta (W8A8-mthreads-FlagOS) es una adaptacion de inferencia sobre el stack FlagOS, con soporte para cuantizacion W8A8, kernels FlagGEMS y backend SGLang con plugin especifico (sglang_fl) sobre MUSA.

## Capacidades

- Generacion de texto y razonamiento de proposito general en chino e ingles.
- Razonamiento matematico (resultados de Math-500 superiores al 94%).
- Razonamiento cientifico de nivel avanzado (GPQA Diamond en torno al 87-89%).
- Generacion de codigo y programacion de agentes (el modelo esta disenado para "agent programming").
- Soporte de tool calling / function calling, con parser dedicado (`xing4_0`) en el stack de inferencia.
- Soporte de salida estructurada (structured output).
- Capacidad de conmutacion de modo de razonamiento (thinking mode switching).
- Soporte de flujos multi-paso y tareas de horizonte largo gracias al contexto de 1M tokens.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Automatizacion de flujos de oficina multi-paso: el modelo puede encadenar acciones sobre documentos, correo y hojas de calculo dentro de un mismo contexto largo, gestionando el estado de la tarea a lo largo de miles de tokens sin perder el hilo.
- Investigacion profunda (deep research): con 1M de contexto puede ingerir grandes volumenes de documentacion y sintetizar conclusiones con citas, adecuado para informes tecnicos o analisis competitivos.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, lo que permite integrarlo en pipelines de CI/CD y asistentes de codigo que invocan herramientas externas (compiladores, linters, ejecutores de tests).
- Agentes autonomos de atencion al cliente: conversaciones multi-turno con historial extenso, invocando APIs de backend mediante function calling para resolver incidencias.
- Procesamiento de documentos intensivos: analisis de contratos, expedientes o bases de conocimiento de gran tamano aprovechando la ventana de 1M tokens para razonar sobre el documento completo.
- Despliegue sobre hardware no NVIDIA: organizaciones con infraestructura MThreads pueden servir el modelo mediante el contenedor FlagOS y SGLang, evitando dependencia de CUDA.
- Evaluacion comparativa de stacks de inferencia: util como referencia para validar la paridad de rendimiento entre el stack nativo NVIDIA y el stack FlagOS/MThreads en tareas de matematicas y ciencia.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando el stack nativo NVIDIA frente al stack MThreads-FlagOS:

| Metrica | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Mthreads-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 95,20 |
| GPQA_Diamond | 89,58 | 87,37 |

Los resultados muestran paridad aproximada entre ambos stacks, con una ligera ventaja del stack FlagOS en Math-500 y una ligera perdida en GPQA Diamond. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 294,5 GB en W8A8; se requiere un pool de memoria agregado de al menos ese orden, distribuido entre GPUs.
- Configuracion de referencia: 8x MTT S5000 (MThreads) con driver y SDK 3.3.5-server.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) dado el tamano del modelo y su cuantizacion W8A8.
- Opciones de despliegue: contenedor FlagOS con SGLang 0.5.18 y plugin sglang_fl sobre MUSA; el script de referencia usa `--tp 8`, `--attention-backend dsa`, `--dsa-decode-backend flashmla_sparse`, `--mem-fraction-static 0.92`.
- Configuracion de inferencia del ejemplo: contexto de 65.536 tokens, `--max-total-tokens 170000`, `--max-running-requests 3`, `--chunked-prefill-size 4096`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el ejemplo de despliegue expone el servidor en el puerto 30000, mientras que el script de invocacion apunta al puerto 30130; conviene verificar la configuracion de red antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xing4.1-Preview (esta ficha) | 285B | ~17B | 1M | Apache 2.0 | MoE con MLA y DSA, entrenado en computo domestico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion verificada sobre modelos comparables de la misma categoria en la documentacion facilitada, por lo que no se ofrece una comparativa numerica.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de investigacion y documentos conviene validar las salidas.
- Sesgos: no se documentan en la model card los sesgos conocidos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de los componentes de terceros incluidos en el contenedor FlagOS.
- Dependencia de hardware especifico: esta adaptacion esta pensada para MThreads MUSA; no es directamente portable a CUDA sin usar la version nativa del modelo.
- Configuracion de inferencia compleja: el arranque requiere numerosas variables de entorno y un plugin especifico; errores en su configuracion pueden degradar el rendimiento o impedir el arranque.
- Contexto efectivo: aunque el modelo soporta 1M tokens, el ejemplo de despliegue limita el contexto a 65.536, por lo que el contexto real dependera de la configuracion del servidor.
- Advertencia de seguridad: el contenedor se ejecuta con `--privileged` y `--network=host` en el ejemplo, lo que amplia la superficie de ataque; debe revisarse en entornos de produccion.
- Datos de entrenamiento no disponibles: no se especifica el volumen de tokens ni la composicion del dataset, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS
- Contenedor FlagOS: harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-fp8-mthreads001-gems5.3.0-tree0.6.1-cx0.13.0-pluginnone-vllm0.10.1-sglang0.5.18-sglangfl0.1.0-cp310-pt29-musa43-x64-3.3.5-server:202612081000
- Modelo en ModelScope: descarga mediante `modelscope download --model FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS`
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
