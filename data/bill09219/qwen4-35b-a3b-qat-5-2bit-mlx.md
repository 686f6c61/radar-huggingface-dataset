# Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX

## Resumen

Qwen4-35B-A3B-QAT-5.2bit-MLX es un checkpoint cuantizado de forma mixta del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Bill09219. Se trata de una conversión al formato MLX pensada específicamente para Apple Silicon, que combina cuantización post-entrenamiento con un proceso de entrenamiento consciente de la cuantización (QAT) mediante destilación KL contra el profesor en BF16 de precisión completa. El objetivo es preservar la calidad del modelo original en tareas de razonamiento, código agéntico y extracción estructurada, evitando los dos compromisos típicos de la cuantización agresiva: el aplastamiento de capas de expertos a 3 bits y la deriva de escalas al convertir de FP16 a BF16 en tiempo de carga.

El modelo base es un MoE multimodal con 35B parámetros totales y 3B activos, al que se suma una tabla de embeddings N-gram por capa (PLE) de 20,5B parámetros, un codificador de visión en BF16 y una cabeza MTP (multi-token prediction). El checkpoint resultante ocupa 34,47 GiB en disco y, con el runtime Splash, mantiene unos 22,73 GiB residentes en memoria unificada al transmitir la tabla PLE desde el SSD por NVMe. Esto lo hace viable en Macs de 48 GB de memoria unificada, un segmento donde las alternativas de 6 bits no caben con margen para caché KV de contexto largo.

La relevancia actual del checkpoint radica en que ofrece 10,88B parámetros protegidos en 6 y 8 bits (frente a 0 en las conversiones planas de 4 bits) con un coste de solo +0,26 GiB de RAM respecto a la versión 4-bit de unsloth, y sin ninguna capa de expertos degradada a 3 bits. El autor reporta 108/108 en DeepSWE v1.1 sobre el repositorio httpx en 14 minutos y 40 segundos en un Apple M5 Pro de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con tabla N-gram PLE por capa, codificador de visión BF16 y cabeza MTP |
| Parametros totales | 56.823B (35,017B backbone + 20,501B PLE + 0,447B visión + 0,859B MTP) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1M tokens con caché KV en BF16 (según model card); valor nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: 6 bits nativos BF16 para 310 módulos densos/GDN/QSA/expertos compartidos y las 10 capas de expertos MoE más sensibles; 8 bits para lm_head; sin módulos a 3 bits; escalas BF16 nativas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX affine), 10 shards, 34,47 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, al que se añaden tres componentes que elevan el recuento lógico a 56,8B: una tabla de embeddings N-gram por capa de 20,5B parámetros que Splash transmite desde SSD, un codificador de visión en BF16 de 0,447B y una cabeza de predicción multi-token de 0,859B. La model card menciona módulos GDN y QSA junto a atención densa, lo que sugiere una arquitectura híbrida con mecanismos de atención lineal o de estado, aunque no se detalla su configuración exacta.

El entrenamiento de cuantización se realizó mediante destilación KL pura contra el profesor BF16 de precisión completa, usando un estimador straight-through (STE) con redondeo exacto de escalas en BF16. El autor reporta 0 tensores en F16 y 0,000% de deriva por conversión en tiempo de carga, frente al ~0,59% medio (0,72% pico) de RMSE relativo que introduce la conversión FP16→BF16 en checkpoints PTQ convencionales. La receta y la configuración de sensibilidad por capa están publicadas en el repositorio de GitHub del autor bajo Apache-2.0. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset de calibración o destilación.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo razonamiento de horizonte largo gracias al contexto extendido.
- Codificación agéntica: el autor valida 108/108 tareas en DeepSWE v1.1 sobre el repositorio httpx, lo que indica competencia en edición de código real con dependencias.
- Extracción estructurada de JSON multi-salto, según la model card uno de los puntos donde la cuantización agresiva a 3 bits degrada el rendimiento.
- Multimodal imagen-texto: pipeline image-text-to-text con codificador de visión BF16 de 0,447B parámetros.
- Predicción multi-token (MTP) preservada en el checkpoint (0,48 GiB), lo que habilita decodificación especulativa en runtimes compatibles.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el perfil de código agéntico lo hace probable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo de código agéntico en local: el checkpoint está validado sobre tareas DeepSWE con edición de ficheros y ejecución de tests, por lo que encaja en flujos de agente que iteran sobre un repositorio. La preservación de MTP y de las capas de expertos a 6 bits mantiene la coherencia en cadenas de varios pasos.
- Extracción de JSON estructurado desde documentos largos: la protección de 10,88B parámetros en 6/8 bits y la ausencia de módulos a 3 bits reducen los fallos de formato en extracciones multi-salto, un caso donde las conversiones planas de 4 bits suelen degradar.
- Análisis de imágenes con contexto textual extenso: el codificador de visión en BF16 y la ventana de hasta 1M tokens permiten procesar capturas, diagramas o documentos escaneados junto a instrucciones largas en una sola pasada.
- Asistentes de investigación sobre corpus grandes: con caché KV en BF16 sin pérdida para 569K tokens en 48 GB, se pueden mantener conversaciones multi-turno sobre bases de código o documentación extensas sin truncar.
- Automatización de refactorizaciones en CI/CD: el modelo puede integrarse como paso de revisión o generación de parches en pipelines, ejecutándose en hardware Apple Silicon sin GPU dedicada.
- Prototipado en estaciones de trabajo Mac: para equipos que desarrollan en Mac y necesitan un modelo de 35B activos con capacidades multimodales sin salir al cloud, este checkpoint es una de las pocas opciones que caben en 48 GB con margen para caché.
- Evaluación comparativa de cuantizaciones: el toolkit del autor incluye un auditor de precisión y deriva de escalas que permite verificar checkpoints antes de desplegarlos, útil en equipos que gestionan varias conversiones MLX.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| DeepSWE v1.1 (httpx) | 108/108 PASS (100%) en 14m 40s | Apple M5 Pro 48 GB con Splash |
| DeepSWE v1.1, comparativa | 92/108 FAIL | mlx-community/Qwen4-35B-A3B-oQ4e-mtp (referencia citada por el autor) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos de DeepSWE proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- RAM unificada residente con Splash: ~22,73 GiB (backbone + visión BF16 0,88 GiB + MTP 0,48 GiB + caché de filas PLE ~0,21 GiB).
- Disco: 34,47 GiB para los 10 shards safetensors; la tabla PLE de 12,8 GB (11,94 GiB) se transmite desde SSD por NVMe, por lo que se recomienda almacenamiento rápido.
- Macs de 48 GB de memoria unificada: configuración objetivo; permite caché KV BF16 de hasta ~569K tokens con el margen restante.
- Macs de 64 GB o más: pueden cargar los 34,47 GiB completos en RAM sin offloading de PLE.
- GPU dedicadas: el formato MLX está orientado a Apple Silicon; no se documenta soporte para A100, H100 o RTX 4090 en esta conversión.
- Runtimes compatibles: Splash (recomendado en 48 GB por el offloading de PLE y DFlash2), oMLX, mlx-lm y LM Studio u otros runtimes MLX que soporten qwen4_moe.
- Throughput y latencia: no disponibles salvo el tiempo total de 14m 40s para 108 tareas DeepSWE en M5 Pro 48 GB.

## Comparativa con modelos similares

| Modelo | Disco | RAM residente (Splash) | Params en 6/8 bits | Módulos a 3 bits | MTP | Entrenamiento |
|---|---:|---:|---:|---:|:---:|---|
| Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX (este) | 34,47 GiB | ~22,73 GiB | 10,88B | 0 | Sí | KL-QAT |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 33,01 GiB | ~22,47 GiB | 0B | 0 | Sí | PTQ |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 32,80 GiB | ~21,06 GiB | 2,71B | 0 | Sí | PTQ |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 45,37 GiB | ~28,87 GiB | 35,73B | 0 | Sí | PTQ |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 28,74 GiB | ~17,01 GiB | 2,15B | 120 | Sí | PTQ |

La comparativa se limita a conversiones MLX del mismo modelo base; no se dispone de datos para comparar con modelos de otros formatos o familias en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de DeepSWE y las cifras de auditoría proceden del autor del checkpoint y no han sido replicados de forma independiente.
- El checkpoint está diseñado para MLX y Apple Silicon; no es directamente utilizable en ecosistemas CUDA, vLLM o TGI.
- El offloading de la tabla PLE depende de Splash; en otros runtimes MLX el consumo de RAM será mayor y puede no caber en 48 GB.
- La cuantización mixta, aunque preserva más parámetros en alta precisión, sigue siendo una aproximación al modelo BF16; no se documenta la degradación exacta frente al original en benchmarks estándar.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad para este checkpoint.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Licencia Apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los componentes derivados.
- El pipeline declarado es image-text-to-text; no se detalla el soporte de tool calling ni de agentes multi-paso en la información disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Toolkit QAT y auditor: https://github.com/heerte869-droid/qwen4-mlx-qat
- Runtime Splash: https://github.com/incoai/splash
