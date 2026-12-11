# 1bit-MONSTER/Qwen3-4B-GGUF-loom

## Resumen

Qwen3-4B-GGUF-loom es una tarjeta de despliegue (Loom card) publicada por 1bit-MONSTER que empaqueta los pesos del modelo Qwen3-4B en formato GGUF (concretamente el archivo `Qwen3-4B-Q4_K_M.gguf` del repositorio `unsloth/Qwen3-4B-GGUF`) para ejecutarlo sobre la ruta Loom del stack HRX de AMD, orientado especificamente al hardware Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se trata de un modelo nuevo ni de un fine-tune: los pesos no residen en el repositorio, sino que un script (`loom-fetch`) los descarga desde el repositorio upstream en una revision fijada y verifica su sha256.

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros desarrollado por el equipo Qwen de Alibaba, con capacidad de razonamiento en modo thinking. Esta tarjeta anade programas `.loom` y un `model.json` que permiten servir el modelo mediante `loom-serve` sobre la GPU integrada de Strix Halo, ademas de cargar un drafter de decodificacion especulativa (`Qwen3-4B-DFlash.Q8_0.gguf` de AtomicChat) para acelerar la generacion.

La relevancia de esta ficha es doble: por un lado, documenta como ejecutar un modelo de 4B en hardware de consumo AMD con aceleracion GPU via HRX/Loom; por otro, el propio autor advierte que la cuantizacion Q4_K_M incluida queda por debajo de su umbral de calidad (90,5 % de coincidencia top-1 frente a BF16, con KLD medio de 0,0461, frente a un umbral del 95 %), por lo que recomienda usar Q8_0 o superior si la calidad es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3); tarjeta de despliegue Loom sobre GGUF |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (incluida en la tarjeta); se recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (pesos); drafter MIT |
| Formato de pesos | GGUF (`Qwen3-4B-Q4_K_M.gguf`, sha256 `f6f851777709861056efcdad3af01da38b31223a3ba26e61a4f8bf3a2195813a`) + programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parametros de la familia Qwen3, con soporte de modo thinking (razonamiento explicito mediante etiquetas think). Esta tarjeta no modifica los pesos: se limita a empaquetar el GGUF Q4_K_M de unsloth junto con programas Loom derivados de `loom-fun/ggml-org-Qwen3-4B-loom@b0944ed9`, re-apuntados al checkpoint de unsloth. La tarjeta tambien integra un drafter de decodificacion especulativa (`Qwen3-4B-DFlash.Q8_0.gguf`, origen `drafter`, licencia MIT) de AtomicChat, que acelera la decodificacion mediante propuestas de tokens verificadas por el modelo principal.

El stack de ejecucion es hrx-loom 0.3.0 sobre la ruta Loom de HRX (AMD), con fallback a la ruta llama.cpp-HRX. La tarjeta esta restringida ("gated") a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El autor documenta que la cuantizacion Q4_K_M mide 90,5 % de coincidencia top-1 y KLD medio de 0,0461 frente al BF16 de Qwen/Qwen3-4B (16 ventanas de 512 tokens de wikitext-2, CPU, `llama-perplexity --kl-divergence`), por debajo de su umbral de calidad del 95 % para cuantizaciones anunciadas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con comparacion del razonamiento en las pruebas de fidelidad.
- Capacidades del modelo base Qwen3-4B: codigo, matematicas y conocimiento general (no detalladas en la informacion proporcionada).
- Decodificacion especulativa mediante drafter Q8_0 (DFlash) para acelerar la generacion.
- Servicio via API compatible con `/v1/chat/completions` (formato OpenAI) a traves de `loom-serve` / `1bit serve`.
- Ejecucion en GPU integrada AMD Strix Halo mediante la ruta Loom de HRX, con fallback a llama.cpp-HRX.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local de un LLM de 4B en un mini-PC con Ryzen AI Max+ 395: la tarjeta permite servir Qwen3-4B por GPU integrada con `loom-serve`, obteniendo 98,58 tok/s de decodificacion en prompts cortos y 56,82 tok/s tras un prompt de 4k tokens, suficiente para asistentes interactivos en local.
- Prototipado de aplicaciones de chat con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin cambios, usando el modo thinking para tareas de razonamiento.
- Evaluacion comparativa de rutas de inferencia en AMD: la tarjeta incluye mediciones frente a la ruta llama.cpp-HRX de referencia, util para decidir que backend usar en produccion sobre Strix Halo.
- Razonamiento con verificacion de fidelidad: el modo thinking y las pruebas de la puerta engine#3158 permiten auditar que el razonamiento generado en GPU coincide con el de una referencia en CPU (divergencias de 0,022-0,351 nats, empates tecnicos).
- Experimentacion con decodificacion especulativa: la carga del drafter Q8_0 de AtomicChat permite medir el impacto del speculative decoding en throughput sobre hardware integrado.
- Entornos de desarrollo sin GPU dedicada: al ejecutarse en una iGPU con memoria unificada, permite tener un asistente de codigo o de documentacion local sin depender de la nube.
- Benchmarking de cuantizaciones: la tarjeta documenta la perdida de calidad de Q4_K_M frente a BF16, util para justificar el uso de Q8_0 en pipelines sensibles a la precision.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (gfx1151), 1bit OS appliance, hrx-loom 0.2.0:

| Arm | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 31,86 (29,4-59,6) | 2272,3 (1659,2-2362,3) | 98,58 (87,8-110,0) | 56,82 (56,5-59,8) |
| Ruta llama.cpp-HRX (referencia) | 62,72 (49,8-424,1) | 2432,03 (916,8-2901,1) | 72,69 (65,0-73,3) | 56,29 (54,1-57,2) |

Fila de velocidad de la puerta engine#3158 (4 rondas intercaladas, un servidor a la vez):

| Prompt | Metrica | Ruta llama.cpp | Loom raw | Loom via `1bit serve` |
|---|---|---|---|---|
| short | prefill tok/s | 540,8 [525,9-541,7] | 1402,3 [1392,4-1422,2] | 1294,5 [1264,7-1334,8] |
| short | decode tok/s (streamed) | 76,2 [74,5-77,0] | 99,8 [96,1-100,9] | 100,6 [98,0-101,0] |
| long2k | prefill tok/s | 2502,6 [2453,9-2514,9] | 3074,1 [3067,7-3102,5] | 3039,4 [3019,7-3120,7] |
| long2k | decode tok/s (streamed) | 65,5 [63,8-65,9] | 107,1 [100,8-107,3] | 105,6 [105,4-107,6] |

Calidad de la cuantizacion (frente a BF16 de Qwen/Qwen3-4B, wikitext-2, CPU):

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,0461 |
| Coincidencia top-1 | 90,5 % |

Precision de la puerta engine#3158 (greedy, thinking on, 512 tokens x 8 prompts, con comparacion del razonamiento): 0,0 % de divergencia tanto en esta tarjeta como en la ruta de referencia; todas las divergencias son empates tecnicos (margenes top-2 en CPU de 0,022-0,351 nats). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); la tarjeta esta restringida a ese hardware.
- Memoria: al usar memoria unificada de la APU, el GGUF Q4_K_M de 4B ocupa aproximadamente 2,5-3 GB; con Q8_0 se situa en torno a 4-4,5 GB (estimacion segun tamano de cuantizacion, no confirmada en la informacion).
- No cabe en GPU consumer NVIDIA/AMD dedicadas por restriccion de la tarjeta, aunque el GGUF upstream si puede ejecutarse en otras plataformas via llama.cpp.
- Despliegue: `hrx-loom[hf]==0.3.0`, `loom-fetch` para descargar pesos y `loom-serve` para servir; fallback a la ruta llama.cpp-HRX.
- Latencias y throughput: TTFT de 31,86 ms, 2272 tok/s de prefill (pp512), 98,58 tok/s de decodificacion (tg128) y 56,82 tok/s tras prompt de 4k tokens.
- Requiere ROCm (libhsa-runtime64) y el appliance 1bit OS para las mediciones documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF-loom (esta ficha) | 4B denso | no disponible | Apache 2.0 | Strix Halo (gfx1151) | Tarjeta Loom; Q4_K_M con 90,5 % top-1 vs BF16 |
| unsloth/Qwen3-4B-GGUF | 4B denso | no disponible | Apache 2.0 | GGUF generico, multiplataforma | Pesos upstream; sin programas Loom |
| Qwen/Qwen3-4B (BF16) | 4B denso | no disponible | Apache 2.0 | Transformers, safetensors | Referencia de calidad usada en las mediciones |
| AtomicChat/Qwen3-4B-DFlash-GGUF | 4B (drafter) | no disponible | MIT | GGUF | Drafter de decodificacion especulativa usado por la tarjeta |

## Limitaciones y advertencias

- La cuantizacion Q4_K_M incluida queda por debajo del umbral de calidad del autor (90,5 % top-1 frente al 95 % exigido); para produccion se recomienda Q8_0 o superior.
- Restriccion de hardware: la tarjeta solo funciona en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); no es portable a otras GPU sin usar el GGUF upstream por otra ruta.
- Los pesos no estan en el repositorio; dependen de la disponibilidad del repositorio upstream en la revision fijada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico en la informacion proporcionada.
- La fidelidad bit a bit no se mantiene durante 512 tokens de razonamiento ni siquiera entre la ruta de referencia y el arbitro en CPU; las divergencias son empates tecnicos, pero implican que la salida no es determinista entre dispositivos.
- La tabla de rendimiento principal se midio con hrx-loom 0.2.0, cuya interfaz difiere de la version 0.3.0 del quick start.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta tarjeta.
- Licencia Apache 2.0 para los pesos y MIT para el drafter; verificar terminos del stack hrx-loom para uso comercial.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Modelo original BF16: https://huggingface.co/Qwen/Qwen3-4B
- Drafter de decodificacion especulativa: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Repositorio HRX/Loom: https://github.com/ROCm/hrx-system
- Tarjetas Loom de referencia: https://huggingface.co/loom-fun
- Familia de tarjetas del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Comentario de la puerta engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7109544282
