# aofusa/jp-tiny-chat-c2-lfm25-230m-jis1-c2

## Resumen

`aofusa/jp-tiny-chat-c2-lfm25-230m-jis1-c2` es una ficha de un modelo de conversación japonés diminuto publicado por el usuario `aofusa`, derivado por ajuste fino de `LiquidAI/LFM2.5-230M`. Se presenta explícitamente como una prueba de concepto (PoC, *stage 1*) orientada a conversación cotidiana en japonés con una restricción de codificación muy estricta: todas las salidas deben ser compatibles con CP932 y limitadas al primer nivel de kanji JIS (JIS X 0208 nivel 1), con una longitud máxima de 140 caracteres por respuesta.

El interés del proyecto no reside en su capacidad de razonamiento —el propio autor documenta resultados muy bajos en JCommonsenseQA (40,0 %), JMMLU (22,0 %) y Japanese MT-Bench (1,2/10)— sino en la demostración de una pipeline de filtrado lingüístico: el modelo alcanza un 100,0 % de conformidad con JIS1/CP932 y un 100,0 % de respuestas de 140 caracteres o menos. Con 175,17 M de parámetros de pesos y un repositorio de 0,8 GB, es un caso de estudio útil para quienes trabajen en modelos ultrapequeños, restricciones de vocabulario y despliegue local en entornos con recursos mínimos.

La arquitectura heredada es la de LFM2.5, de LiquidAI, con un vocabulario reducido de 12 288 tokens. El modelo se publica en safetensors y en varias cuantizaciones GGUF, lo que facilita su ejecución en CPU y GPU de gama baja. La licencia es la LFM Open License v1.0, con atribución obligatoria a LiquidAI y a las fuentes de datos empleadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2.5 (LiquidAI, familia LFM2); detalles internos de capas no disponibles |
| Parámetros totales | 175.167.232 (175,17 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ4_XS, Q2_K, Q4_K_M, Q8_0 |
| Idiomas soportados | japonés (ja) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (334,1 MB) y GGUF |

Tamaños GGUF declarados por el autor: IQ4_XS 93,2 MB, Q2_K 65,8 MB, Q4_K_M 101,8 MB y Q8_0 178,1 MB. Vocabulario: 12 288 tokens. Tamaño del repositorio: 0,8 GB.

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `LiquidAI/LFM2.5-230M`, por lo que hereda la arquitectura LFM2.5 de LiquidAI; la model card no aporta detalles adicionales sobre número de capas, tipo de atención, dimensiones ocultas ni contexto máximo. El vocabulario se reduce a 12 288 tokens y el tokenizador es de tipo ByteLevel BPE, un detalle relevante porque genera tokens de bytes de compatibilidad que pueden producir salidas fuera del conjunto JIS1 si no se restringen en la decodificación.

El ajuste fino se realizó sobre datos sintéticos de chat en japonés generados con `google/gemma-4-31B-it` (licencia Apache 2.0), complementados con Wikipedia japonesa filtrada a JIS1 (`wikimedia/wikipedia`, fichero 20231101.ja, CC BY-SA 4.0). La model card no documenta el número de tokens de entrenamiento, la composición exacta del dataset, la técnica de optimización (SFT, DPO, RLHF) ni hiperparámetros. La innovación destacable es de ingeniería lingüística más que de modelado: el autor publica `banned_output_token_ids.json` con 34 identificadores de tokens de bytes de compatibilidad para prohibir, mediante `logit_bias` a -100, cualquier salida no conforme a JIS1 en `llama-server` y otros motores compatibles con ese parámetro.

## Capacidades

- Conversación cotidiana breve en japonés, con respuestas limitadas a 140 caracteres.
- Generación de texto restringida al repertorio de caracteres CP932 y kanji JIS de primer nivel (conformidad medida del 100,0 %).
- Control opcional de tokens prohibidos vía `logit_bias` para forzar la conformidad estricta con JIS1 en decodificación.
- Inferencia en GGUF con `llama-server` y compatibilidad declarada con endpoints del Hub (`endpoints_compatible`).
- No soporta: generación de código, conocimientos especializados, textos largos ni idiomas distintos del japonés (indicado explícitamente por el autor).
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de pensamiento o etiquetas think: no documentado.

## Casos de uso

- Demostración de filtrado de vocabulario en producción: usar el modelo como banco de pruebas para validar una pipeline de `logit_bias` que garantice salidas 100 % compatibles con CP932/JIS1 antes de aplicar la misma técnica a modelos mayores en sistemas heredados japoneses.
- Sistemas embebidos con interfaz japonesa: con 65,8 MB en Q2_K o 101,8 MB en Q4_K_M, el modelo cabe en dispositivos con pocos cientos de megabytes de memoria y puede ofrecer respuestas de saludo y small talk en paneles, kioscos o electrodomésticos conectados.
- Generación de respuestas cortas para SMS y notificaciones: la restricción de 140 caracteres encaja con mensajes de longitud fija de operadores japoneses y con campos de longitud limitada en formularios o ERP.
- Prototipado rápido de chatbots de dominio acotado: sirve para iterar sobre prompts, plantillas de conversación y ajustes de decodificación antes de invertir en un modelo de mayor tamaño, dado su bajo coste de inferencia (197,7 tok/s medidos en Q4_K_M).
- Validación de corpus sintéticos: el par de modelos (generador `gemma-4-31B-it` y este modelo filtrado) permite estudiar la degradación de calidad al imponer restricciones de conjunto de caracteres en el entrenamiento.
- Experimento educativo sobre ajuste fino: por su tamaño, se puede reentrenar o adaptar en una única GPU de consumo, lo que lo convierte en un caso práctico para enseñar destilación de datos sintéticos y control de salida a nivel de token.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación PoC; Q4_K_M medido con `lfm25_230m_jis1_c2_q4_k_m.gguf`):

| Benchmark | Resultado |
|---|---|
| JIS1/CP932準拠率 (conformidad) | 100,0 % |
| 140文字以内率 (longitud <= 140 caracteres) | 100,0 % |
| Velocidad de inferencia (Q4_K_M) | 197,7 tok/s |
| JCommonsenseQA | 40,0 % |
| JGLUE JNLI | 65,0 % |
| JMMLU (extracto) | 22,0 % |
| Japanese MT-Bench (conversacional) | 1,2 / 10,0 |

Referencia del mismo arnés de evaluación: `gemma-4-31B-it` obtiene JCommonsenseQA 97,0 %, JNLI 81,0 %, JMMLU 83,0 % y MT-Bench 7,2/10. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1 GB en Q2_K, 0,1 GB en IQ4_XS, 0,1–0,2 GB en Q4_K_M y 0,2 GB en Q8_0, más la sobrecarga del motor y del contexto.
- GPU recomendadas: cualquier GPU con más de 1–2 GB de VRAM, incluidas GTX 1650, RTX 3050 o superiores; también funciona íntegramente en CPU.
- Cabe sobradamente en GPU de consumo; en GPUs de gama alta (RTX 4090, A100, H100) el cuello de botella será la latencia del decodificador, no la memoria.
- Opciones de despliegue: `llama.cpp` y `llama-server` (el autor cita este motor y el uso de `logit_bias`), formatos GGUF compatibles con Ollama y otros frontales basados en llama.cpp; endpoints del Hub compatibles según los tags. vLLM y TGI no están documentados para esta arquitectura en la información disponible.
- Rendimiento medido: 197,7 tok/s con Q4_K_M sobre el banco de pruebas del autor; el hardware exacto no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `aofusa/jp-tiny-chat-c2-lfm25-230m-jis1-c2` | 175,17 M | no disponible | LFM Open License v1.0 | Chat japonés PoC filtrado a JIS1/CP932 |
| `LiquidAI/LFM2.5-230M` (base) | ~230 M nominales; 175,17 M en pesos | no disponible | LFM Open License v1.0 | Modelo base generalista de LiquidAI |
| `google/gemma-4-31B-it` | 31 B (tamaño nominal) | no disponible | Apache 2.0 | Modelo generalista; usado aquí como generador de datos y referencia |

No hay datos comparativos publicados frente a otros modelos tiny japoneses (por ejemplo, variantes de Gemma o Qwen ajustadas al japonés). La única comparación documentada es la del apartado de benchmarks, donde el modelo base de 31 B supera ampliamente a este PoC en tareas de conocimiento y conversación, mientras que este último gana en conformidad a JIS1 y en coste de inferencia.

## Limitaciones y advertencias

- Modelo de prueba de concepto: el autor declara explícitamente que no sirve para programación, conocimiento especializado, generación de textos largos ni idiomas distintos del japonés.
- Rendimiento muy limitado en tareas de conocimiento y sentido común (JMMLU 22,0 %, JCommonsenseQA 40,0 %, MT-Bench 1,2/10); riesgo alto de respuestas incoherentes o irrelevantes.
- Riesgo de alucinación elevado en preguntas factuales, dado el tamaño y la calidad de los datos de entrenamiento.
- Restricción fuerte de longitud (140 caracteres): trunca cualquier necesidad de respuesta extensa y no es adecuada para resúmenes, explicaciones o multi-turno profundo.
- La salida solo es conforme a JIS1 si se aplica el filtrado de tokens descrito; sin `logit_bias` sobre `banned_output_token_ids.json`, pueden aparecer bytes fuera de CP932 por efecto del tokenizador ByteLevel BPE.
- Licencia LFM Open License v1.0: revisar los términos antes de uso comercial; exige atribución a LiquidAI y a las fuentes de datos (Wikipedia japonesa bajo CC BY-SA 4.0 y datos sintéticos de `google/gemma-4-31B-it`).
- Sin datos de sesgos, evaluación de seguridad, contexto máximo ni requisitos documentados para producción.
- Repositorio recién creado (descargas 0, likes 0): no cuenta con validación de la comunidad ni mantenimiento acreditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aofusa/jp-tiny-chat-c2-lfm25-230m-jis1-c2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Generador de datos sintéticos: `google/gemma-4-31B-it` (referenciado en la model card; enlace al repositorio no incluido en la información disponible)
- Corpus de Wikipedia japonesa: `wikimedia/wikipedia` (fichero 20231101.ja, CC BY-SA 4.0)
- Repositorio de fichas de tokens prohibidos mencionado: `banned_output_token_ids.json` (incluido en el repositorio del modelo)
