# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantizacion comunitaria del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario hletrd y orientada especificamente al hardware de aceleracion Tensix de Tenstorrent. El modelo convierte los pesos de atencion, DeltaNet y MLP a formatos de bloque flotante propietarios (`bfloat4_b` y `bfloat8_b`) empaquetados en tiles Tensix, con el objetivo de ejecutar inferencia eficiente sobre chips Blackhole y Wormhole mediante el stack tt-metal/ttnn.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: mantiene la arquitectura, capacidades y licencia del Qwen3.5-9B original (Apache 2.0) mientras ofrece dos variantes empaquetadas con distinto compromiso entre tamano y fidelidad numerica. La variante `bfp4-packed` ocupa 9,374 GB y presenta una divergencia KL media de 0,03473 frente a BF16; la variante `bfp8-packed` ocupa 12,833 GB con una KL media de 0,00074. Ambas estan pensadas para ejecutarse con `tensix-runner` o desempaquetarse a BF16 con `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion, DeltaNet y MLP (arquitectura subyacente de Qwen3.5-9B) |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), block floating point en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3.5-9B base, no un entrenamiento nuevo. La cuantizacion aplica formatos de bloque flotante (`bfloat4_b` y `bfloat8_b`) a las capas de atencion, DeltaNet y MLP, mientras que el resto de tensores permanecen en BF16 o FP32. Los pesos se almacenan como tiles Tensix, un formato nativo del hardware de Tenstorrent, y se distribuyen en dos carpetas separadas segun el formato.

La fidelidad numerica se evalua mediante divergencia KL frente a BF16 sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat. La variante BFP4 presenta una KL media de 0,03473 y la BFP8 de 0,00074, lo que refleja el mayor error de cuantizacion de 4 bits frente a 8 bits. No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion especulativa (MTP aparece desactivado en las mediciones).

## Capacidades

- Generacion de texto y razonamiento, heredadas del Qwen3.5-9B base.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Soporte de conversacion con plantilla de chat (evaluado con y sin plantilla).
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner` y tt-metal/ttnn.
- Soporte de tensor parallelism (TP2 y TP4 medidos en Blackhole).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo permite ejecutar Qwen3.5-9B en chips Blackhole p300c con decodificacion trazada a 60,48 tok/s en BFP4 con 1 chip, adecuado para entornos que ya disponen de aceleradores Tensix.
- Despliegue con presupuesto de memoria ajustado: la variante `bfp4-packed` (9,374 GB) reduce el espacio frente a BF16 y permite caber en configuraciones de 1 o 2 chips con un error KL moderado (0,03473).
- Aplicaciones que requieren alta fidelidad numerica: la variante `bfp8-packed` (12,833 GB) ofrece KL de 0,00074, apropiada cuando la precision frente a BF16 es critica.
- Servicio de chat multi-turno: el modelo soporta plantilla de chat y se ha validado la coincidencia de decodificacion greedy con Transformers en 32/32 tokens en 1, 2 y 4 chips.
- Escalado por tensor parallelism: con TP4 en Blackhole se alcanzan 5.667,33 tok/s en pp512 y 124,11 tok/s en tg128, util para servir cargas concurrentes.
- Investigacion en cuantizacion de bloque flotante: el repositorio y las metricas KL permiten estudiar el impacto de BFP4/BFP8 en modelos multimodales de 9B.
- Evaluacion de eficiencia energetica: las mediciones de energia (1,214 J/tok en BFP4 a 1 chip) sirven para comparar coste por token en despliegues Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de fidelidad y rendimiento en Blackhole p300c (180 W TDP, batch 1, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |

Fidelidad: KL media de 0,03473 (BFP4) y 0,00074 (BFP8) sobre 16.312 posiciones. Coincidencia greedy con Transformers en 32/32 tokens en 1, 2 y 4 chips; PCC >= 0,999994 en capas 0, 16 y 31 con 1 chip.

## Requisitos de hardware

- VRAM/memoria: 9,374 GB empaquetados para `bfp4-packed`; 12,833 GB para `bfp8-packed`. El repo completo ocupa 16,7 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP/chip). No se documenta soporte para GPU convencionales en la informacion disponible.
- Escalado: validado en 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Despliegue: `tensix-runner` (commit ce67aea o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar a BF16.
- Stack software: tt-metal, ttnn 0.83.0, tt-forge.
- Throughput: 60,48 tok/s (BFP4, 1 chip, tg128 d=0) hasta 124,11 tok/s (BFP4, TP4).
- Eficiencia: 1,214 J/tok (BFP4, 1 chip) como mejor caso energetico medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Tensix-BFP4 (este) | 9B | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Tenstorrent-Tensix (Xylolabs) | 9B | no disponible | Tiles Tensix | Apache 2.0 | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks de calidad para comparar rendimiento frente a alternativas; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Cuantizacion con perdida: BFP4 introduce una KL media de 0,03473 frente a BF16, lo que puede degradar tareas sensibles a la precision.
- Dependencia de hardware: los pesos estan empaquetados como tiles Tensix y no son directamente utilizables en GPU convencionales sin desempaquetado previo a BF16.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Idiomas: solo se documenta evaluacion en ingles y coreano; el soporte multilingue completo no esta verificado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Sin datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.5-9B y citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio relacionado (Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix): https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
