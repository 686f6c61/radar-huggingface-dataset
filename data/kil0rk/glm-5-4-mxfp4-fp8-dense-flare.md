# kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE

## Resumen
GLM-5.4-MXFP4-FP8-Dense-FLARE es un export firmado del núcleo de ejecución Flare para el checkpoint cuantizado `willyb23/GLM-5.4-MXFP4-FP8-Dense`, derivado a su vez del modelo multimodal `zai-org/GLM-5.4` de Z.ai. Lo publica el usuario `kil0rk` y está empaquetado específicamente para un clúster de cuatro nodos DGX Spark con GPU GB10 (arquitectura SM121), con paralelismo tensorial de tamaño 4 (TP4) y pesos residentes en memoria unificada, sin descarga de expertos MoE a disco.

El modelo base es un transformer multimodal de texto e imagen con capa MoE cuantizada a MXFP4 en los expertos y FP8 en las capas densas, exportado con 77 shards de safetensors que suman 411 GB en el repositorio. La innovación principal del export es la sustitución de la capa MTP (posición 78 del stack) por un borrador especulativo DFlash2 de 5 capas en BF16, que acelera la decodificación con bloques de 8 tokens y hasta 7 propuestas por paso.

Su relevancia ahora es práctica: permite ejecutar un modelo de contexto declarado de 1.048.576 tokens (300.480 tokens efectivos de KV en inferencia) en hardware de escritorio profesional GB10, con throughput de decodificación medido entre 26 y 39 tok/s y prefill de hasta 999 tok/s. Está pensado para despliegues de cluster con el runtime HyperFlare/Flare, no para inferencia genérica en GPU de consumo convencional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE (expertos MXFP4) y capas densas FP8, más capa de visión y borrador especulativo DFlash2 de 5 capas BF16 |
| Parametros totales | no disponible (el repo pesa 411.0 GB;weights residentes ~99.8 GiB por rango) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en el núcleo; 300.480 tokens de capacidad KV servida con `--memory-limit=-0Gb` (281.280 con `-1GiB`) |
| Tipos de cuantizacion | MXFP4 (expertos) y FP8 (capas densas); borrador en BF16; formato `compressed-tensors` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | GLM-5.4 License (clasificada como "other", `license_name: glm-5.4`) |
| Formato de pesos | safetensors (77 shards) y núcleo firmado Flare |

## Arquitectura y entrenamiento
El checkpoint procede de `zai-org/GLM-5.4`, un modelo multimodal con 106 capas objetivo (`num_target_layers=106`), y se cuantiza en dos niveles: MXFP4 para los expertos MoE y FP8 para las capas densas. El export FLARE es un artefacto de despliegue, no un reentrenamiento: se exporta con `ignition export` en TP4 entre cuatro hosts (`dgx5`–`dgx8`), con visión habilitada, modo residente y concurrencia máxima de 4 (auto-seleccionada 2) y chunk de prefill de 4.096 tokens.

La innovación técnica destacada es la decodificación especulativa DFlash2: el borrador `Inferact/GLM-5.4-DFlash2` (5 capas BF16, 3.842.893.808 bytes) toma *target taps* efectivos en `[82, 88, 94, 100, 106]` (salida del ciclo de bucle, capas coda 6/12/18 y normalización final), genera bloques de 8 tokens con profundidad de borrador 7 configurable en anchos 1, 2, 4 y 8, y se sustituye por la capa MTP 78. El export se firma con una clave de publicador (`publisher.json`, core ID `fb5133bf…`) y valida integridad en el primer uso. No se publican datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; la información de la model card se limita a la cadena de cuantización y al proceso de export.

## Capacidades
- Generación de texto con razonamiento en modo extendido ("reasoning content" coherente en el smoke test), en inglés y chino.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`, visión habilitada en el export, `--image-concurrency 4`).
- Decodificación especulativa mediante borrador DFlash2 (anchos 1, 2, 4, 8; profundidad 7; capacidad de 8 tokens).
- Servicio compatible con API OpenAI (`/v1/models`, `/health`) mediante el runtime Flare.
- Ventana de contexto muy larga: 1.048.576 tokens en el núcleo y 300.480 tokens efectivos de KV en servicio con la configuración de memoria por defecto (`--memory-limit=-0Gb`).
- No hay evidencia publicada en la información disponible sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso; el texto de la model card está truncado antes de ese detalle.

## Casos de uso
- Análisis de documentos muy largos en chino o inglés: el export soporta hasta 300.480 tokens de KV simultáneos, suficiente para procesar libros técnicos o expedientes completos en una sola petición sin troceado.
- Atención al cliente multilingüe en entornos bilingües en/zh: el modelo atiende conversaciones multi-turno con contexto largo y puede desplegarse en un clúster DGX Spark local para no depender de nubes externas.
- Procesamiento de pares imagen-texto: con visión habilitada y concurrencia de imagen de 4, es adecuado para clasificación o descripción de capturas de pantalla, gráficos o documentos escaneados.
- Inferencia en clúster on-premise regulado: el modo residente sin descarga de expertos a disco, junto a la firma del publicador (`publisher.json`), encaja en entornos con requisitos de verificación de integridad del artefacto.
- Evaluación y benchmarking de decodificación especulativa: el export incluye configuración reproducible (`ignition export ... --speculative-method dflash2`) y resultados medidos con `lil-bench 1.7.1`, útil para comparar variantes de cuantización MXFP4 en GB10.
- Prototipado de asistentes de código o razonamiento en cargas interactivas de baja concurrencia: con concurrencia automática de 2 y hasta 38,9 tok/s en C2 a 8k de contexto, sirve para sesiones de pocos usuarios con respuestas largas.
- Investigación en cuantización de precisión mixta: el checkpoint es un ejemplo funcional de MXFP4 en expertos más FP8 en capas densas empíricamente validado (prefill 999 tok/s a 8k, 961 tok/s a 32k).

## Benchmarks y rendimiento
Resultados publicados en la model card (medidos en el propio clúster de cuatro GB10 con `lil-bench 1.7.1`, `--memory-limit=-1GiB` salvo donde se indique):

| Escenario | Prefill | TTFT | Decode C1 | Decode C2 |
|---|---|---|---|---|
| 8k (variante 300K KV) | 999 tok/s | 8,195 s | 33,1 tok/s @0 / 34,3 tok/s @8k | 37,0 tok/s @0 / 38,9 tok/s @8k |
| 32k | 961 tok/s | 34,082 s | 27,5 tok/s @0 | no ejecutado |
| 64k | no disponible | no disponible | 30,0 tok/s @64k | no ejecutado |
| 128k | 870 tok/s | 150,68 s | 26,1 tok/s @128k | no disponible |

Comparación del carril DFlash2 frente a la línea base MXFP4 MTP del mismo clúster: prefill 937 tok/s a 32k y 862 tok/s a 128k en la base (961 y 870 con DFlash2); decode C1 22,9 / 22,3 / 22,4 tok/s a 0 / 64k / 128k en la base frente a 27,5 / 30,0 / 26,1 con DFlash2. El smoke test inicial midió 33,2 tok/s de decode con 18 tokens de borrador y 12 aceptados. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, y la ejecución completa de `tool-eval-bench` (109 escenarios) no se completó.

## Requisitos de hardware
- Memoria: aproximadamente 99,8 GiB de pesos residentes por rango, con recursos de dispositivo fijos de 97,42–97,45 GiB por rango, 384,1 MiB de host mapeado y 38 grafos por rango.
- GPU: específicamente 4 × GPU GB10 (arquitectura SM121) en nodos DGX Spark, uno por host, en configuración tensor-parallel 4 (`gb10-tp4-cluster`).
- No cabe en GPU de consumo estándar (RTX 4090, 3090): ni el peso por rango ni el formato del runtime Flare están pensados para hardware fuera de SM121/GB10.
- Despliegue: exclusivamente mediante el runtime Flare/HyperFlare, con `flare orbit run` sobre los cuatro nodos o `--deployment gb10-tp4-cluster --gpus 0` local. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Configuración de memoria: `--memory-limit=-0Gb` produce 300.480 tokens de KV; `--memory-limit=-1GiB` reduce a 281.280 tokens de KV.
- Throughput observado: 999 tok/s de prefill a 8k, 961 tok/s a 32k, 870 tok/s a 128k; decodificación entre 26,1 y 38,9 tok/s según concurrencia y longitud de contexto; TTFT de 8,195 s a 8k y 150,68 s a 128k.
- Concurrencia: el máximo de la receta es 4, la concurrencia automática selecciona 2; los escenarios C8 y C16 se omiten por ese motivo.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada; la única referencia directa es la línea base interna del mismo clúster (MXFP4 MTP frente a DFlash2):

| Variante | Prefill 32k | Prefill 128k | Decode C1 @0 / 64k / 128k |
|---|---|---|---|
| GLM-5.4 MXFP4 MTP (línea base) | 937 tok/s | 862 tok/s | 22,9 / 22,3 / 22,4 tok/s |
| GLM-5.4 MXFP4-FP8-Dense FLARE (DFlash2) | 961 tok/s | 870 tok/s | 27,5 / 30,0 / 26,1 tok/s |

Para comparar con alternativas como DeepSeek o Qwen en el mismo segmento de tamano y contexto, tendría que consultarse documentación externa no disponible aquí.

## Limitaciones y advertencias
- Licencia GLM-5.4 con clausulas adicionales ("other", `license_name: glm-5.4`): es obligatorio revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial; el texto completo no se incluye en la información disponible.
- El export está acoplado a hardware y software concretos: SM121/GB10, cuatro nodos, runtime Flare/HyperFlare rebuild `682c0947` y receta `hyperflare-recipes` commit `286c2f3d`. No es portable a otros backends de inferencia sin reexportar.
- Capacidad de contexto efectiva en servicio (300.480 tokens) inferior al techo declarado en el núcleo (1.048.576 tokens); además, TTFT de 150,68 s a 128k de prefill limita la interactividad en contextos muy largos.
- Concurrencia máxima real de 2 a 4 peticiones, lo que descarta cargas de servidor de alta concurrencia.
- Idiomas limitados a inglés y chino; no se indica cobertura multilingüe adicional.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tamano, sin datos públicos de evaluación de calidad (MMLU, HumanEval, GSM8K) que lo cuantifiquen.
- El smoke test confirma coherencia en el contenido de razonamiento, pero no hay validación completa de tool calling ni de `tool-eval-bench` (109 escenarios no completados).
- El modelo está cuantizado a MXFP4/FP8: puede haber degradación de precisión frente al GLM-5.4 original en tareas sensibles, no cuantificada en la model card.
- El repositorio tiene 39 descargas y 1 like: es un artefacto reciente (creado el 28-12-2026) con poca validación comunitaria.

## Enlaces
- Repo Hugging Face: https://huggingface.co/kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE
- Rama de despliegue `gb10-tp4`: https://huggingface.co/kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE/tree/gb10-tp4
- Modelo base cuantizado: https://huggingface.co/willyb23/GLM-5.4-MXFP4-FP8-Dense
- Modelo original: https://huggingface.co/zai-org/GLM-5.4
- Borrador especulativo DFlash2: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Licencia y avisos (en el propio repo): `LICENSE`, `NOTICE`, `publisher.json`
