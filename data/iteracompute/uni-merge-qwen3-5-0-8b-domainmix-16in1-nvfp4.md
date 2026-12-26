# IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-NVFP4

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-NVFP4 es una cuantizacion NVFP4 (W4A16, formato `compressed-tensors`) del modelo multimodal Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, desarrollado por IteraCompute sobre el modelo base de inclusionAI, que a su vez parte de Qwen/Qwen3.5-0.8B. El modelo original fusiona 16 especialistas de dominio (OCR, GUI, programacion, matematicas, razonamiento, clinico, comercio electronico, embodied y multilingue) en una unica arquitectura `Qwen3_5ForConditionalGeneration` de 24 capas hibridas (DeltaNet + atencion completa), con `hidden_size=1024`, `intermediate_size=3584` y un vocabulario de 248.320 entradas con embeddings atados.

El problema que resuelve esta variante es la huella de memoria: reduce los pesos en precision completa de 1,63 GiB a 0,96 GiB (-40,9 %), lo que permite desplegar un modelo multimodal en GPUs de borde o portatiles con 2-4 GB de VRAM, manteniendo en BF16 nativo el codificador de vision (12 bloques), las 15 tensores de decodificacion especulativa (MTP), las 18 puertas delta de DeltaNet y los embeddings.

Es relevante ahora porque combina tres tendencias simultaneas: fusion de modelos (model merging) para consolidar dominios sin ensamblado en tiempo de inferencia, cuantizacion de 4 bits con escalas de dos niveles compatible con el kernel Marlin de vLLM en Ampere, Ada, Hopper y Blackwell, y despliegue multimodal en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet (RNN con gates) y atencion completa; 24 capas; `Qwen3_5ForConditionalGeneration` con codificador ViT de 12 bloques y cabezal MTP |
| Parametros totales | Etiquetado como 0.8B (nombre del modelo); recuento exacto de parametros no disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM; longitud maxima nativa no disponible |
| Tipos de cuantizacion | NVFP4 (`E2M1`, grupo 16, escala de bloque FP8 `E4M3` y escala global FP32, W4A16); codificador visual, MTP, compuertas DeltaNet, embeddings y normas en BF16 |
| Idiomas soportados | en, zh, fr, th y multilingue (segun metadatos) |
| Licencia | Apache 2.0 (heredada del upstream) |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`), 1 shard de 0,96 GiB |

## Arquitectura y entrenamiento

El modelo base combina 24 capas de las que parte son DeltaNet (recurrentes con compuertas) y parte atencion completa, con `hidden_size=1024`, `intermediate_size=3584` y 248.320 embeddings atados. Incluye un codificador de vision `model.visual.*` de 12 bloques ViT con su merger, y 15 tensores `mtp.*` para decodificacion especulativa. La fusion 16-in-1 se documenta en arXiv:2612.38977 y agrega especialistas de OCR, GUI, codigo, matematicas, razonamiento, dominio clinico, e-commerce, embodied y multilingue.

La cuantizacion de IteraCompute aplica NVFP4 a 150 matrices lineales del decodificador (0,26 GiB empaquetados) y protege en BF16 el resto: 0,70 GiB que cubren el codificador visual y su merger, todos los tensores MTP, 18 puertas de estado/convolucion de DeltaNet (`A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`) y las normas. Las proyecciones hermanas (gate/up, q/k/v, in_proj_qkv/in_proj_z) comparten tensores `weight_global_scale` para ejecucion Marlin FP4 sin avisos. La reconstruccion de pesos medida da una SQNR media de 20,475 dB (minimo 20,44 dB, RMSE equivalente 9,47 %) sobre 788 tensores de salida frente a la revision `84cb468f` del upstream. No se documentan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto con modo conversacional y entrada multimodal imagen-texto (`image-text-to-text`).
- Procesamiento de imagenes mediante el codificador viT de 12 bloques, orientado a tareas de OCR y analisis de capturas de interfaz (GUI).
- Razonamiento y matematicas mejorados por la fusion de los especialistas originales.
- Generacion de codigo y asistencia de programacion.
- Decodificacion especulativa via 15 tensores MTP para acelerar la generacion.
- Razonamiento en contexto largo soportado por las 18 compuertas de estado recurrente de DeltaNet (hasta 32K tokens en la configuracion vLLM de referencia).
- Capacidades multilingues: ingles, chino, frances y tailandes.
- Soporte de tool calling / function calling: no disponible en la documentacion consultada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la documentacion consultada.

## Casos de uso

- OCR y extraccion de datos en dispositivos de borde: ejecucion local del codificador visual para digitalizar documentos o tickets en un portatil con GPU de 4 GB, evitando llamadas a la nube.
- Asistente GUI para automatizacion de escritorio: interpretacion de capturas de pantalla y generacion de instrucciones sobre interfaces, aprovechando el dominio GUI fusionado y la baja huella de memoria.
- Atencion en punto de venta o quiosco (e-commerce): procesamiento de consultas de producto con imagenes en tiempo real en hardware compacto.
- Revision clinica preliminar offline: clasificacion y resumen de informes con imagenes en equipos con gran restriccion de recursos, dado el dominio clinico incluido en la fusion.
- Generacion asistida de codigo en entornos locales: autocompletado y explicacion de fragmentos en IDE con GPUs consumer, gracias a la cuantizacion W4A16 (debe validarse la calidad real).
- Analisis documentos multilingues: consultas en ingles, chino, frances y tailandes sobre imagenes de documentos dentro de equipos de borde.
- Investigacion de fusion de modelos: evaluacion como punto de partida para experimentos con merge domains y cuantizacion FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de pesos: 0,96 GiB (1,03 GB) en NVFP4; 1,63 GiB (1,75 GB) en BF16 original.
- VRAM estimada para inferencia: aproximadamente 2-4 GB de VRAM total considerando pesos en BF16 protegidos (0,70 GiB) mas decodificador en FP4, caché KV y activaciones, segun el autor.
- GPUs objetivo: GPUs de borde RTX, Jetson y portatiles con 2-4 GB de VRAM. Compatibilidad de kernel Marlin para Ampere, Ada, Hopper y Blackwell.
- No se especifica soporte para RTX 4090, A100 o H100 en la documentacion; funcionaria en estas GPUs pero estan sobredimensionadas para esta variante.
- Motores de despliegue recomendados: vLLM >= 0.8.5 con `transformers >= 4.51.0` y `compressed-tensors` (dtype `bfloat16`, `--max-model-len 32768`, `--gpu-memory-utilization 0.90`). Compatibilidad con llama.cpp u Ollama no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-NVFP4 (este) | 0.8B etiquetados | 32768 en ejemplo vLLM | NVFP4 W4A16, 0.96 GiB | Apache 2.0 | Multimodal, fusion 16-in-1, MTP |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (BF16 upstream) | 0.8B etiquetados | no disponible | BF16, 1.63 GiB | Apache 2.0 | Referencia sin cuantizar |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-MXFP4 | 0.8B etiquetados | no disponible | OCP MXFP4 | Apache 2.0 | Variante MXFP4 del mismo modelo |
| Qwen/Qwen3.5-0.8B | 0.8B etiquetados | no disponible | BF16 | no disponible | Modelo base sin fusion ni cuantizacion FP4 |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce error de reconstruccion medido en 20,475 dB SQNR (RMSE 9,47 %); debe evaluarse la degradacion real de calidad en tareas sensibles como OCR o razonamiento.
- Riesgo de alucinacion inherente a modelos de 0.8B, no cuantificado en la documentacion.
- El modelo es una fusion de 16 dominios; la calidad puede variar segun dominio y puede presentar interferencias entre especialistas.
- Cobertura linguistica limitada a en, zh, fr y th; no se documenta soporte de espanol.
- No se documenta soporte verificado de tool calling ni de flujos de agente multi-paso.
- No se documentan datos de entrenamiento ni filtros de sesgo; plausible presencia de sesgos de los modelos fuente.
- El formato NVFP4 W4A16 requiere kernels compatibles (vLLM con Marlin en Ampere o superior); no se garantiza ejecucion en Apple Silicon ni en CPUs.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones propias del upstream Qwen y del corpus fusionado no estan detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-NVFP4
- Modelo upstream (inclusionAI): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante MXFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-MXFP4
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Coleccion de modelos FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/43_colab_uni_merge_qwen3_5_0_8b_domainmix_16in1_nvfp4_mxfp4.ipynb
- Articulo referenciado: arXiv:2612.38977
