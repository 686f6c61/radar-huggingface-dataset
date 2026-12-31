# karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw

## Resumen

VX-Hy4.1-flash-VTQ-4.2bpw es una cuantización en formato GGUF v3 del modelo tencent/Hy4.1-flash, realizada por el usuario karwin7664 mediante la herramienta VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantización vectorial tipo lattice sin calibración. El modelo base es un transformer MoE multilingüe de Tencent con arquitectura híbrida MLA (multi-head latent attention), capas iHC y un módulo Engram, con 42 capas (41 de ellas MoE), 512 expertos enrutados por capa, 16 activos y 1 compartido, y una ventana de contexto de 1M tokens.

La relevancia de esta ficha radica en que se trata de una conversión orientada específicamente a GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V), arquitectura que habitualmente queda fuera de los kernels de inferencia modernos (FlashAttention-2, vLLM en modo estándar, librerías compiladas solo para sm_80+). El repo ocupa 85 GB y comprime el núcleo de 155,58B parámetros a 4,369 bits por peso efectivos, con los expertos MoE (148,579B parámetros) en VTQ_T4, las proyecciones densas y MLA en Q8_0, y los embeddings/LM head en BF16 sin pérdida.

El modelo está orientado a inferencia imagen-texto-texto (pipeline image-text-to-text), conversación multifase y despliegue en servidores con VRAM limitada, ofreciendo una alternativa cuantizada de bajo consumo de memoria frente al checkpoint original, presumiblemente en BF16 o FP8, del modelo de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, iHC y módulo Engram (arch GGUF `hy_v4_flash`) |
| Parametros totales | 220,26B según la model card del repo; 155.577.737.805 en metadatos del Hub (núcleo cuantizado) |
| Parametros activos | 12B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ_T4 (GGML type 68, superbloques de 128 elementos) para los 148,579B de expertos MoE; Q8_0 para proyecciones densas y MLA; BF16 sin pérdida para embeddings y LM head; F32 sin pérdida para normas, routers, indexadores e iHC |
| Idiomas soportados | en, zh, ko, ja y multilingual (tags del repositorio) |
| Licencia | other — tencent-hy-license |
| Formato de pesos | GGUF v3 (5 shards, 79,13 GiB / 84,97 GB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash (revisión `0db369642c550cab91645d0c4a6bc1739da2ac0c`) presenta 42 capas, de las cuales 41 son capas de mezcla de expertos (MoE) con 512 expertos enrutados por capa, 16 activos y 1 experto compartido. Adopta MLA (multi-head latent attention) para reducir el coste de cálculo y memoria de las cabezas de atención, además de un módulo Engram (fusión de K/V) y capas iHC. El total de parámetros del modelo base es de 220,26B con 12B activos, coherente con un MoE de ratio de activación muy bajo.

Esta conversión no entrenó el modelo: el autor de la ficha de Hugging Face aplicó una cuantización sin calibración (calibration-free) con VTQ 1.0 sobre el checkpoint BF16 de Tencent. El esquema cuantiza los expertos MoE con superbloques canónicos de 128 elementos (VTQ_T4, tipo GGML 68), separa `kv_b_proj` en dos tensores (attn_k_b transpuesto y attn_v_b no transpuesto), conserva en BF16 las embeddings y el LM head y mantiene en F32 sin pérdida todas las normas, routers, indexadores e iHC (724 tensores, 0,075B parámetros). El autor reporta una SQNR de 22,31 dB (mínimo por capa 22,311 dB) en los expertos y 45,30 dB (mínimo 43,67 dB) en las proyecciones densas, indicativo de la fidelidad respecto al checkpoint original. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, el uso de RLHF/DPO ni el proceso de entrenamiento del modelo base.

Tags y metadatos adicionales del repo indican compatibilidad con speculative decoding y soporte explícito para CUDA sm_70 (Volta). El modelo se distribuye con el motor VoltaXceed (fork específico de CUDAXceed para V100/Titan V) y la herramienta VTQ como cadena de conversión.

## Capacidades

- Generación de texto en conversación multi-turno, enmarcada en el pipeline image-text-to-text del Hub (admite entradas de imagen y texto).
- Razonamiento, matemáticas y generación de código (competencias típicas del modelo base, presumiblemente optimizadas por Tencent; sin benchmarks publicados en esta ficha).
- Capacidades multilingües en inglés, chino, coreano y japonés, además del tag genérico multilingual.
- Soporte de contexto largo (hasta 1M tokens) para documentos extensos y conversaciones largas.
- Posible soporte de tool calling y function calling, aunque no hay confirmación documentada en la model card más allá de la mención a `endpoints_compatible`.
- Optimización para decodificación especulativa (tag `speculative-decoding`) y para arquitecturas Volta sm_70.
- Ejecución en GPUs Volta (Tesla V100, Titan V) mediante VoltaXceed, y en otras generaciones NVIDIA mediante los forks CUDAXceed (Turing, Ampere, Ada, Hopper, Blackwell).

## Casos de uso

- Atención al cliente en producción con contexto extendido: conversaciones multi-turno de hasta 1M tokens permiten mantener historiales muy largos, adjuntar imágenes del cliente y documentación operativa sin recortes, usando el checkpoint cuantizado en V100 para reducir el coste por servidor.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar facturas, capturas de pantalla y documentos escaneados junto a preguntas en inglés o chino, y despliegue en V100 con 8 o 16 GB de VRAM efectiva por shard si se distribuye por capas.
- Resumen y Q&A sobre corpus extensos en chino, japonés o coreano: la ventana de 1M tokens y la cobertura de esos idiomas hacen viable el resumen de contratos, informes o bases de conocimiento sin trocear.
- Inferencia en hardware legado de centros de datos: clústeres con Tesla V100 que ya no pueden ejecutar modelos modernos en BF16 pueden servir el modelo en formato VTQ con 4,37 bpw, aprovechando VoltaXceed y sus Tensor Cores.
- Asistente de código y generación de fragmentos en IDE con presupuesto de VRAM ajustado: 12B activos y cuantización de 4,37 bpw mantienen la latencia y memoria dentro de rangos accesibles para GPUs de gama profesional/media.
- Prototipado de agentes conversacionales sobre Hugging Face Endpoints: el tag `endpoints_compatible` permite desplegar la cuantización desde el Hub y evaluar agentes de razonamiento multifase antes de migrar a un motor propio.
- Investigación en cuantización: sirve como punto de comparación para medir la degradación de un MoE de 220B al pasar de BF16 a VTQ_T4 con SQNR reportada por capa, útil para calibrar el impacto de esquemas de cuantización vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta únicamente métricas de fidelidad de cuantización (SQNR) frente al checkpoint BF16:

| Metrica | Valor |
|---|---|
| SQNR expertos MoE (VTQ_T4) | 22,312 dB (mínimo por capa 22,311 dB) |
| SQNR proyecciones densas (Q8_0) | 45,30 dB de media (mínimo 43,67 dB) |
| Bits por peso efectivos | 4,369 bpw |
| Tamano en disco | 79,13 GiB / 84,97 GB en 5 shards |
| Número de shards | 5 |
| Tensores del núcleo | 1.379 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 79,13 GiB, por lo que una carga completa requiere aproximadamente 80–90 GB de VRAM sumando KV cache y buffers de activación; la ventana de 1M tokens exige presupuesto adicional no cuantificado en la ficha.
- GPU recomendadas: 2 × Tesla V100 32 GB (64 GB totales, mínimo para cargar shards por partes), 4 × V100 16 GB con sharding, A100 80 GB, H100 80 GB, H200, RTX PRO 6000 y B200; el foco declarado son V100 y Titan V con VoltaXceed.
- Compatibilidad con GPUs de consumo: el modelo no cabe en una sola RTX 4090 (24 GB) ni en RTX 5090; en GPUs de consumo exigiría cuantizaciones más agresivas no publicadas en este repo o descarga en streaming por capas.
- Opciones de despliegue: VoltaXceed (V100/Titan V, sm_70), TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; también CUDAXceed (sm_61 a sm_121a); compatible con Hugging Face Endpoints y con las plantillas cloud indicadas por el autor (Vast.ai, RunPod). No se documenta soporte para llama.cpp, vLLM u Ollama en la información disponible.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo en esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-VTQ-4.2bpw | 220,26B / 12B | 1M | tencent-hy-license | GGUF v3 (4,37 bpw) | Hugging Face (karwin7664), 751 descargas |
| tencent/Hy4.1-flash (base) | 220,26B / 12B | 1M | tencent-hy-license | safetensors (BF16, presumible) | Hugging Face, modelo oficial |
| Otras cuantizaciones GGUF de Hy4.1-flash | 220,26B / 12B | 1M | tencent-hy-license | GGUF | No disponibles en la información de la búsqueda |
| Alternativas MoE de ~200B con contexto extendido (p. ej. DeepSeek-V3, Qwen3 MoE) | no comparado | no comparado | no disponible | no disponible | no disponible |

No se dispone de comparativas documentadas con modelos de la misma categoría dentro de la información proporcionada; las filas alternativas se indican como "no disponible" más allá del propio modelo base.

## Limitaciones y advertencias

- La cuantización introduce pérdida: SQNR de 22,31 dB en expertos MoE sugiere degradación mensurable en tareas sensibles al detalle (matemáticas de precisión, código de razonamiento profundo), aunque el autor no publica benchmarks de calidad.
- No hay evidencia de evaluación de seguridad, sesgos ni alucinaciones del modelo base en la información proporcionada; en producción se recomienda filtrado y validación humana.
- Licencia tencent-hy-license: no es una licencia permisiva estándar; deben revisarse los términos de uso comercial, atribución y redistribución antes de desplegar en producto.
- El modelo base es de origen Tencent y está orientado a idiomas asiáticos y inglés; el soporte de español no está listado en los idiomas declarados, con lo que la calidad en castellano no está verificada.
- La ficha no documenta la cadena de cuantización con suficiente detalle para reproducirla de forma independiente; conviene validar el checkpoint en tareas críticas.
- El despliegue está atado a la cadena de herramientas del autor (VoltaXceed, VTQ, CUDAXceed), lo que limita la portabilidad y depende de mantenimiento externo.
- La ventana de 1M tokens exige memoria KV considerable; en V100 16 GB se requerirá sharding y técnicas de atención optimizadas no descritas en el repo.
- Existe riesgo de dependencia de proveedor y de cambios en la licencia del modelo base; la revisión de la licencia Tencent debe hacerse antes de cualquier uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla y gate de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil del autor en X: https://x.com/CudaXceed
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Hy4.1-flash-VTQ-4.2bpw
- RunPod: https://runpod.io?ref=f5b5tjov
