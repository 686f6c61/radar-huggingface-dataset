# loom-draft/borisbat-dasllama-formats-loom

## Resumen

`loom-draft/borisbat-dasllama-formats-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `borisbat/dasllama-formats`, que segun la model card corresponde a `Qwen3.5-4B/Qwen3.5-4B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al ecosistema Loom sobre ROCm/hrx-system.

El interes practico no esta en el modelo en si, sino en el runtime: es un paquete de inferencia para GPUs AMD (en concreto Strix Halo) que busca competir con llama.cpp ROCm en velocidad de prefill y decode, con una API compatible con OpenAI. La model card reporta mejoras de hasta +63 % en prefill de documentos de 1k tokens y mejoras marginales (+1 % a +5 %) en decode frente al mejor backend de llama.cpp.

Es, sin embargo, un artefacto en estado de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que las pruebas de correctitud (kernel_tests, golden, compare, kl) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint base es un GGUF de Qwen3.5-4B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre del checkpoint sugiere 4B, sin confirmacion explicita) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp se ejecuta con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento: la model card del paquete Loom no describe capas, atencion, datos de preentrenamiento, tokens vistos ni si hubo RLHF o DPO. El unico dato estructural es que el checkpoint subyacente es un GGUF cuantizado en Q4_K_M identificado como `Qwen3.5-4B/Qwen3.5-4B-Q4_K_M.gguf`, y que no incluye cabeza MTP (multi-token prediction), lo que impide usar decodificacion especulativa con el.

La innovacion tecnica del paquete es de runtime, no de modelo: `loom-port` genera kernels y programas `.loom` a partir del GGUF para el stack ROCm/hrx-system, con opciones como espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete expone un servidor con API estilo OpenAI (`/v1/chat/completions`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion segun el preset.
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no determinado.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en GPU AMD: el paquete se levanta con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, adecuado para prototipos de asistentes conversacionales en equipos con Strix Halo sin depender de CUDA.
- Procesamiento de documentos largos: el prefill de 2.864,8 tok/s en documentos de 1k y 2.906,7 tok/s en 2k permite resumir o extraer informacion de documentos de varios miles de tokens con baja latencia inicial, dentro del limite de 40.960 tokens.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) para medir Loom frente a llama.cpp ROCm en decode y prefill.
- Inferencia en un solo flujo con contexto amplio: con 50,4 tok/s de decode a 32k de contexto, es viable para tareas de preguntas y respuestas sobre contexto extenso en una unica sesion.
- Integracion en pipelines de desarrollo con Lemonade: el comando `lemonade pull loom-draft/borisbat-dasllama-formats-loom` permite incorporar el modelo a un entorno de servidor local gestionado, una vez que la version de `hrx-loom` incluya la revision necesaria.
- Escenarios de investigacion sobre kernels generados: los programas `.loom` generados por `loom-port` permiten estudiar la generacion automatica de kernels para ROCm y su fidelidad numerica frente a referencias de llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 70,0 | +5 % |
| Decode, contexto 2k | 67,1 | +2 % |
| Decode, contexto 32k | 50,4 | +1 % |
| Prefill, documento 1k | 2864,8 | +63 % |
| Prefill, documento 2k | 2906,7 | +56 % |
| Prefill, documento 8k | 2650,1 | +41 % |
| Prefill, documento 16k | 2059,8 | +19 % |
| Prefill, documento 32k | 1404,3 | -7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las pruebas de correctitud del runtime (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 4B en Q4_K_M ocupa del orden de 2-3 GB de pesos, mas overhead de contexto y pool de memoria, pero la informacion proporcionada no da cifras.
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, por ejemplo X2-LA03-S01-D01), con ROCm/hrx-system.
- GPU consumer: no hay datos para RTX 4090 ni otras; el paquete esta construido para el backend AMD Loom, no para CUDA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `85a695125d` de `loom-port`) y Lemonade; llama.cpp ROCm se usa como referencia comparativa.
- Latencia y throughput: 70,0 tok/s de decode en prompt corto y hasta 2.906,7 tok/s de prefill en 2k, segun la tabla anterior.
- Nota de compatibilidad: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo / runtime | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| borisbat-dasllama-formats-loom (Loom, Q4_K_M) | no disponible (checkpoint Qwen3.5-4B) | 40.960 tokens en preset Loom | 70,0 tok/s decode corto; 2.864,8 tok/s prefill 1k (Strix Halo, 85 W) | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | no disponible | 65.536 tokens (`-c 65536`) | Referencia base: Loom le saca +1 % a +5 % en decode y hasta +63 % en prefill 1k; -7 % en prefill 32k | MIT (paquete) | Publico y estable |
| Mismo GGUF en llama.cpp Vulkan | no disponible | no disponible | Usado como segundo backend en el calculo del margen | MIT (paquete) | Publico y estable |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros modelos de 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin datos de calidad del modelo: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares, ni informacion sobre sesgos o tasa de alucinacion.
- Contexto limitado a 40.960 tokens por peticion en el preset, por debajo de los 65.536 con los que se ejecuta llama.cpp en la comparativa.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Decodificacion especulativa no disponible: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Tool calling, razonamiento, audio y muestreo figuran como "no determinado", lo que impide asumir su funcionamiento en produccion.
- Rendimiento dependiente del hardware: las cifras son de Strix Halo a 85 W con espera activa en GPU, que consume CPU mientras hay trabajo en vuelo; en otros entornos no se garantizan.
- Licencia MIT del paquete, pero la licencia y condiciones del checkpoint base deben verificarse en `borisbat/dasllama-formats` antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/borisbat-dasllama-formats-loom
- Checkpoint base: https://huggingface.co/borisbat/dasllama-formats
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50542830295
