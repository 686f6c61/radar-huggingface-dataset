# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 es una cuantizacion de Qwen4-35B-A3B, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta version concreta la publica el usuario Ar4ikov y resuelve un problema muy especifico: permitir que el transformer completo, incluidos sus 256 expertos en 40 capas, quepa en una unica GPU de 24 GB (RTX 3090 o RTX 4090) sin descargar expertos a RAM. La receta combina expertos en AWQ W4A16 asimetrico (grupo 128) con capas densas en INT8 simetrico, mas una tabla n-gram PLE en FP8 alojada en RAM del host.

El modelo base declara 35B parametros en su nombre, pero los pesos safetensors reales del repositorio suman 58.258.762.387 parametros, diferencia atribuible a la tabla PLE de 20.5B parametros y a los componentes auxiliares. La arquitectura combina atencion completa con Gated DeltaNet (SSM) e incluye una capa MTP, lo que lo situa en la categoria de modelos hibridos con decodificacion especulativa. Soporta entrada de imagen y texto (pipeline image-text-to-text) y esta orientado a despliegue con vLLM.

Es relevante ahora porque demuestra que un MoE de esta escala puede servirse en hardware de consumo con cuantizacion mixta cuidadosamente disenada, a costa de requisitos de RAM del host (unos 32 GB para la tabla FP8) y de una configuracion de vLLM muy ajustada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion completa, Gated DeltaNet (SSM) y capa MTP |
| Parametros totales | 58.258.762.387 (pesos safetensors reales; el nombre indica 35B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada de vLLM |
| Tipos de cuantizacion | Expertos AWQ INT4 W4A16 asimetrico g128; capas densas INT8 simetrico g128; tabla PLE FP8 e4m3; embeddings y lm_head en BF16 |
| Idiomas soportados | Ingles (en) y ruso (ru) declarados |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinando atencion completa con Gated DeltaNet, un mecanismo de espacio de estados que reduce el coste de contexto largo. Incluye una capa MTP (multi-token prediction) que habilita decodificacion especulativa, y una tabla PLE (probablemente n-gram embedding) de 20.5B parametros que actua como componente auxiliar de prediccion. La torre de vision permite la entrada de imagenes junto con texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en la informacion proporcionada.

La innovacion de esta ficha es la receta de cuantizacion mixta: los expertos enrutados (15.6 GiB) se almacenan en AWQ W4A16 asimetrico con grupo 128, mientras que las proyecciones de atencion completa (q/k/v/o), las proyecciones de Gated DeltaNet y los expertos compartidos usan INT8 simetrico con grupo 128. Se eligio INT8 simetrico para las capas densas porque el kernel Marlin solo tiene ruta de zero-point para 4 bits, y una capa INT8 asimetrica caeria en un kernel lento sin ganancia medible de calidad. Los routers, normas, proyecciones auxiliares y la torre de vision permanecen en BF16. La tabla PLE se cuantiza a FP8 e4m3 con escala global unica y se mantiene en RAM del host, no en VRAM.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 32.768 tokens en la configuracion recomendada.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), gracias a la torre de vision incluida en BF16.
- Razonamiento con modo thinking, soportado por el parser `--reasoning-parser qwen4` de vLLM.
- Decodificacion especulativa mediante la capa MTP incluida en el checkpoint.
- Capacidades multilingues limitadas a ingles y ruso segun los metadatos declarados.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de esta cuantizacion).
- Capacidad de servir multiples peticiones concurrentes (hasta 64 secuencias en la configuracion probada).

## Casos de uso

- Despliegue en estacion de trabajo con una sola RTX 3090 o 4090: el modelo completo cabe en 24 GB de VRAM, lo que permite ejecutar un MoE de 58B parametros en hardware de consumo sin offload de expertos a RAM.
- Asistente multimodal local: la torre de vision en BF16 permite procesar imagenes junto con texto en entornos sin conexion, util para analisis de documentos o capturas.
- Razonamiento con contexto largo: los 32.768 tokens de ventana permiten resumir documentos extensos o mantener conversaciones multi-turno con historial amplio, apoyandose en Gated DeltaNet para reducir el coste del estado.
- Servicio de inferencia con vLLM: la configuracion recomendada con `--max-num-seqs 64`, cache KV en FP8 y prefix caching esta pensada para servir varias peticiones concurrentes con throughput razonable.
- Prototipado de agentes con tool calling: el parser de razonamiento qwen4 y la capa MTP facilitan flujos de razonamiento multi-paso con decodificacion especulativa.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio incluye `build_dense.py`, el script exacto que genera el checkpoint desde el AWQ-ASYM, util para reproducir o adaptar la receta.
- Investigacion en modelos hibridos SSM/atencion: la combinacion de Gated DeltaNet y atencion completa con estado bf16 en cache SSM permite estudiar el equilibrio entre calidad y throughput.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye perplejidad en wikitext-2 y metricas de throughput de la configuracion probada:

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (chunks de 4.000 caracteres) | dentro del ruido run-to-run respecto a la cuantizacion solo de expertos |
| Perplejidad contexto largo (chunks de 60.000 caracteres) | no disponible en el extracto |
| Throughput con cache KV de 1.36 GiB | no disponible en el extracto |
| Throughput con cache KV de 1.71 GiB | 1.056 tok/s con 32 peticiones |
| RAM del host para tabla PLE FP8 | ~32 GB |
| RAM del host para tabla PLE BF16 | ~64 GB |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: el transformer completo, incluidos los 256 expertos en 40 capas, cabe en una GPU de 24 GB (RTX 3090 o RTX 4090). El peso de los expertos cuantizados es de 15.6 GiB.
- RAM del host: ~32 GB para la variante con tabla PLE en FP8; ~64 GB para la variante BF16. La tabla PLE se mantiene en RAM, no en VRAM.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para la configuracion de una sola tarjeta. No se documentan requisitos para A100 o H100, aunque deberian funcionar con mayor holgura.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090.
- Despliegue: imagen Docker `vllm/vllm-openai:qwen4` con vLLM. Requiere flags especificos: `--mamba-ssm-cache-dtype bfloat16`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--max-model-len 32768`, `--max-num-seqs 64`, `--max-num-batched-tokens 2048` y `--reasoning-parser qwen4`.
- Latencia y throughput: 1.056 tok/s con 32 peticiones usando 1.71 GiB de cache KV. La cache KV de 1.36 GiB paso todas las pruebas; 1.71 GiB con `--no-enable-prefix-caching` y 48 secuencias provoco OOM en un prefill de 4k.
- Cuello de botella: el numero de peticiones concurrentes esta limitado por los bloques de cache KV. El estado Gated DeltaNet en bf16 casi duplica el throughput total bajo carga frente al fp32 por defecto, sin cambio medible de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 (esta ficha) | 58.258.762.387 reales | 32.768 | AWQ INT4 expertos + INT8 densas + FP8 PLE | Apache 2.0 | Hugging Face, vLLM |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM | no disponible | no disponible | AWQ INT4 solo expertos | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8 | no disponible | no disponible | AWQ INT4 + INT8 + FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | BF16 | Apache 2.0 | Hugging Face |

Las variantes del mismo autor difieren en el formato de la tabla PLE (FP8 frente a BF16) y en el repositorio que las aloja. La variante BF16 requiere ~64 GB de RAM del host y no fue servida en la maquina de pruebas por falta de memoria libre. No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles y ruso; el rendimiento en castellano no esta verificado y podria degradarse.
- La cuantizacion INT4 de expertos e INT8 de capas densas introduce perdida de calidad, aunque el autor afirma que la perplejidad esta dentro del ruido run-to-run respecto a la cuantizacion solo de expertos.
- La configuracion de vLLM es fragil: cambiar `--max-num-seqs`, la lista de CUDA graphs, `--max-num-batched-tokens` o `--max-model-len` puede provocar OOM. El autor recomienda arrancar una vez sin `--kv-cache-memory-bytes` y leer el log para calcular el tamano adecuado.
- Requiere ~32 GB de RAM del host para la tabla PLE FP8, lo que excluye muchas configuraciones de escritorio.
- La tabla PLE en BF16 (~64 GB de RAM) no fue probada en servicio, solo verificada estructuralmente.
- El modelo base Qwen4-35B-A3B no esta documentado en la informacion disponible en cuanto a sesgos, datos de entrenamiento o riesgos de alucinacion; se heredan los del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- El repositorio tiene solo 76 descargas y 0 likes, lo que indica poca validacion comunitaria.
- La fecha de creacion (2026-12-09) y actualizacion (2026-12-10) son muy recientes; no hay historial de estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8
- Variante BF16 de la tabla PLE: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8/tree/main
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16/tree/main
- Cuantizacion solo de expertos: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
