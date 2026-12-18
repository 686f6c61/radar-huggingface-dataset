# kyonjova/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un núcleo de ejecución (runtime core) empaquetado por el usuario kyonjova para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado en el formato propietario de Flare. No se trata de un modelo entrenado desde cero, sino de una distribución cuantizada y precompilada del modelo DeepSeek V4.1 Flash 1214, orientada a su ejecución en cuatro NVIDIA DGX Spark (GB10 / SM121) interconectadas mediante ConnectX-7 RoCEv2 a 200 Gb/s en doble carril.

La relevancia de esta publicación radica en que Flare es un runtime de inferencia nativo en Rust que ejecuta kernels CUDA precompilados y grafos de ejecución capturados directamente sobre la GPU, sin Python, sin conversión de modelo y sin compilación en tiempo de ejecución. Esto implica que el formato no es cargable por Transformers, vLLM, SGLang ni llama.cpp. La revisión `gb10` soporta texto y visión, concurrencia C=32, una longitud máxima de contexto de 1.048.576 tokens, decodificación especulativa MTP con D=7 adaptativo, escalas CSF por experto y prefill empaquetado.

El repositorio ocupa 518,4 GB y se distribuye bajo licencia MIT, con verificación de firma Ed25519 mediante `publisher.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek V4.1 Flash 1214; runtime Flare con kernels CUDA precompilados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (revisión `gb10`) |
| Tipos de cuantizacion | MXFP4 (etiqueta `mxfp4`), escalas CSF por experto (`csf-expert-scales`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario Flare (no compatible con safetensors, GGUF, vLLM, SGLang, llama.cpp ni Transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 (número de capas, dimensión oculta, configuración de atención o si emplea mezcla de expertos). Lo que sí se documenta es el stack de ejecución de Flare: un runtime nativo en Rust que ejecuta kernels CUDA precompilados y grafos de ejecución capturados directamente sobre GPU, sin conversión de modelo ni compilación en tiempo de ejecución.

La revisión `gb10` incorpora varias técnicas de optimización: paralelismo tensorial TP4 sobre cuatro DGX Spark, decodificación especulativa MTP con D=7 adaptativo y verificación adaptativa (alpha 1.0), escalas CSF por experto, prefill y atención con sharding por filas, prefill empaquetado, y almacenamiento de la tabla de embeddings en disco con escalas residentes y caché de 8 GiB. El núcleo es compatible con RoCEv2 universal: funciona tanto en clústeres conmutados a 200 Gb/s como en anillos sin conmutador de cuatro Spark (`--roce-ring --roce-proxy`). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Soporte de visión según la revisión `gb10` (Text + Vision).
- Concurrencia de hasta C=32 peticiones simultáneas.
- Contexto máximo de 1.048.576 tokens.
- Decodificación especulativa MTP con D=7 adaptativo y verificación adaptativa.
- Prefill empaquetado y atención con sharding por filas.
- Ejecución distribuida en TP4 sobre cuatro DGX Spark mediante RoCEv2 (conmutado o anillo sin conmutador).
- Almacenamiento en disco de la tabla de embeddings con escalas residentes y caché configurable.
- No se documentan capacidades de tool calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Inferencia de contexto largo en clúster local: con 1.048.576 tokens de ventana, el modelo permite procesar documentos extensos, bases de código completas o historiales de conversación muy largos en un clúster de cuatro DGX Spark sin recurrir a la nube.
- Procesamiento multimodal imagen-texto: el pipeline `image-text-to-text` habilita tareas de descripción de imágenes, extracción de información de documentos escaneados y razonamiento visual en entornos on-premise.
- Despliegue en infraestructura DGX Spark: organizaciones que ya disponen de nodos GB10 pueden servir el modelo con TP4 y RoCEv2 sin depender de GPUs de centro de datos, usando el runtime Flare para evitar la pila Python.
- Servicio de inferencia con alta concurrencia: la configuración C=32 y el prefill empaquetado permiten atender múltiples peticiones simultáneas con latencia controlada en un servidor HTTP expuesto en el puerto 8000.
- Evaluación de cuantización MXFP4: investigadores pueden medir el impacto de MXFP4 con escalas CSF por experto frente al modelo base en tareas de razonamiento y visión.
- Reproducción de benchmarks en hardware concreto: el repositorio incluye flags de reproducción y benchmarks medidos en la revisión `gb10`, útil para validar rendimiento antes de adoptar el stack en producción.
- Integración en pipelines de investigación con verificación de integridad: la firma Ed25519 de `publisher.json` permite auditar el origen del paquete antes de cargarlo en entornos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la revisión `gb10` para benchmarks medidos, pero los valores concretos no aparecen en el material proporcionado.

## Requisitos de hardware

- Hardware objetivo: cuatro NVIDIA DGX Spark (GB10 / SM121) en TP4.
- Interconexión: ConnectX-7 RoCEv2 a 200 Gb/s en doble carril, en configuración conmutada o en anillo sin conmutador de cuatro Spark.
- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 518,4 GB en disco.
- No cabe en GPU de consumo (RTX 4090, etc.): el formato Flare y el despliegue TP4 sobre DGX Spark son requisitos del runtime.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare download` y `flare orbit run`). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona benchmarks medidos en la revisión `gb10` sin cifras concretas.
- Ajustes de memoria documentados: `--memory-limit=-8GiB`, caché de embeddings de 8 GiB, 4 workers de embeddings, `--scheduler-checkpoint-extra-work-fraction 0.05`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (runtime cuantizado en formato propietario para DGX Spark). El único punto de referencia es el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que no se detallan parámetros ni benchmarks en este material.

## Limitaciones y advertencias

- Formato propietario: los pesos no son cargables por Transformers, vLLM, SGLang ni llama.cpp; la adopción queda ligada al runtime Flare.
- Hardware muy específico: requiere cuatro DGX Spark (GB10 / SM121) con ConnectX-7 RoCEv2; no hay soporte documentado para otras GPUs.
- La cuantización MXFP4 puede degradar la precisión frente al modelo base; no se publican métricas comparativas en la información disponible.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- La licencia MIT del repositorio cubre el paquete Flare; conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214 (también MIT según la model card) antes de uso comercial.
- El paquete incluye firma Ed25519 y requiere aceptar el namespace del publicador `kyonjova` en el primer uso.
- El tamaño del repositorio (518,4 GB) implica requisitos de almacenamiento y ancho de banda de descarga considerables.
- No se dispone de información sobre tool calling, agentes o capacidades multilingües, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE
- Revisión `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/tree/gb10
- Model card de la revisión `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb10/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime y recetas: https://github.com/NVIDIA/hyperflare-inference
- Recetas de Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
