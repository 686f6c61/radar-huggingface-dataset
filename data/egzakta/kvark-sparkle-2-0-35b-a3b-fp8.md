# Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8

## Resumen

Kvark-Sparkle-2.0-35B-A3B-FP8 es la version en precision FP8 con escalado por bloques del modelo Kvark-Sparkle-2.0-35B-A3B, desarrollado por Egzakta. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, derivado del modelo base homonimo y orientado a vLLM y SGLang. Su propuesta central es el "razonamiento eficiente": reducir de forma significativa el numero de tokens de razonamiento generados manteniendo una precision practicamente identica a la de su referencia.

El modelo parte de Qwen4-35B-A3B y solo reentrena 130 tensores nativos en BF16 (2,39 GiB) de mezcla de secuencias; los 64.231 tensores cuantizados en FP8 (expertos, PLE, router, vision y MTP) son byte a byte identicos a Qwen/Qwen4-35B-A3B-FP8. Incluye una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y un codificador de vision de 27 capas.

Es relevante ahora porque demuestra que se puede recortar el coste de inferencia en tareas de razonamiento (hasta un 34,2% menos de tokens en media por suite) con una perdida de precision agregada de solo 1,91 puntos porcentuales y una velocidad de decodificacion de 4.785 tok/s con MTP=3. La licencia Apache 2.0 sin tope de ingresos lo hace apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal con MTP y codificador de vision de 27 capas |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~35B (denominacion 35B-A3B; A3B indica ~3B activos segun nomenclatura del autor) |
| Longitud de contexto | 65.536 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | FP8 con escalado por bloques (pesos oficiales); en el modelo base existen BF16 y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (uso comercial permitido, sin tope de ingresos) |
| Formato de pesos | safetensors (FP8); libreria transformers |

## Arquitectura y entrenamiento

El modelo es una variante MoE multimodal derivada de Qwen4-35B-A3B. La innovacion principal no reside en un reentrenamiento masivo, sino en un ajuste quirurgico: solo se actualizan 130 tensores nativos en BF16 responsables de la mezcla de secuencias, mientras que el resto de la red (expertos, PLE, router, vision y MTP) se mantiene identico a la version FP8 de Qwen4. Esto implica cero perdida por recuantizacion en esos tensores. Conserva la cabeza MTP para decodificacion especulativa (hasta 3 tokens especulativos) y el codificador de vision de 27 capas.

El objetivo del ajuste es el razonamiento eficiente: reducir la longitud de las cadenas de razonamiento sin degradar la precision. El modelo soporta modos de esfuerzo de razonamiento configurables (off, low, high por defecto, xhigh) mediante el template de chat. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activado por defecto en esfuerzo "high".
- Razonamiento matematico (AIME, HMMT) y cientifico (GPQA Diamond).
- Generacion y evaluacion de codigo (LiveCodeBench v6).
- Vision: pipeline image-text-to-text con codificador de vision de 27 capas.
- Tool calling / function calling (parser qwen3_coder, auto tool choice en vLLM).
- Capacidades de agente y planificacion multi-paso (benchmark F2 hard planning).
- Recuperacion y uso de contexto (FRAMES retrieval) y seguimiento de instrucciones estrictas (IFEval).
- Control de esfuerzo de razonamiento (off/low/high/xhigh) y decodificacion especulativa MTP.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada: con 65.536 tokens de contexto y modo de razonamiento desactivable, gestiona conversaciones multi-turno largas reduciendo latencia cuando no se requiere cadena de pensamiento.
- Generacion de codigo en produccion: soporta tool calling y se integra en pipelines de CI/CD mediante vLLM con parser qwen3_coder para autocompletado, revision y correccion de codigo.
- Agentes autonomos de planificacion: el benchmark F2 hard planning y el soporte multi-paso permiten orquestar tareas con descomposicion y ejecucion secuencial de subtareas.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y el codificador de vision permiten extraer y razonar sobre contenido de capturas, graficos o formularios.
- Razonamiento matematico y cientifico asistido: util en entornos educativos o de investigacion donde se requiere resolver problemas tipo AIME/HMMT con cadenas de razonamiento controladas.
- Recuperacion aumentada (RAG): la capacidad de retrieval (FRAMES) y el contexto largo lo hacen adecuado para responder sobre grandes corpus documentales.
- Servicio de inferencia de alto rendimiento: con FP8 y MTP=3 alcanza 4.785 tok/s en una H200, apto para despliegues con requisitos de throughput elevados.

## Benchmarks y rendimiento

Resultados medidos con FP8 y MTP=3 en ambos modelos (Confirm-313, tope de 32k):

| Benchmark | Items | Kvark-Sparkle (%) | Qwen4 FP8 (%) | Delta (pp) | Tokens razonamiento medios (Kvark / Qwen4) |
|---|---:|---:|---:|---:|---:|
| GPQA Diamond | 32 | 81,25 | 75,00 | +6,25 | 3.071 / 7.115 |
| MMLU-Pro | 32 | 81,25 | 84,38 | -3,13 | 201 / 544 |
| IFEval (strict) | 32 | 87,50 | 87,50 | 0,00 | 498 / 660 |
| BFCL tool calling | 32 | 68,75 | 65,62 | +3,13 | 35,7 / 46,2 |
| FinBench | 32 | 62,50 | 68,75 | -6,25 | 273 / 644 |
| FRAMES retrieval | 32 | 62,50 | 71,88 | -9,38 | 161 / 264 |
| AIME 2025 + 2026 | 25 | 84,00 | 88,00 | -4,00 | 6.809 / 8.656 |
| HMMT Feb 2025 + 2026 | 32 | 71,88 | 68,75 | +3,13 | 10.355 / 15.193 |
| F2 hard planning | 32 | 68,75 | 78,12 | -9,37 | 12.947 / 14.872 |
| LiveCodeBench v6 | 32 | 50,00 | 50,00 | 0,00 | 12.053 / 13.742 |
| Resumen agrupado | 313 | 71,57 | 73,48 | -1,91 | 4.592 / 6.118 |

En el panel de desarrollo de 160 items logra paridad exacta de precision (73,12% vs 73,12%) con una reduccion del 44,2% en tokens de razonamiento medianos (369 vs 660). Throughput en 1x H200 con vLLM: 2.948 tok/s con MTP=0 y 4.785 tok/s con MTP=3 (aceleracion 1,62x).

## Requisitos de hardware

- VRAM estimada: aproximadamente 55 GB en disco para los pesos FP8; servicio comodo en una unica GPU de 80 GB o 141 GB con cache KV en FP8.
- GPU recomendadas: H200 (141 GB), H100 (80 GB), A100 (80 GB) para despliegue completo; GPU consumer no suficiente para FP8 completo sin offloading.
- Cabe en GPU consumer: no de forma completa; requeriria cuantizaciones adicionales (GGUF del modelo base) y no esta confirmado para esta variante.
- Opciones de despliegue: vLLM y SGLang (soportados oficialmente); el modelo base ofrece BF16 y GGUF para llama.cpp/Ollama.
- Latencia y throughput: 4.785 tok/s de decodificacion con MTP=3 y 2.948 tok/s con MTP=0 en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision agregada (Confirm-313) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B-FP8 | ~56,8 B (MoE) | 65.536 | 71,57% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | ~35B (MoE) | no disponible en la informacion | 73,48% | no disponible en la informacion | Hugging Face |
| Kvark-Sparkle-2.0-35B-A3B (BF16) | ~56,8 B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa disponible es frente a Qwen4-35B-A3B-FP8, su referencia: pierde 1,91 pp de precision agregada pero reduce tokens de razonamiento un 25% (34,2% en media por suite) y es mas rapido. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de retrieval y financieras donde pierde precision frente a Qwen4 (FRAMES -9,38 pp, FinBench -6,25 pp).
- El modo de razonamiento viene activado por defecto en "high", lo que incrementa latencia y consumo de tokens si no se desactiva.
- La reduccion de tokens de razonamiento puede penalizar tareas de planificacion compleja (F2 hard planning -9,37 pp).
- Requiere hardware de gama alta (80-141 GB de VRAM) para FP8 completo; no apto para GPU consumer sin cuantizacion adicional.
- Los benchmarks se basan en muestras pequenas (25-32 items por suite), por lo que la variabilidad estadistica es alta.
- Licencia Apache 2.0 permite uso comercial sin tope de ingresos, pero conviene verificar las condiciones del modelo base Qwen4 subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Referencia Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
