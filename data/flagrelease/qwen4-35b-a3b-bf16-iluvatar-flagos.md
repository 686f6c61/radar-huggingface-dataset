# FlagRelease/Qwen4-35B-A3B-BF16-iluvatar-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen que acepta entradas de texto, imagen y video, activa solo 3B de parametros por inferencia y soporta de forma nativa una ventana de contexto de 1M tokens. Emplea una arquitectura hibrida que combina atencion lineal y atencion dispersa, disenada para flujos de trabajo de agentes de largo horizonte. La variante aqui documentada es un port de FlagRelease para el stack FlagOS sobre hardware Iluvatar, no el modelo original.

Esta ficha corresponde al repositorio `FlagRelease/Qwen4-35B-A3B-BF16-iluvatar-FlagOS`, una adaptacion cross-chip de dia 0 publicada por la comunidad Zhongzhi FlagOS. El paquete incluye pesos en BF16 (31 shards, 105,84 GiB), scripts de inferencia preconfigurados y una imagen de contenedor FlagOS-Iluvatar lista para desplegar sobre 8 GPU Iluvatar BI-V150 de 32 GB. Forma parte de un conjunto de 11 variantes de despliegue para 10 chips distintos, con cuantizaciones desde 16 bits hasta 4 bits.

Su relevancia radica en que extiende la cobertura de despliegue del modelo base desde centros de datos hasta endpoints personales y hardware no-NVIDIA, manteniendo la licencia Apache 2.0 y los pesos abiertos. El repositorio incluye validacion de consistencia frente a una referencia nativa vLLM 0.32 sobre los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion lineal + atencion dispersa) |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | 3B por inferencia |
| Longitud de contexto | 1.000.000 tokens (nativo); servidor de referencia limitado a 32.768 en el despliegue Iluvatar |
| Tipos de cuantizacion | BF16 (esta variante); el ecosistema FlagOS incluye W4A16, W8A8 y W4A8 en otras variantes |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (31 shards, BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal nativo con una arquitectura hibrida que combina mecanismos de atencion lineal con atencion dispersa. Esta combinacion esta orientada a reducir el coste computacional en contextos muy largos (hasta 1M tokens) y a sostener flujos de agentes de multiples pasos. Con 56,8B de parametros totales y solo 3B activos por token, el coste de inferencia se mantiene bajo en relacion a la capacidad total del modelo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La informacion disponible no especifica innovaciones de decodificacion adicionales. La model card menciona MTP (multi-token prediction) como una capacidad del modelo base que no fue medida en este port. El repositorio de FlagRelease se centra en la adaptacion del runtime: integra el plugin `vllm-plugin-FL` (version `0.5.0-dev`, rama `day0-qwen4-35b-a3b-iluvatar`), FlagGems 5.5.0.dev0 y FlagGems-vllm, sobre vLLM 0.32.0. La validacion de consistencia compara los resultados del stack FlagOS contra una referencia nativa vLLM 0.32 ejecutando los mismos pesos.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Entrada multimodal nativa: texto, imagen y video.
- Razonamiento matematico (evaluado en MATH-500).
- Razonamiento cientifico de nivel experto (evaluado en GPQA-Diamond).
- Comprension visual y multimodal (evaluado en MMBench-en y MMStar).
- Ingenieria de software y tareas de codigo (evaluado en DeepSWE v1.1).
- Automatizacion de tareas y flujos de agentes (evaluado en AutomationBench-AA).
- Soporte de contexto largo de hasta 1M tokens para analisis de documentos extensos.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentos largos: la ventana nativa de 1M tokens permite procesar informes, expedientes o bases de conocimiento completas en una sola pasada sin troceado, lo que simplifica pipelines de extraccion y resumen.
- Bases de conocimiento empresariales: el modelo puede indexar y consultar documentacion interna combinando recuperacion con contexto largo, y su naturaleza MoE mantiene el coste por consulta contenido al activar solo 3B de parametros.
- Flujos de agentes de largo horizonte: la combinacion de atencion lineal y dispersa y su rendimiento en AutomationBench-AA (57,9) lo hacen adecuado para automatizaciones de multiples pasos con estado persistente.
- Asistencia en ingenieria de software: con 61,8 en DeepSWE v1.1, puede integrarse en revision de codigo, generacion de parches y tareas de mantenimiento dentro de pipelines de CI/CD.
- Analisis de video e imagen: la entrada multimodal nativa permite tareas de descripcion, extraccion de informacion y control de calidad visual en entornos con hardware Iluvatar.
- Despliegue en infraestructura no-NVIDIA: el paquete FlagOS-Iluvatar esta pensado para organizaciones con clusters Iluvatar BI-V150 que necesitan servir un modelo multimodal sin depender de GPU NVIDIA.
- Evaluacion y prototipado en centros de datos con requisitos de soberania tecnologica: la licencia Apache 2.0 y los pesos abiertos facilitan auditoria y adaptacion interna.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B-Nvidia-Origin (vLLM 0.32 nativo) | Qwen4-35B-A3B-Iluvatar-FlagOS |
|---|---|---|
| Math_500 | 90,98 | 94,6 |
| GPQA_Diamond | 82,65 | En evaluacion |
| Mmbench_en | 91,8 | En evaluacion |
| MmStar | 78,53 | En evaluacion |

Las evaluaciones se realizaron el 2026-12-01/02 con evalscope 1.11.1 sobre un servicio en modo grafo, 16 peticiones concurrentes y muestreo con `temperature=1.0, top_k=20, top_p=0.95`. MATH-500 se ejecuto sin errores. En GPQA-Diamond la ultima pregunta se interrumpio por un OOM del host y se conto como incorrecta (197 evaluadas: 80,71%). Las capacidades multimodales y MTP no se midieron en este port.

Segun la model card, el modelo base obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y, en la mayoria de benchmarks evaluados, a Qwen3.8-27B e Inkling2 Mini. No se proporcionan las cifras completas de esas comparaciones.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan 105,84 GiB (31 shards); con overhead de KV cache y activaciones, el despliegue de referencia usa 8 GPU de 32 GB (256 GB en total) con `--gpu-memory-utilization 0.9`.
- GPU de referencia: 8 x Iluvatar BI-V150 de 32 GB, con driver CoreX 4.5.0 y PyTorch 2.10.0 de proveedor.
- Paralelismo: tensor-parallel-size 8, pipeline-parallel-size 1.
- No cabe en una GPU de consumo individual en BF16; las variantes W4A16, W8A8 y W4A8 del ecosistema FlagOS reducen los requisitos para otros chips (Iluvatar MR100, AMD y CPU ARM de Mac, respectivamente).
- Opciones de despliegue: contenedor `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen4-35b-a3b-iluvatar-20261202` con vLLM 0.32.0 y el plugin vllm-plugin-FL; scripts de inferencia preconfigurados en `/auto-day0`.
- Configuracion del servidor de referencia: `--max-model-len 32768`, `--max-num-seqs 16`, `--language-model-only`, compilacion con `cudagraph_capture_sizes: [16]`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta variante) | ~56,8B | 3B | 1M nativo | Apache 2.0 | MoE multimodal; port FlagOS para Iluvatar |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 y AutomationBench-AA segun la model card |
| Qwen3.8-27B | 27B (segun denominacion) | No aplica (denso) | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoria de benchmarks evaluados |
| Inkling2 Mini | No disponible | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoria de benchmarks evaluados |

Los datos de los modelos comparables provienen unicamente de las afirmaciones de la model card; no se dispone de sus especificaciones completas ni de sus cifras detalladas.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; no hay soporte declarado de castellano ni de otras lenguas.
- Capacidades multimodales y MTP no validadas en este port: la propia model card indica que no se midieron en la variante Iluvatar.
- GPQA-Diamond, MMBench-en y MMStar figuran como "en evaluacion"; no hay resultados publicados para esta variante.
- El servidor de referencia limita la longitud a 32.768 tokens pese al contexto nativo de 1M, por lo que el despliegue por defecto no explota la ventana completa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las cautelas habituales en modelos generativos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Dependencia de hardware especifico: el paquete esta atado a 8 GPU Iluvatar BI-V150 y a versiones concretas de driver, PyTorch y plugin; `/workspace` y `/models` son bind mounts del host que deben remontarse en tiempo de ejecucion.
- La referencia de rendimiento se midio con 16 peticiones concurrentes y una configuracion concreta de muestreo; no es extrapolable a otros regimenes de carga.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los componentes del stack FlagOS y de las herramientas de terceros incluidas en la imagen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validacion muy reciente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-iluvatar-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-iluvatar-FlagOS`
- Imagen de contenedor: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen4-35b-a3b-iluvatar-20261202` (digest sha256:d718f29b6ca25825401b663b880ff144e7150f8821425a1574f02ba71b20ec46)
- Codigo del plugin: `flagos-day0/vllm-plugin-FL`, commit `cc449122`
- Modelo base Qwen4-35B-A3B (Alibaba Qwen): no disponible en la informacion proporcionada
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada
