# FlagRelease/Qwen4-35B-A3B-W8A8-amd-FlagOS

## Resumen

Qwen4-35B-A3B-W8A8-amd-FlagOS es una distribución cuantizada en 8 bits (W8A8) del modelo multimodal MoE Qwen4-35B-A3B de Alibaba Qwen, adaptada y empaquetada por la comunidad FlagRelease (Zhongzhi FlagOS) para su despliegue sobre hardware AMD mediante la pila de software FlagOS y vLLM 0.32.0 con ROCm 7.2.4. El modelo base activa aproximadamente 3.000 millones de parámetros por inferencia sobre un total de unos 56.800 millones, y admite entradas de texto, imagen y vídeo con una ventana de contexto nativa de 1 millón de tokens.

La relevancia de esta variante concreta reside en la portabilidad: FlagOS publicó 11 variantes de despliegue para 10 chips distintos el mismo día del lanzamiento del modelo, cubriendo desde centros de datos hasta equipos personales. Esta build W8A8 está pensada para aceleradores AMD y se ha validado contra una referencia nativa de vLLM, con resultados de benchmarks y métricas de rendimiento publicados por el autor.

Arquitectónicamente, el modelo combina atención lineal y atención dispersa (híbrida) para sostener flujos de trabajo agénticos de horizonte largo y tareas especializadas. Se distribuye bajo licencia Apache 2.0 con pesos abiertos, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), multimodal (texto, imagen, vídeo) |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B por inferencia (A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | W8A8 (8 bits pesos y activaciones), formato compressed-tensors |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |
| Tamano del repo | 80,2 GB (directorio de pesos ~74 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de Alibaba Qwen que combina mecanismos de atención lineal con atención dispersa en una arquitectura híbrida. Esta combinación está orientada a sostener contextos de hasta 1 millón de tokens y flujos agénticos de múltiples pasos sin que el coste de atención crezca de forma cuadrática insostenible. Al ser un MoE con ~56,8 B de parámetros totales y ~3 B activos por token, el coste computacional por inferencia se mantiene bajo en relación con la capacidad total del modelo.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card de esta variante se centra en la adaptación de despliegue (cuantización W8A8 para AMD, integración con FlagOS y vLLM), no en el proceso de entrenamiento del modelo base. La build incluye scripts de inferencia preconfigurados para el hardware y software de destino, así como una imagen de contenedor FlagOS-AMD lista para usar, y se ha validado comparando los resultados de la pila FlagOS contra una referencia nativa de vLLM 0.32 sobre los mismos pesos.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto, imagen y vídeo de forma nativa.
- Razonamiento matemático y resolución de problemas: puntuaciones altas en MATH-500 y GPQA Diamond según los benchmarks publicados.
- Ingeniería de software: evaluado en DeepSWE v1.1 con 61,8 puntos.
- Automatización de tareas y flujos agénticos: evaluado en AutomationBench-AA con 57,9 puntos.
- Contexto largo: ventana nativa de 1 millón de tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del modelo.
- Modo de razonamiento (thinking) activable, empleado en la evaluación de MATH-500 con temperatura 0,9.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el enfoque en flujos agénticos y automatización lo hace plausible; conviene verificarlo en la documentación del modelo base.

## Casos de uso

- Análisis de documentos largos: con 1 millón de tokens de contexto, el modelo puede procesar contratos, informes anuales o expedientes completos sin fragmentación, manteniendo coherencia entre secciones distantes.
- Bases de conocimiento empresariales: la combinación de contexto largo y capacidades multimodales permite indexar y consultar documentación con imágenes y tablas incrustadas.
- Automatización de tareas multi-paso: los resultados en AutomationBench-AA (57,9) lo sitúan como candidato para orquestar flujos de trabajo con múltiples herramientas y pasos intermedios.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1, puede emplearse en revisión de código, generación de parches y tareas de mantenimiento dentro de pipelines de desarrollo.
- Procesamiento de vídeo e imagen en producción: al aceptar vídeo de forma nativa, sirve para moderación de contenido, análisis de escenas o extracción de información de material audiovisual.
- Despliegue en hardware AMD de sobremesa: la build W8A8 está validada sobre AMD Ryzen AI Max+ 395 con Radeon 8060S y 128 GB de memoria unificada, lo que permite ejecutar el modelo en un equipo personal con GPU integrada.
- Atención al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y adjuntos multimodales.

## Benchmarks y rendimiento

Resultados publicados por el autor (MATH-500 evaluado el 2026-12-03 con evalscope 1.11.1, thinking activado, temperatura 0,9):

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-W8A8-AMD-FlagOS |
|---|---|---|
| MATH-500 | 93,8 | 95,0 |
| GPQA Diamond | 84,85 | 81,31 |
| MMBench-en | 93,2 | 92,3 |
| MMStar | 79,93 | 75,05 |

Rendimiento de inferencia en un solo flujo (medido el 2026-12-04 con `vllm bench serve`, host inactivo, `--ignore-eos`):

| Entrada-Salida | Batch | TTFT | Prefill | TPOT | Decode | Throughput de salida |
|---|---|---:|---:|---:|---:|---:|
| 4K-1K | bs=1 | 1,99 s | 2055 tok/s | 23,55 ms | 42,5 tok/s | 39,3 tok/s |
| 4K-1K | bs=2 | 3,79 s | 2162 tok/s (total) | 29,63 ms | 33,7 tok/s/req, 67,5 total | 60,0 tok/s |
| 8K-1K | bs=1 | 3,55 s | 2311 tok/s | 23,63 ms | 42,3 tok/s | 36,9 tok/s |
| 8K-1K | bs=2 | 6,99 s | 2343 tok/s (total) | 29,38 ms | 34,0 tok/s/req, 68,1 total | 55,3 tok/s |

El autor indica que el resto de benchmarks no se ejecutaron para esta release.

## Requisitos de hardware

- VRAM/memoria: el directorio de pesos ocupa ~74 GB; el repo completo 80,2 GB. En el hardware de referencia (AMD Ryzen AI Max+ 395, Radeon 8060S, 128 GB de memoria unificada con 96 GiB reservados para GPU) el modelo cabe holgadamente.
- GPU recomendadas: aceleradores AMD compatibles con ROCm 7.2.4 y gfx1151 (Radeon 8060S). Para el modelo base en BF16 se mencionan chips de T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar en las variantes FlagOS correspondientes.
- GPU de consumo: sí, en equipos con memoria unificada amplia como el Ryzen AI Max+ 395; no cabe en GPUs de consumo con 24 GB o menos en esta cuantización W8A8.
- Despliegue: vLLM 0.32.0+flagos dentro de la imagen de contenedor FlagOS-AMD (ROCm 7.2.4, PyTorch 2.13.0+rocm7.2, FlagTree 0.7.0+amd3.6). El entrypoint `serve-model` arranca el servidor.
- Latencia y throughput: TTFT de ~2 s con 4K de entrada y bs=1; decode de ~42 tok/s en un solo flujo y ~68 tok/s agregados con bs=2, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta build W8A8) | ~56,8 B | ~3 B | 1M | Apache 2.0 | Multimodal, MoE híbrido, build AMD W8A8 |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 (61,8) y AutomationBench-AA (57,9) según el autor |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks evaluados |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks evaluados |

Los datos de los modelos comparables no están detallados en la información disponible; solo se indica que Qwen4-35B-A3B los supera en los benchmarks citados.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés según los metadatos; el rendimiento en castellano no está garantizado ni evaluado.
- La cuantización W8A8 introduce una degradación medible frente al original en varias métricas: GPQA Diamond baja de 84,85 a 81,31 y MMStar de 79,93 a 75,05. En MATH-500, en cambio, la build cuantizada obtiene una puntuación superior (95,0 frente a 93,8), lo que sugiere variabilidad de medición.
- Riesgo de alucinación: no cuantificado en la información disponible; como en todo modelo generativo, debe validarse la salida en producción.
- Sesgos: no documentados en la información proporcionada.
- Tool calling y function calling: no confirmados explícitamente para esta variante; verificar antes de integrar en pipelines agénticos.
- La build está atada a un stack muy específico (ROCm 7.2.4, gfx1151, vLLM 0.32.0+flagos); su uso en otro hardware AMD requiere verificar compatibilidad.
- Los benchmarks publicados son parciales: solo se ejecutaron cuatro métricas para esta release, y el autor lo indica explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B por si añaden restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-W8A8-amd-FlagOS
- ModelScope (descarga de pesos): https://modelscope.cn/models/FlagRelease/Qwen4-35B-A3B-W8A8-amd-FlagOS
- Repositorio de imágenes de contenedor FlagOS: harbor.baai.ac.cn/flagrelease-public
- vLLM: https://github.com/vllm-project/vllm
- ROCm: https://github.com/ROCm/ROCm
- Documentación de Qwen (modelo base): no disponible en la información proporcionada
