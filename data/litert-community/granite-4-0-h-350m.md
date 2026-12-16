# litert-community/granite-4.0-h-350m

## Resumen

Granite-4.0-h-350m en formato LiteRT-LM es la conversión de `ibm-granite/granite-4.0-h-350m` realizada por la comunidad `litert-community` para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo original de IBM emplea una arquitectura híbrida Mamba2/attention: 28 bloques Mamba2 (selective-scan) intercalados con 4 bloques de atención con grouped-query attention, lo que mantiene el estado recurrente acotado en lugar de un KV cache creciente.

Con 350 millones de parámetros, este modelo está pensado para entornos edge donde los recursos de memoria y cómputo son limitados: móviles Android, Raspberry Pi y portátiles. La conversión ofrece tres variantes (fp16, int8 e int8_gpu) con pesos en formato `.litertlm`, verificadas a nivel de logits contra la referencia en PyTorch, y licencia Apache 2.0, lo que facilita su integración en productos comerciales.

Su relevancia actual radica en que permite desplegar un modelo de generación de texto con estado recurrente eficiente en memoria en hardware de consumo, con mediciones reales publicadas en Galaxy S26, Pixel 8a y Raspberry Pi 5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 28 bloques Mamba2 (selective-scan) + 4 bloques de atención GQA |
| Parámetros totales | 350M (según nombre del modelo; desglose no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16, int8 dynamic weight-only (linears + embedding; convs/SSM en float), int8_gpu (mismos pesos int8 con scan rank-≤4 y activaciones fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); pesos base en safetensors en el modelo original de IBM |

Tamaños de fichero:

| Fichero | Receta | Tamaño |
|---|---|---|
| `granite-4.0-h-350m_fp16.litertlm` | fp16 en linears + embedding; convs/SSM en fp32 | 723 MB |
| `granite-4.0-h-350m_int8.litertlm` | int8 dynamic weight-only | 436 MB |
| `granite-4.0-h-350m_int8_gpu.litertlm` | int8 con scan rank-≤4 y activaciones fp32 | 481 MB |

## Arquitectura y entrenamiento

La arquitectura es híbrida: 28 bloques Mamba2 con selective-scan intercalados con 4 bloques de atención con grouped-query attention. Los bloques Mamba2 mantienen estado recurrente por capa (convolución + SSM) en lugar de un KV cache que crece con el contexto, de modo que el uso de memoria permanece prácticamente plano respecto a la longitud de contexto; solo las 4 capas de atención conservan KV cache.

La conversión a LiteRT-LM está verificada a nivel de logits: un export en float coincide exactamente con el modelo de Hugging Face en cada posición de decodificación (comparación teacher-forced de 8 pasos, `max|logit diff| ≤ 3.9e-4`, correlación 1.000000, top-1 idéntico en todas las posiciones), tanto en la ruta de prefill por chunks como en la de decodificación paso a paso. El fichero no antepone token BOS, lo que coincide con la plantilla de chat oficial de Granite; a 350M de escala esto importa porque un `<|end_of_text|>` antepuesto degrada mediblemente las respuestas greedy. Los buffers de estado conv/SSM de Mamba2 se enlazan mediante el mecanismo de state binding generalizado de LiteRT-LM 0.15 (`ExecutorMetadata`); LiteRT-LM 0.14 no puede enlazarlos. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en dispositivo (on-device) con el runtime LiteRT-LM.
- Ejecución en CPU de móviles Android, Raspberry Pi y Mac (probado en litert-lm 0.15.0, 0.16.1, 0.17.1, 0.18.0 y 0.19.2 en Mac CPU).
- Ruta GPU disponible mediante el fichero `_int8_gpu` (probado en Mac GPU con litert-lm 0.19.2).
- Eficiencia de memoria con contexto: el estado recurrente de Mamba2 evita el crecimiento del KV cache.
- Soporte de plantilla de chat oficial de Granite (sin BOS antepuesto).
- Capacidades de tool calling, agentes, razonamiento multilingüe o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de texto en móvil Android: el modelo puede ejecutarse en CPU con el fichero int8 (436 MB) y una tasa de decodificación de 11,5 tok/s en Galaxy S26 y 8,9 tok/s en Pixel 8a, adecuado para respuestas cortas interactivas sin conexión.
- Aplicaciones offline en Raspberry Pi 5: con 4 hilos en CPU ofrece 3,8 tok/s de decodificación y 8 tok/s de prefill, válido para generación de texto de baja frecuencia (resúmenes, clasificación, respuestas a comandos) en entornos sin red.
- Prototipado de pipelines de generación en portátil: el fichero fp16 (723 MB) reproduce fielmente la referencia de PyTorch token a token, útil para validar prompts y plantillas de chat antes de portar a móvil.
- Clasificación y extracción de información en edge: con prompts cortos y salidas acotadas, la ventana de prefill medida (TTFT de 21-30 s en móvil y Raspberry Pi) es aceptable para tareas por lotes o bajo demanda.
- Integración en apps de privacidad por diseño: al ejecutarse íntegramente en el dispositivo, los datos del usuario no salen del terminal, lo que encaja en casos con requisitos de cumplimiento estrictos.
- Evaluación comparativa de runtimes on-device: el modelo sirve como referencia para medir LiteRT-LM frente a otras alternativas (llama.cpp, Ollama) en el mismo hardware, gracias a las mediciones publicadas en Galaxy S26, Pixel 8a y Raspberry Pi 5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT (s) | Variante |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 9,5 | 9 | 25,05 | fp16 |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | No arranca (`engine_create_failed`) | — | — | fp16 |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 3,8 | 8 | 30,43 | fp16 |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 11,5 | 11 | 21,39 | int8 |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | No arranca (`engine_create_failed`) | — | — | int8 |
| Pixel 8a | LiteRT-LM 0.16.0 | CPU | 8,9 | 8 | 28,01 | int8 |

## Requisitos de hardware

- VRAM/RAM estimada: el fichero int8 ocupa 436 MB y el fp16 723 MB; el runtime CPU descomprime pesos fp16 a fp32 en RAM, con un pico medido de ~3,7 GB en iPhone frente a ~2,1 GB para int8.
- GPUs recomendadas: no se especifican GPU de escritorio; la ruta GPU probada es Mac GPU con litert-lm 0.19.2 usando el fichero `_int8_gpu`. En Android GPU con LiteRT-LM 0.16.0 el backend GPU falló al crear el engine (`engine_create_failed`) tanto en fp16 como en int8.
- Cabe en GPU de consumo: no hay datos de RTX 4090, A100 o H100 en la información disponible; el modelo está orientado a móviles, Raspberry Pi y Mac.
- Opciones de despliegue: LiteRT-LM (runtime de Google AI Edge), versiones probadas 0.15.0, 0.16.1, 0.17.1, 0.18.0 y 0.19.2 en Mac CPU. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: ver tabla de benchmarks (decode 3,8-11,5 tok/s; TTFT 21,39-30,43 s en los dispositivos medidos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/granite-4.0-h-350m | 350M | No disponible | Apache 2.0 | `.litertlm` | Hugging Face (litert-community) |
| ibm-granite/granite-4.0-h-350m | 350M | No disponible | Apache 2.0 | safetensors (modelo base) | Hugging Face (IBM) |
| litert-community/granite-4.0-h-1b | No disponible | No disponible | No disponible | `.litertlm` | Hugging Face (litert-community) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. El modelo de 1B es el compañero de mayor tamaño de la misma familia y comunidad; el modelo base de IBM es la referencia en PyTorch frente a la cual se verifica la conversión.

## Limitaciones y advertencias

- Reutilización de estado del engine (no es un problema de cuantización): si se reutiliza un mismo objeto `Engine` entre conversaciones con prefijos comunes crecientes, la respuesta puede cortarse tras pocos tokens; en int8 aparece en longitudes de plantilla de chat 33-37 y en `_int8_gpu` en 37-41. Un `Engine` nuevo por conversación funciona correctamente en todas las longitudes probadas. La causa es el runtime arrastrando estado recurrente entre conversaciones (issue LiteRT-LM#3165); el fp16 lo tolera, el int8 no. Hay un fix en LiteRT-LM main (commit e1f86b05, 2026-11-03) incluido en v0.20.0, aunque el modelo no se ha probado con Engine compartido en v0.20.0.
- Ruta GPU en Android: con LiteRT-LM 0.16.0 el backend GPU falló al crear el engine en Galaxy S26 para fp16 e int8.
- Fichero fp16 en Mac GPU: solo CPU; el delegado WebGPU rechaza DEQUANTIZE, EMBEDDING_LOOKUP y tensores de rango 5, por lo que no se crea engine. Para GPU hay que usar `_int8_gpu`.
- Recomendación en móvil: usar int8 por tamaño y velocidad; fp16 es la variante de calidad/escritorio.
- BOS: el fichero no antepone BOS; hacerlo degrada mediblemente las respuestas greedy a 350M.
- Memoria en móvil: fp16 puede alcanzar ~3,7 GB de pico en iPhone frente a ~2,1 GB de int8.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Sesgos y riesgo de alucinación: no se documentan en la información disponible; a 350M de escala el riesgo de alucinación es inherentemente alto y debe validarse en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM y de LiteRT-LM.
- Compatibilidad de runtime: LiteRT-LM 0.14 no puede enlazar los buffers de estado de Mamba2; se requiere 0.15 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/granite-4.0-h-350m
- Modelo base (IBM): https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Modelo compañero de 1B: https://huggingface.co/litert-community/granite-4.0-h-1b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue de estado recurrente: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit del fix: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release v0.20.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Ficha de mediciones fp16 (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.0-h-350m-fp16/CARD.md
- Ficha de mediciones int8 (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.0-h-350m-int8/CARD.md
