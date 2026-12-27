# ktquant/nemotron-3.5-decision-8b-ktq

## Resumen

KTQ-v1 (Knapsack Trellis Quant) son cuantizaciones del modelo NVIDIA Nemotron-3.5-Decision-8B-BF16, publicadas por KTQuant y orientadas a un relector de decisiones ("decision readout head") que emite probabilidades de decision en lugar de texto generativo. El repositorio incluye tres niveles de cuantizacion en formato propietario `.rad` que reducen el peso del modelo base de 15,81 GiB (BF16) hasta 5,60 GiB, con una divergencia KL frente al original entre 0,000120 y 0,001105 y un 100,0 % de coincidencia en top-1.

La relevancia es practica: permiten ejecutar un encoder de 8B parámetros para decisión y feature extraction en una única GPU RDNA4 (AMD Radeon AI PRO R9700, `gfx1201`), con velocidad de prefill superior al modelo en BF16 (4.252 - 4.529 tok/s frente a 3.915 tok/s) y capacidad de convivencia en tarjeta con otros modelos de la familia (Embed 8B y Rerank 8B). El pipeline declarado es `feature-extraction` y la licencia es OpenMDW 1.1.

No se dispone de datos sobre idiomas soportados, número exacto de parámetros activos ni composición del dataset de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA Nemotron-3.5-Decision-8B-BF16; cuantizacion KTQ-v1 con trellis `cub` + `mad`) |
| Parametros totales | 8B (segun identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (verificado en YaRN 28K; `max-model-len: 32768` en configuracion de referencia) |
| Tipos de cuantizacion | KTQ-v1: tres niveles `m662` (7,17 GiB), `m612` (6,71 GiB), `m488` (5,60 GiB); 0.125-bit por capa con codebooks trellis `cub` + `mad`; `embed_tokens` y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.rad` (formato Radiance; libreria `radiance`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-3.5-Decision-8B en BF16, un modelo de decision readout de 8B parámetros parametrizado como `feature-extraction`. Las cuantizaciones KTQ-v1 aplican una asignacion de bits por capa de 0,125 bits con codebooks trellis híbridos `cub` + `mad`, y mantienen `embed_tokens` y normas en BF16. La cabeza de lectura de decision utiliza orden natural `cub` + `hout`.

La evaluacion se realizó en una GPU AMD Radeon AI PRO R9700 (`gfx1201`, tensor parallel 1) frente al modelo BF16, con `RADIANCE_KTQ_PREFILL=i8g128`. No se han detallado en la informacion disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO. La cuantizacion no requiere reentrenamiento y está calibrada para preservar las probabilidades de salida del relector de decision.

## Capacidades

- Extraccion de features y readout de decisiones probabilísticas mediante las rutas `/v1/systemone` y `/v1/decisions`.
- Coincidencia top-1 del 100,0 % frente al modelo BF16 en todos los niveles KTQ-v1 evaluados.
- Contexto largo verificado: 28K tokens con YaRN sin errores de ejecucion, configurado a 32.768 tokens.
- Cuantizacion selectiva para convivencia en una sola GPU (`m488` previsto para co-residencia con Embed 8B y Rerank 8B).
- Compatible con Radiance 2.13.0+ y plugin `radiance-ktq` r0.7.9+.
- Generacion de texto libre, tool calling, uso de agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutado y clasificacion de peticiones en un pipeline de IA: el modelo emite probabilidades de decision via `/v1/decisions`, adecuadas para dirigir una consulta hacia herramientas, agentes o modelos generativos distintos.
- Deteccion de punto de parada en agentes multi-paso: la cabeza de decision puede usarse para decidir si un resultado intermedio es suficiente o si se requiere otra iteracion, con la ventaja de mantener coincidencia top-1 del 100 % frente a BF16.
- Sistemas de moderacion y filtrado: `feature-extraction` sobre documentos o mensajes permite alimentar cabezas downstream con embedding util para deteccion de contenido sensible.
- Reranking o seleccion de candidatos en recuperacion aumentada: el modelo puede puntuar decisiones sobre documentos recuperados cuando la salida se combina con modelos Rerank 8B en la misma tarjeta (facilitado por `m488`).
- Analisis de contextos largos: el soporte de 32.768 tokens con YaRN permite evaluar documentos completos o conversaciones extensas en una sola pasada.
- Despliegue acotado en estaciones con GPU RDNA4: para entornos donde la VRAM es limitada, el tier `m612` (6,71 GiB) proporciona un equilibrio entre tamaño y KL; `m488` (5,60 GiB) permite cargar varios modelos de la familia en la misma GPU.
- Orquestacion local de agentes de codigo: emplear la ruta `/v1/decisions` como mecanismo de branching cuando se requiera decidir entre aplicar un parche, pedir mas informacion o abortar.

## Benchmarks y rendimiento

| Tier | Tamano | KL Mean | KL p99 | Top-1 Match | Prefill (1x R9700) |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 15,81 GiB | 0,000000 | 0,000000 | 100,0 % | 3.915 tok/s |
| `m662` | 7,17 GiB | 0,000120 | 0,001646 | 100,0 % | 4.252 tok/s |
| `m612` | 6,71 GiB | 0,000157 | 0,001899 | 100,0 % | 4.338 tok/s |
| `m488` | 5,60 GiB | 0,001105 | 0,016790 | 100,0 % | 4.529 tok/s |

Todos los niveles superan las pruebas `decision_proxy` y las comprobaciones de contexto largo YaRN 28K sin errores en tiempo de ejecucion. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,60 GiB para `m488`, 6,71 GiB para `m612` y 7,17 GiB para `m662`, mas la cache de prefijo y el resto de estado del runtime. `no-prefix-cache: true` puede activarse para reducir memoria.
- GPU de referencia: 1x AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4), tensor parallel 1. No se proporcionan datos de rendimiento en GPUs NVIDIA ni en consumer gama RTX.
- Con `m488` (5,60 GiB) y `m612` (6,71 GiB) el modelo es compatible con tarjetas de 8 GiB o mas; `m662` (7,17 GiB) requiere margen adicional.
- Opciones de despliegue: Radiance 2.13.0+ con plugin `radiance-ktq` r0.7.9+; configuracion de ejemplo con `max-model-len: 32768` y `max-num-batched-tokens: 32768`. Para VRAM reducida, `embedding-placement: ram`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de prefill medido en R9700: 3.915 tok/s (BF16), 4.252 tok/s (`m662`), 4.338 tok/s (`m612`), 4.529 tok/s (`m488`). No se han publicado cifras de latencia o throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| ktquant/nemotron-3.5-decision-8b-ktq | 8B | 32.768 tokens | openmdw-1.1 | `.rad` para Radiance | Cuantizaciones KTQ-v1 de 5,60 - 7,17 GiB, evaluadas en R9700 |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B | no disponible | no disponible | BF16 standard | Modelo base de referencia, 15,81 GiB |
| Otros modelos de la familia mencionados (Embed 8B, Rerank 8B) | 8B | no disponible | no disponible | no disponible | Previstos para co-residencia en la misma GPU con `m488` |

No se dispone de datos de benchmarks comparativos con alternativas de otros proveedores.

## Limitaciones y advertencias

- El modelo está diseñado para readout de decisiones y feature extraction, no como modelo generativo de proposito general; no se han documentado capacidades conversacionales.
- La cuantizacion KL p99 crece, con `m488` alcanzando 0,016790 frente a 0,001646 en `m662`; en tareas sensibles a probabilidades de salida se recomienda `m662`.
- Los resultados solo estan verificados en GPU AMD Radeon AI PRO R9700 con Radiance 2.13.0+ y `radiance-ktq` r0.7.9+; no hay pruebas en otros backends ni en vLLM, llama.cpp u Ollama.
- No se han publicado datos sobre idiomas soportados ni sobre sesgos del modelo base.
- El formato `.rad` es propietario de Radiance, lo que limita la portabilidad a otros stacks de inferencia.
- Licencia OpenMDW 1.1: deben revisarse los terminos concretos antes de uso comercial en produccion; los derechos sobre el modelo base NVIDIA deben verificarse por separado.
- El repositorio tiene 20,9 GB pero solo descarga por archivo individual; el contenido de la licencia o condiciones adicionales no se detalla en la informacion disponible.
- La etiqueta de fecha de creacion indica 2026-12-27; no hay historial de adopcion (0 descargas, 0 likes), por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-decision-8b-ktq
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Radiance (runtime): https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Contacto KTQuant: mail@ktquant.org (autores `@keptn42` y `@Hero422`)
