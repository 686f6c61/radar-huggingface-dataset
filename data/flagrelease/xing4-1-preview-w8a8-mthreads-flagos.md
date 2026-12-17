# FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Cuenta con 285.000 millones de parametros totales, de los cuales aproximadamente 17.000 millones se activan por token, y soporta de forma nativa una ventana de contexto de 1 millon de tokens.

La version aqui documentada, Xing4.1-Preview-W8A8-mthreads-FlagOS, es una adaptacion de FlagRelease para el stack FlagOS sobre aceleradores Mthreads (GPU MTT S5000), con cuantizacion W8A8 en FP8. El modelo original fue entrenado en plataformas de computo completamente domesticas y esta orientado a escenarios de oficina multi-paso, investigacion profunda, generacion de codigo y flujos de trabajo intensivos en documentos.

Su relevancia actual radica en que combina un contexto extremadamente largo (1M tokens) con atencion dispersa DSA y representacion KV comprimida MLA, lo que reduce el coste de memoria en ventanas extensas, y ademas ofrece modos de razonamiento conmutables, tool calling y salida estructurada, capacidades clave para despliegues agenticos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 45 capas con backbone MoE (42 capas MoE), MLA para KV comprimida y atencion dispersa DSA |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token (8 expertos enrutados de 256 + 1 experto compartido) |
| Longitud de contexto | 1M tokens (nativo); el script de despliegue de FlagOS usa 8192 |
| Tipos de cuantizacion | FP8 W8A8 (esta variante FlagOS); no se detallan otras |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 294,5 GB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Transformer de 45 capas, de las cuales 42 son capas MoE. En cada capa MoE se seleccionan 8 expertos enrutados de un total de 256, junto con 1 experto compartido, lo que da lugar a los aproximadamente 17B parametros activos por token sobre un total de 285B. Para gestionar el contexto de 1M tokens de forma eficiente en memoria, utiliza MLA (Multi-head Latent Attention) para la representacion KV comprimida y DSA (atencion dispersa) en lugar de atencion densa completa.

La model card indica que la serie Xing 4 se entreno en plataformas de computo completamente domesticas, aunque no se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante FlagOS anade una capa de adaptacion de inferencia sobre el stack FlagOS-Mthreads, con un contenedor Docker preconfigurado y validacion de consistencia frente al stack nativo de Nvidia.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Modo de razonamiento conmutable (thinking mode switching).
- Tool calling / function calling con parser dedicado (`xing4_0`).
- Salida estructurada.
- Razonamiento multi-paso y soporte para agentes.
- Generacion de codigo y tareas de programacion de agentes.
- Procesamiento de documentos intensivos y flujos de oficina multi-paso.
- Investigacion profunda (deep research) sobre contexto largo.
- Ventana de contexto nativa de 1M tokens para tareas de horizonte largo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, lo que permite incluir manuales, politicas y transcripciones previas sin truncar el contexto.
- Generacion de codigo en produccion: con soporte de tool calling y salida estructurada, puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de build y test.
- Agentes autonomos multi-paso: su capacidad de razonamiento multi-paso y modo thinking lo hace adecuado para orquestar tareas que requieren planificacion, ejecucion de herramientas y verificacion intermedia.
- Investigacion profunda sobre corpus largos: con 1M tokens de contexto puede analizar informes extensos, contratos o documentacion tecnica completa en una sola pasada sin fragmentacion.
- Flujos de oficina automatizados: generacion de informes, resumenes y extraccion de datos estructurados a partir de documentos empresariales, apoyandose en salida estructurada.
- Asistentes de analisis de codigo en repositorios grandes: la ventana extendida permite cargar multiples ficheros y contexto de proyecto para tareas de refactorizacion o explicacion.
- Despliegue en entornos con aceleradores Mthreads: la variante FlagOS permite ejecutar el modelo en GPU MTT S5000 x8 mediante el contenedor y los scripts proporcionados, util en infraestructuras no-Nvidia.

## Benchmarks y rendimiento

| Metrica | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Mthreads-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 95,20 |
| GPQA_Diamond | 89,58 | 87,37 |

Solo se han publicado estos dos resultados en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 294,5 GB en safetensors FP8 W8A8; el despliegue de referencia usa 8 GPU MTT S5000 con tensor parallelism (`--tp 8`) y `--mem-fraction-static 0.92`.
- GPU recomendadas: MTT S5000 x8 (configuracion validada por FlagOS). No se documentan configuraciones para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: no disponible; por el tamano (285B totales, ~17B activos) y el requisito de 8 aceleradores, no es viable en GPUs consumer convencionales.
- Opciones de despliegue: contenedor Docker FlagOS-Mthreads con SGLang (`sglang.launch_server`) y backend de atencion DSA (`--attention-backend dsa --dsa-decode-backend flashmla_sparse`), backend MoE `deep_gemm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. El script de referencia limita a `--max-running-requests 3`, `--max-total-tokens 170000` y `--context-length 8192`, lo que sugiere un despliegue orientado a baja concurrencia con contexto reducido respecto al maximo nativo.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria (MoE de ~285B con contexto de 1M). No se han incluido parametros, contexto ni licencia de modelos comparables en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.1-Preview-W8A8-mthreads-FlagOS | 285B totales / ~17B activos | 1M nativo (8192 en script FlagOS) | Apache 2.0 | Hugging Face / ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de gran escala, existe riesgo inherente, especialmente en tareas de investigacion profunda.
- Limitaciones de idioma: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales del modelo base Xingchen; conviene revisar la licencia del modelo original.
- Caveats de produccion: el script de despliegue de FlagOS fija `--context-length 8192`, muy por debajo del 1M nativo, por lo que el contexto largo requiere configuracion adicional no documentada. El despliegue depende de `--trust-remote-code` y de un contenedor especifico con multiples variables de entorno del stack FlagOS. La cuantizacion W8A8 FP8 puede introducir degradacion frente a precision completa (GPQA_Diamond baja de 89,58 a 87,37 en la variante FlagOS).
- El modelo requiere hardware Mthreads especifico para esta variante; no hay guia para otros aceleradores.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-mthreads-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Xing4.1-Preview-FP8-mthreads-FlagOS`
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-fp8-mthreads001-gems5.3.0-tree0.6.1-cx0.13.0-pluginnone-vllm0.10.1-sglang0.5.18-sglangfl0.1.0-cp310-pt29-musa43-x64-3.3.5-server:202612101853`
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
