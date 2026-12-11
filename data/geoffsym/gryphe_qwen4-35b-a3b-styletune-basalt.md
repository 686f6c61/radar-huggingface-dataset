# geoffsym/Gryphe_Qwen4-35B-A3B-StyleTune-basalt

## Resumen

Gryphe_Qwen4-35B-A3B-StyleTune-basalt es un paquete de pesos cuantizados para el motor de inferencia Basalt, derivado del fine-tune Gryphe/Qwen4-35B-A3B-StyleTune, que a su vez parte del modelo Qwen4-35B-A3B de Qwen. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de precision mixta pensada para ejecutar un modelo MoE de 35 000 millones de parametros (con unos 3000 millones activos por token) en GPUs de consumo con memoria limitada. El autor del paquete es el usuario de Hugging Face geoffsym.

La relevancia de esta publicacion reside en la tecnica de cuantizacion: los expertos enrutados se almacenan en NVFP4, las proyecciones densas y la cabeza de salida en int8, las hiperconexiones en FP8, la torre de vision en BF16 y se incorpora un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) junto con pesos MTP actualizados. El resultado es un fichero de 32,03 GiB que, segun el autor, alcanza unos 163 tokens por segundo en decodificacion y 1932 tokens por segundo en prefill sobre una RTX 5060 Ti de 16 GB, con contexto de hasta 1 048 576 tokens.

El modelo resultante es multimodal (image-text-to-text), con licencia Apache 2.0, y requiere Basalt 0.7.0 o superior sobre NVIDIA Blackwell (sm_120). Es, por tanto, una pieza de infraestructura orientada a desplegar un LLM grande y multimodal en hardware modesto, no un modelo de proposito general distribuible en cualquier runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y capa MTP; empaquetado para el motor Basalt |
| Parametros totales | 35B (aproximado, segun el nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun el sufijo A3B) |
| Longitud de contexto | Hasta 1 048 576 tokens (configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | Expertos enrutados NVFP4, proyecciones densas y cabeza de salida int8, hiperconexiones FP8, tabla n-gram IQ4_NL, torre de vision BF16, KV cache int8 o fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (paquete propietario del motor Basalt); repo de 68,8 GB, fichero principal de 32,03 GiB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con aproximadamente 35 000 millones de parametros totales y unos 3000 millones activos por token, segun la nomenclatura del nombre. Incluye una torre de vision (pipeline image-text-to-text) y una capa MTP (multi-token prediction) que actua como cabecera de prediccion adicional. Sobre esta base, Gryphe aplico un ajuste fino de estilo (StyleTune) cuyos datos y metodo de entrenamiento no se detallan en la informacion disponible.

La contribucion tecnica de este paquete es la conversion a precision mixta para Basalt: expertos enrutados en NVFP4 con escalas calculadas por minimos cuadrados en lugar de la calibracion oficial (lo que el autor cifra en un incremento de aproximadamente 0,007 KLD, un 0,4 % de diferencia en top-1), proyecciones densas y cabeza en int8, hiperconexiones en FP8, tabla n-gram en IQ4_NL y torre de vision en BF16. Ademas, se injertan los pesos MTP actualizados publicados por Qwen el 2026-12-07 y se incorpora un drafter Dflash2 para decodificacion especulativa, con una tasa de aceptacion de borradores del 57,4 % al 66,0 % segun la configuracion.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagen junto con texto.
- Procesamiento de contexto muy largo: la configuracion de servicio admite hasta 1 048 576 tokens, adecuada para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa integrada mediante el drafter Dflash2, que acelera la generacion.
- Prediccion multi-token (MTP) como capa auxiliar de generacion.
- Capacidades de codigo y matematicas: no confirmadas de forma explicita en la informacion disponible, aunque plausibles en un modelo Qwen de esta familia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.

## Casos de uso

- Inferencia local de un modelo de 35B en GPU de consumo: gracias a la cuantizacion NVFP4/int8 y a los 32 GiB del paquete, un modelo MoE grande puede servirse en una RTX 5060 Ti de 16 GB con desbordamiento a RAM, segun las mediciones del autor.
- Analisis de documentos muy largos: con contexto de hasta 1 048 576 tokens, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada sin trocear.
- Procesamiento de imagenes con descripcion textual: la torre de vision en BF16 permite tareas de image-text-to-text como captioning, respuesta a preguntas sobre imagenes o extraccion de datos de capturas y formularios.
- Servicio de chat con latencia interactiva: los 162-163 tokens por segundo en decodificacion y los 1932-1953 tokens por segundo en prefill permiten conversaciones fluidas en hardware modesto.
- Prototipado de asistentes con estilo afinado: el ajuste StyleTune de Gryphe esta pensado para respuestas con un estilo concreto, util en demos de escritura o atencion al cliente donde importa el tono.
- Evaluacion de tecnicas de cuantizacion: el paquete sirve como referencia para medir el impacto de NVFP4 con escalas por minimos cuadrados frente a la calibracion oficial, con metricas de KLD y top-1 documentadas.
- Despliegue en estaciones Blackwell: al requerir sm_120, encaja en equipos con GPUs de la generacion RTX 50 o equivalentes para inferencia de un MoE multimodal de gran contexto.

## Benchmarks y rendimiento

El autor publica mediciones de serving en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decodificacion (t/s) | Aceptacion de drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262 144 | fp16 | 2048 | 1932,3 | 163,9 | 66,0 % | 13,99 | 22,31 | --vision dynamic |
| 1 048 576 | int8 | 2048 | 1953,6 | 162,5 | 57,4 % | 13,99 | 22,31 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de calidad es la diferencia de 0,007 KLD (0,4 % top-1) frente al paquete calibrado oficialmente.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB medidos en la configuracion de servicio, con 22,31 GiB de RAM del sistema adicionales.
- GPU recomendadas: NVIDIA Blackwell con sm_120 (RTX 5060 Ti y superiores de la generacion RTX 50); el motor Basalt 0.7.0+ exige esta arquitectura.
- Cabe en GPU de consumo: si, segun la medicion del autor en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: exclusivamente el motor Basalt (basalt-inference serve); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: prefill de 1932-1953 t/s y decodificacion de 162-163 t/s con prompts de 2048 tokens, segun la tabla anterior.
- KV cache: configurable en fp16 o int8; el contexto maximo de ejemplo es 1 048 576 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gryphe_Qwen4-35B-A3B-StyleTune-basalt | 35B totales / 3B activos | Hasta 1 048 576 | .basalt (NVFP4/int8/FP8) | Apache 2.0 | Hugging Face, motor Basalt |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B totales / 3B activos | No disponible | safetensors | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | .basalt | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque no se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120) y Basalt 0.7.0 o superior; no funciona en GPUs anteriores ni en runtimes alternativos.
- Formato propietario: el paquete .basalt no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructuras existentes.
- Calibracion suboptima: los expertos NVFP4 usan escalas por minimos cuadrados en lugar de la calibracion oficial, con una perdida de calidad medida de 0,007 KLD y 0,4 % en top-1.
- Idiomas no declarados: el campo de idiomas esta vacio, por lo que no hay garantia documentada de cobertura multilingue.
- Datos de entrenamiento del fine-tune no disponibles: se desconoce la composicion del dataset de StyleTune y los posibles sesgos introducidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los LLM.
- Sin benchmarks de calidad publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares para este paquete.
- Pesos MTP injertados manualmente: la capa MTP se sustituye por la del checkpoint oficial de Qwen, lo que introduce una dependencia de la version concreta de ese checkpoint.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune de Gryphe.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/geoffsym/Gryphe_Qwen4-35B-A3B-StyleTune-basalt
- Modelo base (fine-tune): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete de referencia de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
