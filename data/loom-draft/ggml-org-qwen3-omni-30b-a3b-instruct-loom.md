# loom-draft/ggml-org-Qwen3-Omni-30B-A3B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF `ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF` en cuantizacion Q4_K_M. El modelo subyacente es Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal (texto, imagen y audio) de Qwen con arquitectura MoE de 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pensado para inferencia eficiente en hardware modesto.

El paquete esta orientado a ejecutar ese GGUF sin modificar sobre GPUs AMD Strix Halo mediante el runtime ROCm/hrx-system y `loom-serve`, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia radica en que permite servir un modelo MoE multimodal de 30B en un APU de AMD con un rendimiento comparable o superior a llama.cpp ROCm en contextos cortos, aunque con limitaciones importantes: es un runtime en estado de borrador, no expone las capacidades de imagen y audio del modelo original, y no hay evidencia publicada de correccion numerica frente a la referencia.

El repositorio tiene 63 descargas, 0 likes, tamano de 0,0 GB reportado (los pesos se descargan por separado con `loom-fetch`) y licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo Qwen3-Omni; runtime Loom sobre ROCm/hrx-system |
| Parametros totales | 30B (segun nombre del checkpoint: 30B-A3B) |
| Parametros activos | 3B (segun nombre del checkpoint: 30B-A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base soporta mas, no disponible en detalle |
| Tipos de cuantizacion | Q4_K_M (GGUF, unico incluido en el paquete) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-Omni-30B-A3B-Instruct-Q4_K_M.gguf) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-Omni-30B-A3B-Instruct, es un transformer con arquitectura Mixture of Experts: 30.000 millones de parametros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El checkpoint de origen es multimodal (entrada de imagen y audio, salida de texto y audio), pero este paquete Loom solo expone la ruta de texto: la model card indica explicitamente que imagen y audio no estan soportados por Loom aunque el modelo upstream si los tiene.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF, DPO u otras fases de alineamiento. El paquete Loom se genera automaticamente con `loom-port` (sin LLM en el bucle) a partir del GGUF sin modificar; no implica reentrenamiento ni fine-tuning. La innovacion tecnica del paquete es el propio runtime: kernels generados para AMD Strix Halo, espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto en una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion segun el preset.
- Concurrencia limitada a 1 peticion simultanea.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; las etiquetas think del modelo base no estan verificadas en este runtime.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada y salida de audio: no soportada por Loom (el modelo upstream si la soporta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de texto en local sobre un APU AMD Strix Halo: desplegando `loom-serve` con el preset del paquete se obtiene un endpoint compatible con OpenAI para integrar en aplicaciones existentes sin cambiar el cliente.
- Asistente de documentacion con contexto largo: el limite de 40.960 tokens permite pasar manuales o ficheros de codigo extensos como contexto en una sola peticion, con prefill medido de 1.665 tok/s para documentos de 2k tokens y 649 tok/s para 32k.
- Prototipado de agentes en un unico equipo: al ser un MoE 30B-A3B, la decodificacion ronda 76-87 tok/s en contextos cortos y medios, suficiente para bucles de agente de un solo hilo (concurrencia 1).
- Evaluacion comparativa de runtimes: el paquete incluye benchmarks frente a llama.cpp ROCm b1412 sobre el mismo GGUF, util como referencia para decidir entre motores en hardware AMD.
- Generacion de codigo asistida en entornos sin GPU NVIDIA: el modelo base Qwen3 es conocido por su rendimiento en codigo, y este paquete permite ejecutarlo en ROCm; no obstante, la calidad de codigo no esta verificada en este runtime (gate `compare` sin evidencia).
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del checkpoint simplifica el uso comercial, siempre que se asuma el estado de borrador del runtime.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF en AMD DevLab Dispatch Strix Halo a 85 W (mediana de 3 sesiones, medicion del 2026-12-20):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 86,8 | +11 % |
| Decode, contexto 2k | 76,2 | +6 % |
| Decode, contexto 32k | 26,6 | -28 % |
| Prefill, documento 1k | 1.668,9 | -2 % |
| Prefill, documento 2k | 1.665,4 | +3 % |
| Prefill, documento 8k | 1.439,4 | +0 % |
| Prefill, documento 16k | 1.014,2 | -10 % |
| Prefill, documento 32k | 649,3 | -19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los gates de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un MoE 30B-A3B ocupa en torno a 18-19 GB de pesos, mas el pool de memoria fijado por el preset.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), probado en runners AMD DevLab Dispatch a 85 W.
- GPU NVIDIA: no soportada por este paquete (runtime ROCm/hrx-system).
- Cabe en GPU de consumo: si, en APUs Strix Halo; no se documenta soporte en GPUs de consumo NVIDIA.
- Opciones de despliegue: `lemonade pull loom-draft/ggml-org-Qwen3-Omni-30B-A3B-Instruct-loom`, o `loom-fetch` + `loom-serve` de `hrx-loom 0.3.0`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: ver tabla de benchmarks (86,8 tok/s decode corto, 26,6 tok/s a 32k, prefill de 649-1.669 tok/s segun longitud).
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-Omni-30B-A3B-Instruct Q4_K_M via Loom) | 30B totales / 3B activos | 40.960 tokens (preset) | 86,8 tok/s decode corto en Strix Halo 85 W | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF via llama.cpp ROCm b1412 | 30B / 3B | 65.536 configurado (`-c 65536`) | Inferior en decode corto (-11 %), superior a 32k | MIT | Ampliamente disponible |
| Qwen3-Omni-30B-A3B-Instruct original (formato nativo) | 30B / 3B | no disponible | no disponible | MIT | Hugging Face (soporta imagen y audio) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia publicada, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Capacidades multimodales no disponibles: imagen y audio del modelo upstream no estan soportadas por Loom.
- Concurrencia de 1 peticion y limite de salida de 4.096 tokens por defecto.
- Rendimiento degradado en contextos largos: -28 % en decode a 32k y -19 % en prefill a 32k frente a llama.cpp.
- Tool calling y modo de razonamiento no determinados; no asumir su funcionamiento en produccion.
- Idiomas soportados no declarados en la model card.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada para este paquete; son inherentes al modelo base y no estan mitigados por el runtime.
- Licencia MIT permisiva para uso comercial, pero el estado de borrador del runtime desaconseja produccion sin validacion propia.
- Hardware restringido a AMD Strix Halo con ROCm; no hay soporte documentado para NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-Omni-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50558926859
