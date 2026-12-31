# Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Compact-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview Compact es una reedición cuantizada en GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Joakimpalm-Zen el 28 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones activos por token, orientado a generación de texto conversacional. El repositorio ofrece tres variantes GGUF (referencia Q8_0 MXFP4, N4B y H104) diseñadas específicamente para ejecutarse en Apple Silicon con Metal, dividiendo el cómputo de expertos entre GPU y CPU.

La relevancia de esta ficha radica en que documenta una técnica de despliegue poco habitual: en lugar de cargar los 95B completos en memoria de dispositivo, las variantes reparten los expertos MoE entre GPU (slots "hot") y CPU (resto de expertos), reduciendo el uso de VRAM a 12-15 GB a costa de throughput. La variante H104 rebaja el tamaño en disco a 39,7 GB frente a los 55,1 GB de la referencia. No se han publicado especificaciones de arquitectura interna, idiomas soportados ni benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer; numero de capas y detalles internos no disponibles. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.192.439.439 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 7.000 millones (segun el sufijo A7B del nombre); cifra exacta no disponible |
| Longitud de contexto | Capacidad de contexto configurada en el Runner: 250.000 tokens; la verificacion de referencia mas larga ejecutada uso 2.048 tokens de entrada. No hay medicion de recuperacion a 250.000 tokens |
| Tipos de cuantizacion | GGUF mixta: Q8_0 MXFP4 (referencia), N4B con embedding Q4_K y salida Q5_K, H104 con MXFP4, IQ3_XXS en expertos y Q6_K en matrices densas seleccionadas |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de mistralai/NemoChonk-Nano-95B-A7B-Preview, con 95.192.439.439 parámetros totales y unos 7.000 millones activos. La model card del repositorio no detalla el número de capas del trunk, el número de expertos por capa ni la composición del dataset de entrenamiento. Sí menciona que el modelo base incluye 40 capas de trunk y un bloque MTP (multi-token prediction), presente en las variantes Q8_0 y N4B pero omitido en H104.

Esta reedición no es un entrenamiento nuevo, sino una recuantización y redistribución de pesos. La variante N4B parte de un padre Q8_0 MXFP4, recuantiza el embedding a Q4_K y la salida a Q5_K, y conserva trunk, expertos y bloque MTP. La variante H104 usa Q6_K en matrices densas seleccionadas, mantiene 104 slots de expertos nativos MXFP4 en Metal y mapea los 408 slots restantes a la permutación del padre usando el archivo IQ3_XXS de la release GSQ-RCO de ISTA-DASLab, que se ejecutan en CPU. Ambas variantes dividen intencionadamente el cómputo de expertos entre GPU y CPU.

El procedimiento de evaluación usa una referencia float32 de los pesos fuente, KL de doble precisión sobre vocabulario completo y acuerdo top-1. El umbral exigido fue KL media ≤ 0,05 y al menos 97 % de acuerdo claro. H104 lo superó por poco; N4B redujo ligeramente la pérdida en la muestra pero perdió 33 coincidencias top-1 netas. No se menciona RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Generación de texto conversacional (pipeline text-generation y etiqueta conversational).
- Razonamiento de varios pasos y uso en modo agente: no documentado explícitamente en la model card.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades multilingües: no disponibles; los idiomas soportados no se especifican.
- Modo de pensamiento (etiquetas think): no mencionado.
- Visión y audio: no disponibles; el modelo es exclusivamente de texto.
- Decodificación con MTP (multi-token prediction) disponible en Q8_0 y N4B, desactivable con `--no-mtp`.
- Ejecución híbrida GPU/CPU con selección de expertos "hot" en Metal (`--hot-experts`).

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo está pensado para ejecutarse en Mac con Metal (probado en M5 Mac de 128 GB) mediante el Runner del autor, con planners de memoria para un slot, contexto 250.000 y batch 256. Es adecuado cuando no se dispone de GPUs discretas con 80-140 GB de VRAM.
- Prototipado y evaluación de cuantizaciones MoE: las métricas NLL, KL y acuerdo top-1 publicadas (con hashes de procedencia en evaluation.json) permiten reproducir la comparación entre Q8_0 MXFP4, N4B y H104 frente a una referencia float32.
- Despliegue con restricción de memoria de host: H104 ocupa 26,16 GB de memoria de host frente a 42,37 GB de las otras dos variantes, lo que lo hace adecuado para máquinas con 64-96 GB de RAM unificada donde el contexto de 250.000 tokens sería inviable de otro modo.
- Asistentes conversacionales de contexto largo en entornos de desarrollo: con una ventana configurable de 250.000 tokens y soporte conversacional, puede sostener sesiones largas de revisión de código o documentación, aunque no hay medición de recuperación a esa longitud y conviene validarla antes de producción.
- Generación de texto por lotes en Mac: en N4B se midieron 82,36 tok/s de prompt y 27,74 tok/s de decodificación con 512 tokens de prompt y 64 generados, suficiente para tareas de resumen o clasificación por lotes no interactivas.
- Experimentación con decodificación especulativa: N4B conserva el bloque MTP y permite activar drafting; el autor lo desactiva en el ejemplo para reproducir la configuración evaluada, por lo que habría que medir por separado la ganancia real de latencia.
- Integración mediante endpoints compatibles: el repositorio está etiquetado como endpoints_compatible, lo que facilita su exposición tras una API compatible con el esquema habitual de chat completions, siempre que el backend soporte GGUF con reparto GPU/CPU.

## Benchmarks y rendimiento

Resultados de la model card del autor sobre la pantalla de evaluación descrita (referencia float32, KL de doble precisión, 512 tokens de prompt y 64 generados, medianas de tres procesos en Metal):

| Variante | NLL media | KL media | Top-1 claro / 1.481 | Top-1 total / 2.047 | Prompt tok/s | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 MXFP4 (referencia) | 2,47203 | 0,006024 | 1.480 | 1.973 | 81,58 | 27,20 |
| N4B (Q4K-Embed-Q5K-Head) | 2,47081 | 0,006987 | 1.480 | 1.940 | 82,36 | 27,74 |
| H104 (MXFP4-IQ3-H104) | 2,50109 | 0,049400 | 1.445 | 1.796 | 22,33 | 16,86 |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información proporcionada. Las tasas de H104 proceden de un prototipo con los mismos pesos, anteriores a una corrección de etiqueta de tipo GGUF y a controles de admisión más estrictos, por lo que son indicativas. El autor advierte que las diferencias de N4B justifican repetir las pruebas.

Memoria estimada por el planificador del Runner (un slot, contexto 250.000, batch 256, Metal, GB decimales):

| Variante | Bytes | Dispositivo (GB) | Host (GB) | Combinado (GB) |
|---|---:|---:|---:|---:|
| Q8_0 MXFP4 | 55.111.639.040 | 12,72 | 42,37 | 55,09 |
| N4B | 54.406.995.968 | 12,01 | 42,37 | 54,38 |
| H104 | 39.744.773.120 | 15,36 | 26,16 | 41,52 |

## Requisitos de hardware

- Memoria de dispositivo: entre 12,01 y 15,36 GB segun variante, segun las estimaciones del planificador del Runner (un slot, contexto 250.000, batch 256). Hay que dejar margen para el runtime, el sistema operativo y otras asignaciones.
- Memoria de host: 42,37 GB para Q8_0 y N4B; 26,16 GB para H104.
- Plataforma probada: Apple Silicon con macOS 15 o posterior, Xcode Command Line Tools y Metal; el autor probó en un M5 Mac de 128 GB. No hay medición de encaje en GPU discretas.
- GPU CUDA, PCIe offload, adaptadores, entrenamiento, warm sharing y ejecución solo en CPU no están soportados por el Runner para estas variantes (H104 exige Metal y un único slot).
- GPU recomendadas: no disponibles; el autor no publica datos de A100, H100 ni RTX 4090.
- Opciones de despliegue: Runner de xyntetik-runner (commit 193e128862b168e1d48e70a1ed1e858155d10d72) con Metal; vLLM, llama.cpp, Ollama y TGI no se mencionan ni se han validado.
- Rendimiento medido (Metal, medianas de tres procesos, 512 tokens de prompt, 64 generados): prompt 81,58 / 82,36 / 22,33 tok/s y decodificación 27,20 / 27,74 / 16,86 tok/s para Q8_0 MXFP4, N4B y H104 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview Compact (este repo) | 95,19B totales, ~7B activos | 250.000 tokens configurados; verificado a 2.048 | Decode 27,2-27,7 tok/s en Metal (N4B/Q8_0); KL 0,0060-0,0494 frente a referencia float32 | mistral-5-ecosystem-open-weight | GGUF en Hugging Face; Runner propio |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (padre) | 95,19B totales | No disponible | No disponible | mistral-5-ecosystem-open-weight | Pesos originales en Hugging Face |
| Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF | 95,19B | No disponible | Referencia de este repo (81,58 / 27,20 tok/s) | mistral-5-ecosystem-open-weight | GGUF en Hugging Face |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face; fuente del archivo IQ3_XXS |

No se dispone de comparaciones con modelos de la misma categoría fuera de la familia NemoChonk.

## Limitaciones y advertencias

- No hay datos de sesgos ni de idiomas soportados; el comportamiento multilingüe es desconocido y debe evaluarse antes de uso en producción.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de generación larga.
- La ventana de contexto de 250.000 tokens es una capacidad configurada en el Runner, no un rendimiento medido; la comprobación de referencia más larga usó 2.048 tokens y no hay medición de recuperación a 250.000.
- H104 pierde 204 posiciones que la referencia acierta y gana 27, con KL media de 0,0494, justo por debajo del umbral de 0,05. La precisión sería insuficiente para tareas que exijan fidelidad alta al modelo original.
- N4B reduce ligeramente el NLL en la muestra pero pierde 33 coincidencias top-1 netas; las diferencias son pequeñas y requieren repetición de pruebas.
- Restricción de plataforma importante: las variantes están validadas solo en Apple Silicon con Metal y macOS 15 o posterior. No hay soporte de CUDA, PCIe offload, adaptadores ni entrenamiento, y no hay medición de encaje en GPU discreta.
- La licencia mistral-5-ecosystem-open-weight impone condiciones propias del ecosistema Mistral; la model card remite a LICENSE.md y las etiquetas del Hub indican "other". Conviene revisar los términos de atribución y uso comercial antes de desplegar.
- El tamaño del repositorio es de 94,2 GB y cada archivo GGUF ronda los 39-55 GB; el despliegue exige hardware con al menos 64 GB de memoria unificada en el caso de H104 y 128 GB en los casos de Q8_0 y N4B, con margen adicional.
- Los datos de rendimiento son de una única muestra y con prompts cortos; el autor califica las cifras de H104 como indicativas.

## Enlaces

- Repositorio principal: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Compact-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Padre Q8_0 MXFP4: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF/tree/c9f422c4295c5980382bf16da7179d6a467ac3a9
- Release GSQ-RCO (fuente del archivo IQ3_XXS): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/tree/e91443894077fb5c48c426c242fe05e277bf9137
- Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner/commit/193e128862b168e1d48e70a1ed1e858155d10d72
