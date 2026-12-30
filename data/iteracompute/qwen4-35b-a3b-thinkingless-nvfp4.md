# IteraCompute/Qwen4-35B-A3B-Thinkingless-NVFP4

## Resumen

Qwen4-35B-A3B-Thinkingless-NVFP4 es una cuantización publicada por IteraCompute sobre el modelo base Ash-Eriga/Qwen4-35B-A3B-Thinkingless, un modelo MoE de la familia Qwen4 con modalidad image-text-to-text. La variante "Thinkingless" del modelo upstream se describe en la documentación del autor como una versión de "respuesta directa en espacio de pesos" (Weight-Space Direct-Answer) sin redundancia de razonamiento explícito. El repositorio aplica `compressed-tensors` NVFP4 (W4A16, grupo 16) a las matrices del LLM y del MoE, y cuantiza a FP8-E4M3 la tabla PLE (parameter lookup embeddings), reduciendo el peso total de 105,84 GiB a 41,93 GiB.

La motivación principal es de despliegue: el modelo original en BF16 requiere 2 GPU de 80 GB, mientras que esta versión deja los pesos activos en GPU en 22,86 GiB (más 19,07 GiB de tabla PLE en FP8-E4M3), lo que permite un objetivo mínimo de una GPU de 32 GB (RTX 5090) o una GPU de 48 GB, o bien una GPU de 24 GB con descarga de PLE a host. Se preservan en BF16 los módulos sensibles (visión, MTP, routers MoE, puertas de expertos compartidos, puertas de estado DeltaNet, embeddings, `lm_head` y normalizaciones).

Es relevante para desarrolladores que necesitan evaluar modelos multimodales MoE de ~35B (3B activos) en hardware de workstation sin renunciar al soporte de visión y tooling nativo de Qwen4. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet (modelo base `qwen4_moe`); cuantización NVFP4 W4A16 grupo 16 + FP8-E4M3 PLE |
| Parametros totales | 35B (según el identificador del modelo base; recuento no verificado) |
| Parametros activos | 3B (según el identificador del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, group 16) en 20.610 matrices del LLM y MoE; FP8-E4M3 para la tabla PLE; BF16 nativo en 24,39 GiB de módulos protegidos (visión, MTP, routers, puertas, embeddings, `lm_head`, normas) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, `compressed-tensors`), 45,0 GB de repo |

## Arquitectura y entrenamiento

El modelo es un MoE basado en la arquitectura Qwen4 (`qwen4_moe`), con módulos DeltaNet (puertas de estado) y un componente de visión (`model.visual.*`, 333 tensores) que habilita el pipeline image-text-to-text. El modelo base incluye además módulos MTP (multi-token prediction, 31 tensores) y routers de MoE con puertas de expertos compartidos. La variante "Thinkingless" del upstream se describe como generación en espacio de pesos sin cadena de razonamiento explícita (respuesta directa), aunque la model card no detalla el proceso de entrenamiento ni los datos utilizados.

La cuantización de IteraCompute aplica NVFP4 con bloques de grupo 16 a 20.610 matrices (17,55 GiB empaquetados) y cuantiza la tabla PLE a FP8-E4M3 con escala escalar global (19,07 GiB). Los módulos sensibles a la precisión se mantienen en BF16 nativo (24,39 GiB): visión, MTP, routers MoE, puertas de expertos compartidos, puertas de estado DeltaNet, embeddings, `lm_head` y normalizaciones. La reconstrucción de pesos frente al BF16 fijado (revisión `94e61b0bee6b23ae04b22452fdcac7636a417f86`) alcanza un SQNR medio de 20,477 dB (mínimo 20,41 dB, RMSE equivalente del 9,47 %) medido sobre 1.887 tensores de salida. La verificación incluye divisibilidad de grupo 16, formas de doble escala, escala escalar global FP8 PLE y ausencia de NaN/Inf. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento de respuesta directa (variante Thinkingless, sin cadena de razonamiento explícita).
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias al módulo de visión preservado en BF16.
- Soporte multilingüe limitado a inglés y chino según la declaración del repositorio.
- Capacidad de predicción multi-token (MTP) preservada en el paquete de pesos.
- Integración esperada con tool calling y function calling por herencia de la familia Qwen4 (no se documenta explícitamente en la model card).
- Compatibilidad con `vLLM` (etiqueta `vllm` y `compressed-tensors`), y con `transformers` (`library_name: transformers`).

## Casos de uso

- Despliegue multimodal en workstation de un solo GPU: la cuantización deja 22,86 GiB de pesos en GPU, lo que permite servir el modelo en una RTX 5090 de 32 GB o en GPU de 48 GB sin infraestructura multi-GPU.
- Asistentes de visión y documentos: análisis de capturas, diagramas o documentos escaneados mediante el módulo visual, con respuestas directas y baja latencia de generación al no emitir cadenas de razonamiento largas.
- Inferencia local con GPU de 24 GB: descargando la tabla PLE (19,07 GiB) a memoria del host, el modelo cabe en tarjetas consumer de 24 GB con cuantización NVFP4.
- Servidores de API compatibles con OpenAI: usando `vLLM` con `compressed-tensors`, los endpoints pueden exponer el modelo con precisión reducida y menor huella de memoria que el BF16.
- Pipelines de agentes con MTP: el soporte de predicción multi-token puede aprovecharse en decodificación especulativa para mejorar el throughput en flujos multi-paso.
- Investigación en cuantización de MoE: el repositorio documenta SQNR, verificación de integridad y estrategia de protección selectiva de módulos, útil como referencia para estudiar cuantización NVFP4 en arquitecturas Qwen4 y DeltaNet.
- Evaluación de compromiso precisión/memoria: comparar esta variante NVFP4 y la edición MXFP4 del mismo repositorio para elegir el formato adecuado según el hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara la lista `results` vacía.

| Metrica | Valor declarado |
|---|---|
| Huella total del artefacto | 41,93 GiB (10 shards, −60,4 % frente a 105,84 GiB BF16) |
| Pesos en GPU | 22,86 GiB |
| Tabla PLE (FP8-E4M3) | 19,07 GiB |
| Matrices cuantizadas | 20.610 (17,55 GiB empaquetados) |
| Módulos BF16 protegidos | 24,39 GiB (visión: 333 tensores; MTP: 31 tensores; routers, puertas, embeddings, `lm_head`, normas) |
| SQNR de reconstrucción | 20,477 dB medio (mín 20,41 dB; RMSE eq. 9,47 %) |
| Objetivo mínimo de GPU única | 1x RTX 5090 de 32 GB / GPU workstation de 48 GB (o 24 GB + PLE en host) |

## Requisitos de hardware

- VRAM estimada: 22,86 GiB de pesos en GPU más 19,07 GiB de tabla PLE en FP8-E4M3; el autor indica objetivo mínimo de una RTX 5090 de 32 GB o una GPU de 48 GB, o bien 24 GB con la PLE descargada a CPU.
- GPU recomendadas: RTX 5090 de 32 GB, GPU workstation de 48 GB. Para el modelo base BF16 harían falta 2 GPU de 80 GB.
- Cabe en GPU consumer: sí, en tarjetas con NVFP4 nativo (RTX 5090) o con descarga de PLE en GPU de 24 GB.
- Opciones de despliegue: `vLLM` (etiqueta `vllm` y formato `compressed-tensors`), `transformers`. No se documenta `llama.cpp`, `Ollama` ni `TGI`.
- Latencia y throughput estimados: no disponibles.
- La cuantización NVFP4 requiere kernels compatibles con FP4 (`compressed-tensors` en `vLLM`); los resultados dependen del runtime objetivo según el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-Thinkingless-NVFP4 | 35B totales (3B activos, no verificado) | no disponible | NVFP4 W4A16 + FP8-E4M3 PLE | Apache 2.0 | Publicado |
| IteraCompute/Qwen4-35B-A3B-Thinkingless-MXFP4 | 35B totales (3B activos, no verificado) | no disponible | OCP MXFP4 | Apache 2.0 | Publicado en el mismo repositorio |
| Ash-Eriga/Qwen4-35B-A3B-Thinkingless | 35B totales (3B activos, no verificado) | no disponible | BF16, 105,84 GiB | Apache 2.0 | Upstream |

No se dispone de comparativas de rendimiento con otros modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de degradación por cuantización: el SQNR medio de reconstrucción es 20,477 dB (RMSE equivalente 9,47 %); el autor recomienda validar benchmarks de código, razonamiento y latencia en el runtime objetivo (`vLLM` o `SGLang`).
- No se han publicado resultados de benchmarks downstream, por lo que la calidad real de tareas no está verificada.
- Idiomas limitados a inglés y chino; sin cobertura declarada de castellano.
- No se documenta la longitud de contexto ni el comportamiento en contextos largos.
- Riesgo de alucinación inherente a un modelo de respuesta directa "Thinkingless", sin cadena de razonamiento explícita para verificar el proceso.
- La cuantización NVFP4 requiere hardware y kernels específicos; el rendimiento en GPUs sin soporte FP4 será limitado.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos correspondientes; la licencia se hereda del modelo base, por lo que deberán revisarse las condiciones del upstream.
- La documentación del autor incluye advertencias sobre servicios de pago de la plataforma (comisión del 8 % no reembolsable en recargas) que no afectan al uso local del modelo, pero conviene considerar si se contrata el servicio API.
- El recuento de parámetros (35B totales, 3B activos) no está verificado explícitamente en la model card; proviene del identificador del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Thinkingless-NVFP4
- Modelo base: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless (revisión fijada `94e61b0bee6b23ae04b22452fdcac7636a417f86`)
- Edición OCP MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Thinkingless-MXFP4
- Especificación `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/ y catálogo de modelos https://iteracompute.com/models/
- API compatible OpenAI/Anthropic: https://api.iteracompute.com/v1
- Documentación de la API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
