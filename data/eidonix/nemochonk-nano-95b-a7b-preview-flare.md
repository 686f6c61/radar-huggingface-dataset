# eidonix/NemoChonk-Nano-95B-A7B-Preview-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FLARE es un paquete de ejecución (runtime) publicado por el usuario eidonix sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de tipo Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos, ventana de contexto de 1M tokens y codificador de visión Pixtral activado. El repositorio no distribuye pesos en formatos estándar (safetensors, GGUF), sino "Flare cores" precompilados con kernels CUDA, grafos de ejecución capturados y firmas Ed25519, empaquetados en dos revisiones de plataforma: `gb202` v2 (RTX PRO 6000 Blackwell, SM120) y `gb10` v3 (NVIDIA DGX Spark, SM121).

La propuesta técnica central es la cuantización "100% estrictamente sin pérdida" del tronco objetivo: BF16 GDP sin cuantización MXFP8 con pérdida, expertos enrutados en MXFP4, `lm_head` en BF12 con CSR bit-exacto y decodificación especulativa adaptativa MTP-7 con cabezal de borrador cuantizado (MXFP8 en `gb202`, NVFP4 con MSE sin pérdida en `gb10`). Cada revisión es un único núcleo unificado de aproximadamente 60 GiB que soporta tanto TP1 como TP2 con Decode Context Parallelism (DCP2), con deduplicación de pesos del 93,8–95,8% mediante LCM.

Es relevante ahora porque demuestra una vía de despliegue de un MoE de ~95B con contexto de 1M tokens en hardware de estación de trabajo Blackwell (96 GiB) y en DGX Spark (121 GiB unificados), con pools de KV de entre 4,99M y 23,71M tokens. La contrapartida es que el formato solo es cargable por Flare v0.7.6 o superior: Transformers, vLLM, SGLang y llama.cpp no pueden leerlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con codificador de vision Pixtral (30 capas) y decodificacion especulativa MTP-7 adaptativa |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (ventana del modelo); pools de KV medidos de 4,99M a 23,71M tokens segun despliegue |
| Tipos de cuantizacion | BF16 GDP (tronco), MXFP4 (expertos enrutados), BF12+CSR (`lm_head`), MXFP8 o NVFP4 (cabezal de borrador MTP); soporte de mxfp4, mxfp8 y nvfp4 en el runtime |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Flare core propietario (pesos preparados + kernels CUDA compilados + grafos capturados + firmas Ed25519); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95,2B parámetros totales con 6,7B activos, ventana de contexto de 1M tokens y un codificador de visión Pixtral de 30 capas. La model card del paquete Flare no documenta datos de entrenamiento del modelo base (número de tokens, composición del dataset, ni si hubo RLHF o DPO); toda esa información no está disponible en la documentación proporcionada.

Las innovaciones técnicas documentadas pertenecen al runtime Flare, no al entrenamiento. Destacan: decodificación especulativa adaptativa MTP-7 (anchuras W=1,2,4,8, capacidad 128) con grafos dedicados No-MTP (`--mtp-draft-tokens 0`) y cabezal de borrador cuantizado sin pérdida (MXFP8 en `gb202`, NVFP4 con optimización MSE en `gb10`); Decode Context Parallelism (DCP2) que fragmenta tanto el KV de Sparse MQA (128 tokens por página) como el codificador de visión Pixtral entre rangos TP2; atención selectiva con FP8-TC para lotes de verificación de 64 CTA o más con `return_lse=True`; y un conjunto de kernels SM120/SM121 con Programmatic Dependent Launch (`triton.enable_pdl`). La model card reporta KLD frente al profesor de 0,000239 nats de mediana en `gb202` v2 y 0,000306 nats en `gb10` v3, por debajo del suelo de repetición independiente del propio profesor (0,012816 nats), y 97,85% de top-1 en `gb10` v3.

## Capacidades

- Generación de texto en modo `text-generation` y comprensión conjunta de imagen y texto en modo `image-text-to-text` (codificador Pixtral de 30 capas activado).
- Razonamiento con modo de pensamiento configurable: etiquetas think con soporte de `reasoning_effort` en niveles `none`, `minimal`, `low`, `medium` y `high`.
- Decodificación especulativa adaptativa MTP-7 y modo No-MTP, con cabezal de borrador cuantizado sin pérdida.
- Contexto largo de 1M tokens con pools de KV escalables hasta 23,71M tokens en configuración TP2 de dos nodos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling y de agentes multi-paso: no documentado de forma explícita en la model card.
- Paralelismo de tensor TP1 y TP2 con Decode Context Parallelism (DCP2) y transporte PCIe P2P o 200GbE RoCE.
- Ejecución con grafos capturados y kernels CUDA precompilados para SM120 y SM121, con firma Ed25519 de editor.

## Casos de uso

- Atención al cliente con contexto largo: el pool de KV de 4,99M tokens en `gb202-tp1` permite mantener decenas de conversaciones multi-turno simultáneas (hasta 32 de concurrencia máxima) sin truncar el historial, algo útil en soporte técnico con documentación extensa adjunta.
- Análisis de documentos e imágenes en estación de trabajo: al estar activado el codificador Pixtral y soportar `image-text-to-text`, el modelo puede extraer información de capturas, planos o páginas escaneadas junto con texto largo en una única RTX PRO 6000 Blackwell de 96 GiB.
- Despliegue en clúster de dos DGX Spark: con `gb10-tp2-cluster` (DCP2 sobre 200GbE RoCE) se alcanzan 23,71M tokens de KV en vivo y 32 de concurrencia, adecuado para servir un asistente interno con memoria de sesión muy prolongada en hardware de bajo consumo.
- Procesamiento por lotes de código y razonamiento con modo de pensamiento: el ajuste de `reasoning_effort` permite degradar a `none` o `minimal` en tareas mecánicas y subir a `high` en depuración compleja, controlando el coste de decodificación.
- Evaluación comparativa de cuantización sin pérdida: el paquete sirve como banco de pruebas para medir el impacto de MXFP4 en expertos y BF12 en `lm_head` frente a BF16 puro mediante la métrica KLD reportada.
- Inferencia de baja latencia en un solo nodo: `gb10-tp1` con MTP-7 reporta 39,71 tok/s a concurrencia 1 y 96,84 tok/s a concurrencia 4, suficiente para asistentes interactivos en un DGX Spark.
- Prellenado intensivo de prompts largos: el prellenado en frío de `gb202-tp1` alcanza 19.083 tok/s (+29–32% frente a la revisión anterior), lo que favorece cargas de resumen y recuperación sobre contextos de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas del runtime:

| Metrica | gb202 v2 | gb10 v3 |
|---|---|---|
| KLD mediana vs profesor (nats) | 0,000239 | 0,000306 |
| KLD media vs profesor (nats) | 0,009894 | 0,008778 |
| Top-1 coincidencia | no disponible | 97,85% |
| Prellenado en frio (tp1) | 19.083 tok/s (+29–32%) | no disponible |
| Decodificacion MTP-7 C=1 (tp1) | no disponible | 39,71 tok/s (+9,4%) |
| Decodificacion MTP-7 C=4 (tp1) | no disponible | 96,84 tok/s (+18,4%) |
| Pool KV tp1 | 4,99M tokens (31,03 GiB, 700 snaps) | 7,00M tokens en vivo (42,5 GiB, 983 snaps) |
| Pool KV tp2 | 19,51M tokens (119,3 GiB, 2.702 snaps) | 23,71M tokens en vivo (143,2 GiB, 3.283 snaps) |
| Concurrencia maxima | 32 (tp1) / 64 (tp2) | 16 (tp1) / 32 (tp2) |
| Tamano de descarga | 59,80 GiB | 59,75 GiB |

## Requisitos de hardware

- VRAM estimada: el núcleo ocupa aproximadamente 60 GiB de descarga; las asignaciones fijas de dispositivo medidas son 62,23 GiB en `gb10-tp1` y 33,58 GiB por rango en `gb10-tp2` (reducción de 1,08 GiB y 1,40 GiB por rango frente a la versión anterior).
- GPU recomendadas: 1 o 2 RTX PRO 6000 Blackwell de 96 GiB (SM120) con PCIe P2P; 1 o 2 nodos NVIDIA DGX Spark de 121 GiB unificados (SM121) con 200GbE RoCE para el clúster.
- Cabe en GPU de consumo: no. El paquete requiere SM120 o SM121 y al menos 96 GiB de memoria por GPU o por nodo, por lo que no es ejecutable en RTX 4090, 5090 ni GPUs de consumo convencionales.
- Opciones de despliegue: exclusivamente Flare v0.7.6 o superior sin parches; Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato. Los despliegues documentados son `gb202-tp1`, `gb202-tp2`, `gb10-tp1` y `gb10-tp2-cluster`.
- Latencia y throughput: 19.083 tok/s de prellenado en frío en `gb202-tp1` sobre hardware Max-Q de 300 W; 39,71 tok/s a C=1 y 96,84 tok/s a C=4 en decodificación MTP-7 con `gb10-tp1`. No se reportan valores de latencia por token ni de prellenado para `gb10`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FLARE | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Flare core propietario (SM120/SM121) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M tokens | no disponible | pesos estándar de Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es frente al propio modelo base: el paquete Flare no altera la precisión del tronco (BF16 GDP, MXFP4 en expertos) y reporta KLD por debajo del suelo de repetición del profesor. No se dispone de datos de benchmarks ni de comparativas frente a otros modelos de parámetros equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El formato es propietario: solo Flare v0.7.6 o superior puede cargarlo. No hay integración con Transformers, vLLM, SGLang ni llama.cpp, lo que limita su portabilidad y su uso en infraestructuras estándar.
- Requiere hardware Blackwell específico (SM120 o SM121) con al menos 96 GiB por GPU o 121 GiB unificados por nodo; no hay ruta de ejecución en GPUs Hopper, Ampere o de consumo.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": no se detallan en la información disponible las restricciones concretas para uso comercial, redistribución o despliegue en producción, por lo que debe revisarse el archivo LICENSE.md antes de adoptarlo.
- Los idiomas soportados no están documentados; no puede asumirse cobertura multilingüe más allá de lo que declare el modelo base.
- La model card no documenta sesgos conocidos ni tasas de alucinación del modelo base; los únicos indicadores de fidelidad son métricas KLD frente al profesor, que no miden corrección factual.
- Los datos de rendimiento proceden del propio editor del paquete y no han sido replicados de forma independiente en la información disponible.
- El repositorio tiene un tamaño de 160,9 GB y 107 descargas en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.
- El soporte de tool calling, agentes y capacidades multilingües no está confirmado en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Nano-95B-A7B-Preview-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada
