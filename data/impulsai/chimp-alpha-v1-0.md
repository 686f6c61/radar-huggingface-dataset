# impulsai/CHImp-Alpha-v1.0

## Resumen

CHImp Alpha v1.0 es una compresión y reordenación del modelo Qwen3.8-Flash-Next de Qwen, un transformer de mezcla de expertos (MoE) de 125.000 millones de parámetros con 6.000 millones activos por token, más una tabla de n-gramas de 51.000 millones de parámetros, sumando 176.943.899.520 pesos en total. Lo distribuye impulsAI (impulsAI.ch) como cuantización GGUF para llama.cpp, con el objetivo explícito de hacer viable un modelo de este tamaño en una única GPU de 32 GB más 128 GB de RAM del sistema.

La propuesta central es la eficiencia de despliegue sin renunciar a la calidad: el modelo ocupa 92,2 GiB de pesos frente a los 175,3 GiB de la conversión de referencia en 8 bits (Q8_0), y según el autor selecciona el mismo siguiente token que esa referencia en el 93,0 % de las posiciones, con una divergencia KL media de 0,041 y una perplejidad solo un 0,58 % superior. Incorpora decodificación especulativa mediante una cabeza borrador separada de 1,8 GiB y soporte nativo de tool calling y contexto de 65.536 tokens.

Es relevante ahora porque demuestra que un MoE de escala frontier puede servirse en hardware de estación de trabajo con calidad casi indistinguible de la referencia de 8 bits, a 41 tokens por segundo. La contrapartida es que esta build es solo texto (el modelo original admite imágenes), está orientada a llama.cpp y su licencia es la comunitaria de Qwen, no una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tabla de n-gramas; 10 de 512 expertos activos por token |
| Parametros totales | 176.943.899.520 (125B MoE + 51B de tabla de n-gramas) |
| Parametros activos | 6B por token (según model card); 10 de 512 expertos |
| Longitud de contexto | 65.536 tokens por defecto |
| Tipos de cuantizacion | GGUF propietaria del autor (92,2 GiB en tres ficheros) + cabeza borrador de 1,8 GiB; referencia Q8_0 de 175,3 GiB |
| Idiomas soportados | en, de |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Runtime medido | llama.cpp b10909 (bundle CUDA-13 unsloth) |
| Tamano del repositorio | 101,0 GB |
| Modalidad | Solo texto (el modelo base admite imágenes; esta build no) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de Qwen con 125.000 millones de parámetros totales y 6.000 millones activos por token, enrutando 10 de 512 expertos. A esa arquitectura se le añade una tabla de n-gramas de 51.000 millones de parámetros, lo que eleva el total a 176.943.899.520 pesos. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en la información disponible.

La innovación de esta build es la compresión y la disposición de los pesos: 24,9 GiB residen en la GPU, 40,5 GiB se leen de forma constante desde RAM y 26,8 GiB permanecen en disco y se leen en fragmentos pequeños. Incorpora además decodificación especulativa mediante una cabeza borrador independiente de 1,8 GiB cuyas propuestas verifica el modelo principal, de modo que el texto generado no cambia; el autor reporta 41 tok/s con la cabeza activa frente a 29,5 tok/s sin ella. El modelo conserva el modo de razonamiento (thinking) del original, desactivable, y las mediciones publicadas se hicieron con thinking off.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Generación de código en Python y otros lenguajes, con resultados medidos en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento de varios pasos y modo thinking activable (las mediciones publicadas usan thinking off).
- Tool calling y function calling en formato OpenAI, servido mediante `llama-server --jinja`.
- Uso como agente en entornos de terminal y tareas de sistema (evaluado con Terminal-Bench Core y el agente Terminus-2).
- Capacidades multilingües limitadas a inglés y alemán según la model card.
- Decodificación especulativa integrada mediante cabeza borrador separada.
- Sin capacidad de visión en esta build, a diferencia del modelo base.

## Casos de uso

- Asistencia de código en local: el modelo resuelve funciones Python completas con un 95,7 % en HumanEval y un 94,5 % en HumanEval+, por lo que puede integrarse en un servidor llama.cpp interno para autocompletado y generación de tests sin enviar código a la nube.
- Agentes de operaciones en terminal: con un 52,5 % en Terminal-Bench Core, es adecuado para tareas de reparación de builds, manipulación de datos o recuperación de repositorios en contenedores Docker, siempre con supervisión humana dado el porcentaje de fallo.
- Automatización con herramientas externas: el soporte nativo de function calling estilo OpenAI (73,7 % single-turn en BFCL v4) permite conectarlo a APIs internas, bases de datos o sistemas de ticketing mediante esquemas JSON.
- Atención al cliente en inglés y alemán: la ventana de 65.536 tokens permite mantener conversaciones largas con historial extenso y documentación adjunta, en los dos idiomas soportados.
- Procesamiento de documentación técnica: con 132 tok/s de lectura de prompt en prompts de 60 a 440 tokens, un prompt de 400 tokens tarda 2-3 segundos, lo que hace viable el resumen y la extracción de información de documentos medianos en un servidor de un solo nodo.
- Despliegue en estación de trabajo con una sola GPU: al caber en una tarjeta de 32 GB más 128 GB de RAM, sirve para prototipado y evaluación de un modelo de escala 125B sin clúster ni coste de cloud.
- Evaluación comparativa de cuantizaciones: su métrica de coincidencia del 93 % con la referencia Q8_0 lo convierte en un caso de estudio para medir el impacto real de la compresión agresiva en tareas de código y tool calling.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre esta build concreta, servida con llama.cpp b10909, contexto de 64k, cabeza borrador activa, thinking off, temperatura 0 (BFCL con su valor por defecto de 0,001) y pass@1. La referencia de 8 bits no se ejecutó en estos benchmarks porque no cabe en la máquina de prueba.

| Benchmark | Qué mide | CHImp Alpha v1.0 |
|---|---|---|
| HumanEval (EvalPlus 0.3.1) | 164 funciones Python, pass@1 en tests originales | 95,7 % (157/164) |
| HumanEval+ (EvalPlus 0.3.1) | Mismos problemas con tests ~80× mayores | 94,5 % (155/164) |
| MBPP (EvalPlus 0.3.1) | 378 problemas Python, tests originales | 91,8 % (347/378) |
| MBPP+ (EvalPlus 0.3.1) | Mismos problemas con tests extendidos | 78,6 % (297/378) |
| Terminal-Bench Core 0.1.1 | 80 tareas reales en terminal Docker, agente Terminus-2 | 52,5 % (42/80) |
| BFCL v4 single-turn | Function calling estilo OpenAI, 11 de 13 categorías | 73,7 % (2574/3491 llamadas) |
| BFCL v4 multi-turn | Uso de herramientas multi-turno basado en estado | 60,5 % (121/200 escenarios, 1/4 categorías) |

| Métrica de fidelidad frente a Q8_0 | Valor |
|---|---|
| Coincidencia del siguiente token (131.072 tokens de Wikipedia) | 93,0 % |
| Divergencia KL media | 0,041 (mediana 0,011) |
| Perplejidad | 3,838 frente a 3,816 (+0,58 %) |
| Throughput de decodificación | 41 tok/s con cabeza borrador; 29,5 tok/s sin ella |
| Throughput de lectura de prompt | 132 tok/s (prompts de código de 60-440 tokens); 212 tok/s (prompts de tool calling de ~370 tokens) |

## Requisitos de hardware

- Configuración medida: una GPU RTX Pro 4500 de 32 GB, CPU Ryzen 9 5950X y 128 GB de DDR4.
- Reparto de pesos: 24,9 GiB en VRAM, 40,5 GiB leídos de forma constante desde RAM y 26,8 GiB en disco leídos en fragmentos.
- Con el contexto por defecto de 64k se usaron 31,0 GiB de los 31,9 GiB de la tarjeta, incluidos unos 0,9 GiB del escritorio; es necesario liberar VRAM y no ejecutar aplicaciones gráficas pesadas en paralelo.
- Requiere 128 GB de RAM del sistema; no cabe en una GPU de consumo de 24 GB ni en configuraciones con menos memoria principal.
- Despliegue mediante llama.cpp b10909 (bundle CUDA-13 de unsloth) y `llama-server --jinja` para function calling.
- No se documentan opciones para vLLM, TGI u Ollama en la información disponible.
- Throughput estimado: 41 tok/s de decodificación (44 en código, 48 en JSON, 32 en prosa alemana) y 132-212 tok/s de prefill según el tipo de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y licencia | Disponibilidad |
|---|---|---|---|---|
| CHImp Alpha v1.0 | 176,9B totales (125B MoE + 51B n-gramas), 6B activos | 65.536 | GGUF, qwen-community-1.0 | Hugging Face, 73 descargas, 2 likes |
| Qwen3.8-Flash-Next (Q8_0) | 176,9B totales, 6B activos | 65.536 (según build) | Pesos de referencia, qwen-community-1.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF del mismo base | 176,9B totales | Según build | GGUF, qwen-community-1.0 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento se limita a la referencia Q8_0 del propio modelo base.

## Limitaciones y advertencias

- Solo texto: pierde la capacidad de visión del modelo base Qwen3.8-Flash-Next.
- Idiomas limitados a inglés y alemán; no hay soporte declarado de castellano.
- Licencia qwen-community-1.0: no es una licencia permisiva y puede imponer restricciones al uso comercial; conviene revisar el enlace de licencia antes de desplegar en producción.
- Los benchmarks publicados los ha ejecutado el propio autor de la cuantización, no un tercero independiente; la referencia de 8 bits no se evaluó en las mismas pruebas.
- El rendimiento depende críticamente del hardware: 32 GB de VRAM y 128 GB de RAM; con menos memoria el modelo no arranca o degrada severamente.
- La lectura constante de 40,5 GiB desde RAM y de 26,8 GiB desde disco condiciona la latencia y el throughput; un almacenamiento lento penalizará la generación.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la model card.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El soporte de tool calling multi-turno en BFCL v4 solo cubre 1 de 4 categorías, con un 60,5 %, lo que limita la fiabilidad en flujos de agente complejos.
- La build depende de una versión concreta de llama.cpp (b10909) y de un bundle CUDA-13 específico; otras versiones pueden no reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/impulsai/CHImp-Alpha-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio de construcción: https://github.com/zurd46/Qwen3.8FlashNextTQ1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://impulsai.ch
