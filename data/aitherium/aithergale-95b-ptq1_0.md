# Aitherium/AitherGale-95B-PTQ1_0

## Resumen

AitherGale-95B-PTQ1_0 es una cuantización GGUF de muy baja precisión (ternaria, 1,75 bits por peso) del modelo Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), una arquitectura MoE de 94,7B parámetros totales con 7,3B activos, 512 expertos enrutados y 1M de contexto con visión nativa. El modelo lo publica Aitherium dentro de su familia "Aither" y está pensado para ejecutarse en una única GPU de 32 GB (RTX 5090) con margen para la caché KV de 1M de tokens.

El propio autor lo etiqueta como artefacto de investigación experimental: la cuantización PTQ1_0 es un paso RTN ternario sin calibrar ni rotar (sin Hadamard, sin imatrix, sin QAT) sobre los 512 expertos enrutados, con un RMSE relativo de 44,0–47,5 % por capa MoE enrutada frente a MXFP4. El tronco de atención en Q8_0 mantiene inglés fluido, pero el razonamiento y la generación de código degradan hacia bucles, tanto en `llama.cpp` como en `ocak`. Es relevante como referencia de compresión extrema y de integración de proyectores multimodales (visión y audio), no como modelo de producción diaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido (512 expertos enrutados, 29 capas MoE; incluye Hyper-Connections y parámetros SSM) |
| Parametros totales | 98.492.739.727 (~98,5B; el autor cita 94,7B en el modelo base) |
| Parametros activos | ~7,3B (`A7B`) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Ternaria `TYPE_PTQ1_0` (1,75 bpw) en expertos enrutados; `Q8_0` en tronco de atención; `Q6_K` en embeddings/salida; `F32` en normas, routers, Hyper-Connections y SSM |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | GGUF (un único archivo de 23,844 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Mistral 5 con 512 expertos enrutados distribuidos en 29 capas MoE, 94,7B parámetros totales y 7,3B activos, junto con componentes Hyper-Connections (`hc_*`) y parámetros SSM, y soporte nativo de visión. Aitherium aplica un cuantizador propio (`deepseek_v4_quantizer.py`, modo `ptq1_0` con `trunk_quant=q8_0`) que comprime los expertos enrutados a ternario uniforme de 1,75 bpw (143 expertos, 58 tensores sobre los 512E) mientras protege el tronco: proyecciones 2D de atención/GDP/shared/latent en Q8_0, `token_embd`/`output` en Q6_K y normas, gates de router, Hyper-Connections y SSM en F32 (373 tensores de tronco y 644 preservados).

No hay información sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La cuantización se realizó en local sobre una RTX 5070 Laptop en 182,51 s, partiendo del GGUF MXFP4 de 59,90 GB. El paquete incluye proyectores multimodales: visión (`AitherGale-95B-mmproj-Q8_0.gguf`, 1,702 GiB) y audio (`AitherGale-95B-v3-WhisperSmall-AudioProj.audioproj.gguf`, 72,06 MiB, Whisper-Small a 12,5 Hz, `d_llm=3072`, con `libawzeal_whisper.so` y paridad CUDA 1,0000). La verificación de KLD y de tokens por segundo en decodificación `batch=1` está pendiente de integrar el grafo de arquitectura `nemochonk` de `ggml-org/llama.cpp#35028` en el runtime propio de PTQ1_0/LB2_BIN; el fine-tuning LoRA de audio-visión de etapa 2 se sigue por separado.

## Capacidades

- Generación de texto conversacional en inglés fluido gracias al tronco Q8_0.
- Razonamiento y generación de código en modo degradado: el autor advierte de bucles en tareas de código y razonamiento enrutado.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) mediante el proyector de visión Q8_0.
- Capacidad de audio de etapa 1 mediante proyector Whisper-Small (transcripción a 12,5 Hz).
- Ventana de contexto de 1M tokens.
- Arquitectura MoE con 512 expertos enrutados y 7,3B parámetros activos.
- Compatibilidad con endpoints (`endpoints_compatible`) y formato conversacional.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Investigación en cuantización extrema: sirve como referencia reproducible (SHA-256 y `SHA256SUMS.txt`) para medir el impacto de cuantización ternaria RTN sin calibrar sobre un MoE de 95B, comparando RMSE por capa y KLD frente a MXFP4 o IQ2_M.
- Pruebas de integración de proyectores multimodales: el paquete incluye proyector de visión y de audio Whisper-Small, útil para validar pipelines de audio-visión en el runtime `awzeal-core`/`LB2_BIN`.
- Evaluación de arquitecturas híbridas MoE+SSM+Hyper-Connections: el modelo permite estudiar el grafo `nemochonk` y su integración en `llama.cpp` (PR #35028).
- Prototipado de contexto largo en una sola GPU: con 1M de contexto y 23,844 GiB de pesos, cabe en una RTX 5090 de 32 GB con 8+ GiB de margen para la caché KV, lo que permite experimentar con ventanas muy largas sin infraestructura multigpu.
- Benchmarking de runtimes: comparar `llama.cpp` y `ocak` sobre el mismo GGUF para medir latencia, throughput y estabilidad en decodificación `batch=1`.
- Docencia y divulgación sobre compresión de modelos: ilustra de forma cuantificable (44,0–47,5 % de RMSE relativo) por qué la cuantización ternaria sin calibración degrada el razonamiento aunque preserve la fluidez superficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas de fidelidad de pesos: RMSE relativo de 44,0–47,5 % (`cos ~0,88–0,90`) por capa MoE enrutada frente a `NemoChonk-Nano-95B-A7B-Preview-MXFP4`. No hay datos de MMLU, HumanEval, GSM8K ni de tokens por segundo para este modelo.

## Requisitos de hardware

- VRAM para inferencia: 23,844 GiB de pesos (25.602.632.512 bytes) en un único GGUF, más 1,702 GiB del proyector de visión y ~328 MiB de proyectores de audio (72,06 MiB + 255,40 MiB).
- GPU recomendada: una RTX 5090 de 32 GB, con 8+ GiB de margen para la caché KV de 1M de tokens.
- Comparación de tamaño: 23,844 GiB frente a 59,90 GB del MXFP4 upstream y 37,04 GB del IQ2_M.
- No cabe en GPU de consumo de 16 GB ni de 24 GB sin offload a CPU o reducción de contexto.
- Opciones de despliegue: `llama.cpp` y `ocak` (el autor indica que el razonamiento enrutado degrada en ambos); el runtime propio `awzeal-core` con `LB2_BIN` es necesario para las variantes Hadamard de mayor precisión.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de KLD y de tok/s en `batch=1` están pendientes de integrar el grafo `nemochonk` de `llama.cpp#35028`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Estado |
|---|---|---|---|---|---|
| AitherGale-95B-PTQ1_0 | 98,5B totales / 7,3B activos | 1M | PTQ1_0 ternaria, 23,844 GiB | Mistral 5 Ecosystem Open-Weight | Experimental, degradado en código/razonamiento |
| AitherGale-95B-MixedV3-Hadamard | 95B (base) | 1M | Walsh-Hadamard H_128 + PTQ2_0/PTQ2_A32/MXFP4, 0 expertos ternarios | Mistral 5 Ecosystem Open-Weight | Requiere `awzeal-core` LB2_BIN |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (ggml-org) | 94,7B / 7,3B activos | 1M | MXFP4 59,90 GB / IQ2_M 37,04 GB | Mistral 5 Ecosystem Open-Weight | Estándar upstream en `llama.cpp` |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B | 1M | 8,81 GiB, 148–179 tok/s en RTX 5090 | No disponible en la información | Recomendado por el autor para coding diario |

## Limitaciones y advertencias

- El autor lo declara explícitamente "Experimental Research Artifact — Not Recommended for Daily Coding or Stock `llama.cpp` / `ocak`".
- Cuantización ternaria RTN sin calibrar ni rotar: RMSE relativo de 44,0–47,5 % por capa MoE enrutada, con degradación de código y razonamiento hacia bucles.
- Riesgo alto de alucinación y de respuestas incoherentes en tareas de razonamiento multi-paso.
- Idiomas soportados no declarados; la model card solo menciona fluidez en inglés del tronco.
- Licencia Mistral 5 Ecosystem Open-Weight: uso local, benchmarks y productos embebidos permitidos; el alojamiento como API Model-as-a-Service independiente requiere licencia comercial de Mistral.
- Requiere el runtime propio `awzeal-core`/`LB2_BIN` para las variantes Hadamard; las métricas de KLD y throughput en decodificación `batch=1` aún no están verificadas.
- El fine-tuning LoRA de audio-visión de etapa 2 está pendiente; la capacidad de audio es solo de etapa 1.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- [AitherGale-95B-PTQ1_0 en Hugging Face](https://huggingface.co/Aitherium/AitherGale-95B-PTQ1_0)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [GGUF upstream: ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF](https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF)
- [AitherGale-95B-MixedV3-Hadamard](https://huggingface.co/Aitherium/AitherGale-95B-MixedV3-Hadamard)
- [AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE](https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE)
- [AitherZeal-35B-Engineer-v1-Mixed](https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed)
- [AitherCore Anima 14B](https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32)
- [AitherCore Anima 8B](https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32)
- [Aither-AudioProj-v3-WhisperSmall](https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall)
- [Aither Model Forge](https://app.aitherium.com/forge/models)
- [Blog de Aitherium sobre consolidación spine y world-model halting](https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/)
- [PR de llama.cpp #35028 (grafo de arquitectura nemochonk)](https://github.com/ggml-org/llama.cpp/pull/35028)
