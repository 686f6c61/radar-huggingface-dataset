# litert-community/decider-0.8b-LiteRT

## Resumen
`decider-0.8b-LiteRT` es la conversión a LiteRT-LM del modelo `Mapika/decider-0.8b`, un modelo híbrido de decisión con salida estructurada. No genera texto libre: emite decisiones tipadas con probabilidades calibradas por opción (tareas de tipo choice, score y noul). Está orientado a la clasificación y el enrutamiento de prompts estructurados en inglés, con un único pase de inferencia.

La arquitectura combina 18 capas de atención lineal y 6 capas de atención completa, con una ventana máxima de 4.096 tokens por fila renderizada. Deriva de `Qwen/Qwen3.5-0.8B-Base` mediante ajuste fino, con 0,8B parámetros nominales. El repositorio incluye dos ficheros liteRT: fp16 (1,63 GB) y dynamic-int8 (0,96 GB).

Su relevancia práctica está en la ejecución en dispositivos: el fichero int8 funciona en la CPU y la GPU de Android y en la GPU Metal de los Mac, mientras que el fp16 está pensado para CPU de escritorio por su fidelidad a las probabilidades del modelo original. Es una alternativa ligera para decidir o puntuar sin generar texto, integrable en endpoints estilo `/v1/systemone`.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida con atención lineal y atención completa (18 capas de atención lineal y 6 de atención completa; gated DeltaNet) |
| Parámetros totales | 0,8B (nominal; 0,8b según el id del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 4.096 tokens por fila renderizada |
| Tipos de cuantización | FP16 (fucandad de pesos completamente conectados y embeddings, cómputo en float) y dynamic-int8 (pesos dense int8 más embeddings int8 CHANNELWISE; convoluciones y la regla delta permanecen en float) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`decider-0.8b_fp16.litertlm`, `decider-0.8b_int8.litertlm`); el modelo base original está en pesos HF (no disponible archivo concreto en la información) |

## Arquitectura y entrenamiento
El modelo es una arquitectura híbrida de transformer con 18 capas de atención lineal y 6 capas de atención completa, etiquetada como gated DeltaNet, y con una ventana máxima de 4.096 tokens por fila. Se basa en `Qwen/Qwen3.5-0.8B-Base` y fue ajustada finamente para producir decisiones tipadas en un solo pase: choice (entre 2 y 255 opciones), score (entre 2 y 10 niveles) y noul (probabilidad de sí). La pregunta score se expande en una fila sí/no por nivel, de forma que la salida se compone de filas independientes.

En la conversión a LiteRT-LM se usan plantillas de prompt de identidad, sin token de inicio, token de fin 248044, `ExecutorMetadata` con 48 buffers de estado y preferencia de activaciones fp32. El fichero fp16 aplica casting a fp16 de los pesos completamente conectados y de embeddings con cómputo float; el int8 aplica cuantización dinámica int8 en las capas completamente conectadas y embeddings int8 CHANNELWISE, manteniendo las convoluciones y la regla delta en float. Se conoce la receta del pipeline base (ajuste desde Qwen3.5-0.8B-Base) pero no se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. En el repo se publican 40 fixtures sintéticos en inglés que generan 120 filas independientes (incluida una de 255 opciones) y las salidas oráculo en fp32.

## Capacidades
- Emisión de decisiones estructuradas de un único pase: elección (choice, 2-255 opciones), puntuación (score, 2-10 niveles) y probabilidad de «sí» (noul).
- Probabilidades calibradas por opción, con salida de opción más probable y probabilidades por nivel.
- Enrutamiento y clasificación de tickets o consultas tipo «quién debería gestionar esto», «¿se ha solicitado un reembolso?».
- Puntuación de preguntas binarias y de niveles ordenados en un rango acotado.
- Procesamiento de entradas hasta 4.096 tokens por fila renderizada (prefill troceado exact-fit en CPU).
- No genera texto libre: no es un modelo de chat generativo.
- Sin soporte documentado de tool calling, agentes, visión, audio ni casos multi-paso autónomos más allá de la decisión por fila.
- Capacidad multilingüe: solo inglés declarado.

## Casos de uso
- Enrutamiento de tickets de soporte: se pasa el texto del ticket como estado y plantillas de decisión con opciones de departamento (choice), la probabilidad de petición de reembolso (noul) y el nivel de frustración (score), y se usa la opción con mayor probabilidad para asignar el equipo. El modelo está entrenado y evaluado para este patrón exacto (el ejemplo publicado asigna 0,9996 a billing y 0,9611 a refund-request en fp32).
- Clasificación de leads o formularios en movilidad: en Android o Mac con el fichero int8 se puede puntuar urgencia o categoría de una consulta sin servidor externo, aprovechando la huella de menos de 1 GB.
- Moderación y triaje de contenido: decisiones binarias y multinivel con umbrales calibrados para priorizar colas de revisión humana según probabilidad de «sí».
- Automatización de encuestas o formularios estructurados: para cada respuesta free-text se pide una choice entre categorías predefinidas y un score de satisfacción de 2 a 10 niveles.
- Enrutado de peticiones en un backend interno: el checkout de decisión permite sustituir reglas manuales por puntuaciones calibradas en tareas de sí/no (por ejemplo, detección de intención de cancelación).
- Inferencia offline en dispositivo para clasificación de documentos cortos: con el fichero fp16 en CPU de escritorio se obtienen probabilidades próximas al original (diferencias máximas de 6,6e-06 en 120 filas del corpus de validación).
- Evaluación de cortes en pipelines de datos: aplicar el modelo para preguntar «¿es este texto una queja?» sobre fragmentos de hasta 4.096 tokens sin recurrir a un LLM generativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos publicados son de acuerdo de conversión frente al oráculo fp32:

| Fichero | Backend / esquema | Filas | Argmax idéntico | Empates | Máx. \|Δp\| | p95 \|Δp\| | Mediana \|Δp\| | Filas > 0,02 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| fp16 | CPU / exact-fit | 120 | 120/120 | 0 | 6,61611557e-06 | 3,06963921e-06 | 1,1920929e-07 | 0 |
| int8 | CPU / exact-fit | 120 | 117/120 | 0 | 0,159999788 | 0,067937851 | 0,00210475922 | 27 |
| int8 | CPU / one padded prefill | 119 | 116/119 | 0 | 0,129208088 | 0,0709148347 | 0,00181061029 | 25 |
| int8 | Metal GPU / one padded prefill | 119 | 118/119 | 0 | 0,0731657743 | 0,0250394106 | 0,000544799026 | 10 |

El fp16 reproduce el argmax en las 120 filas y mantiene las probabilidades prácticamente idénticas al oráculo fp32. El int8 en CPU se desvía con 27 de 120 filas por encima de 0,02 de diferencia absoluta; en la GPU Metal el número baja a 10 de 119. Para la fidelidad de probabilidades upstream se recomienda el fichero fp16. En el CLI de referencia, con fp16, se coincidió en los 40 diccionarios de respuesta de los fixtures con tolerancia 1e-4 tras el redondeo upstream (36 exactos).

## Requisitos de hardware
- VRAM/RAM estimada: el fichero int8 ocupa 0,96 GB y el fp16 ocupa 1,63 GB; como el modelo es de 0,8B, es viable en memoria de dispositivos móviles. Los 48 buffers de estado añaden una huella adicional no cuantificada en la información.
- GPU recomendadas: GPU Metal de los Mac, GPU de Snapdragon Galaxy S26 y CPU de Android para el fichero int8. CPU de escritorio para el fp16. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en hardware de consumo: sí, en móviles Android modernos y Mac; no se identifica una recipiente de GPU de consumo concreta más allá de las mencionadas.
- Opciones de despliegue: LiteRT-LM ≥0.15 (la operación describe y engine se verificó en 0.17.1), `ai-edge-litert` 2.2.0 para leer el grafo de referencia, runtime LiteRT-LM con ejecución en CPU o GPU Metal. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica una limitación operativa: en GPU usar solo hasta 1.024 tokens y una única regla de alimentación (un solo prefill troceado/padded); textos más largos requieren CPU.
- Nota numérica: el int8 en CPU cuantiza dinámicamente las activaciones de las capas completamente conectadas; en GPU calcula con los pesos int8 en float.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `litert-community/decider-0.8b-LiteRT` (este) | 0,8B | 4.096 tokens por fila | Decisiones tipadas con probabilidades; sin texto libre | Apache-2.0 | LiteRT-LM, dos ficheros (fp16 e int8) |
| `Mapika/decider-0.8b` | 0,8B | No disponible | Mismo decider original | No disponible en la información | Hugging Face (origen) |
| `Qwen/Qwen3.5-0.8B-Base` | 0,8B | No disponible | Modelo base generativo | No disponible en la información | Hugging Face |
| `litert-community/Qwen3.5-0.8B` | 0,8B | No disponible | Clasificación y generación (en LiteRT-LM) | No disponible en la información | Hugging Face (fichero int8 citado) |

No hay datos de rendimiento comparables en la información disponible para cuantificar la superioridad o no de este modelo frente a los anteriores.

## Limitaciones y advertencias
- Solo inglés (`language: en`); no se han validado otros idiomas.
- No genera texto: cualquier caso que requiera respuesta redactada debe usar otro modelo.
- Límite de 4.096 tokens por fila renderizada; entradas más largas no caben en una fila y requieren partición.
- En GPU solo hasta 1.024 tokens y una sola regla de alimentación; por encima hay que usar CPU.
- El fichero int8 altera las probabilidades: hasta 27 de 120 filas superan 0,02 de diferencia frente al original fp32 en CPU exact-fit (máximo 0,16). Usa fp16 si las probabilidades calibradas son críticas.
- Las mediciones publicadas son de acuerdo de conversión, no de precisión real de la tarea ni de calibración con tráfico real.
- Riesgo de alucinación inherente al modelo: aunque emite probabilidades, no dispone de criterios de abstención documentados.
- Dependencia de versiones: se exige LiteRT-LM ≥0.15 y `ai-edge-litert` 2.2.0 para lectura; versiones anteriores pueden no soportar la vinculación de estado híbrido.
- No se detallan sesgos específicos ni composición de los datos de entrenamiento.
- Licencia Apache-2.0 permite uso comercial; el ajuste fino y las obligaciones del modelo base deben verificarse en el repositorio de `Mapika/decider-0.8b`.

## Enlaces
- Modelo: https://huggingface.co/litert-community/decider-0.8b-LiteRT
- Fichero fp16: https://huggingface.co/litert-community/decider-0.8b-LiteRT/blob/main/decider-0.8b_fp16.litertlm
- Fichero int8: https://huggingface.co/litert-community/decider-0.8b-LiteRT/blob/main/decider-0.8b_int8.litertlm
- Checksums: https://huggingface.co/litert-community/decider-0.8b-LiteRT/blob/main/SHA256SUMS
- Ejemplo `systemone`: `reference/fixtures/systemone_example.json`
- Corpus de 40 fixtures: `reference/fixtures/fixtures.json`
- Salidas oráculo fp32: `reference/fixtures/oracle_fp32.json`
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Modelo original Qwen base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Conversión LiteRT de Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
