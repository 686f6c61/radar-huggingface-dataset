# 1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `UD-Q4_K_XL` de Qwen4-35B-A3B, originalmente publicado por unsloth. El paquete lo distribuye el usuario 1bit-MONSTER como re-host de la tarjeta de AMD (loom-fun) con el checkpoint re-apuntado a la revisión `252c8a4e` de unsloth, que incorpora una cabeza MTP reentrenada para decodificación especulativa.

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos por token (denominación A3B), con soporte de visión (pipeline `image-text-to-text`) y una ventana de contexto de 1.048.576 tokens según el informe de admisión incluido en la tarjeta. Su relevancia radica en que demuestra la ejecución de un modelo multimodal de 35B en una APU AMD Ryzen AI Max+ 395 ("Strix Halo") con aceleración mediante kernels específicos de ROCm y decodificación especulativa MTP, reportando entre 93 % y 267 % más rendimiento que llama.cpp b1399 en el mismo hardware.

La licencia del paquete es Apache 2.0 y el repositorio tiene 791 descargas. La propia tarjeta advierte de que la cuantización UD-Q4_K_XL no alcanza el umbral de calidad del 95 % de coincidencia top-1 fijado por sus autores (mide 91,8 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con cabeza MTP para decodificación especulativa |
| Parametros totales | 35B |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (admisión verificada: 1.048.487 tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete apunta a `Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de inferencia equiparable a un modelo denso de ~3B manteniendo la capacidad representacional de un 35B. Incluye una cabeza de predicción multi-token (MTP) utilizada como drafter en decodificación especulativa; la revisión `252c8a4e` de unsloth ("Update MTP weights (1207)") reentrenó esa cabeza, elevando la tasa de aceptación de tokens propuestos del 69 % al 78 % (1.927 propuestas medidas) en el hardware de referencia.

El paquete Loom no modifica los pesos: según la tarjeta, todos los programas, kernels y ficheros de tokenizador son copia byte a byte de la tarjeta de AMD (loom-fun), y solo difieren `model.json`, `model.json.lock`, `README.md`, `REPORT.md`, `info.json`, un fichero de licencia y `REHOST.md`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento opcional controlable mediante `enable_thinking` en el template de chat (etiquetas think).
- Capacidad multimodal de visión: el pipeline declarado es `image-text-to-text`, con preset `vision-mtp` en Loom.
- Decodificación especulativa mediante cabeza MTP integrada, con 78 % de aceptación de tokens propuestos en la medición de referencia.
- Contexto largo: ventana de 1.048.576 tokens con admisión verificada hasta 1.048.487 tokens.
- Soporte de agentes y razonamiento multi-paso: la batería de validación incluye filas `agent` y `agent_think_off`.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) mediante `loom-serve`.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar, reduciendo la necesidad de resúmenes intermedios.
- Análisis de documentos largos con imágenes: el pipeline `image-text-to-text` permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada, adecuado para extracción de datos de contratos o informes técnicos.
- Asistente de código en estación de trabajo local: al ejecutarse en una APU Strix Halo con 3B parámetros activos, es viable como copiloto local sin GPU dedicada, con decodificación a 79-83 tok/s en prompts cortos y contexto de 2k.
- Procesamiento por lotes de prefill intensivo: los 2.826-3.147 tok/s de prefill en documentos de 1k-2k tokens lo hacen adecuado para indexación, resumen masivo y clasificación de corpus en local.
- Agentes multi-paso con herramientas: la validación incluye pruebas de agente con y sin modo thinking, lo que respalda su uso en flujos de automatización que requieren planificación y ejecución de acciones.
- Evaluación comparativa de motores de inferencia: el paquete incluye una batería de gates (consistencia, spec, golden, agent, sampling, compare, vision) que sirve como referencia reproducible para medir kernels ROCm frente a llama.cpp.
- Prototipado multimodal en hardware AMD: permite validar aplicaciones de visión y lenguaje en Radeon/Strix Halo antes de migrar a GPUs de datacenter.

## Benchmarks y rendimiento

Mediciones del gate del 2026-12-08 sobre el checkpoint `252c8a4e` (Strix Halo, dos rondas intercaladas por brazo):

| Metrica | llama.cpp b1399 | Loom | Margen |
|---|---:|---:|---:|
| Decode tok/s, prompt corto | 41,1 | 79,2 | +93 % |
| Decode tok/s, contexto 2k | 38,6 | 83,0 | +115 % |
| Prefill tok/s, documento 1k | 837,2 | 2826,1 | +238 % |
| Prefill tok/s, documento 2k | 856,4 | 3147,1 | +267 % |
| Aceptación de tokens especulativos | — | 78 % (1927 propuestas) | — |
| Compare gate (24 prompts greedy) | — | 6/24 coincidencia total, mediana 40 tokens, divergencia máx. 0,62 | PASS |
| Admisión de contexto | — | 1.048.487 de 1.048.576 tokens | PASS |

Sesión anterior del 2026-12-04 sobre el checkpoint `facdd82c` / `0813a7b` (no aplicable a los bytes actuales):

| Metrica | llama.cpp | Loom | Margen | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---:|---:|---:|---:|---:|---:|
| Decode tok/s, prompt corto | 51,4 | 103,1 | +91 % | 149,8 | 69 % | 54,0 |
| Decode tok/s, contexto 32k | 42,4 | — | — | 137,8 | — | 45,5 |
| Prefill tok/s, documento 1k | 1010,4 | — | — | 8458 | — | — |

Calidad de cuantización: 91,8 % de coincidencia top-1 (KLD media 0,0407) frente a la referencia F32-activation construida desde el paquete BF16 de unsloth (16 × 512 wikitext-2, CPU, 2026-12-21). La tarjeta indica que el 93,9 % medido contra llama.cpp upstream es redondeo de compilador/conv PLE, no pérdida adicional de cuantización. El umbral interno para una cuantización publicitada es del 95 %, por lo que este checkpoint queda por debajo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo de 35B en Q4_K_XL requiere aproximadamente 18-20 GB de pesos más overhead de contexto KV, coherente con su ejecución en una APU con memoria unificada de 128 GB.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (APU con memoria unificada), con `--device=amdgpu://` y `completion_spin_ns=4294967295`.
- AMD Radeon AI PRO R9700 (gfx1201, 32 GB): no soportada a fecha de 3 de diciembre de 2026; las variantes de kernel RDNA4 están en desarrollo y sin validar.
- GPU NVIDIA: no disponible en la información proporcionada.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; comparativas frente a llama.cpp b1399 (build 13012, `4066b9d40`) y llama.cpp Vulkan.
- Throughput medido: 79,2-83,0 tok/s de decode y 2.826-3.147 tok/s de prefill en Strix Halo (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom (este) | 35B totales / 3B activos | 1.048.576 | 79,2-83,0 tok/s decode; 2826-3147 tok/s prefill (Strix Halo) | Apache 2.0 | Hugging Face, 791 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | Referencia de calidad (BF16) | no disponible | Hugging Face |
| loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B / 3B activos | 1.048.576 | 103,1 tok/s decode con drafter anterior (69 % aceptación) | Apache 2.0 | Hugging Face (tarjeta original) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 91,8 % de coincidencia top-1 frente al 95 % exigido; para producción de calidad se recomienda un paquete de mayor precisión del mismo modelo.
- El paquete es específico de AMD Loom y Strix Halo; no es un GGUF estándar directamente consumible por llama.cpp sin extraer el checkpoint subyacente.
- AMD Radeon AI PRO R9700 no soportada: los kernels RDNA4 no están validados.
- Divergencia frente a llama.cpp: en el compare gate solo 6 de 24 prompts greedy coinciden completamente (mediana de 40 tokens coincidentes, divergencia máxima 0,62), lo que implica diferencias numéricas no despreciables entre motores.
- Las cifras absolutas de rendimiento son sensibles a la carga del host (ronda 1: 89,4 tok/s; ronda 2: 68,9 tok/s); debe leerse la ratio frente a llama.cpp, no el valor absoluto.
- El repositorio ocupa 0,0 GB según los metadatos, por lo que los pesos no están alojados en este repositorio: el paquete referencia el checkpoint de unsloth y requiere descarga aparte.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Uso comercial: permitido bajo Apache 2.0, pero sujeta a las condiciones del modelo base y del checkpoint de unsloth.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tarjeta original (mirror): https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Repositorio del sistema Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Issue de re-gate: https://github.com/1bit-MONSTER/engine/issues/4018
