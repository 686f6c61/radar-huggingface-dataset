# igorls/Qwen4-35B-A3B-ninfer

## Resumen

Qwen4-35B-A3B-ninfer es un conjunto de artefactos preconvertidos en formato `.ninfer` v3 del modelo `Qwen/Qwen4-35B-A3B`, publicados por el usuario igorls. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo base de Qwen a un formato propietario optimizado para el motor de inferencia `igorls/ninfer`, apuntando específicamente a GPUs NVIDIA Blackwell con arquitectura `sm_120a` (RTX PRO 6000 Blackwell de 96 GB y GeForce RTX 5090 de 32 GB).

El modelo base es un LM MoE de 35B de parámetros totales, con componentes adicionales: 20B de PLE (Per-Layer Embeddings), 2B de MTP (Multi-Token Prediction) y un encoder de visión de 27 capas. El paquete cubre texto, visión y MTP. La arquitectura interna descrita incluye 40 capas (30 GDN + 10 QSA), 256 expertos con top-8, dimensión oculta 2048 y contexto nativo de 1M de tokens mediante QSA (atención de estado lineal combinada).

Su relevancia es acotada pero concreta: ofrece una ruta de despliegue cuantizada (FP8 y NVFP4) con pesos listos para ejecutar en hardware Blackwell, incluyendo decodificación especulativa vía MTP y una tabla PLE en formato NF4. El repositorio ocupa 85,8 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (30 capas GDN + 10 capas QSA), con encoder de visión de 27 capas y componente MTP |
| Parametros totales | 35B (MoE) + 20B PLE + 2B MTP |
| Parametros activos | top-8 de 256 expertos (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1M tokens nativo (QSA) |
| Tipos de cuantizacion | FP8 (`fp8_e4m3fn_block128x128_bf16` en expertos, `fp8_e4m3fn_row_fp32` en mixers) y NVFP4 (expertos `nvfp4`, mixers FP8); tabla PLE en `nf4_g16_e4m3fn` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (propietario del motor ninfer); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mezcla de capas de estado lineal (GDN, 30 capas) y capas de atención QSA (10 capas), lo que permite un contexto nativo de 1M tokens con coste de atención reducido en la mayor parte de la profundidad. La dimensión oculta es H=2048, con 256 expertos y enrutamiento top-8. Incorpora además un componente PLE (Per-Layer Embeddings) de 20B con `ple_layer_ids=[1]` y `ple_conv_dilation=3`, y un cabezal MTP de 2B para decodificación especulativa. El encoder de visión tiene 27 capas y el protocolo de chat es `encoding_qwen4`.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. La contribución de este repositorio no es el entrenamiento, sino la conversión de pesos a dos variantes cuantizadas (FP8 y NVFP4) con metadatos de despliegue para Blackwell, incluyendo la cuantización de la tabla PLE a NF4 y la separación de componentes texto, visión y MTP en un único artefacto.

## Capacidades

- Generación de texto y razonamiento sobre contextos de hasta 1M tokens gracias a QSA.
- Procesamiento de visión: el artefacto incluye el encoder de 27 capas, por lo que soporta entrada de imágenes.
- Decodificación especulativa mediante MTP (Multi-Token Prediction), con `--spec mtp --draft-tokens 2`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo thinking: no disponible en la información proporcionada.
- Ejecución con KV cache en FP8 y estado lineal en FP32 (`linear_state=fp32`).

## Casos de uso

- Despliegue de inferencia de largo contexto en RTX PRO 6000 Blackwell: con 48 GiB de capacidad de KV cache en la variante FP8 (~1,87M tokens) o 61,1 GiB en NVFP4 (~2,38M tokens), el modelo puede mantener sesiones de documento completo o repositorios de código en memoria sin truncar.
- Procesamiento de documentos con visión: al incluir el encoder de 27 capas, se puede usar para extracción de información de PDFs escaneados, facturas o capturas, combinando imagen y texto en una sola pasada.
- Servicio de chat de baja latencia en una sola GPU: la variante NVFP4 con MTP alcanza 292,8 tok/s en decodificación de un solo stream, adecuada para asistentes interactivos con un usuario concurrente por GPU.
- Evaluación de modelos Qwen4 en hardware consumer de gama alta: la variante NVFP4 cabe en una RTX 5090 (32 GB) usando Disk PLE (~21 GiB de pesos residentes), lo que permite probar el modelo base en estaciones de trabajo sin GPU de datacenter.
- Generación de código con contexto de repositorio: el contexto de 1M tokens y el rendimiento medido en el corpus "NInfer Code" (PPL 1,66) sugieren utilidad para autocompletado y revisión sobre bases de código extensas.
- Benchmarking y validación de cuantización: los artefactos permiten comparar FP8 frente a NVFP4 con la misma herramienta `ninfer-perplexity`, útil para decidir el compromiso entre huella de memoria y calidad (diferencia de PPL de 0,0592 entre ambas variantes).
- Investigación sobre decodificación especulativa: el par MTP con `--draft-tokens 2` y una tasa de aceptación del 59,7% sirve como banco de pruebas para estudiar el equilibrio entre velocidad y calidad en MoE.

## Benchmarks y rendimiento

Resultados de perplejidad medidos con `ninfer-perplexity` sobre un corpus de 261.161 tokens (ventana/stride 4096/2048, KV FP8):

| Artefacto | Chino ref. | Inglés largo | Inglés ref. | Código NInfer | PPL global | NLL global |
|---|---:|---:|---:|---:|---:|---:|
| FP8 (`pro6000_fp8`) | 5,7522 | 7,8494 | 6,5337 | 1,6616 | 4,7150 | 1,5508 |
| NVFP4 (`pro6000_nvfp4`) | 5,8217 | 7,9680 | 6,6518 | 1,6698 | 4,7742 | 1,5632 (+0,0125) |

Rendimiento de decodificación en RTX PRO 6000 Blackwell 96 GB (CUDA 13.2, single stream, PLE residente en dispositivo, KV FP8, antes de optimizaciones Wave-3):

| Configuración | Throughput | Capacidad KV cache |
|---|---:|---:|
| FP8 (`--spec none`) | 212,7 tok/s | 48,0 GiB (~1,87M tokens) |
| NVFP4 (`--spec none`) | 226,0 tok/s | 61,1 GiB (~2,38M tokens) |
| NVFP4 (`--spec mtp --draft-tokens 2`) | 292,8 tok/s (59,7% accept, 2,19 tok/round) | 60,4 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: variante FP8 con pesos residentes de 45,0 GiB (45,8 GiB con MTP); variante NVFP4 con 31,8 GiB residentes (32,4 GiB con MTP, ~21 GiB con Disk PLE).
- Tamaño en disco: 47 GiB (FP8) y 33,5 GiB (NVFP4), con ficheros partidos (`.part-0001`).
- GPU objetivo: NVIDIA RTX PRO 6000 Blackwell (96 GB) para ambas variantes; NVIDIA GeForce RTX 5090 (32 GB) solo para NVFP4 con Disk PLE.
- No cabe en GPUs consumer de 24 GB ni en arquitecturas anteriores a Blackwell (`sm_120a` es requisito).
- Despliegue: exclusivamente mediante el motor `igorls/ninfer` (binario `./ninfer`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 212,7 tok/s (FP8) y 226,0 tok/s (NVFP4) sin especulación; 292,8 tok/s con MTP en NVFP4, medidos en RTX PRO 6000.
- Requiere CUDA 13.2 para las mediciones reportadas; `kv-dtype fp8` y `linear_state fp32`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ninfer (este) | 35B MoE + 20B PLE + 2B MTP | 1M | Apache 2.0 | `.ninfer` v3, motor ninfer, solo Blackwell | Cuantizado FP8/NVFP4, MTP especulativo |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE + 20B PLE + 2B MTP | 1M | Apache 2.0 | safetensors (presumiblemente) | Pesos originales sin cuantizar; datos de despliegue no disponibles |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- El formato `.ninfer` es propietario y solo lo lee el motor `igorls/ninfer`; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware Blackwell (`sm_120a`); no funciona en Ampere, Ada ni Hopper.
- La variante FP8 no cabe en RTX 5090 (32 GB); solo la NVFP4 con Disk PLE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- Los benchmarks de perplejidad y velocidad son mediciones del autor, en un único hardware y con un corpus concreto; no son comparables directamente con evaluaciones estándar.
- No hay información sobre sesgos, tasa de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo Qwen original.
- El rendimiento reportado es "early bring-up", previo a optimizaciones Wave-3, por lo que las cifras pueden cambiar con versiones posteriores del motor.
- No se declaran idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas distintos del chino e inglés evaluados en perplejidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/igorls/Qwen4-35B-A3B-ninfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia ninfer: https://github.com/igorls/ninfer
