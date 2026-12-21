# amd/Qwen3.8-27B-DFlash2-Quark-hip-ep-suzhan

## Resumen

`amd/Qwen3.8-27B-DFlash2-Quark-hip-ep-suzhan` es un paquete de decodificacion especulativa publicado por AMD para el modelo Qwen3.8-27B, empaquetado en formato ONNX Runtime con cuantizacion int4 (W4A16) y orientado al execution provider `hip-ep` sobre las iGPU AMD Ryzen AI Max (Strix Halo, gfx1151). No es un modelo de lenguaje independiente: es un drafter DFlash2 —un borrador por bloques condicionado a los estados ocultos del modelo objetivo— junto con el grafo de verificacion del modelo objetivo y sus pesos, de modo que todo el pipeline se ejecuta desde una unica descarga de 17,91 GB.

El drafter predice bloques completos de tokens en una sola llamada usando codebooks de predecesor y sucesor, y el modelo objetivo verifica esos borradores en paralelo. La mejora medida por el autor es de 2,01x en tokens por segundo agregados (26,85 frente a 13,36 tok/s) sobre Spec-Bench con 240 prompts, en Windows 11 con `HIPDNN_EP_STRICT=1`. El repositorio incluye ademas los scripts de exportacion y cuantizacion, el harness de benchmark y los registros crudos por prompt.

Su relevancia es practica: demuestra un camino reproducible para acelerar la inferencia de un modelo de 27B en hardware de consumo con memoria unificada, sin salir del ecosistema ONNX Runtime y con pesos verificados por SHA-256 en `manifest.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo objetivo Qwen3.8-27B) con drafter DFlash2 de bloques y decodificacion especulativa |
| Parametros totales | No disponible (el modelo objetivo se denomina Qwen3.8-27B; el conteo exacto no se detalla) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 MatMulNBits (bloque 32 para las capas propias del drafter, bloque 128 para el `lm_head` reutilizado), activaciones FP16 (W4A16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con datos externos `.onnx.data`), tablas de embeddings `.npy` en FP16, codebooks `.npy`, tokenizer JSON |
| Libreria | onnxruntime |
| Tamano del repositorio | 17,9 GB |
| Modelo base | incoai/Qwen3.8-27B-DFlash2 (revision `015e795645c7`) |
| Hiperparametros del drafter | `dflash2:5:cap8` (ancho maximo de verificacion 8) |
| Hardware de referencia | AMD Radeon 8060S iGPU (gfx1151, Strix Halo), Windows 11, hip-ep en modo estricto |

## Arquitectura y entrenamiento

El componente principal es un drafter DFlash2 de tipo bloque: un modelo condicionado a los estados ocultos del objetivo que genera un bloque entero de tokens en una unica llamada, apoyandose en dos codebooks (`predecessor_codebook.npy` y `successor_codebook.npy`, 127,1 MB cada uno). El grafo del drafter (`dflash2.onnx`, 109,2 kB) con sus pesos externos (1,70 GB) se ejecuta junto al grafo objetivo `target/text_hipep_all.onnx`, que es una edicion solo de grafo del export estandar de AMD de Qwen/Qwen3.8-27B: el `lm_head` puntua todas las filas en lugar de solo la ultima, se exponen dos taps MTP (`mtp_hidden_prenorm` y `mtp_hidden_norm`) y un tap de contexto `dflash_context` que concatena los residuales de entrada a las capas 6, 20, 34, 48 y 62 (5 x 5120 = 25600 caracteristicas por fila). Los pesos del transformer se leen sin modificar de los ficheros del objetivo.

El bucle de decodificacion especulativa voraz funciona en cuatro fases: prefill del objetivo, que devuelve logits y las caracteristicas `dflash_context` de cada fila; borrador, donde una llamada del drafter anade las caracteristicas de contexto que aun no ha visto a su propia cache KV y propone un bloque de tokens tras el token ancla; verificacion, donde el objetivo procesa los tokens pendientes mas los k borradores en una sola llamada (ancho maximo 8); y aceptacion del prefijo mas largo coincidente mas el siguiente token propio del objetivo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la informacion disponible solo describe el proceso de exportacion y cuantizacion, no el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo objetivo Qwen3.8-27B incluido en `target/`.
- Aceleracion de la decodificacion mediante especulacion por bloques con verificacion paralela (hasta 8 tokens borrador por paso).
- Uso de taps de estados ocultos intermedios (capas 6, 20, 34, 48 y 62) como contexto para el drafter.
- Puntuacion completa de filas en el `lm_head` del grafo de especulacion, que permite verificar todos los borradores en una llamada.
- Ejecucion estricta en GPU: con `HIPDNN_EP_STRICT=1`, la sesion falla en lugar de ejecutar un nodo en CPU.
- Plantilla de chat incluida (`target/chat_template.jinja`) y tokenizer de 11,1 MB.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un LLM de 27B en equipos con Ryzen AI Max (Strix Halo): el paquete permite ejecutar el modelo objetivo y el drafter desde una unica descarga de 17,9 GB, sin necesidad de montar por separado el export ONNX y el especulador, lo que simplifica el despliegue en portatiles y mini-PC con memoria unificada.
- Aceleracion de la generacion en tiempo real para asistentes interactivos: con 26,85 tok/s agregados frente a 13,36 tok/s en decodificacion simple, el pipeline resulta adecuado para chat de baja latencia en hardware integrado donde no cabe una GPU dedicada.
- Evaluacion reproducible de decodificacion especulativa: el repositorio incluye `scripts/qwen38_spec_bench.py`, `spec_bench_data.py` y los registros crudos en `results/`, de modo que un equipo de investigacion puede reproducir la comparativa de 240 prompts de Spec-Bench y medir el impacto de distintos hiperparametros `dflash2:k:capN`.
- Integracion en pipelines ONNX Runtime con execution providers personalizados: al estar todo en ONNX, el paquete sirve como referencia para validar el soporte de `hip-ep` y de operadores MatMulNBits en un EP concreto, incluido el modo estricto que evita caidas silenciosas a CPU.
- Generacion de texto por lotes en entornos Windows: el harness de referencia (`dflash_runner.py`, `hipep_runtime.py`) proporciona un punto de partida para procesar prompts en serie con el grafo objetivo y el drafter ya cableados.
- Auditoria de artefactos de modelo: `manifest.json` con tamanos y SHA-256 de cada fichero, junto con `AMD_MODIFICATION.txt` y los avisos por peso modificado, permite verificar integridad y trazabilidad en entornos con requisitos de cumplimiento.
- Reutilizacion del grafo objetivo con otros especuladores: `target/text_hipep_all.onnx` expone taps MTP y de contexto que pueden alimentar otros drafters, y el repositorio incluye runners para Eagle3 y MTP (`qwen36_eagle3_runner.py`, `qwen36_mtp_runner.py`).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Speedup agregado en decodificacion | 2,01x |
| Tokens por segundo con especulacion | 26,85 tok/s |
| Tokens por segundo en decodificacion simple | 13,36 tok/s |
| Conjunto de evaluacion | Spec-Bench, 240 prompts |
| Hiperparametros | `dflash2:5:cap8` |
| Hardware | AMD Radeon 8060S iGPU (gfx1151), Windows 11, hip-ep estricto |

No se han publicado en la informacion disponible resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) para este paquete.

## Requisitos de hardware

- Memoria: el repositorio ocupa 17,9 GB; los pesos del objetivo suman 13,39 GB (`target/text.onnx.data`) mas 2,54 GB de la tabla de embeddings FP16, y el drafter 1,70 GB mas 254 MB de codebooks. Se requiere memoria unificada o VRAM suficiente para cargar el objetivo y el drafter simultaneamente, mas la cache KV.
- GPU de referencia: AMD Radeon 8060S iGPU (gfx1151, Strix Halo) bajo Windows 11 con el execution provider `hip-ep`.
- GPU consumer: el diseno apunta explicitamente a iGPU de Strix Halo; no se documenta compatibilidad con GPUs NVIDIA ni con otras arquitecturas AMD.
- Despliegue: ONNX Runtime con el EP `hip-ep`; el repositorio aporta `hipep_runtime.py` y `dflash_runner.py` como runtime de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Modo estricto: `HIPDNN_EP_STRICT=1` hace que la sesion falle si algun nodo tendria que ejecutarse en CPU, lo que conviene para medir rendimiento real en GPU pero puede impedir la carga si falta soporte de algun operador.
- Latencia y throughput: 26,85 tok/s agregados con especulacion y 13,36 tok/s sin ella en el hardware de referencia; no se proporcionan cifras de latencia por token ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| amd/Qwen3.8-27B-DFlash2-Quark-hip-ep-suzhan | Paquete de drafter DFlash2 + objetivo ONNX int4 para hip-ep | Objetivo Qwen3.8-27B (conteo exacto no disponible) | No disponible | 2,01x sobre decodificacion simple (26,85 vs 13,36 tok/s) en Strix Halo | Apache 2.0 | Hugging Face, 17,9 GB |
| incoai/Qwen3.8-27B-DFlash2 | Drafter DFlash2 de origen (sin exportar) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| amd/Qwen3.8-27B-fp16-ve-fp16-int4-k_quant-gs128-text-dml-onnx | Export ONNX int4 del objetivo para DirectML | Objetivo Qwen3.8-27B | No disponible | Decodificacion simple, sin especulacion | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo original en pesos nativos | 27B (segun denominacion) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el grafo objetivo y el runtime de especulacion; usarlo como modelo de generacion convencional no aprovecha el drafter.
- Los pesos estan cuantizados a int4 (W4A16), lo que introduce perdida de precision frente al modelo original en FP16/BF16; no se documenta la degradacion de calidad asociada.
- La aceleracion de 2,01x esta medida en un unico entorno (Radeon 8060S, Windows 11, hip-ep estricto) y con un unico conjunto (Spec-Bench, 240 prompts); no hay garantia de que se traslade a otras cargas, longitudes de contexto o temperaturas de muestreo distintas de la decodificacion voraz.
- El bucle descrito es de decodificacion voraz; el comportamiento con muestreo estocastico no se detalla en la informacion disponible.
- Con `HIPDNN_EP_STRICT=1` cualquier operador no soportado por `hip-ep` provoca el fallo de la sesion en lugar de una caida a CPU, lo que puede bloquear el despliegue en configuraciones distintas de la probada.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto; deben verificarse en la documentacion del modelo base Qwen/Qwen3.8-27B antes de usarlo en produccion.
- La licencia Apache 2.0 del repositorio no necesariamente cubre los terminos del modelo base; conviene revisar `source/` y `SOURCE.md`, que recopilan las licencias y model cards de origen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los resultados declarados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/Qwen3.8-27B-DFlash2-Quark-hip-ep-suzhan
- Drafter de origen: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Export ONNX del objetivo para DirectML: https://huggingface.co/amd/Qwen3.8-27B-fp16-ve-fp16-int4-k_quant-gs128-text-dml-onnx
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion hip-ep speculators: https://huggingface.co/collections/amd/hip-ep-speculators-6ad8617cb41b5e7b389b0333
