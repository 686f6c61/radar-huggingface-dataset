# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 es una cuantizacion GGUF v3 realizadas por karwin7664 sobre el modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (a su vez derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214). Emplea el formato propietario VTQ 1.0 (variante `VTQ_T3`, tipo GGML 66) para reducir el peso de los expertos enrutados de un MoE de 543.580 millones de parametros a 3,125 bits por peso, manteniendo las proyecciones densas en `Q8_0` y las capas criticas (embeddings, normas, routers, compresores) en BF16 o F32 sin perdida.

La relevancia del artefacto reside en su publico objetivo: esta optimizado para ejecucion nativa en Tesla V100 (`sm_70`) mediante el motor VoltaXceed, con soporte hibrido x86_64 AVX2 cuando no hay GPU compatible. El repo ocupa 228,7 GB y se publica bajo licencia MIT, con 1.847 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (DeepSeek-V4.1-Flash-1214), 40 capas y 384 expertos |
| Parametros totales | 551.880.835.184 (segun metadatos Hub); 543,58 B de parametros enrutados MoE |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T3 (3,125 bpw, tipo GGML 66) para expertos enrutados; Q8_0 para proyecciones densas; BF16/F32 para embeddings, normas, routers, compresores, indexadores y mHC |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (repo de 228,7 GB; el nucleo VTQ-T3 y el drafter DSpark suman aproximadamente 219 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 40 capas y 384 expertos enrutados (`40L x 384E`). La cuantizacion de los expertos se hace con VTQ_T3, una tecnica de cuantizacion vectorial con trellis E8 sobre superbloques de 128 elementos que alcanza 16,17 dB de SQNR respecto al origen MXFP4. Las proyecciones densas (`wo_a/b`, `wq_a/b`, `wkv` y expertos compartidos) conservan calidad practicamente sin perdida con Q8_0 (45,01 dB de SQNR medio, 43,96 dB minimo). El repo incluye un drafter especulativo DSpark de 3 capas (`VX-DeepSeek-V4.1-Flash-1214-DSpark-VTQ-T3.gguf`, 5,64 GiB) bit a bit identico al original.

La rama "Uncensored" proviene del proceso de abliteracion aplicado por OpenUncensored sobre DeepSeek-V4.1-Flash-1214: 62 tensores densos FP8 en escalera (`layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`) fueron modificados y verificados por SHA-256 contra los shards LFS de origen en Hugging Face. Ademas, el modelo depende de dos sidecars compartidos con el base (Engram, 188,83 GiB en FP8 sin perdida, capas 1 y 14; Vision, 925,6 MiB en BF16 sin perdida), alojados en el repo `karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared`. La model card no documenta numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (el repo esta etiquetado como `conversational`).
- Razonamiento mediante el drafter especulativo DSpark de 3 capas integrado.
- Vision, a traves del sidecar Vision de 925,6 MiB en BF16.
- Capacidad de memoria extendida (Engram) suministrada por el sidecar compartido en FP8.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ajuste de la censura mediante abliteracion (comportamiento "uncensored").
- No hay informacion sobre tool calling, function calling, agentes, multi-step reasoning ni capacidades multilingues especificas en la documentacion disponible.

## Casos de uso

- **Inferencia soberana sobre hardware V100 existente**: permite ejecutar un MoE de 543 mil millones de parametros en flotas legacy de Tesla V100 (`sm_70`) mediante VoltaXceed, alineando el coste de capital ya amortizado con la demanda de modelos grandes.
- **Despliegue en cluster hibrido GPU/CPU**: la combinacion de VTQ_T3 para expertos (3,125 bpw) y x86_64 AVX2 para fallback permite repartir capas entre GPU y CPU en estaciones con VRAM limitada.
- **Investigacion sobre alineacion y desalineacion**: al estar construido por abliteracion sobre el modelo base, sirve para estudiar efectos de la eliminacion de direcciones de rechazo sobre calidad, sesgo y seguridad.
- **Aplicaciones de vision multimodal**: el sidecar Vision en BF16 permite tareas de descripcion de imagenes, OCR y preguntas visuales integradas en el mismo pipeline de generacion.
- **Prototipado de agentes con memoria extendida**: el sidecar Engram en FP8 ofrece un mecanismo de memoria de 188,83 GiB sin perdida que puede explotarse para contexto persistente en tareas de investigacion.
- **Evaluacion de decodificacion especulativa**: incluye un drafter DSpark verificado bit a bit, util para estudios de throughput y aceptacion en entornos MoE con cuantizacion agresiva.
- **Generacion de texto general en produccion con licencia permisiva**: al ser MIT, cualquier uso comercial queda habilitado sin obligaciones de redistribucion, aunque el autor advierte sobre contenido no filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad de cuantizacion: SQNR de 16,17 dB frente a MXFP4 para los expertos VTQ_T3, y 45,01 dB medio / 43,96 dB minimo para las proyecciones densas Q8_0. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 228,7 GB; el nucleo VTQ-T3 mas el drafter DSpark suman aproximadamente 219 GiB, a los que hay que anadir los sidecars Engram (188,83 GiB) y Vision (925,6 MiB) en disco. La VRAM efectiva depende del reparto de capas y expertos.
- GPU recomendadas: Tesla V100 (`sm_70`) como objetivo nativo; tambien soportado en Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`) a traves de los forks `CUDAXceed` (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed).
- No cabe en GPUs de consumo individuales por tamano; se requiere conjunto de GPUs o despliegue hibrido con CPU AVX2.
- Motores de despliegue: CUDAXceed (hub unificado), VoltaXceed (objetivo primario), AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, TuringXceed, VTQ (herramienta de cuantizacion). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3 | 551,88 B totales (543,58 B MoE enrutados) | no disponible | MIT | Hugging Face, 228,7 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MIT | Hugging Face |
| karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared (sidecars) | no disponible (Engram 188,83 GiB + Vision 925,6 MiB) | no disponible | no disponible | Hugging Face |

No hay datos publicados de benchmarks ni de rendimiento para establecer comparativas cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo: el modelo puede generar contenido sensible sin filtros, lo que exige controles de seguridad aguas arriba en produccion.
- La cuantizacion VTQ_T3 en expertos con 3,125 bpw introduce perdida (SQNR 16,17 dB respecto a MXFP4); las tareas sensibles a precision numerica pueden degradarse.
- El repositorio de 228,7 GB y los sidecars adicionales presentes en el repo Shared complican su despliegue en entornos con ancho de banda o almacenamiento limitados.
- La model card no documenta idiomas soportados, longitud de contexto, contenidos de entrenamiento ni si hubo RLHF/DPO; estos datos deben validarse en produccion.
- No hay soporte declarado para llama.cpp, Ollama, vLLM ni TGI: el ecosistema CUDAXceed/VoltaXceed es obligatorio para el uso nativo.
- La compatibilidad con endpoints y el formato GGUF v3 con tipo GGML 66 (VTQ_T3) son especificos de la cadena de herramientas VTQ y CUDAXceed; el uso con motores estandar puede requerir conversion.
- El modelo y sus sidecars pueden estar sujetos a terminos derivados del modelo base original; se debe revisar la licencia del upstream DeepSeek-V4.1-Flash-1214 antes de uso comercial.

## Enlaces

- https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3
- https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- https://github.com/wjsghk7664/CUDAXceed
- https://github.com/wjsghk7664/VoltaXceed
- https://github.com/wjsghk7664/AmpereXceed
- https://github.com/wjsghk7664/AdaXceed
- https://github.com/wjsghk7664/HopperXceed
- https://github.com/wjsghk7664/BlackwellXceed
- https://github.com/wjsghk7664/TuringXceed
- https://github.com/wjsghk7664/VTQ
- https://github.com/wjsghk7664/cudaxceed-cloud
- https://wjsghk7664.github.io/CUDAXceed/
- https://github.com/wjsghk7664/CUDAXceed/discussions
- https://x.com/CudaXceed
- https://github.com/sponsors/wjsghk7664
