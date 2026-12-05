# eval-apply/silvann_tq_D8_ministral_3_14b

## Resumen

silvann_tq_D8_ministral_3_14b es una reempaquetación cuantizada del modelo Ministral-3-14B-Instruct-2512 de Mistral AI, publicada por el usuario eval-apply. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del modelo original de Mistral, pero almacenados en un formato propietario denominado `silvann-packed-v3`, pensado para ser leído por el motor de inferencia SiLVANN (el intérprete GPU de Eval-Apply y su librería de redes neuronales). Cada matriz de capa se guarda a 8 bits por peso mediante TurboQuant, con una escala por fila, y cada matriz se rota sobre su eje de entrada con una rotación bloqueada de Hadamard y signos.

El resultado ocupa aproximadamente 13,5 GB, frente a los ~28 GB que requeriría el modelo en bf16/fp16, lo que reduce a la mitad el espacio en disco y la memoria necesaria para cargarlo. El autor reporta 26 tokens por segundo en decodificación sobre una única AMD Instinct MI50, y una perplejidad de 0,763 bits por byte en WikiText-2 (16 ventanas de 512 tokens). La ventana de contexto es la del modelo original, limitada por la memoria de la tarjeta: cada 100 MB de VRAM albergan unas 625 posiciones de contexto.

La relevancia de esta ficha es acotada pero clara: demuestra una vía de cuantización a 8 bits con rotaciones Hadamard que preserva calidad razonable y permite ejecutar un modelo de 14B en hardware de gama alta con aceleradores AMD, aunque a costa de un formato no estándar que exige el runtime propietario de SiLVANN y no es compatible con transformers, vLLM ni llama.cpp. Solo se incluye el modelo de texto; el codificador de visión del modelo original no está presente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Ministral-3-14B-Instruct-2512; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 14B (segun el nombre y el modelo base) |
| Parametros activos | no aplica (modelo denso, `D8` indica denso a 8 bits) |
| Longitud de contexto | La del modelo base, limitada por memoria: ~625 posiciones por cada 100 MB de VRAM |
| Tipos de cuantizacion | 8 bits por peso (TurboQuant, escala por fila) en matrices de capa, embedding y head; normas sin perdida |
| Idiomas soportados | no disponible (los del modelo base, no detallados en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | `silvann-packed-v3` (`pack.json`, `layers/NNN/`, `global.pkl`); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Ministral-3-14B-Instruct-2512, un transformer denso de 14 000 millones de parámetros de Mistral AI. Esta publicación no entrena ni ajusta nada: se limita a recomprimir los pesos. La innovación técnica está en el codec de almacenamiento. Cada matriz de capa se cuantiza a 8 bits con TurboQuant usando una escala por fila, y antes de la cuantización se aplica una rotación bloqueada de Hadamard y signos sobre el eje de entrada, una técnica que reparte la energía de los valores y reduce los valores atípicos, mejorando la fidelidad de la cuantización. El embedding y la cabeza de salida también van a 8 bits, mientras que las normas se conservan sin pérdida.

No hay información sobre el dataset de entrenamiento, el número de tokens, ni sobre procesos de RLHF o DPO en la información proporcionada; todo ello corresponde al modelo original de Mistral, no a esta publicación. El repositorio incluye el tokenizador, la plantilla de chat, el system prompt y las configuraciones originales, de modo que el comportamiento conversacional debería ser el del modelo base, salvo por la degradación introducida por la cuantización a 8 bits.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo instruct de Mistral, incluyendo conversación multi-turno y seguimiento de instrucciones.
- Generación de código y matemáticas: no hay datos específicos en la información proporcionada, pero son capacidades esperables del modelo base.
- Tool calling / function calling: no confirmado en la información proporcionada; depende de la plantilla de chat original, que se incluye.
- Agentes y razonamiento multi-paso: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües: no detalladas; dependen del modelo base.
- Visión: no disponible. El codificador de visión del modelo original no está incluido; solo se empaquetó el modelo de texto.
- Modo thinking: no se menciona en la información proporcionada.

## Casos de uso

- Inferencia de un modelo de 14B en una sola GPU AMD de gama alta: con 13,5 GB de pesos, cabe en tarjetas con 16 GB o más y permite desplegar un modelo instruct de 14B sin recurrir a cuantizaciones de 4 bits, manteniendo mayor fidelidad.
- Experimentación con cuantización a 8 bits y rotaciones Hadamard: útil para investigadores que quieran reproducir o evaluar el codec TurboQuant y comparar la perplejidad frente a otras técnicas de cuantización.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas del runtime SiLVANN frente a vLLM o llama.cpp en términos de throughput (26 tok/s en MI50) y calidad (0,763 bpb en WikiText-2).
- Despliegue en entornos con VRAM ajustada: el modelo permite reservar memoria para el contexto de forma proporcional (unas 625 posiciones por cada 100 MB), lo que facilita ajustar la ventana de contexto al hardware disponible.
- Generación de texto y asistentes conversacionales en producción sobre hardware AMD Instinct: el formato está pensado para el intérprete GPU de Eval-Apply, por lo que encaja en infraestructuras que ya usen ese stack.
- Archivado y distribución de pesos con licencia Apache 2.0: al ocupar la mitad que el modelo original, reduce costes de almacenamiento y transferencia en espejos internos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Perplejidad en WikiText-2 | 0,763 bits por byte | 16 ventanas de 512 tokens |
| Velocidad de decodificación | 26 tokens/s | Una AMD Instinct MI50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor remite a la página de resultados de SiLVANN para la tabla completa, que no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,5 GB solo para los pesos; hay que sumar la memoria del contexto (unas 625 posiciones por cada 100 MB adicionales).
- GPU recomendadas: AMD Instinct MI50 (medida reportada), y en general aceleradores con 16 GB o más de VRAM compatibles con el runtime SiLVANN.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; el formato requiere el runtime propietario, no probado en RTX 4090 u otras tarjetas de consumo en la información proporcionada.
- Opciones de despliegue: únicamente el runtime SiLVANN; no es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26 tokens/s en decodificación sobre una MI50; no hay datos de prefill ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silvann_tq_D8_ministral_3_14b | 14B | El del base, limitado por VRAM | `silvann-packed-v3`, 8 bits | Apache 2.0 | Solo runtime SiLVANN |
| mistralai/Ministral-3-14B-Instruct-2512 | 14B | El del modelo original | safetensors (bf16/fp16) | Apache 2.0 | transformers, vLLM, llama.cpp (via conversion) |
| Cuantizaciones GGUF de Ministral-3-14B | 14B | El del modelo original | GGUF (Q8_0, Q4_K_M, etc.) | Apache 2.0 | llama.cpp, Ollama |

La comparación cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos solo los lee el runtime SiLVANN; no se pueden cargar con transformers, vLLM ni llama.cpp, lo que limita la portabilidad y ata el despliegue a un único motor.
- Sin visión: el codificador de visión del modelo original no está incluido, por lo que no se pueden usar entradas de imagen.
- Degradación por cuantización: aunque el autor reporta 0,763 bpb en WikiText-2, no se ofrecen comparaciones con el modelo en bf16 para cuantificar la pérdida real en tareas de razonamiento o código.
- Contexto dependiente de VRAM: la ventana útil queda limitada por la memoria de la tarjeta (unas 625 posiciones por cada 100 MB), lo que puede ser insuficiente para casos de contexto largo.
- Riesgo de alucinación: inherente al modelo base; no hay evaluaciones específicas de esta versión cuantizada.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo original de Mistral.
- Licencia: Apache 2.0, lo que permite uso comercial, pero el autor recuerda que la autoría del modelo es de Mistral AI y que este repositorio solo cambia el almacenamiento de los pesos.
- Soporte limitado: 141 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D8_ministral_3_14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Página de resultados de SiLVANN: mencionada en la model card, sin URL disponible en la información proporcionada.
