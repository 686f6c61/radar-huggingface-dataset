# loom-draft/Qwen-Qwen3-1.7B-loom

## Resumen

`loom-draft/Qwen-Qwen3-1.7B-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-1.7B-GGUF` en cuantizacion Q8_0. Lo publica el usuario `loom-draft` y se produce con la herramienta `loom-port`, un generador que traduce el grafo del modelo a programas ejecutables sobre el runtime ROCm/hrx-system, sin intervencion de un LLM en el bucle.

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3 de Alibaba, con soporte de razonamiento en modo think y una ventana de contexto configurada aqui en 40.960 tokens por peticion. La relevancia de este repositorio no esta en el modelo en si, sino en el formato: es una prueba de concepto de despliegue de LLMs sobre GPUs AMD Strix Halo mediante el stack Loom, con mediciones comparativas frente a llama.cpp ROCm.

El paquete se publica bajo licencia MIT y esta marcado explicitamente como runtime en borrador: requiere una compilacion concreta de `loom-serve` desde el commit `c78994a957` de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), segun el modelo base Qwen3-1.7B |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF de origen); el paquete Loom se genera a partir de `Qwen3-1.7B-Q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json` (paquete Loom) generados desde GGUF Q8_0 |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Decodificacion especulativa | no aplica (sin cabezal MTP en el GGUF ni drafter publicado) |
| Entrada de imagen / audio | no aplica |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3. Este repositorio no contiene un fine-tuning: es una recompilacion del checkpoint GGUF original (`Qwen3-1.7B-Q8_0.gguf`) a un formato de ejecucion propio de Loom, con kernels generados y un preset de inferencia. Por tanto, no hay datos de entrenamiento, dataset, ni fases de RLHF/DPO atribuibles a este paquete; cualquier informacion de entrenamiento corresponde al modelo Qwen3-1.7B original y no se detalla en la informacion disponible.

La innovacion tecnica relevante es el propio pipeline de Loom: `loom-port` (commit `c78994a957`) genera los programas `.loom` contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El preset incluye ajustes como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa activa en las mediciones.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento en modo think heredado de Qwen3: la model card marca la capacidad de reasoning/thinking como "not determined" en este paquete.
- Tool calling / function calling: marcado como "not determined" en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ventana de contexto de 40.960 tokens por peticion, con prefill medido hasta 32k tokens.
- Inferencia con un solo stream concurrente (1 peticion a la vez).
- Sin soporte de vision, audio ni decodificacion especulativa.

## Casos de uso

- Evaluacion de rendimiento de LLMs en GPUs AMD Strix Halo: el paquete incluye mediciones de decode y prefill frente a llama.cpp ROCm, por lo que sirve para comparar el stack Loom con llama.cpp en el mismo hardware y con el mismo GGUF.
- Chat local en equipos con GPU integrada AMD: un modelo Q8_0 de 1,7B con 40.960 tokens de contexto cabe en memoria unificada de Strix Halo y ofrece decode de ~100 tok/s en prompt corto, adecuado para asistentes personales sin GPU dedicada.
- Procesamiento de documentos largos: el prefill de 5.439 tok/s en documentos de 2k y de 2.609 tok/s en 32k permite resumir o extraer informacion de documentos extensos en una sola peticion.
- Prototipado de servidores compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes (SDK de OpenAI, frameworks de agentes) cambiando solo la URL base.
- Validacion de pipelines de compilacion Loom: util para desarrolladores que quieran probar `loom-port` y `loom-serve` con un modelo pequeno antes de portar checkpoints mayores.
- Benchmarking de kernels generados: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) permiten verificar la fidelidad numerica frente a llama.cpp, algo relevante para quien desarrolle kernels ROCm personalizados.
- Inferencia en entornos con restricciones de licencia permisiva: al ser MIT, se puede integrar en productos comerciales sin obligaciones de atribucion mas alla de la licencia.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 100,9 | -1 % |
| Decode tok/s, contexto 2k | 91,7 | +1 % |
| Decode tok/s, contexto 32k | 35,3 | -8 % |
| Prefill tok/s, documento 1k | 5.052,0 | -8 % |
| Prefill tok/s, documento 2k | 5.439,0 | +0 % |
| Prefill tok/s, documento 8k | 4.275,2 | +3 % |
| Prefill tok/s, documento 16k | 3.404,5 | +10 % |
| Prefill tok/s, documento 32k | 2.609,0 | +19 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia resumida: Loom servido con espera activa y preset por defecto; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; medianas de 1 a 6 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma sesion estimado en +-3 %. Roofline no calculado. Medicion del 2026-12-18 en el runner X2-LA03-S02-D03.

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (memoria unificada), con backend ROCm via hrx-system; las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es GGUF Q8_0 de 1,7B, lo que sitúa los pesos en torno a 1,8 GB, mas el pool de memoria fijado con `--pool_backing=fixed` y la cache KV para hasta 40.960 tokens.
- GPU recomendadas: Strix Halo (APU AMD); no hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en APUs Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde `loom-port` c78994a957) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-1.7B-loom`); llama.cpp ROCm como referencia comparativa.
- Throughput: 100,9 tok/s decode en prompt corto, 91,7 tok/s a 2k y 35,3 tok/s a 32k; prefill de 5.439 tok/s a 2k y 2.609 tok/s a 32k.
- Latencia: no disponible de forma explicita; con 1 stream concurrente.
- Correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-loom (este) | 1,7B denso | 40.960 | MIT | `.loom` + `model.json` | Runtime en borrador, solo Strix Halo/ROCm; 100,9 tok/s decode |
| Qwen/Qwen3-1.7B-GGUF | 1,7B denso | 40.960 (config. Qwen3) | Apache 2.0 (modelo base) | GGUF | Checkpoint de origen; ejecutable con llama.cpp, Ollama, etc. |
| llama.cpp ROCm (b1411) + mismo GGUF | 1,7B denso | 65.536 configurado (`-c 65536`) | MIT (llama.cpp) | GGUF | Referencia de rendimiento: margenes de -8 % a +19 % frente a Loom |
| Lemonade | no aplica | no aplica | no disponible | servidor | No puede servir este paquete todavia segun la model card |

No se dispone de comparativas con otros modelos de 1,7B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Solo 1 peticion concurrente y salida maxima de 4.096 tokens en el preset; no apto para cargas de alta concurrencia sin cambios.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que la fidelidad numerica frente a llama.cpp no esta verificada en la model card.
- Tool calling y modo thinking marcados como "not determined"; no asumir su funcionamiento en produccion.
- Sin decodificacion especulativa (no hay cabezal MTP en el GGUF ni drafter publicado para este modelo).
- Rendimiento inferior a llama.cpp en decode a 32k (-8 %) y en prefill de 1k (-8 %); superior en prefill de 16k y 32k.
- Hardware restringido: mediciones solo en AMD Strix Halo; no hay datos de otros aceleradores.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada; son los inherentes al modelo base Qwen3-1.7B.
- Idiomas soportados no documentados en este paquete.
- Licencia MIT del paquete; el modelo base Qwen3-1.7B tiene su propia licencia (Apache 2.0 segun el repositorio de origen), que conviene verificar antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50233585923
- Fichero info.json del paquete: https://huggingface.co/loom-draft/Qwen-Qwen3-1.7B-loom/blob/main/info.json
