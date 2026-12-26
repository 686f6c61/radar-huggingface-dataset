# FlagRelease/Hy4-flash-INT8-mthreads-FlagOS

## Resumen

Hy4-flash-INT8-mthreads-FlagOS es una distribucion cuantizada a 8 bits del modelo multimodal Hy4 Flash de Tencent Hunyuan, publicada por la comunidad Zhongzhi FlagOS dentro del repositorio FlagRelease. El modelo original es un transformer hibrido con arquitectura Latent MoE y un componente Engram, disenado para cargas de trabajo de oficina: busqueda profunda, procesamiento de documentos, generacion de presentaciones y uso de ordenador (Computer Use). Nativamente acepta texto e imagen como entrada y produce texto.

El modelo cuenta con aproximadamente 220.000 millones de parametros totales (unos 64.000 millones corresponden a los parametros Engram) y activa alrededor de 12.000 millones por token. Soporta una longitud de contexto de hasta 1 millon de tokens y su huella de KV Cache es una sexta parte de la de Hy4. Esta version concreta se distribuye en formato `safetensors` con cuantizacion INT8 (`compressed-tensors`) y viene acompanada de una imagen Docker FlagOS-MThreads con configuracion lista para desplegar sobre ocho GPU Moore Threads MTT S5000 mediante SGLang.

Su relevancia inmediata radica en que la adaptacion cross-chip de FlagOS cubre nueve fabricantes de chips (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsigMicro e Iluvatar CoreX) y, segun la model card, sobre NVIDIA H100 obtiene hasta un 35,9 % mas de throughput de salida y hasta un 29,1 % menos de latencia hasta el primer token frente al stack nativo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con hybrid attention, Latent MoE y Engram |
| Parametros totales | 220.251.201.958 (~220 B, de los cuales ~64 B son parametros Engram) |
| Parametros activos | ~12 B por token |
| Longitud de contexto | Hasta 1.000.000 tokens (en la configuracion de ejemplo del servidor se limita a 65.544) |
| Tipos de cuantizacion | INT8 (w8a8_int8, formato `compressed-tensors`) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Hy4 Flash emplea una arquitectura hibrida que combina atencion hibrida (hybrid attention), Latent MoE y Engram. El modelo activa aproximadamente 12.000 millones de parametros por token sobre un total de unos 220.000 millones, lo que lo situa en la categoria de modelos MoE de gran escala con activacion dispersa. El componente Engram aporta alrededor de 64.000 millones de parametros y esta orientado a la memoria y recuperacion de conocimiento. La atencion hibrida, junto con el mecanismo DSA (que el script de despliegue invoca con backends `flashmla_sparse` para prefill y decode), reduce la huella de KV Cache a una sexta parte de la del modelo Hy4 completo, un factor determinante para sostener ventanas de contexto de hasta 1 millon de tokens.

No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La model card si menciona que el modelo fue desarrollado por Tencent Hunyuan y que la adaptacion a FlagOS se completo en el dia 0 sobre nueve fabricantes de chips, con optimizaciones especificas de FlagOS 2.2 (FlagTree 0.6.1, FlagGems 5.3.0, plugin-FL sglang_fl 0.1.0).

## Capacidades

- Generacion de texto en chino e ingles.
- Comprension de imagenes como entrada y generacion de texto como salida (multimodal texto-imagen).
- Razonamiento matematico (Math_500: 95,6) y razonamiento cientifico de nivel avanzado (GPQA_Diamond: 92,42).
- Procesamiento de documentos y generacion de presentaciones (PPT), segun los casos de uso declarados por el autor.
- Busqueda profunda (deep search) y Computer Use para escenarios de oficina.
- Modo de razonamiento configurable mediante el parser `hunyuan` de SGLang.
- Compatibilidad con la API compatible OpenAI de SGLang (`/v1/chat/completions`).
- Soporte de contexto largo de hasta 1 millon de tokens.
- Integracion documentada con AnythingLLM.

## Casos de uso

- Busqueda profunda y sintesis de informacion: el modelo puede encadenar consultas y resumir fuentes gracias a una ventana de hasta 1 millon de tokens, lo que permite mantener en contexto documentos extensos sin truncar.
- Procesamiento de documentos empresariales: con entrada multimodal (imagen) y contexto largo, resulta adecuado para extraer datos de facturas, contratos o informes escaneados y consolidarlos en salidas estructuradas.
- Generacion de presentaciones: es uno de los escenarios objetivo declarados por Tencent Hunyuan; el modelo puede transformar documentacion de origen en esquemas de diapositivas.
- Automatizacion de tareas de oficina tipo Computer Use: el modelo esta disenado para interpretar capturas de pantalla y decidir acciones sobre interfaces, lo que permite construir agentes de escritorio.
- Asistente de atencion al cliente en chino e ingles: la ventana de 1 millon de tokens y la huella reducida de KV Cache (una sexta parte de Hy4) facilitan conversaciones multi-turno con historial extenso a un coste menor por tarea.
- Analisis de imagenes en pipelines de validacion: la API admite imagenes en base64, por lo que puede integrarse en flujos de control de calidad visual o revision de contenido.
- Despliegue sobre hardware no NVIDIA: la imagen FlagOS-MThreads permite ejecutar el modelo sobre GPU Moore Threads MTT S5000 x8 en entornos donde no se dispone de aceleradores NVIDIA.

## Benchmarks y rendimiento

| Metrica | Hy4-flash-Nvidia-Origin | Hy4-flash-MThreads-FlagOS |
|---|---:|---:|
| MMBench_en | 92,2 | 93,8 |
| MMStar | 71,67 | 71,83 |
| Math_500 | no disponible | 95,6 |
| GPQA_Diamond | no disponible | 92,42 |

La model card referenciacomo baseline completo el panel de FlagEval (enlace incluido en la seccion de enlaces). Ademas, indica que el build de FlagOS sobre NVIDIA H100 logra hasta un 35,9 % mas de throughput de salida y hasta un 29,1 % menos de latencia hasta el primer token que el stack nativo de NVIDIA. En el benchmark interno WorkIndex de Tencent Hunyuan, Hy4 Flash obtiene 42,1 frente a los 39,7 de Hy4 Preview, con un coste por tarea inferior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita para cuantizacion INT8, pero el repositorio pesa 288,6 GB y el despliegue de referencia utiliza 8 GPU en tensor parallelism (`--tp-size 8`), por lo que se requiere un nodo de 8 aceleradores con al menos 36 GB utiles por tarjeta.
- Hardware de referencia validado: MTT S5000 x8 (Moore Threads), con Docker 24.0.9, driver 3.3.5-server y SDK 3.3.5-server.
- GPU NVIDIA: la model card menciona resultados sobre H100 (hasta 35,9 % mas de throughput y 29,1 % menos de TTFT frente al stack nativo), pero no detalla la configuracion exacta de tarjetas.
- GPU de consumo: no cabe en GPU de consumo convencionales; con 220.000 millones de parametros totales y 288,6 GB de pesos en INT8 el despliegue exige multiples aceleradores.
- Opciones de despliegue: SGLang (utilizado en la configuracion de referencia, con `--quantization w8a8_int8`, `--attention-backend dsa`, `--enable-multimodal`), imagen Docker `hy4-flash-mthreads-20261217`, descarga de pesos mediante ModelScope. No se documenta despliegue con llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput y latencia: no se proporcionan numeros absolutos de tokens por segundo ni de latencia en milisegundos; solo las mejoras relativas frente al stack nativo de NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-INT8-mthreads-FlagOS | ~220 B totales, ~12 B activos | Hasta 1 M tokens | Apache 2.0 | Hugging Face y ModelScope |
| Hy4 Preview (referencia del propio autor) | no disponible | no disponible | no disponible | Mencionado en la model card |
| Hy4 (referencia del propio autor) | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la propia familia Hy4.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de chino e ingles; no se garantiza calidad en castellano u otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no se publican tasas de alucinacion ni datos de fiabilidad factual.
- Longitud de contexto: aunque el modelo declara 1 millon de tokens, la configuracion de servidor de ejemplo limita `--context-length` a 65.544 tokens; alcanzar el maximo teoricode requiere ajustes adicionales y mas memoria.
- Coste de despliegue: 220.000 millones de parametros y 288,6 GB de pesos implican un nodo de 8 GPU, lo que limita su uso a clusters o entornos con multiples aceleradores.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo con `trust-remote-code` conviene revisar el codigo remoto y la disponibilidad de los pesos base de Tencent Hunyuan antes de distribuirlo en produccion.
- Dependencias especificas: la imagen proporcionada esta fijada a versiones concretas (FlagTree 0.6.1, FlagGems 5.3.0, SGLang con plugin sglang_fl 0.1.0, MUSA 4.3); cambios de version pueden romper la compatibilidad.
- La model card indica que esta version es INT8 (`w8a8_int8`) con `dtype bfloat16` para activaciones, por lo que los requisitos efectivos de memoria pueden variar segun la implementacion.
- El repositorio tiene un numero muy bajo de descargas (58) y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-mthreads-FlagOS
- FlagEval (baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3935
- AnythingLLM (integracion documentada): https://anythingllm.com/
- Repositorio de pesos via ModelScope: `FlagRelease/Hy4-flash-INT8-mthreads-FlagOS`
