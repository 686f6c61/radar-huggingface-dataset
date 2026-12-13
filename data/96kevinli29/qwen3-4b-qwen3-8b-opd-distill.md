# 96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill

## Resumen

Qwen3-4B-Qwen3-8B-OPD-Distill es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen3-4B-Base mediante un proceso de destilacion on-policy a partir de Qwen3-8B en modo thinking. Lo desarrolla el autor 96kevinli29 junto con la comunidad Sea-Fill, y esta pensado especificamente para razonamiento matematico de cadena larga (long chain-of-thought). El modelo resuelve el problema de que los modelos pequenos fallan en problemas matematicos dificiles cuando se les da un presupuesto de respuesta largo, mejorando la fiabilidad del primer intento sin aumentar el techo de capacidad.

La arquitectura es un transformer denso de la familia Qwen3 con 4.022.468.096 parametros totales segun los pesos en safetensors, ventana de contexto de 32.768 tokens (usada en la configuracion de vLLM) y licencia Apache 2.0. Su relevancia actual reside en que demuestra empiricamente que la destilacion on-policy (KL inversa por token contra el profesor) a escala pequena mejora sustancialmente pass@1 en matematicas competitivas (AIME 2026 pasa de 15,8 a 31,3) mientras el techo pass@120 se mantiene practicamente igual.

El modelo genera sus razonamientos dentro de etiquetas think y emite la respuesta final en un bloque `\boxed{}`. Esta disenado exclusivamente para matematicas: no esta ajustado para seguridad conversacional ni para uso de herramientas, por lo que su ambito de aplicacion en produccion es acotado y especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de vLLM indicada por el autor) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; el repo contiene safetensors en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, sobre el que se aplico primero un SFT con soluciones de DeepSeek-R1, dando lugar al checkpoint intermedio Qwen3-4B-R1-SFT. Sobre ese punto de partida se realizo una destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor (Qwen3-8B en modo thinking) mediante KL inversa por token, usando las top-64 log-probabilidades del profesor. El entrenamiento duro 142 pasos sobre 13.597 problemas de DAPO-Math-17k, con respuestas limitadas a 7.168 tokens, semilla 2 y el framework verl.

El formato de chat sigue la plantilla de Qwen: el turno del asistente es un bloque de etiquetas think seguido de la solucion final, y se anade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}." El token de fin de secuencia se fija a `<|im_end|>`. La innovacion tecnica destacable es el uso de destilacion on-policy a escala pequena con profesor de solo el doble de tamano, midiendo tanto pass@1 como pass@120 para separar mejora de fiabilidad de mejora de techo de capacidad.

## Capacidades

- Generacion de texto y razonamiento matematico de cadena larga (long chain-of-thought) en modo thinking.
- Resolucion de problemas de competicion: aritmetica modular, algebra, conteo, problemas tipo AMC y AIME.
- Tareas de razonamiento algorithmic (BBH: counting objects, word sorting, Dyck languages).
- Emision de respuesta final estructurada en bloque `\boxed{}` para extraccion automatica.
- Soporte de tool calling / function calling: no soportado de forma explicita (el autor indica que no esta ajustado para uso de herramientas).
- Soporte de agentes y razonamiento multi-paso: no soportado de forma nativa; el razonamiento multi-paso se limita al propio CoT.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking con presupuesto de tokens configurable (hasta 30.720 tokens en evaluacion); sin vision ni audio.

## Casos de uso

- Evaluacion de pipelines de razonamiento matematico: el modelo sirve como sujeto de prueba para medir pass@1 y pass@120 en benchmarks tipo AIME o AMC, con scoring estricto que exige cierre de etiquetas think y respuesta correcta en `\boxed{}`.
- Generacion de soluciones paso a paso para datasets de entrenamiento: dado su formato de salida consistente, se puede usar para producir cadenas de razonamiento matematico etiquetadas y verificar la respuesta final de forma automatica.
- Tutoria matematica offline en ingles: con 32.768 tokens de contexto puede mantener explicaciones largas de problemas de competicion, aunque sin garantias de seguridad conversacional.
- Investigacion en destilacion: es un checkpoint de referencia para reproducir experimentos de destilacion on-policy a escala pequena comparando contra Qwen3-4B-R1-SFT y Qwen3-4B-Base.
- Verificacion de soluciones simbolicas: integrado en un pipeline que extrae el contenido de `\boxed{}` y lo compara con la respuesta de referencia mediante un checker simbolico.
- Generacion de distractores y variantes de problemas: el modelo puede producir soluciones largas y variadas sobre los mismos problemas de DAPO-Math-17k, utiles para aumentar la diversidad de un corpus de entrenamiento.
- Despliegue en entornos con VRAM limitada: al ser un modelo de 4.000 millones de parametros en BF16 (unos 8 GB), cabe en GPUs de consumo para inferencia por lotes pequenos con vLLM.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0,6, scoring estricto. Presupuesto de respuesta de 30.720 tokens para AMC23 y AIME 2026, 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras cada uno). Celdas en pass@1 / pass@120 en % (BBH en pass@1 / pass@8).

| Modelo | GSM8K | AMC23 | AIME 2026 | BBH |
|---|---|---|---|---|
| Qwen3-4B-Base | 76,0 / 99,0 | 43,5 / 92,5 | 8,2 / 40,9 | 22,4 / 53,2 |
| Qwen3-4B-R1-SFT | 90,0 / 98,5 | 54,4 / 95,0 | 15,8 / 55,7 | 40,6 / 63,3 |
| Qwen3-4B-Qwen3-8B-OPD-Distill | 89,2 / 97,0 | 72,2 / 95,0 | 31,3 / 73,1 | 47,4 / 69,3 |

La mejora principal se concentra en pass@1 sobre problemas dificiles (AIME 2026: +15,5 puntos frente al SFT; AMC23: +17,8 puntos), mientras que el techo pass@120 sube de forma mucho mas moderada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos; con cache KV para 32.768 tokens de contexto se recomienda al menos 16-24 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia por lotes con contexto largo; RTX 4090 (24 GB) suficiente para una peticion con contexto completo en BF16.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 16 GB si se reduce el contexto o se cuantiza a 8 bits (la cuantizacion no la publica el autor, habria que generarla).
- Opciones de despliegue: vLLM (configuracion oficial del autor con `max_model_len=32768`), transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles. llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible; el autor no publica mediciones. El coste practico es alto por la generacion de hasta 30.720 tokens de razonamiento por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2026 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Qwen3-8B-OPD-Distill | 4,02 B | 32.768 | 31,3 | Apache 2.0 | Hugging Face |
| Qwen3-4B-R1-SFT | 4,02 B | 32.768 (heredado) | 15,8 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4,02 B | 32.768 (heredado) | 8,2 | Apache 2.0 | Hugging Face |

Las tres alternativas comparten tamano y familia; la diferencia esta en el post-entrenamiento. Frente a modelos de razonamiento de otros laboratorios del mismo orden de parametros no hay datos comparables en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- Entrenado solo en matematicas: no esta ajustado para seguridad conversacional, tool use ni tareas generales de chat.
- Riesgo de alucinacion en problemas fuera de distribucion: el modelo puede generar razonamientos largos y plausibles con una respuesta final incorrecta.
- Con presupuestos de respuesta largos, algunas respuestas a problemas dificiles se cortan antes de cerrar etiquetas think y dar la respuesta, lo que el scoring estricto cuenta como fallo.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Ventana de contexto de 32.768 tokens: problemas que requieran mas contexto no estan soportados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el ambito realista es investigacion y evaluacion; no hay garantias de robustez para produccion en dominios ajenos a las matematicas.
- El modelo depende de la plantilla de chat de Qwen y del sufijo de prompt con `\boxed{}`; usarlo fuera de ese formato degrada la calidad de las respuestas.
- No se publican variantes cuantizadas ni mediciones de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill
- Modelo base (SFT intermedio): https://huggingface.co/96kevinli29/Qwen3-4B-R1-SFT
- Paper: https://arxiv.org/abs/2609.37326
- Dataset de entrenamiento DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Organizacion Qwen: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
