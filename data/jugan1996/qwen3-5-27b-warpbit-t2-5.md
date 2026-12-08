# Jugan1996/Qwen3.5-27B-WarpBit-T2.5

## Resumen

Qwen3.5-27B-WarpBit-T2.5 es un checkpoint cuantizado del modelo Qwen/Qwen3.5-27B, publicado por el usuario Jugan1996 utilizando la herramienta WarpBit de Lishu-Technologies. Su proposito es comprimir un modelo de 27B parametros (50,1 GiB en BF16) hasta 8,28 GiB de VRAM residente en GPU mediante una cuantizacion heterogenea de 2,5 bits basada en trellis de desplazamiento de bits, permitiendo su ejecucion en una unica GPU consumer de 12 GB como la RTX 3060.

La relevancia del checkpoint reside en que, segun la model card, el modelo cuantizado supera en perplejidad y precision Top-1 al Qwen3.5-9B sin cuantizar en BF16, manteniendo una velocidad de decodificacion de 24,5 tok/s con batch size 1. Esto lo situa como una alternativa practica para desplegar modelos de mayor capacidad en hardware de gama media.

La arquitectura subyacente es la del Qwen3.5-27B original (no detallada en la informacion disponible), sobre la que se aplica una compresion en tres niveles: embeddings en RAM host mapeada, 64 capas decodificadoras en trellis de 2,5 bits y lm_head en 4,125 bits. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3.5-27B; detalles no disponibles) |
| Parametros totales | 26,9B (segun desglose de la model card) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 4096 tokens en la configuracion de ejemplo (max-model-len); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 2,5-bit trellis (256 estados, L=13) en capas decodificadoras; 4,125-bit en embeddings y lm_head |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint propietario WarpBit para vLLM (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El checkpoint no entrena el modelo desde cero: parte de Qwen/Qwen3.5-27B y aplica una compresion heterogenea en tres niveles. Las 64 capas decodificadoras (24,35B parametros) se almacenan en un formato trellis de 2,5 bits con 256 estados (L=13) denominado Irwin-Hall Bitshift Trellis, combinado con Block-LDLQ, alcanzando 2,625 bits por peso y ocupando 7,44 GiB de VRAM. Los embeddings (1,27B) se mantienen en 4,125 bits en RAM host mapeada mediante cudaHostAllocMapped, sin consumo de VRAM. El lm_head (1,27B) usa WarpBit H4-G128-GPTQ a 4,125 bits y ocupa 0,61 GiB. Norms, Conv1d y Rotary se mantienen en FP16/FP32.

La innovacion tecnica principal es el uso de kernels CUDA personalizados con doble pipeline: LSU (62,5%) e INT32 ALU (37,5%), con un ancho de banda efectivo de 243-258 GB/s. El sistema requiere compilar los kernels con `warpbit build` y sirve el modelo a traves de una API compatible con OpenAI sobre vLLM. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3.5-27B base (no detalladas en la informacion disponible).
- Generacion de codigo y matematicas: presumiblemente soportadas por el modelo base, aunque no se documentan explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Inferencia eficiente en VRAM reducida: capacidad destacada del checkpoint, con 24,5 tok/s en RTX 3060 12 GB.

## Casos de uso

- Despliegue de un modelo de 27B en GPU consumer: permite ejecutar un modelo de gran tamano en una RTX 3060 de 12 GB, algo inviable con el BF16 original (50,1 GiB), usando vLLM con `--max-model-len 4096` y `--max-num-seqs 1`.
- Prototipado e investigacion en hardware limitado: investigadores sin acceso a GPUs de 80 GB pueden evaluar el comportamiento de un modelo de 27B en tareas de generacion tecnica y ficcion, con una perdida de perplejidad de 1,4987 frente a 1,3775 del BF16.
- Servicio de inferencia de baja concurrencia: la configuracion recomendada (`--max-num-seqs 1`) lo hace adecuado para asistentes personales o demos interactivas donde la latencia por peticion prima sobre el throughput agregado.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion 2,5-bit frente a GGUF Q4_K_M en terminos de NLL y Top-1.
- Generacion de texto en entornos con restricciones de memoria: al liberar 2,48 GiB para KV cache, permite conversaciones de varios turnos dentro de la ventana de 4096 tokens.
- Experimentacion con kernels CUDA personalizados: util para desarrolladores que quieran validar el stack WarpBit en sus propias GPUs (sm_80, sm_86, sm_89, sm_90).

## Benchmarks y rendimiento

Evaluado en un panel congelado de 8.192 tokens de contenido tecnico y de ficcion, en una RTX 3060 12 GB con vLLM 0.34.0 y CUDA Graph completo:

| Modelo y formato | VRAM residente | Cabe en 12 GB | Velocidad (B=1) | Tech NLL (↓) | Tech Top-1 (↑) |
|---|---|---|---|---|---|
| Qwen3.5-27B BF16 | 50,1 GiB | No (requiere 80 GB) | — | 1,3775 | 67,48% |
| Qwen3.5-27B-WarpBit-T2.5 | 8,28 GiB | Si (+2,48 GiB KV) | 24,5 tok/s | 1,4987 | 65,11% |
| Qwen3.5-9B BF16 | 19,31 GB | No | — | 1,5563 | 64,58% |
| Qwen3.5-9B GGUF Q4_K_M | 5,78 GB | Si | — | 1,5740 | 64,36% |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,28 GiB de VRAM residente en GPU, mas 2,48 GiB libres para KV cache en una GPU de 12 GB.
- GPU recomendadas: NVIDIA con compute capability sm_80, sm_86, sm_89 o sm_90 (A100, RTX 3090, RTX 4090, H100, RTX 3060).
- Cabe en GPU consumer: si, en RTX 3060 12 GB y superiores.
- Opciones de despliegue: vLLM >= 0.30 con el stack WarpBit (comando `warpbit serve`); no compatible con llama.cpp, Ollama ni TGI segun la informacion disponible.
- Requisitos de software: Linux o WSL2, CUDA Toolkit (nvcc), PyTorch >= 2.3, compilacion de kernels con `warpbit build`.
- Latencia y throughput: 24,5 tok/s en decodificacion con batch size 1 en RTX 3060; ancho de banda efectivo de 243-258 GB/s.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | Contexto | Tech NLL | Tech Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.5-27B-WarpBit-T2.5 | 26,9B | 8,28 GiB | 4096 (config. ejemplo) | 1,4987 | 65,11% | Apache-2.0 | Hugging Face |
| Qwen3.5-27B BF16 | 27B | 50,1 GiB | No disponible | 1,3775 | 67,48% | No disponible | Hugging Face |
| Qwen3.5-9B BF16 | 9B | 19,31 GB | No disponible | 1,5563 | 64,58% | No disponible | Hugging Face |
| Qwen3.5-9B GGUF Q4_K_M | 9B | 5,78 GB | No disponible | 1,5740 | 64,36% | No disponible | Hugging Face |

## Limitaciones y advertencias

- Perdida de calidad respecto al BF16: el NLL tecnico sube de 1,3775 a 1,4987 y el Top-1 baja de 67,48% a 65,11%, por lo que no es equivalente al modelo original.
- Dependencia de un stack propietario: requiere compilar kernels CUDA de WarpBit y usar su comando `warpbit serve`; no funciona con herramientas estandar como llama.cpp, Ollama o TGI.
- Restricciones de despliegue: la configuracion recomendada limita a `--max-num-seqs 1` y `--max-model-len 4096`, lo que reduce el throughput y el contexto util frente al modelo base.
- Compatibilidad de hardware limitada: solo GPUs NVIDIA con sm_80, sm_86, sm_89 o sm_90; no soporta GPUs mas antiguas ni aceleradores no NVIDIA.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; se desconoce el comportamiento multilingue del checkpoint cuantizado.
- Licencia: Apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-27B y del stack WarpBit (Apache-2.0 segun la model card).
- Madurez: checkpoint con 0 descargas y 0 likes en el momento de la consulta, publicado el 2026-12-08; sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-27B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
