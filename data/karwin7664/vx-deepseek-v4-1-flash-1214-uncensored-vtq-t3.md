# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3

## Resumen

La ficha describe el modelo `VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3`, una cuantización GGUF v3 del modelo `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, que a su vez deriva del `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Publicado por el usuario `karwin7664`, el checkpoint está diseñado específicamente para GPUs Volta (`Tesla V100 sm_70`) y se distribuye con el formato propietario VTQ 1.0 (`VTQ_T3`, 3.125 bpw, tipo GGML 66).

El modelo conserva la arquitectura MoE de DeepSeek con 40 capas y 384 expertos enrutados, con 551.880.835.184 parámetros totales según los metadatos del Hub. La cuantización reduce el peso de los expertos enrutados hasta los 3.125 bits por peso usando superbloques E8 trellis de 128 elementos, mientras que las proyecciones densas se mantienen en `Q8_0` y las capas críticas (embeddings, normas, routers, compressors, indexers y mHC) permanecen en BF16/F32 sin pérdida.

La versión incorpora un borrado parcial de restricciones mediante "abliteración" (62 tensores densos FP8 ramp-ablated) y se acompaña de un drafter especulativo DSpark de 3 capas y de sidecars compartidos para Engram y visión. Su relevancia es concreta: permite ejecutar un modelo de más de 500 mil millones de parámetros en hardware Volta con VRAM relativamente limitada gracias a la cuantización agresiva, una combinación poco frecuente en el ecosistema GGUF.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados, shared experts) |
| Parametros totales | 551.880.835.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T3 (3.125 bpw) en expertos enrutados; Q8_0 en densas; FP8/BF16/F32 sin pérdida en embeddings/normas/routers/compressors/indexers/mHC |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos: 40 capas y 384 expertos enrutados, con expertos compartidos (`shared_experts`) y proyecciones densas habituales (`wo_a/b`, `wq_a/b`, `wkv`). Según la model card, 62 tensores densos FP8 fueron sometidos a "ramp abliteration" en `layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`, verificados con SHA-256 frente a los shards del Hub. No hay detalles sobre el corpus de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO.

La cuantización VTQ 1.0 es el elemento técnico más diferencial: los expertos enrutados se codifican con `VTQ_T3` (3.125 bpw) usando superbloques E8 trellis de 128 elementos, con un SQNR de 16.17 dB respecto al MXFP4 de origen. Las proyecciones densas usan `Q8_0` (SQNR medio 45.01 dB, mínimo 43.96 dB). Embeddings, normas, routers, compressors, indexers y mHC se mantienen en BF16/F32. El paquete incluye un drafter especulativo DSpark de 3 capas (`VX-DeepSeek-V4.1-Flash-1214-DSpark-VTQ-T3.gguf`, 5.64 GiB, bit-idéntico al upstream) y sidecars compartidos: Engram FP8 (188.83 GiB, capas 1 y 14) y visión BF16 (925.6 MiB).

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento y matemáticas (heredado del modelo base DeepSeek-V4.1-Flash, no detallado en la ficha).
- Generación de código (función estándar en la familia DeepSeek, no detallada).
- Capacidad multimodal de visión mediante el sidecar BF16 de 925.6 MiB.
- Mecanismo Engram en capas 1 y 14 (FP8), presumiblemente memoria/recuperación externa.
- Decodificación especulativa mediante el drafter DSpark de 3 capas.
- Funcionamiento sin censura parcial (62 tensores abliterados).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte nativo en `CUDAXceed` y sus forks (VoltaXceed, AmpereXceed, AdaXceed, BlackwellXceed, TuringXceed).

## Casos de uso

- Inferencia en GPUs Volta (Tesla V100 de 16/32 GiB): el modelo está específicamente optimizado para `sm_70`, y la cuantización VTQ-T3 reduce el peso a ~3.125 bpw en los expertos permitiendo cargar un modelo de >500B con menos VRAM que el checkpoint FP8 original.
- Despliegue en clústeres V100 existentes: organizaciones con gran parque de V100 pueden aprovechar el modelo sin migrar a Ampere o Ada, gracias a los forks de CUDAXceed.
- Investigación sobre cuantización extrema en MoE: la combinación E8 trellis + SQNR documentado permite reproducir y validar metodologías de cuantización a 3 bits por peso.
- Aplicaciones conversacionales sin filtros editoriales: el proceso de abliteración permite usar el modelo en escenarios donde las restricciones del modelo base son un problema (redacción técnica, análisis de contenidos sensibles, role-play).
- Generación multimodal con visión: el sidecar BF16 permite procesar imágenes junto al texto, útil en tareas de captioning y descripción de documentos.
- Aceleración con decodificación especulativa: el drafter DSpark de 3 capas puede integrarse en el pipeline de `VoltaXceed` para mejorar throughput en aplicaciones interactivas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación introducida por VTQ-T3 frente al checkpoint Uncensored original en FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos publicados son las métricas de fidelidad de la cuantización:

| Metrica | Valor | Fuente |
|---|---|---|
| SQNR VTQ_T3 vs MXFP4 (expertos enrutados) | 16.17 dB | model card |
| SQNR Q8_0 medio (proyecciones densas) | 45.01 dB | model card |
| SQNR Q8_0 mínimo (proyecciones densas) | 43.96 dB | model card |
| Fidelidad DSpark drafter | 100% bit-idéntico | model card |
| Fidelidad sidecars Engram/Vision | 100% SHA-256 idéntico | model card |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo principal ocupa 228.7 GB en disco. Con los sidecars (Engram 188.83 GiB + Visión 925.6 MiB) procedentes del repo compartido, el total ronda ~400 GB si se cargan completos. No se indica el layout exacto por GPU ni si Engram puede offloadeares.
- GPU recomendadas: Tesla V100 (target nativo, `sm_70`). Compatible con A100, RTX 30/40/50, L40S, B200, RTX PRO 6000 y Quadro RTX Turing mediante los forks correspondientes de CUDAXceed.
- Cabe en consumer GPU: no con el modelo completo; sí en configuraciones multi-GPU o con offloading extremo. No se documenta.
- Opciones de despliegue: `vx serve` (VoltaXceed) como comando principal de la model card; `CUDAXceed` como hub unificado y forks por arquitectura. No se mencionan vLLM, llama.cpp estándar, Ollama ni TGI: la cuantización VTQ_T3 usa un tipo GGML (`66`) propietario, por lo que solo los motores del ecosistema Xceed lo soportan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Motor |
|---|---|---|---|---|---|
| VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 | 551.880.835.184 | no disponible | MIT | GGUF v3 (VTQ_T3) | CUDAXceed/VoltaXceed |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | no disponible en la ficha | no disponible | MIT (según la card del derivado) | FP8 | diverso |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible en la ficha | no disponible | no disponible | no disponible | diverso |

No se dispone de datos suficientes sobre alternativas comparables para incluir métricas de rendimiento ni contexto. La comparativa relevante es entre el checkpoint original (FP8), el checkpoint Uncensored en FP8 y esta cuantización VTQ-T3, que reduce el tamaño a ~3.125 bpw en los expertos pero necesita motores propios.

## Limitaciones y advertencias

- La abliteración de 62 tensores FP8 puede introducir degradaciones en capacidades generales o incrementar comportamientos inseguros; no se documentan evaluaciones de seguridad ni de calidad tras el proceso.
- La cuantización a 3.125 bpw produce un SQNR de 16.17 dB, notablemente inferior al ~45 dB de las capas densas, por lo que la degradación de calidad de los expertos enrutados no puede descartarse sin evaluaciones aguas abajo.
- No se indica la longitud de contexto real ni los idiomas soportados en la información disponible.
- El tipo GGML 66 (VTQ_T3) es propietario del ecosistema Xceed: no es compatible con llama.cpp estándar, Ollama, vLLM ni TGI. Esto limita la portabilidad y la integración en pilas convencionales.
- El repo principal pesa 228.7 GB, y los sidecars compartidos suman ~190 GiB adicionales: el almacenamiento y el ancho de banda de memoria son requisitos reales.
- La licencia MIT del derivado no garantiza que el modelo base (no documentado en la ficha) cubra los mismos términos; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- La ficha del Hub tiene 0 likes y 502 descargas, sin pipeline declarado: el soporte de la comunidad es bajo y la documentación técnica detallada del upstream no está en esta ficha.
- El uso de "uncensored" implica responsabilidad del operador en entornos de producción y potenciales problemas con cláusulas de uso aceptable en los servicios de hosting.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecars compartidos: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (target V100): https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y setup GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Red social del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
