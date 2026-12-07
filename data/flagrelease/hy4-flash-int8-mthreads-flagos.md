# FlagRelease/Hy4-flash-INT8-mthreads-FlagOS

## Resumen

Hy4-flash es un modelo multimodal de gran escala desarrollado por Tencent Hunyuan, publicado como pesos abiertos bajo licencia Apache 2.0. El modelo que nos ocupa, FlagRelease/Hy4-flash-INT8-mthreads-FlagOS, es una adaptación cuantizada a INT8 (W8A8) del Hy4 Flash original, realizada por la comunidad Zhongzhi FlagOS sobre la pila de software unificada FlagOS. Esta build está específicamente optimizada para GPUs Moore Threads (MTT S5000) mediante el backend MUSA y el stack SGLang, y constituye una de las nueve adaptaciones cross-chip de día cero que FlagOS completó para este modelo.

El modelo cuenta con aproximadamente 220.000 millones de parámetros totales, de los cuales unos 64.000 millones corresponden a parámetros Engram, y activa alrededor de 12.000 millones por token gracias a su arquitectura Latent MoE. Soporta de forma nativa entradas de texto e imagen con salida de texto, y ofrece una longitud de contexto máxima de 1 millón de tokens. Su arquitectura híbrida de atención (hybrid attention) reduce la huella de KV Cache a una sexta parte de la del Hy4 original.

Hy4 Flash está diseñado para cargas de trabajo de oficina como deep search, procesamiento de documentos, generación de presentaciones y Computer Use. Según la model card, la build FlagOS sobre NVIDIA H100 logra hasta un 35,9% más de throughput de salida y hasta un 29,1% menos de latencia hasta el primer token en comparación con el stack nativo de NVIDIA. En el benchmark interno WorkIndex de Tencent Hunyuan, Hy4 Flash obtiene 42,1 frente a los 39,7 de Hy4 Preview, con un coste por tarea inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con hybrid attention, Latent MoE y Engram |
| Parametros totales | 220.251.201.958 (~220 B, incluye ~64 B Engram) |
| Parametros activos | ~12 B por token |
| Longitud de contexto | 1.000.000 tokens (máximo nativo); 65.544 tokens en la configuración de despliegue de la model card |
| Tipos de cuantizacion | INT8 (W8A8), formato compressed-tensors |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |
| Tamano del repo | 288,6 GB |

## Arquitectura y entrenamiento

Hy4 Flash emplea una arquitectura transformer con tres componentes diferenciados: hybrid attention, Latent MoE y Engram. La combinación de atención híbrida y Latent MoE permite activar solo unos 12.000 millones de parámetros por token sobre un total de 220.000 millones, lo que reduce el coste computacional por token manteniendo una capacidad de representación propia de un modelo mucho mayor. Los parámetros Engram (~64.000 millones) forman parte del diseño y contribuyen a la memoria y el razonamiento del modelo. La huella de KV Cache es una sexta parte de la del Hy4, lo que resulta crítico para sostener contextos de hasta 1 millón de tokens.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni confirma si se aplicaron fases de RLHF o DPO. Sí se documenta que el modelo fue adaptado por la comunidad FlagOS a nueve fabricantes de chips (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, Muxi, Moore Threads, TsingMicro e Iluvatar CoreX) mediante la pila FlagOS 2.2, que incluye optimizaciones de rendimiento específicas. La build INT8 aquí descrita usa el backend de atención DSA con prefill y decode sobre FlashMLA sparse, y se sirve con SGLang 0.5.6 sobre el runtime MUSA de Moore Threads.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante el parámetro `reasoning_effort` (incluye valor `none` para desactivarlo).
- Procesamiento de imágenes: entrada multimodal nativa (texto + imagen) con salida de texto, con soporte de imágenes codificadas en base64 vía API compatible con OpenAI.
- Razonamiento matemático: resultados de 95,6 en Math-500 en la build FlagOS.
- Razonamiento científico y de conocimiento: 92,42 en GPQA Diamond.
- Comprensión visual: 92,4 en MMBench y 80,73 en MMStar.
- Procesamiento de documentos y deep search, orientado a flujos de oficina.
- Generación de presentaciones (PPT) y soporte de Computer Use según la model card.
- Contexto largo de hasta 1 millón de tokens para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües limitadas a chino e inglés.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`), con parser de razonamiento `hunyuan` y plantilla de chat propia.

## Casos de uso

- Deep search documental: el modelo puede ingerir corpus extensos y mantener el hilo de razonamiento sobre ellos gracias a su ventana de hasta 1 millón de tokens, lo que permite resumir y cruzar información de múltiples documentos en una sola pasada.
- Procesamiento de documentos de oficina: extracción de datos, clasificación y resumen de PDFs e imágenes escaneadas aprovechando la entrada multimodal nativa y los buenos resultados en MMBench y MMStar.
- Generación automática de presentaciones: a partir de un brief textual o de documentos de entrada, el modelo puede estructurar el contenido de las diapositivas, una de las cargas de trabajo declaradas por el autor.
- Computer Use y automatización de tareas de escritorio: el modelo puede interpretar capturas de pantalla y decidir acciones sobre interfaces, lo que encaja en pipelines de agentes que operan entornos gráficos.
- Asistencia matemática y científica: con 95,6 en Math-500 y 92,42 en GPQA Diamond, es adecuado para tutores o validadores de razonamiento técnico en entornos educativos y de investigación.
- Atención al cliente multilingüe (chino/inglés): conversaciones multi-turno con contexto largo para resolver consultas que requieren consultar historiales extensos o documentación de producto.
- Despliegue en infraestructura no-NVIDIA: al estar adaptado a Moore Threads MTT S5000 mediante FlagOS, permite servir un modelo de 220 B en clústeres con GPUs nacionales chinas, reduciendo la dependencia de hardware NVIDIA.

## Benchmarks y rendimiento

| Benchmark | Hy4-flash-Nvidia-Origin | Hy4-flash-Mthreads-FlagOS |
|---|---|---|
| Math-500 | 96 | 95,6 |
| GPQA Diamond | 92,42 | 92,42 |
| MMBench | 92,6 | 92,4 |
| MMStar | 80,93 | 80,73 |

La model card reporta además que la build FlagOS sobre NVIDIA H100 logra hasta un 35,9% más de throughput de salida y hasta un 29,1% menos de latencia hasta el primer token frente al stack nativo de NVIDIA. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 288,6 GB en INT8 (W8A8); en la configuración de la model card se sirve con tensor parallelism de 8 GPUs, es decir, unos 36 GB por GPU como mínimo para los pesos, más overhead de KV Cache y activaciones.
- GPU recomendadas: Moore Threads MTT S5000 (8 tarjetas en la configuración documentada); la build FlagOS también está adaptada a NVIDIA (H100 validado), Huawei Ascend, Hygon, Kunlunxin, Muxi, T-Head, TsingMicro e Iluvatar CoreX.
- No cabe en GPUs de consumo: con 220 B de parámetros totales y 288,6 GB de pesos en INT8, requiere un clúster multi-GPU.
- Opciones de despliegue: SGLang 0.5.6 (configuración documentada, backend MUSA), contenedor Docker FlagOS-Mthreads preconfigurado; el stack incluye también referencias a vLLM 0.10.1 en la imagen.
- Configuración de servido documentada: `--tp-size 8`, `--quantization w8a8_int8`, `--context-length 65544`, `--max-total-tokens 802816`, `--max-running-requests 32`, `--mem-fraction-static 0.85`.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo en la información disponible; solo las mejoras relativas frente al stack nativo de NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4-flash-INT8-mthreads-FlagOS | ~220 B totales, ~12 B activos | 1 M tokens | Apache 2.0 | Build INT8 para Moore Threads vía FlagOS |
| Hy4 Flash (original, Tencent Hunyuan) | ~220 B totales, ~12 B activos | 1 M tokens | Apache 2.0 | Pesos nativos, stack NVIDIA |
| Hy4 Preview | no disponible | no disponible | no disponible | Versión previa; WorkIndex 39,7 frente a 42,1 de Flash |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otros fabricantes de la misma categoría (por ejemplo, alternativas MoE multimodales de ~200 B). Los únicos puntos de comparación documentados son el Hy4 Flash original y el Hy4 Preview.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se garantiza un rendimiento adecuado en castellano u otras lenguas.
- Riesgo de alucinación inherente a los modelos generativos de gran escala; los benchmarks de razonamiento no eliminan este riesgo en producción.
- La build está optimizada y validada para Moore Threads MTT S5000; el rendimiento en otros hardwares puede diferir y requerir configuraciones distintas.
- La configuración de despliegue documentada limita el contexto a 65.544 tokens pese a que el modelo soporta hasta 1 millón; usar la ventana completa exige ajustar parámetros y recursos.
- La cuantización INT8 introduce una ligera degradación frente a los pesos originales (por ejemplo, 95,6 frente a 96 en Math-500), aceptable pero no despreciable en tareas sensibles a la precisión.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros incluidos en la imagen Docker (SGLang, FlagOS, runtime MUSA).
- El modelo está pensado para cargas de oficina (deep search, documentos, PPT, Computer Use); no se documentan capacidades de código o tool calling en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-mthreads-FlagOS
- Imagen Docker FlagOS-Mthreads: `harbor.baai.ac.cn/flagrelease-public/hy4-flash-mthreads001-gems5.3.0-tree0.6.1-cx0.13.0-pluginnone-vllm0.10.1-sglang0.0.0-sglangfl0.1.0-cp310-pt29-musa43-x64-3.3.5-server:202611241554`
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/Hy4-flash-INT8-mthreads-FlagOS`
