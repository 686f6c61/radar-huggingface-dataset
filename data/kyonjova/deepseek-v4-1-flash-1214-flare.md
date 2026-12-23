# kyonjova/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un paquete de inferencia precompilado y firmado por la comunidad (usuario kyonjova) para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, empaquetado en el formato propietario Flare. No es un modelo nuevo ni un fine-tuning: es un runtime core unificado que contiene los pesos cuantizados en MXFP4 junto con kernels CUDA precompilados, grafos de ejecución capturados y recetas de despliegue para clústeres de tres (TP3) o cuatro (TP4) NVIDIA DGX Spark (GB10 / SM121) conectados mediante RoCEv2 de 200 Gb/s.

El paquete ocupa 481,22 GiB en total (74,01 GiB por rango en TP4 y 96,6 GiB por rango en TP3), lo que permite ejecutar un modelo multimodal de texto e imagen de gran tamaño en hardware de escritorio de NVIDIA en lugar de en nodos H100 o B200. Su relevancia radica en que demuestra una vía de despliegue de modelos frontera en clústeres locales de bajo coste, con decodificación especulativa adaptativa (MTP D=7), escalas de expertos CSF, prefill empaquetado y sharding de embeddings en disco.

Flare es un runtime nativo en Rust que ejecuta kernels CUDA y grafos capturados directamente en la GPU, sin Python, sin conversión de modelo y sin compilación en tiempo de ejecución. Esto implica que Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base DeepSeek V4.1 Flash; el paquete Flare incluye kernels CUDA precompilados y grafos de ejecución) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el paquete menciona 3,07M de entradas KV en modo RAM-promoted y 29,74M en modo High-KV en disco) |
| Tipos de cuantizacion | MXFP4 (tag `mxfp4`), escalas de expertos CSF (`csf-expert-scales`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario Flare (`model.safetensors` dentro del core Flare; no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 (número de capas, dimensiones, tipo de atención o composición del dataset de entrenamiento). Lo que sí detalla el paquete es la capa de runtime: un core unificado Flare con tensor parallelism de 3 o 4 rangos (LCM=12), colectivos compatibles con malla RoCEv2, prefill y atención con sharding asimétrico de filas, prefill empaquetado (`packed-prefill`), decodificación especulativa adaptativa con MTP de profundidad 7 (`MTP D=7 adaptive`), escalas CSF para expertos y soporte de `--prompt-logprobs` y `--shard-embed-tokens`.

El paquete se distribuye con firma Ed25519 verificada mediante `publisher.json` en la raíz de `main`, y Flare exige revisar y aceptar el namespace `kyonjova` y la licencia MIT en el primer uso. Existen dos revisiones: `gb10` (actual, TP3 y TP4, 481,22 GiB, con prompt-logprobs y sharding de embeddings) y `gb10-1214` (archivo del 14 de diciembre, solo TP4, 482,79 GiB, chunk de 8.192, sin prompt-logprobs ni TP3).

## Capacidades

- Generación de texto e imagen a texto (pipeline `image-text-to-text`), con soporte de visión integrado en el paquete unificado.
- Decodificación especulativa adaptativa con MTP D=7, pensada para reducir la latencia de generación en clúster.
- Modo de prompt logprobs (`--prompt-logprobs`) para evaluación y selección de respuestas.
- Sharding de tokens de embedding (`--shard-embed-tokens`) y almacenamiento de la tabla de embeddings en disco con escalas residentes y caché configurable (24 GiB por defecto en modo RAM-promoted).
- Concurrencia máxima configurable (32 en el ejemplo de lanzamiento) con política de planificación `balanced`.
- Ejecución en tres o cuatro DGX Spark con colectivos RoCEv2 compatibles con malla conmutada, anillo sin conmutador (`--roce-ring`) y cadena abierta (`--roce-chain`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Despliegue local de un modelo multimodal de gran tamaño en un clúster de tres o cuatro DGX Spark: el paquete permite servir el modelo con `flare orbit run` y una API HTTP en el puerto 8000, sin necesidad de nodos H100 o B200.
- Evaluación y benchmarking de modelos con logprobs: la opción `--prompt-logprobs` permite obtener probabilidades de tokens para comparar respuestas, calibrar umbrales o construir datasets de preferencias.
- Atención multimodal en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en hardware local con RoCEv2, el modelo procesa imágenes y texto sin salida a la nube.
- Investigación en decodificación especulativa: el MTP D=7 adaptativo y la verificación adaptativa permiten medir el impacto de la especulación en latencia y throughput sobre GB10.
- Prototipado de pipelines de visión-lenguaje en laboratorio: el modo High-KV en disco (29,74M de entradas KV) facilita experimentos con contextos muy largos sin agotar la memoria del clúster.
- Integración en infraestructura de inferencia propia basada en Rust: al ser un runtime nativo sin Python, encaja en entornos donde se quiere evitar la pila Python y la compilación en tiempo de ejecución.
- Formación y reproducción de recetas: los repositorios `NVIDIA/hyperflare-inference` y `local-inference-lab/hyperflare-recipes` permiten reproducir los comandos de lanzamiento y las mediciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "measured benchmarks" y "reproduction commands" en el README de la revisión `gb10`, pero no se incluyen cifras en el extracto proporcionado.

## Requisitos de hardware

- Hardware objetivo: tres (TP3) o cuatro (TP4) NVIDIA DGX Spark con GB10 / SM121.
- Memoria del paquete: 481,22 GiB en total; 74,01 GiB por rango en TP4 y 96,6 GiB por rango en TP3.
- Interconexión: RoCEv2 de 200 Gb/s con ConnectX-7 en doble raíl; soporta clúster conmutado, anillo sin conmutador de 4 Spark (`--roce-ring --roce-proxy`) y cadena abierta de 3 Spark (`--roce-chain --roce-proxy`).
- Caché de embeddings: 24 GiB en modo RAM-promoted (3,07M de entradas KV, 0 MiB de swap) o 2 GiB en modo High-KV en disco (29,74M de entradas KV).
- Límite de memoria configurable con `--memory-limit=-8GiB` y `--kv-cache-limit memory`.
- No cabe en GPU de consumo (RTX 4090, etc.): el paquete requiere un clúster de DGX Spark.
- Opciones de despliegue: únicamente el runtime Flare (`flare download` y `flare orbit run`). No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE (este) | No disponible | No disponible (3,07M–29,74M entradas KV en caché) | Flare propietario, TP3/TP4 en DGX Spark | MIT | Hugging Face, 159 descargas, 1 like |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | Pesos originales del modelo base | MIT | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- El paquete solo se ejecuta con el runtime Flare; no es cargable por Transformers, vLLM, SGLang, llama.cpp ni Ollama, lo que limita su portabilidad.
- Requiere hardware específico (DGX Spark GB10 / SM121) y una interconexión RoCEv2 de 200 Gb/s; no funciona en GPU de consumo ni en nodos con otra arquitectura.
- El paquete está firmado por la comunidad (namespace `kyonjova`), no por DeepSeek ni por NVIDIA; Flare solicita aceptar explícitamente el namespace y la licencia MIT en el primer uso.
- La cuantización MXFP4 y las escalas CSF pueden degradar la precisión respecto a los pesos originales del modelo base; no se publican métricas de degradación en la información disponible.
- El modelo base es de diciembre de 2026 y el paquete se actualizó por última vez el 21 de diciembre de 2026; puede haber cambios de compatibilidad con versiones posteriores de Flare.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia MIT del paquete cubre el runtime core, pero el uso comercial del modelo base debe verificarse contra la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1214 (indicada como MIT en los créditos del autor).
- La revisión `gb10-1214` está archivada y no incluye `--prompt-logprobs` ni despliegue TP3; no debe usarse para nuevos despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE
- Revisión `gb10` (actual): https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/tree/gb10
- README de `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb10/README.md
- Revisión `gb10-1214` (archivo): https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/tree/gb10-1214
- README de `gb10-1214`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb10-1214/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime y recetas (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Recetas de la comunidad: https://github.com/local-inference-lab/hyperflare-recipes
