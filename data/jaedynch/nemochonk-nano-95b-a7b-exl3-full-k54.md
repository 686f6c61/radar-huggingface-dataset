# jaedynch/NemoChonk-Nano-95B-A7B-EXL3-full-k54

## Resumen

`jaedynch/NemoChonk-Nano-95B-A7B-EXL3-full-k54` es un sidecar de cuantizacion EXL3 calibrado para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mistral 5 Nano de arquitectura MoE con 95.000 millones de parametros totales y 7.000 millones activos. No es un modelo autonomo: contiene unicamente las 144 proyecciones logicas del tronco (240 matrices EXL3 empaquetadas, con K4 en las claves GDP y K5 en el resto), y requiere el checkpoint oficial completo para los expertos enrutados en MXFP4, embeddings, normas, router, cabeza de salida y pesos de borrador MTP.

El sidecar esta pensado para el runtime Crucible (v0.51.4 o superior) sobre GPUs AMD con ROCm, en concreto Strix Halo (gfx1151). Su proposito es reducir la huella de memoria residente del tronco y mejorar el throughput de decodificacion mediante decodificacion especulativa, manteniendo una fidelidad numerica superior a la cuantizacion por defecto G32. El repositorio ocupa 1,9 GB y la licencia es la Mistral 5 Ecosystem Open-Weight License.

Es relevante ahora porque demuestra una via practica de ejecutar modelos MoE de casi 100.000 millones de parametros en hardware de consumo con memoria unificada, combinando cuantizacion calibrada del tronco con pesos MXFP4 para los expertos y decodificacion especulativa con pesos MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE del modelo base Mistral 5 Nano (sidecar EXL3 del tronco) |
| Parametros totales | 95B en el modelo base; el sidecar solo contiene 144 proyecciones logicas del tronco |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible (se menciona un limite DSA de 2.048 tokens en las mediciones) |
| Tipos de cuantizacion | EXL3 empaquetado K4/K5 en el tronco; MXFP4 en los expertos enrutados (checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `nemochonk.exl3.mul1` v1 en `trunk.safetensors` (1.880.072.384 bytes) + `trunk.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parametros totales con 7B activos por token, con expertos enrutados almacenados en MXFP4 y pesos de borrador MTP (multi-token prediction) para decodificacion especulativa. El sidecar sustituye exclusivamente las proyecciones del tronco por matrices EXL3 empaquetadas: 240 matrices resultantes de 144 proyecciones logicas, con cuantizacion K4 en las claves GDP y K5 en el resto.

La calibracion se realizo con la politica `full-k54` (beam=64, sigma_reg=0.30, seed=463, out_scales=true) y un digest de calibracion especifico (`231b1dfbfd4d50cd630a5c76d13643d15b10df9e0bbfce1cabe7eab16b5d0761`). El cargador HIP de Crucible verifica los SHA-256 de los shards del checkpoint base y del payload del sidecar antes de cargar los pesos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Mistral 5 Nano MoE (95B/A7B).
- Decodificacion especulativa con pesos MTP: el sidecar reporta mejoras de throughput con `spec=3` y con `R=8`.
- Inferencia de contexto largo mas alla del limite DSA de 2.048 tokens, con mejor fidelidad KLD en esa region.
- Capacidad de ejecucion en GPU AMD via ROCm (gfx1151, Radeon 8060S).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada para este sidecar.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en Strix Halo: usar el sidecar junto al checkpoint base en Crucible para ejecutar el modelo en memoria unificada de una APU AMD, reduciendo 318 MB de pesos residentes del tronco respecto al empaquetado G32 por defecto.
- Servicio de chat de baja latencia con decodificacion especulativa: activar `spec=3` o `R=8` en Crucible para alcanzar entre 84 y 285 tok/s segun configuracion, adecuado para asistentes interactivos en hardware de consumo.
- Evaluacion de calidad de cuantizacion: emplear el sidecar como referencia calibrada para medir KLD frente a MXFP8 y BF16 en tareas de codigo, matematicas y WikiText-2.
- Despliegue en entornos con VRAM limitada: sustituir el tronco por el sidecar EXL3 para liberar memoria y permitir cargar el checkpoint base completo en GPUs con menos de 32 GB.
- Investigacion en cuantizacion MoE: reproducir la politica `full-k54` y sus digests para estudios de calibracion de proyecciones del tronco con expertos en MXFP4.
- Pipelines de generacion de codigo y matematicas: aprovechar la mejora de KLD en OOD de codigo y matematicas (0,014533 nats frente a 0,019419 nats en la region posterior a 2.048 tokens) para tareas tecnicas.
- Prototipado de agentes con contexto medio: usar la ventana de contexto del modelo base con el tronco cuantizado para reducir coste de memoria en pruebas de agentes multi-paso.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Crucible v0.51.4, AMD Radeon 8060S, ROCm 10.2:

| Metrica | Sidecar full-k54 | Stock (G32) | Diferencia |
|---|---|---|---|
| Memoria residente del tronco | -318 MB | referencia | -318 MB |
| Decode `spec=0` (tok/s) | 53,149 | 52,432 | +1,37% (5/5 victorias) |
| Decode `spec=3` (tok/s) | 84,744 | 81,699 | +3,73% (5/5 victorias) |
| Decode `R=8` (tok/s) | 285,550 | 274,588 | +3,99% |
| KLD vs MXFP8 (nats) | 0,012758 | 0,017536 | -27,25% |
| KLD vs BF16 (nats) | 0,014065 | 0,018785 | -25,13% |
| KLD tras limite 2.048 tokens (nats) | 0,014533 | 0,019419 | -25,16% |

El KLD se midio con doble oraculo sobre 12.288 tokens disjuntos (4K WikiText-2 de test mas 8K de codigo y matematicas OOD, sin solapamiento de 32 tokens con la calibracion). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el sidecar ocupa 1,88 GB; el checkpoint base completo (expertos MXFP4, embeddings, normas, router, cabeza y MTP) debe anadirse aparte y su tamano no esta disponible en la informacion proporcionada.
- GPU recomendadas: AMD Radeon 8060S (Strix Halo, gfx1151) con ROCm 10.2 es el entorno medido; no hay datos para NVIDIA.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada; no hay datos para RTX 4090 u otras consumer NVIDIA.
- Opciones de despliegue: Crucible v0.51.4 o superior con el cargador HIP; se requiere inferencia no exacta (`CRUCIBLE_NEMO_TRUNK` no funciona en modo exacto). vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: 53,149 tok/s (`spec=0`), 84,744 tok/s (`spec=3`) y 285,550 tok/s (`R=8`) en Radeon 8060S con ROCm 10.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-full-k54 (sidecar) | 95B totales / 7B activos (base) | no disponible | 84,7 tok/s con spec=3 en Radeon 8060S | Mistral 5 Ecosystem Open-Weight | Hugging Face, requiere checkpoint base |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | 81,7 tok/s con spec=3 en Radeon 8060S | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Trunk G32 por defecto (stock) | 95B / 7B | no disponible | 52,4 tok/s (spec=0), 81,7 tok/s (spec=3) | Mistral 5 Ecosystem Open-Weight | Incluido en Crucible |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revision `9cd610c3f4de49ebdaed5ca745acee74757713d6`) no puede ejecutarse.
- Dependencia de runtime: solo funciona con Crucible v0.51.4 o superior y cargador HIP; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de hardware: las mediciones son exclusivamente sobre AMD Radeon 8060S con ROCm 10.2; el rendimiento en otras GPU no esta verificado.
- Restriccion de modo: `CRUCIBLE_NEMO_TRUNK` exige inferencia no exacta; en modo exacto debe desactivarse.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con restricciones de uso comercial que deben revisarse en `LICENSE.md`.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; heredados del modelo base.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Contexto: existe un limite DSA de 2.048 tokens documentado en las mediciones; el comportamiento mas alla de ese limite esta medido pero no se especifica la ventana maxima.
- Verificacion de integridad obligatoria: el cargador HIP comprueba SHA-256 de shards y payload; saltarse esta verificacion invalida la reproducibilidad de las mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jaedynch/NemoChonk-Nano-95B-A7B-EXL3-full-k54
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Crucible: https://github.com/jaedync/crucible-strix-halo
- Licencia: LICENSE.md en el repositorio
