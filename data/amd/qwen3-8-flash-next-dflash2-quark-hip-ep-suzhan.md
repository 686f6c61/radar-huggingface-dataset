# amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep-suzhan

## Resumen

`amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep-suzhan` es un paquete ONNX autocontenido publicado por AMD que combina un modelo borrador (drafter) DFlash2 para decodificación especulativa con el modelo objetivo completo Qwen3.8-Flash-Next en su variante de grafos modificados. El objetivo del repositorio es acelerar la decodificación greedy de Qwen3.8-Flash-Next sobre la iGPU AMD Radeon 8060S (gfx1151, Strix Halo) mediante el execution provider `hip-ep` de ONNX Runtime, con pesos cuantizados en int4 (W4A16, bloque 32) y activaciones FP16.

El modelo objetivo original es Qwen/Qwen3.8-Flash-Next: 48 capas, arquitectura MoE con 512 expertos y 10 activos por token, combinando Gated DeltaNet con atención dispersa y embeddings de n-gramas (engram). El drafter DFlash2 tiene 5 capas de decodificador con convoluciones causales dinámicas agrupadas, se condiciona a cinco estados ocultos del objetivo y propone hasta 7 tokens por llamada, con un selector de candidatos que traza un camino entre los 16 candidatos principales de cada posición.

La relevancia práctica es que el paquete permite ejecutar todo el pipeline especulativo desde una única descarga de 125,0 GB, con una ganancia medida de hasta 1,73x en tokens/s de decodificación agrupada (61,52 frente a 35,50 tok/s) en Spec-Bench con 240 prompts. La revisión 2 introduce rollback de estados, una puerta de confianza por posición y fusión de matmuls int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Objetivo: transformer MoE con Gated DeltaNet + atención dispersa + embeddings engram; drafter: DFlash2 de 5 capas con convoluciones causales dinámicas agrupadas |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos activos de 512 (solo objetivo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 MatMulNBits, bloque 32, activaciones FP16 (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el drafter; Qwen Community License 1.0 para el modelo objetivo en `target/` |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El objetivo Qwen3.8-Flash-Next tiene 48 capas, 512 expertos con 10 activos por token, Gated DeltaNet combinado con atención dispersa y embeddings de n-gramas (engram). El drafter DFlash2 es un modelo de bloques de 5 capas de decodificador con convoluciones causales dinámicas agrupadas, condicionado a cinco estados ocultos del objetivo; cada llamada propone hasta 7 tokens con una confianza por token, y un selector de candidatos traza un camino entre los 16 candidatos principales de cada posición.

La exportación se realiza a ONNX para el execution provider `hip-ep` en iGPUs AMD Ryzen AI Max (Strix Halo). La revisión 2 incorpora: rollback de estados (el grafo `target/text_advance.onnx` devuelve las entradas por fila de los operadores de estado y recalcula los estados sobre las filas aceptadas en 2,8 ms tras una aceptación parcial), una puerta de confianza por posición (`t0.6/0.65/0.7/0.8/0.8/0.8/0.9`) que permite usar k=7 en lugar de 6, fusión de matmuls int4 que leen la misma activación (objetivo 593 -> 388 nodos, drafter 53 -> 33; una llamada al drafter pasa de 5,64 a 5,52 ms) y tablas de host para paginar filas de embedding y engram. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva mediante decodificación especulativa greedy sobre Qwen3.8-Flash-Next.
- Borrador de bloques de hasta 7 tokens por llamada con confianza por token y selección entre los 16 candidatos principales por posición.
- Vocabulario de borrador de 65.536 tokens de los 248.320 del objetivo (los ids del borrador son ids del objetivo), que cubren el 98,7% de los tokens emitidos por decodificación simple en el benchmark.
- Rollback de estados tras aceptación parcial en Gated DeltaNet y convoluciones, sin reenviar filas ya procesadas.
- Ejecución estricta en GPU mediante `HIPDNN_EP_STRICT=1` (una sesión falla en lugar de ejecutar un nodo en CPU).
- Capacidades multilingües, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia local en Strix Halo: desplegar Qwen3.8-Flash-Next en una iGPU Radeon 8060S con 96 GB de memoria unificada dedicada a GPU y obtener hasta 1,73x de velocidad de decodificación frente a decodificación simple, útil para asistentes locales de baja latencia.
- Servicio de generación greedy en producción: usar el pipeline especulativo cuando la salida determinista es aceptable (extracción estructurada, clasificación, resúmenes), aprovechando la puerta de confianza por posición para limitar el coste de verificación.
- Evaluación de decodificación especulativa: reproducir el harness de `scripts/` y los registros de `results/` para medir el impacto de cambios en grafos, cuantización o build de hip-ep sobre el throughput.
- Integración en ONNX Runtime con execution providers personalizados: el paquete sirve como referencia de exportación de un drafter DFlash2 y de un objetivo MoE con Gated DeltaNet a ONNX con `hip-ep`.
- Investigación sobre rollback de estados en modelos híbridos: el grafo `target/text_advance.onnx` y el mecanismo de recomputación de estados sobre filas aceptadas son un caso concreto de manejo de estados no rebobinables en decodificación especulativa.
- Despliegue en Windows 11 con memoria unificada: el diseño de tablas de host para paginar filas de embedding y engram reduce la penalización de la primera pasada sobre texto no decodificado (de 11-19% a aproximadamente 3%).

## Benchmarks y rendimiento

| Configuracion | Throughput (tok/s) | Speedup | Conjunto |
|---|---|---|---|
| Decodificacion simple | 35,50 | 1,00x | Spec-Bench, 240 prompts |
| DFlash2 revision 2 (`dflash2:7:t0.6/0.65/0.7/0.8/0.8/0.8/0.9:b`) | 61,52 | 1,73x | Spec-Bench, 240 prompts |
| DFlash2 revision 2, 192 prompts adicionales | 63,85 frente a 35,54 | 1,80x | 192 prompts |
| DFlash2 revision 1 (`dflash2:6:t0.8:c`) | 52,76 | 1,51x | Spec-Bench, 240 prompts |

Otros datos medidos: una llamada al drafter tarda 5,52 ms (frente a 5,64 ms antes de fusionar matmuls); una llamada al objetivo de 1-4 filas reduce su tiempo un 1,5-2% (sin diferencia en 5-8 filas); el rollback de estados cuesta 2,8 ms. La corrección de un bug de hip-ep `main` (checked at `52d8a616`) sobre MatMulNBits int4 de una sola columna de salida en llamadas de 5 a 8 filas no afectó a la velocidad (0,996 del speedup sin la corrección, intervalo del 95%: 0,985 a 1,008, 144 prompts), pero sí a las características de estado oculto de las filas afectadas.

## Requisitos de hardware

- GPU: AMD Radeon 8060S iGPU (gfx1151, Strix Halo), con 128 GB de memoria unificada y 96 GB dedicados a la GPU.
- Sistema: Windows 11 con hip-ep en modo estricto (`HIPDNN_EP_STRICT=1`).
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 125,0 GB y el entorno de referencia dedica 96 GB a la GPU.
- Cabe en GPU de consumo: sí, en iGPU Strix Halo con memoria unificada; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: ONNX Runtime con execution provider `hip-ep`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 61,52 tok/s agrupados (1,73x) y 63,85 tok/s en los 192 prompts adicionales (1,80x); llamada al drafter de 5,52 ms; rollback de estados de 2,8 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep-suzhan | no disponible (objetivo: 512 expertos, 10 activos) | no disponible | 61,52 tok/s (1,73x sobre decodificación simple) en Strix Halo | Apache-2.0 (drafter) y Qwen Community License 1.0 (objetivo) | Hugging Face, ONNX |
| amd/Qwen3.8-Flash-Next-DSpark-Quark-hip-ep | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| amd/Qwen3.8-Flash-Next_gpuep_1.0_gpu_128 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Los tres primeros comparten los mismos archivos de pesos del objetivo; el cuarto es el origen del drafter. No se dispone de datos de rendimiento de los modelos comparables.

## Limitaciones y advertencias

- Licencia mixta: el drafter es Apache-2.0, pero el modelo objetivo en `target/` y la copia int4 del `lm_head` dentro del drafter se distribuyen bajo Qwen Community License 1.0; hay que revisar sus restricciones para uso comercial.
- El vocabulario del borrador cubre 65.536 de los 248.320 tokens del objetivo (98,7% de los tokens emitidos por decodificación simple en el benchmark); el 1,3% restante no puede proponerse como borrador.
- Solo se soporta decodificación especulativa greedy; no se documenta muestreo.
- Dependencia de hardware muy específica: iGPU Strix Halo (gfx1151), Windows 11 y el execution provider `hip-ep` en modo estricto.
- Bug conocido en hip-ep `main` (checked at `52d8a616`): un MatMulNBits int4 de una sola columna de salida se calcula mal en llamadas de 5 a 8 filas (las filas 5-8 reciben los valores de las filas 1-4); afecta a los 48 nodos `shared_expert_gate` de las capas MoE y a las características de estado oculto, aunque los tokens greedy coincidieron en 71 de 72 llamadas comparadas.
- La primera pasada sobre texto no decodificado es aproximadamente un 3% más lenta que una pasada repetida, incluso con las tablas de host.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio: https://huggingface.co/amd/Qwen3.8-Flash-Next-DFlash2-Quark-hip-ep-suzhan
- Modelo base del drafter: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos del objetivo (gpuep): https://huggingface.co/amd/Qwen3.8-Flash-Next_gpuep_1.0_gpu_128
- Variante DSpark: https://huggingface.co/amd/Qwen3.8-Flash-Next-DSpark-Quark-hip-ep
- Colección hip-ep speculators: https://huggingface.co/collections/amd/hip-ep-speculators-6ad8617cb41b5e7b389b0333
