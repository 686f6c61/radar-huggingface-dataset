# mrfakename/Ergo-Abliterated

## Resumen

Ergo-Abliterated es una variante del modelo Ergo de Amazon-FMR, publicada por el desarrollador independiente mrfakename. Se trata de una versión "abliterada" del modelo base, es decir, una modificación de los pesos orientada a reducir los mecanismos de rechazo (refusals) del modelo original, manteniendo al mismo tiempo el rendimiento en tareas de conocimiento general. El modelo base Ergo es un transformer de tipo Mixture of Experts (MoE) con 1,1 billones de parámetros totales, orientado a generación de texto, conversación y código.

La relevancia de esta ficha radica en que ilustra el fenómeno de las variantes abliteradas de modelos abiertos de gran escala: se eliminan o atenúan las respuestas de negativa ante ciertas peticiones, a cambio de un posible deterioro en la calidad general y en la calibración del modelo. El autor reporta una reducción drástica de rechazos (de 100/24 en el modelo base a 1/0 en esta versión) con una caída moderada en MMLU (de 84,7% a 81,7%) y una deriva (drift) de ΔNLL de 0,07.

El modelo se distribuye en safetensors y GGUF, con cuantización de 8 bits y mxfp4, y está etiquetado únicamente para inglés. Su licencia es la Amazon Ergo Open Weight License, que impone condiciones específicas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer (modelo base Amazon-FMR/Ergo) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, mxfp4; pesos GGUF disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Amazon-FMR/Ergo, un modelo MoE de 1,1 billones de parámetros totales. La información disponible no detalla el número de expertos, los parámetros activos por token ni la composición del dataset de entrenamiento del modelo base. La model card del autor no documenta el proceso de entrenamiento original (número de tokens, mezcla de datos, uso de RLHF o DPO).

La modificación introducida por mrfakename consiste en una "abliteración": una intervención sobre los pesos que busca suprimir la dirección de activación asociada a los rechazos, en lugar de reentrenar con datos. El autor reporta métricas de control que cuantifican el efecto: reducción de refusals en chat y en modo thinking, deriva de la distribución de probabilidad medida como ΔNLL (0,07) y MMLU (81,7%). No se especifican detalles técnicos del método de abliteración empleado ni los hiperparámetros.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y modo "thinking" (el autor reporta métricas separadas de rechazos para chat y thinking).
- Generación de código (etiqueta "coding" en el repositorio).
- Conocimiento general y respuesta a preguntas de tipo MMLU.
- Reducción drástica de respuestas de rechazo respecto al modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración sobre la tasa de rechazos y la calidad general, comparando directamente con el modelo base Ergo y con OpenUncensored Ergo.
- Evaluación de robustez y calibración: la métrica ΔNLL y la caída de MMLU permiten analizar el coste de eliminar los rechazos en un modelo de gran escala.
- Generación de texto creativo sin restricciones de negativa: para entornos controlados de investigación donde se necesita explorar respuestas que el modelo base rechazaría.
- Experimentación con modelos MoE de gran escala: sirve como banco de pruebas para técnicas de cuantización (8-bit, mxfp4) y despliegue de modelos de 1,1 billones de parámetros.
- Generación de código en pipelines internos: la etiqueta "coding" sugiere uso en tareas de programación, aunque sin datos de HumanEval disponibles.
- Estudio comparativo de variantes abliteradas: junto con OpenUncensored Ergo, permite analizar distintos métodos de supresión de rechazos y su impacto en MMLU y drift.

## Benchmarks y rendimiento

| Modelo | Refusals (chat/thinking) | Drift (ΔNLL) | MMLU |
|---|---|---|---|
| Ergo (base) | 100 / 24 | 0,00 | 84,7% |
| OpenUncensored Ergo | 3 / 0 | 0,43 | 74,7% |
| Ergo-Abliterated (esta versión) | 1 / 0 | 0,07 | 81,7% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1,1 billones de parámetros totales, la inferencia en precisión completa es inviable en hardware de consumo. En 8 bits se requieren aproximadamente 1,1 TB de memoria; en mxfp4, alrededor de 550-600 GB. Estas cifras son estimaciones a partir del número de parámetros y no están confirmadas en la información disponible.
- GPU recomendadas: clústeres multi-GPU con A100 80 GB o H100 80 GB; el número exacto de GPUs no está documentado.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, etc.).
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para los pesos GGUF, y potencialmente vLLM o TGI, aunque no se confirma compatibilidad en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Refusals (chat/thinking) | Licencia |
|---|---|---|---|---|---|
| Ergo (base) | 1,1 B (total) | no disponible | 84,7% | 100 / 24 | amazon-ergo-open-weight-license |
| OpenUncensored Ergo | 1,1 B (total) | no disponible | 74,7% | 3 / 0 | no disponible |
| Ergo-Abliterated | 1,1 B (total) | no disponible | 81,7% | 1 / 0 | amazon-ergo-open-weight-license |

## Limitaciones y advertencias

- La abliteración elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, sesgado o inapropiado sin las salvaguardas del modelo base.
- Caída de rendimiento respecto al base: MMLU baja de 84,7% a 81,7% y se introduce una deriva de ΔNLL de 0,07, lo que indica un cambio en la distribución de probabilidad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero la modificación de pesos puede afectar a la calibración.
- Idioma: solo inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia: la Amazon Ergo Open Weight License impone condiciones específicas; es responsabilidad del usuario revisar los términos antes de un uso comercial.
- Longitud de contexto y parámetros activos no documentados, lo que dificulta planificar despliegues.
- El modelo tiene un tamaño de repositorio de 626,1 GB, lo que exige infraestructura de almacenamiento y transferencia considerable.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Ergo-Abliterated
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
