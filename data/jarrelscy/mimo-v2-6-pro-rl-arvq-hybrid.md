# jarrelscy/MiMo-V2.6-Pro-RL-ARVQ-hybrid

## Resumen

MiMo-V2.6-Pro-RL-ARVQ-hybrid es una comprobación experimental de cuantización del modelo XiaomiMiMo/MiMo-V2.6-Pro-RL, publicada por el usuario jarrelscy. No es un modelo entrenado desde cero, sino una conversión de pesos del modelo base de Xiaomi a un esquema mixto de precisión reducida: una parte de los expertos enrutados usa NVFP4 y el resto usa libros de código ARVQ FP4 con escalas de bloque en FP16. El objetivo es reducir el espacio en disco y los requisitos de memoria en inferencia manteniendo el comportamiento del profesor original.

El checkpoint cuenta con 118.995.574.417 parámetros totales según los safetensors, con un repositorio de 660 GB. La model card describe una arquitectura MoE con 26.496 expertos enrutados distribuidos en 69 capas, además de pesos de backbone, MTP, visión, audio, tokenizador de audio y DFlash. La calibración y la evaluación de calidad publicadas son exclusivamente de texto.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de cuantización extrema por experto en un MoE de gran tamaño; por otro, el propio autor declara el checkpoint como experimental y no listo para producción (`production_ready=false`), con la paridad en runtime de servicio, el despliegue en SM120 y el ajuste de memoria para 1M de contexto aún sin cualificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados), pesos de backbone, MTP, vision, audio, audio-tokenizer y DFlash |
| Parametros totales | 118.995.574.417 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona 1M de contexto como objetivo no cualificado) |
| Tipos de cuantizacion | Hibrido: NVFP4 en 1325 de 26496 expertos enrutados; ARVQ FP4 con libros por experto y escalas de bloque FP16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm, custom_code) |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala con 26.496 expertos enrutados repartidos en 69 capas. Esta conversión no reentrena el modelo: aplica una asignación global de precisión basada en el beneficio de error de salida ponderado por enrutamiento, medida sobre 65.536 tokens de calibración exclusivos de entrenamiento. 1325 expertos reciben NVFP4 y el resto conserva libros de código ARVQ FP4 por experto con escalas de bloque FP16.

El proceso de ajuste posterior a la vectorización (PV) se completó para las capas 21 a 69, mientras que las capas 1 a 20 conservan candidatos aceptados en una campaña anterior (la capa 9 mantiene la inicialización). La capa 69 requirió una reparación: el experto 7 presentaba desbordamiento FP16 en el SwiGLU, por lo que se redujeron a la mitad las escalas de la proyección up y se duplicaron las de down, preservando la función matemática. Tras la reparación, el error RMS relativo de validación MoE bajó de 0,787677 a 0,579308 y el de auditoría de 0,870055 a 0,766571. La emulación independiente del modelo completo sobre 16.368 tokens puntuados arroja una KL profesor-alumno de 0,824378 nats/token, perplejidad del profesor nativo de 8,799630, perplejidad del alumno híbrido de 10,273446 y exceso de NLL de 0,154853 nats/token.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base MiMo-V2.6-Pro-RL.
- Codigo y matematicas: capacidades del modelo base, no reentrenadas en esta conversión.
- Vision: los pesos de visión se conservan en el checkpoint, aunque la calibración y la evaluación publicadas son solo de texto.
- Audio: se conservan pesos de audio, tokenizador de audio y DFlash.
- Tool calling y function calling: no documentado en la información disponible.
- Agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Investigación en cuantización de MoE: sirve como referencia reproducible para estudiar asignación de precisión por experto y el impacto de NVFP4 frente a ARVQ FP4 en un modelo de 119B parámetros.
- Evaluación de emulación de calidad: los informes `evaluation/full_model.json` y `evaluation/layer69_recovery.json` permiten auditar la degradación medida (KL, perplejidad, exceso de NLL) antes de adoptar el checkpoint.
- Despliegue experimental con vLLM: el repositorio declara `library_name: vllm` y código personalizado, por lo que se usaría para probar la carga del checkpoint en ese runtime, aceptando que la paridad de servicio no está verificada.
- Estudio de recuperación de expertos problemáticos: la reparación de la capa 69 documenta un caso práctico de desbordamiento FP16 en SwiGLU y su corrección mediante reequilibrado de escalas.
- Base para comparativas de huella de memoria: con 660 GB de repositorio, permite medir el ahorro frente al modelo base en entornos con VRAM limitada.
- Análisis de procedencia de pesos: `pv_progress.json` y `upload_verification.json` permiten rastrear el origen de cada capa y verificar hashes, útil en auditorías de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación son métricas de emulación de calidad, no benchmarks estándar:

| Metrica | Valor |
|---|---|
| Tokens de evaluacion | 16.368 (documentos excluidos de PV, validacion y seleccion) |
| KL profesor-alumno | 0,824378 nats/token |
| Perplejidad profesor nativo | 8,799630 |
| Perplejidad alumno hibrido | 10,273446 |
| Exceso de NLL | 0,154853 nats/token |
| Error RMS relativo MoE (validacion, capa 69) | 0,787677 → 0,579308 |
| Error RMS de auditoria (capa 69) | 0,870055 → 0,766571 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 118.995.574.417 parámetros, una inferencia en FP16 requeriría del orden de 238 GB solo para pesos; el esquema híbrido NVFP4/ARVQ reduce esa cifra, pero el autor no publica el total exacto.
- GPU recomendadas: no disponibles en la información proporcionada. La model card menciona SM120 como objetivo de servicio aún no cualificado.
- GPU de consumo: no confirmado. El tamaño del repositorio (660 GB) y el número de parámetros hacen improbable un despliegue completo en GPU de consumo.
- Opciones de despliegue: vLLM (librería declarada, con `custom_code`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la prueba de paridad en runtime de servicio no se ha realizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| MiMo-V2.6-Pro-RL-ARVQ-hybrid | 118.995.574.417 | no disponible | MIT | Experimental, `production_ready=false` |
| XiaomiMiMo/MiMo-V2.6-Pro-RL (base) | no disponible | no disponible | no disponible | Modelo de referencia del que deriva |
| Otras conversiones del mismo base | no disponible | no disponible | no disponible | No documentadas en la información disponible |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint experimental: el autor declara explícitamente `production_ready=false`.
- La evaluación de calidad es una emulación aritmética de calibración, no una prueba de paridad en runtime de servicio.
- El despliegue en SM120 y el ajuste de memoria para 1M de contexto están sin cualificar.
- Los errores relativos publicados se normalizan por la salida del MoE, no por el bloque residual completo, lo que limita su interpretación.
- Los orígenes mixtos de las capas (1-20 de una campaña anterior, 21-69 de la pasada PV) no deben interpretarse como una campaña híbrida única de 69 capas.
- La reparación de la capa 69 altera escalas de proyección; la cuantización y el redondeo de activaciones pueden diferir del modelo original.
- Calibración y evaluación solo de texto: el comportamiento de visión y audio tras la cuantización no está verificado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan del modelo base.
- Idiomas soportados: no disponibles.
- Licencia MIT, que permite uso comercial, pero sin garantías de calidad del checkpoint experimental.
- Solo 30 descargas y 4 likes: comunidad muy reducida, sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/jarrelscy/MiMo-V2.6-Pro-RL-ARVQ-hybrid
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Informe de evaluación completo: `evaluation/full_model.json` (en el repositorio)
- Informe de recuperación de capa 69: `evaluation/layer69_recovery.json` (en el repositorio)
- Progreso de PV por capa: `pv_progress.json` (en el repositorio)
- Informes de PV: `pv_reports/` (en el repositorio)
- Verificación de subida: `upload_verification.json` (en el repositorio)
