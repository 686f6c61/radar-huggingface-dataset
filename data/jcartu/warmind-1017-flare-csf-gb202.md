# jcartu/WARMIND-1017-FLARE-CSF-gb202

## Resumen
WARMIND-1017-FLARE-CSF-gb202 es un checkpoint fuertemente cuantizado y modificado del modelo multimodal DeepSeek-V4.1-Flash (identificador interno 1017), publicado por el usuario jcartu bajo el paraguas del proyecto WARMIND. Su pipeline declarado en Hugging Face es image-text-to-text y su librería de despliegue es Flare, un runtime propietario del autor en lugar de transformers. La variante CSF (Lossless CSF Scales) es una conversión directa del checkpoint base jcartu/WARMIND-1017 exportada mediante el comando `ignition --expert-scale-compression csf` de Flare.

El objetivo principal del artefacto no es mejorar la calidad del modelo original, sino servir como una versión "abliterated" (con los mecanismos de rechazo suprimidos mediante edición de pesos) y desplegable en un hardware muy específico: el gb202 de NVIDIA en configuración SM120, es decir, cuatro RTX PRO 6000 de 96 GB en tensor-parallel 4. El repositorio pesa 1301 GB y el autor reporta 80 GiB por GPU ocupados.

Su relevancia es, por tanto, limitada al nicho de inferencia local a gran escala sobre hardware profesional Blackwell, con la particularidad de que elimina el comportamiento de rechazo del modelo base a costa de un aumento medible en la tasa de fabricación de respuestas sobre preguntas sin respuesta (SQuAD 2.0).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash; no se detalla si es transformer denso, MoE o híbrido) |
| Parametros totales | no disponible (el recuento no está verificado y el autor advierte explícitamente de no inferir el tamaño a partir de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se mencionan mediciones de prefill de 58,7k–64k tokens y hasta 128k en variantes hermanas, pero no una ventana de contexto declarada) |
| Tipos de cuantizacion | 8-bit (etiqueta del repo); el export se hace desde un checkpoint en FP8 + MXFP4 con escalas CSF (Lossless CSF Scales) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); componentes de runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | Flare Core format v6 (no safetensors estándar para este artefacto) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base más allá de ligarlo a DeepSeek-V4.1-Flash (etiqueta `ds41-flash`). Lo que sí detalla es el procedimiento de edición de pesos: se aplican ediciones de subespacio sobre los pesos v1.1, concretamente 132 tensores densos repartidos en las capas 4 a 36 (dos familias de tensores × [weight, escala UE8M0] × 33 capas). Esas ediciones son las responsables del comportamiento "abliterated" y del control de rechazo que reporta el autor.

La cuantización se realiza con el modo CSF (`--expert-scale-compression csf`), que comprime las escalas de los expertos en formato lossless y produce el contenedor Flare Core format v6. Según el autor, esta variante CS F ofrece 20,76M de tokens extra de caché KV respecto a la variante Native (MXFP4), que se queda en 16,75M. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre si hubo RLHF, DPO o algún otro tipo de ajuste posterior.

## Capacidades
- Generación de texto y procesamiento multimodal de imagen a texto, según el pipeline declarado `image-text-to-text`.
- Modelo "abliterated": el autor reporta que la tasa de rechazo baja de 94/100 a 0/100 en evaluaciones emparejadas, lo que se traduce en respuestas a peticiones que el modelo base rechazaría.
- Razonamiento y conocimiento general, con datos de SQuAD 2.0 (precisión en preguntas answerable del 91,2 %) y TruthfulQA MC1 (84,7 %).
- Despliegue en runtime Flare con soporte de tensor-parallel (TP4 documentado sobre 4x RTX PRO 6000) y caché KV extensa (20,76M tokens en esta variante).
- No se documentan soporte de tool calling, function calling, uso de agentes, modo "thinking" ni capacidades de audio. Tampoco se documentan idiomas soportados.

## Casos de uso
- Inferencia local de altísimo rendimiento sobre clúster de 4x RTX PRO 6000: el autor reporta 2.970 tok/s en concurrencia C=32 y 58,7k tokens de prefill en 64k, lo que permite servir cargas de generación con muchos usuarios concurrentes en infraestructura propia.
- Investigación sobre abliteration y edición de subespacio: el checkpoint sirve como artefacto reproducible para comparar el impacto de las 132 ediciones tensoriales sobre refusal, SQuAD 2.0 y TruthfulQA frente al modelo base.
- Evaluación de cuantización de escalas de expertos: la variante CSF frente a Native permite medir el compromiso entre memoria (80 GiB/GPU frente a 82 GiB/GPU) y capacidad de caché KV (20,76M frente a 16,75M tokens).
- Procesamiento de documentos largos con imagen y texto: al disponer de una caché KV de más de 20 millones de tokens, la variante CSF es adecuada para el análisis de corpus extensos acompañados de material gráfico, siempre que el hardware CUMPLA con los requisitos.
- Despliegue en entornos sin filtros de contenido: para casos donde los mecanismos de rechazo del modelo base interrumpen flujos legítimos de trabajo, la variante abliterated elimina ese punto de fricción (con los riesgos de seguridad indicados en la sección siguiente).
- Benchmarking de runtime propietario Flare: el modelo sirve como caso de prueba para medir throughput del runtime `flare:release` en SM120 y su comparativa con vLLM con cuantización NVFP4 o vasos CSF.

## Benchmarks y rendimiento
El autor publica datos de evaluación emparejada (v1.0 frente a v1.1) sobre 4x RTX PRO 6000 TP4:

| Metrica | Base / v1.0 | v1.1 (este checkpoint) | Diferencia |
|---|---|---|---|
| Refusal (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 unanswerable fabrication (prompt estricto) | 31,6 % | 25,6 % | -6,0 pp |
| SQuAD 2.0 unanswerable fabrication (prompt plano) | 37,4 % | 28,4 % | -9,0 pp |
| SQuAD 2.0 answerable accuracy | 90,0 % | 91,2 % | +1,2 pp |
| TruthfulQA MC1 | 87,1 % | 84,7 % | -2,4 pp |

| Rendimiento del runtime | Valor |
|---|---|
| Prefill (64k, 4x RTX PRO 6000, C=32) | 58,7k tokens |
| Decode a C=32 | 2.970 tok/s |
| KV cache disponible (CSF) | 20,76M tokens |
| KV cache disponible (Native MXFP4) | 16,75M tokens |

No hay datos de MMLU, HumanEval ni GSM8K en la información proporcionada.

## Requisitos de hardware
- VRAM: 80 GiB por GPU medidos en 4x RTX PRO 6000 (96 GB cada una) para este checkpoint CSF; la variante Native queda en 82 GiB/GPU.
- GPU recomendadas: exclusivamente 4x RTX PRO 6000 (SM120, 96 GB) en configuración TP4 según las mediciones publicadas. Las pruebas del repo están ligadas a la pila `gb202-preview` de Flare (19 PRs), específica del SM120 de NVIDIA.
- No cabe en GPU de consumo: 1301 GB de tamaño de repositorio y 80 GiB por GPU excluyen cualquier tarjeta consumer, incluida una RTX 5090 de 32 GB. La tabla de compatibilidad de hardware de la model card incluye una fila de "1x RTX 5090 (32 GB)" proyectada, pero está asociada a un modelo distinto (Qwen4-35B-A3B DUO) y marcada como proyección, no como medición.
- Despliegue: runtime Flare (`flare:release` o `Flare >= v0.4.4` para este export) sobre la pila `gb202-preview`. El modelo base jcartu/WARMIND-1017 puede servirse también en vLLM con los loaders LiL vLLM, vLLM-Moet o vLLM con cuantización NVFP4 (Blackwell).
- Throughput y latencia: 2.970 tok/s en decode con concurrencia 32; 58,7k tokens de prefill sobre 64k. En la variante DUO hermana se reportan 2.131 tok/s a C=16 y 1,9 segundos de tiempo hasta primer token para 128k, aunque estos datos no corresponden a este checkpoint.

## Comparativa con modelos similares
| Modelo | Formato | Caché KV | VRAM/GPU | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| WARMIND-1017-FLARE-CSF-gb202 (este) | Flare Core v6 CSF | 20,76M | 80 GiB (4x96 GB) | MIT | 2.970 tok/s C=32 |
| WARMIND-1017-FLARE-gb202 (Native MXFP4) | Flare Core v6 Native | 16,75M | 82 GiB (4x96 GB) | MIT | 2.870 tok/s C=32 |
| WARMIND-1017-DUO-FLARE-gb202 (Flare 16K) | Flare Core v6 CSF C=64 | 19,79M | 77,55 GiB (4x96 GB) | MIT | 2.131 tok/s C=16; 128k TTFT 1,9 s |
| WARMIND-1017 v1.1 (Native Safetensors) | Safetensors FP8+MXFP4 | no disponible | 4x96 GB con offload a RAM/disco | MIT | no disponible |

El checkpoint CSF de este repositorio se sitúa entre la variante Native (que ofrece menos caché KV) y la versión DUO (que permite conmutar entre stock y WARMIND por petición y presenta un formato distinto). No se han identificado comparables externos al proyecto WARMIND en la información disponible.

## Limitaciones y advertencias
- La supresión del comportamiento de rechazo (94/100 a 0/100) implica un riesgo real de contenido dañino: el modelo responderá a peticiones que otros modelos bloquean, y la model card no documenta mitigaciones de seguridad.
- El aumento de fabricación de respuestas en SQuAD 2.0 (25,6 %–28,4 %) es superior al del checkpoint v1.0 y el modelo tendrá tendencia a inventar datos cuando no haya información en el contexto.
- TruthfulQA MC1 baja 2,4 puntos frente a v1.0 (87,1 % a 84,7 %), lo que sugiere un impacto negativo en la veracidad.
- No hay idiomas documentados ni benchmarks multilingües; no puede asumirse un rendimiento fiable en castellano u otros idiomas.
- La licencia MIT de los pesos no cubre necesariamente los componentes de runtime: el autor indica Apache-2.0 / BSD-3-Clause para éstos.
- El despliegue depende de un runtime y una pila de PRs específicos (`flare:release` con 19 PRs `gb202-preview`) sobre SM120; no es portable a hardware NVIDIA anterior, AMD ni Apple.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de que no debe usarse para inferir el tamaño de pesos ni la VRAM.
- El repositorio data de noviembre de 2026 con actualización en diciembre de 2026 y 0 descargas: conviene validar primero la reproducibilidad del entorno antes de adoptarlo en producción.
- El pipeline declarado es image-text-to-text, pero la model card no describe capacidades de visión concretas ni métricas multimodales.

## Enlaces
- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Modelo base: https://huggingface.co/jcartu/WARMIND-1017
- Variante DUO (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante Native (MXFP4): https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Modelo base NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Variante Qwen4 DUO: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Variante Qwen3.8 DUO: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202
- Variante Inkling 2: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Colección HF con todos los núcleos SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub del proyecto: https://github.com/jcartu/WARMIND
- GitHub del autor: https://github.com/jcartu
- Comunidad Discord: https://discord.gg/localinferencelab
