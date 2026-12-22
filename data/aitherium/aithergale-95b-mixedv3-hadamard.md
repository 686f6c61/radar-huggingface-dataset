# Aitherium/AitherGale-95B-MixedV3-Hadamard

## Resumen

AitherGale-95B-MixedV3-Hadamard es una cuantizacion GGUF de un solo archivo del modelo Mistral 5 Nano (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicado por Aitherium dentro de su familia de modelos locales. El modelo original es un transformer MoE de 94,7B parametros totales con 7,3B activos, 512 expertos enrutados en 29 capas MoE, 1M de tokens de contexto y vision nativa. Esta version comprime los expertos enrutados mediante una combinacion de transformada de Walsh-Hadamard `H_128` y cuantizacion mixta `LB2_BIN` v3, reduciendo el cuerpo a 28,851 GiB (30.978.106.944 bytes) frente a los 59,90 GB del MXFP4 original.

La relevancia de esta ficha radica en que el artefacto esta orientado a hardware de consumo: un unico archivo GGUF que cabe en una RTX 5090 de 32 GB o en una estacion de trabajo con 48-64 GB de memoria unificada, con un proyector de vision Q8_0 de 1,702 GiB y un proyector de audio basado en Whisper-Small de 72,06 MiB. Sin embargo, el propio autor advierte de que el formato `LB2_BIN` tipo 150 y la transformada Hadamard no son compatibles con `llama.cpp` estandar ni con `ocak`: requieren el runtime propietario `awzeal-core` una vez integrado el grafo de arquitectura `nemochonk` (PR `ggml-org/llama.cpp#35028`). No hay resultados de KLD ni de tok/s publicados todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Nano / NemoChonk) con 29 capas MoE, 512 expertos enrutados, Hyper-Connections y parametros SSM |
| Parametros totales | 94,7B (30.887.325.455 parametros en metadatos del Hub) |
| Parametros activos | 7,3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos: `PTQ2_0` (24.307 tensores), `PTQ2_A32` (5.096), `MXFP4` sin perdida (293 expertos calientes). Tronco: `Q8_0` en proyecciones 2D de atencion/GDP/shared/latent, `Q6_K` en `token_embd`/`output`, `F32` en normas, router gates, `hc_*` y parametros SSM |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF (archivo unico de 28,851 GiB, SHA-256 `82376fa5...1275d`) |

Artefactos adicionales: proyector de vision `AitherGale-95B-mmproj-Q8_0.gguf` (1,702 GiB) y proyector de audio `AitherGale-95B-v3-WhisperSmall-AudioProj.audioproj.gguf` (72,06 MiB) junto a `whisper-small-q8_0.gguf` (255,40 MiB).

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de Mistral con 94,7B parametros totales y 7,3B activos, organizado en 29 capas MoE con 512 expertos enrutados. La model card menciona explicitamente parametros SSM, Hyper-Connections (`hc_*`) y proyecciones de atencion/GDP/shared/latent, lo que indica una arquitectura hibrida que combina atencion con componentes de estado recurrente. Incluye vision nativa y, en esta build, un proyector de audio Stage-1 basado en Whisper-Small a 12,5 Hz con `d_llm=3072` y paridad CUDA `1.0000` en `libawzeal_whisper.so`.

La cuantizacion es el elemento tecnico diferenciador. Los expertos enrutados pasan por una transformada de Walsh-Hadamard `H_128` seguida de cuantizacion mixta global con distribucion Zipf (`LB2_BIN` v3, `flags=13`), asignando `PTQ2_0` a la mayoria de expertos, `PTQ2_A32` a un subconjunto y `MXFP4` sin perdida a 293 expertos calientes. El tronco se protege con `Q8_0` en proyecciones 2D, `Q6_K` en embeddings y salida, y `F32` en normas, gates del router y parametros SSM (373 tensores de tronco y 644 preservados). El proceso se ejecuto en una RTX 5070 Laptop con CUDA en 519,83 s usando `deepseek_v4_quantizer.py` con `mixed_v3_hadamard` y `trunk_quant=q8_0`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 1M tokens.
- Vision nativa mediante el proyector `mmproj` Q8_0 (pipeline `image-text-to-text`).
- Audio de entrada en Stage-1 mediante proyector Whisper-Small a 12,5 Hz; el fine-tuning LoRA de AudioVision Stage-2 se indica como trabajo separado.
- Razonamiento y codigo heredados del modelo base Mistral 5 Nano; no hay benchmarks publicados para esta cuantizacion.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible para esta build concreta.
- Capacidades multilingues: no disponibles en los metadatos del Hub.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con 28,851 GiB de cuerpo mas 1,702 GiB de proyector de vision, el modelo cabe en una RTX 5090 de 32 GB y permite procesar imagenes y texto en local sin depender de APIs externas.
- Analisis de documentos largos: la ventana de 1M tokens permite ingerir contratos, informes o bases de codigo completas en una sola pasada, util para resumen y extraccion estructurada.
- Transcripcion y comprension de audio en local: el proyector Whisper-Small de 72,06 MiB habilita entrada de voz en pipelines de dictado o analisis de reuniones, siempre que se use el runtime `awzeal-core` con `libawzeal_whisper.so`.
- Investigacion sobre cuantizacion extrema: el esquema Hadamard `H_128` + `LB2_BIN` v3 con expertos mixtos `PTQ2_0`/`PTQ2_A32`/`MXFP4` sirve como caso de estudio reproducible (SHA-256 verificables, `SHA256SUMS.txt`) para evaluar perdida de calidad en MoE de gran escala.
- Prototipado de agentes con vision: en entornos donde se controle el runtime, el modelo puede recibir capturas de pantalla o imagenes y generar acciones, aunque el soporte de tool calling no esta verificado en esta build.
- Evaluacion comparativa de builds: al ser una version de mayor precision que `AitherGale-95B-PTQ1_0` (cero expertos ternarios), es adecuada como referencia para medir el impacto de la cuantizacion ternaria frente a la de 2 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de KLD y de tok/s en decodificacion `batch=1` estan pendientes de la integracion del PR `ggml-org/llama.cpp#35028` en el runtime `awzeal-core`. Tampoco se publican cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada: 28,851 GiB para el cuerpo GGUF, mas 1,702 GiB del proyector de vision y 72,06 MiB del proyector de audio (mas 255,40 MiB de `whisper-small-q8_0.gguf`). Total aproximado de 30,9 GiB en el caso multimodal completo.
- GPU objetivo declarada: una RTX 5090 de 32 GB o una estacion de trabajo con 48-64 GB de memoria unificada.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB sin descargar componentes a RAM del sistema.
- El autor indica que esta build es 6,06 GB mas pequena que el `IQ2_M` upstream de 37,04 GB.
- Opciones de despliegue: no es compatible con `llama.cpp` estandar ni con `ocak`; requiere `awzeal-core` con el grafo `nemochonk` (PR `ggml-org/llama.cpp#35028`) y el runtime `LB2_BIN` tipo 150 con Walsh-Hadamard `H_128`. Para `llama.cpp` estandar se recomienda el GGUF upstream `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` en `MXFP4` o `IQ2_M`.
- Latencia y throughput: no disponibles; las cifras de tok/s estan pendientes de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherGale-95B-MixedV3-Hadamard | 94,7B totales / 7,3B activos | 1M | GGUF `LB2_BIN` + Hadamard, 28,851 GiB | Mistral 5 Ecosystem Open-Weight | Solo con runtime `awzeal-core` |
| AitherGale-95B-PTQ1_0 | 94,7B / 7,3B | 1M | GGUF ternario `PTQ1_0` | Mistral 5 Ecosystem Open-Weight | Runtime `awzeal-core`; sustituido por esta build |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (upstream) | 94,7B / 7,3B | 1M | GGUF `MXFP4` (59,90 GB) o `IQ2_M` (37,04 GB) | Mistral 5 Ecosystem Open-Weight | `llama.cpp` estandar |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B | 1M | 8,81 GiB en GPU | Licencia Aitherium (no detallada) | Runtime Aitherium; 148-179 tok/s en RTX 5090 |

## Limitaciones y advertencias

- Incompatibilidad de runtime: el formato `LB2_BIN` tipo 150 y la transformada Hadamard `H_128` no funcionan en `llama.cpp` estandar ni en `ocak`; sin `awzeal-core` actualizado el modelo no es ejecutable.
- Ausencia de verificacion en vivo: no hay recibos de KLD ni de tok/s publicados; la propia model card califica el estado como "Runtime Preview".
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License permite uso local, benchmarks y productos embebidos, pero el alojamiento como Model-as-a-Service independiente requiere licencia comercial de Mistral.
- Idiomas soportados no declarados en el Hub; no se puede garantizar cobertura multilingue mas alla del modelo base.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para esta cuantizacion; la compresion agresiva de expertos a 2 bits puede degradar la fidelidad respecto al modelo original, especialmente en tareas de razonamiento y codigo.
- El proyector de audio es Stage-1 y el fine-tuning LoRA de AudioVision Stage-2 esta pendiente, por lo que la calidad audio-texto no esta validada de extremo a extremo.
- El autor recomienda modelos alternativos verificados en vivo (`AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE`, `AitherCore Anima 14B`, `AitherApex-552B-1214-MixedV3-Hadamard`) si se necesita un despliegue inmediato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherGale-95B-MixedV3-Hadamard
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF upstream: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Build ternaria sustituida: https://huggingface.co/Aitherium/AitherGale-95B-PTQ1_0
- Runtime `awzeal-core`: https://github.com/Aitherium/awzeal-core
- PR de arquitectura `nemochonk` en `llama.cpp`: https://github.com/ggml-org/llama.cpp/pull/35028
- Alternativa verificada 35B: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Alternativa verificada 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Alternativa frontier 552B: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Proyector de audio: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- Blog tecnico de Aitherium: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
