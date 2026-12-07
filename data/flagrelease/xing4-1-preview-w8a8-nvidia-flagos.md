# FlagRelease/Xing4.1-Preview-W8A8-nvidia-FlagOS

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo MoE (Mixture of Experts) perteneciente a la familia Xingchen Semantic Large Model, disenado especificamente para programacion de agentes y tareas complejas de horizonte largo. Desarrollado sobre plataformas de computo totalmente domesticas, cuenta con 285.000 millones de parametros totales y aproximadamente 17.000 millones activados por token, lo que lo posiciona en la liga de los modelos frontier open source con activacion eficiente.

La arquitectura combina atencion MLA (Multi-head Latent Attention) para representacion comprimida de KV con atencion dispersa DSA (DeepSeek Sparse Attention), sobre un backbone Transformer de 45 capas, 42 de las cuales son capas MoE. Cada token selecciona 8 expertos de 256 enrutados mas 1 experto compartido, y el modelo soporta de forma nativa una ventana de contexto de 1 millon de tokens. Esta version concreta, publicada por FlagRelease, es una adaptacion W8A8 (cuantizacion de pesos y activaciones a 8 bits) optimizada para el stack FlagOS sobre GPUs Nvidia, lo que amplia las opciones de despliegue en inferencia.

Su relevancia actual radica en dos factores: por un lado, la combinacion de contexto de 1M tokens con atencion dispersa y modo de razonamiento conmutable lo hace idoneo para flujos de trabajo de oficina multi-paso, investigacion profunda y generacion de codigo en produccion; por otro, la adaptacion FlagOS valida la paridad numerica con el stack nativo Nvidia en benchmarks como Math-500 y GPQA Diamond.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA y DSA (sparse attention), 45 capas (42 MoE) |
| Parametros totales | 286.548.019.456 (~285B) |
| Parametros activos | ~17B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.000.000 tokens (nativo); 65.536 en la configuracion de servidor de ejemplo |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits, compressed-tensors) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con custom_code, 8-bit, compressed-tensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone Transformer de 45 capas, de las cuales 42 son capas MoE. La representacion de clave-valor se comprime mediante MLA (Multi-head Latent Attention), tecnica que reduce el coste de memoria del KV cache en contextos largos. Sobre esa base, incorpora DSA (DeepSeek Sparse Attention) con un parametro `index_topk` de 2048, que limita la atencion a un subconjunto disperso de tokens y hace viable el contexto de 1M tokens sin un crecimiento cuadratico del coste. El enrutamiento MoE selecciona 8 expertos de 256 enrutados mas 1 experto compartido por token, lo que da lugar a los ~17B parametros activos.

El entrenamiento se realizo sobre plataformas de computo domesticas, segun indica la model card, e incluye una fase de RL (el nombre del contenedor hace referencia a `rl-1125`). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles del pipeline de RLHF/DPO. La adaptacion FlagOS introduce un plugin de vLLM (`xing4_0`) con parsers de razonamiento y tool calling, y utiliza un `hf-overrides` que mapea el modelo a `deepseek_v32` con `index_topk: 2048`, lo que sugiere compatibilidad estructural con la familia DeepSeek V3.2.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de pensamiento conmutable (`enable_thinking`).
- Generacion de codigo y tareas de programacion de agentes, segun el diseno declarado del modelo.
- Razonamiento matematico de alto rendimiento (Math-500: 94,19).
- Tool calling y function calling nativos, con parser dedicado (`xing4_0`) y `--enable-auto-tool-choice` en vLLM.
- Salida estructurada (structured output) para integracion en pipelines.
- Soporte de agentes y razonamiento multi-paso orientado a flujos de oficina y tareas de horizonte largo.
- Capacidades multilingues limitadas a chino e ingles.
- Contexto largo nativo de 1M tokens, adecuado para documentos densos e investigacion profunda.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana nativa de 1M tokens, manteniendo el hilo de conversaciones extensas o historiales de cliente sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, por lo que puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas de build y test de forma autonoma.
- Investigacion profunda (deep research): con 1M tokens de contexto y modo de razonamiento, puede ingerir corpus documentales extensos y sintetizar conclusiones con trazabilidad a las fuentes.
- Flujos de oficina multi-paso: automatizacion de tareas que requieren encadenar lectura de documentos, extraccion de datos y generacion de informes, aprovechando el razonamiento multi-paso y el tool calling.
- Procesamiento de documentos densos: analisis de contratos, expedientes o documentacion tecnica de gran volumen en una sola pasada, gracias a la atencion dispersa que mantiene el coste manejable.
- Asistentes de codigo con contexto de repositorio: la ventana de 1M tokens permite cargar repositorios medianos completos para tareas de refactorizacion o explicacion de codigo.
- Despliegue en infraestructura Nvidia estandar: la version W8A8 con FlagOS permite servir el modelo en 8x H100 con vLLM y un contenedor preconfigurado, reduciendo el tiempo de puesta en marcha a minutos.

## Benchmarks y rendimiento

| Metrica | Xing4.1-Preview-Nvidia-Origin | Xing4.1-Preview-Nvidia-FlagOS |
|---|---|---|
| Math-500 | 94,19 | 94,19 |
| GPQA_Diamond | 89,58 | 89,69 |

Los datos muestran paridad numerica entre el stack nativo Nvidia y la adaptacion FlagOS, con una ligera mejora en GPQA Diamond para FlagOS. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 294,8 GB en W8A8; con overhead de KV cache y activaciones, se recomienda al menos 8x H100 (640 GB de VRAM agregada) para servir con `tensor-parallel-size 8` y `gpu-memory-utilization 0.88`, como en la configuracion de referencia.
- GPU recomendadas: 8x Nvidia H100 (configuracion validada en la model card). No se documenta soporte para A100 ni para GPUs consumer.
- No cabe en GPU consumer: los ~285B parametros, incluso a 8 bits, superan ampliamente la VRAM de una RTX 4090 (24 GB) o similar.
- Opciones de despliegue: vLLM 0.24.0 con plugin FlagOS (`VLLM_PLUGINS=fl,xing4_0`), contenedor Docker `harbor.baai.ac.cn/flagrelease-public/...` con CUDA 12.9, PyTorch 2.11 y driver 580.105.08. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La configuracion de referencia usa `max-num-seqs 64`, `max-num-batched-tokens 16384` y `max-model-len 65536`, con CUDA graphs en modo `FULL_DECODE_ONLY`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xing4.1-Preview (W8A8 FlagOS) | ~285B | ~17B | 1M | Apache-2.0 | MoE con MLA + DSA, zh/en |
| DeepSeek V3.2 | no disponible | no disponible | no disponible | no disponible | El `hf-overrides` mapea a `deepseek_v32`, lo que sugiere arquitectura compatible |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte para castellano ni otros idiomas, lo que puede degradar la calidad en esos casos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento no elimina este riesgo en tareas de investigacion o generacion factual.
- La ventana nativa es de 1M tokens, pero la configuracion de servidor de ejemplo limita `max-model-len` a 65.536; para aprovechar el contexto completo es necesario ajustar la configuracion y disponer de VRAM suficiente.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las dependencias de `custom_code` y del stack FlagOS para cumplimiento en produccion.
- El modelo requiere `--trust-remote-code` y `hf-overrides` especificos; no es plug-and-play en stacks genericos.
- Solo se valida en 8x H100 con driver y CUDA concretos; otros entornos no estan documentados.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni resultados en benchmarks de codigo o multilingues.
- El numero de descargas (58) y likes (0) es bajo, lo que indica poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.1-Preview-W8A8-nvidia-FlagOS
- Repositorio de modelos ModelScope (referenciado en la model card): `modelscope download --model FlagRelease/Xing4.1-Preview-W8A8-nvidia-FlagOS`
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/xing4.1-preview-rl-1125-w8a8-nvidia003-gems0.0.0-treenone-cxnone-plugin0.0.0-vllm0.24.0-sglangnone-sglangflnone-cp312-pt211-cu129-x64-580.105.08:202611260632`
- AnythingLLM (integracion cliente): https://anythingllm.com/
