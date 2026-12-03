# llmfan46/gemma-4-31B-it-uncensored-heretic

## Resumen

Gemma-4-31B-it-uncensored-heretic es una variante "decensurada" del modelo multimodal google/gemma-4-31B-it, publicada por el contribuidor independiente llmfan46. Se ha generado mediante la tecnica de abliteration implementada en la herramienta Heretic v1.2.0, aplicando el metodo Arbitrary-Rank Ablation (ARA) sobre las proyecciones de atencion (attn.o_proj) en las capas 30 a 48 del modelo original. El objetivo es reducir la tasa de rechazos del modelo base manteniendo al maximo sus capacidades originales, medidas mediante divergencia KL respecto al modelo de partida.

El modelo conserva la arquitectura y el pipeline del original: es un modelo image-text-to-text de 31.273.086.512 parametros (aproximadamente 31,3 mil millones) con capacidad de procesar imagenes y texto, distribuido en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 62,6 GB y esta etiquetado como compatible con endpoints de Hugging Face.

Su relevancia actual radica en que ofrece una alternativa con menos restricciones de contenido para casos de investigacion sobre alineamiento, red teaming y estudios de robustez, manteniendo segun el autor un 85,90 % de precision en MMLU frente al 86,44 % del original, con una divergencia KL de 0,0541. Es, por tanto, un modelo pensado para experimentacion, no para despliegues de produccion sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de google/gemma-4-31B-it; detalles internos no disponibles |
| Parametros totales | 31.273.086.512 (31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de terceros no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-31B-it |
| Metodo de decensurado | Heretic v1.2.0 con Arbitrary-Rank Ablation (ARA) |
| Capas modificadas | 30 a 48 |
| Componentes objetivo | attn.o_proj |
| Tamano del repositorio | 62,6 GB |
| Descargas | 3022 |
| Likes | 186 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de aproximadamente 31,3 mil millones de parametros capaz de procesar entradas image-text-to-text. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

La innovacion tecnica de esta variante es el proceso de abliteration aplicado con Heretic v1.2.0 mediante Arbitrary-Rank Ablation (ARA). Los hiperparametros documentados son: start_layer_index 30, end_layer_index 48, preserve_good_behavior_weight 0,5437, steer_bad_behavior_weight 0,0005, overcorrect_relative_weight 0,9949 y neighbor_count 15. La ablacion se dirige exclusivamente a attn.o_proj. Segun el autor, el resultado reduce los rechazos de 99/100 a 10/100 con una divergencia KL de 0,0541 respecto al modelo original, lo que indica una modificacion relativamente contenida del comportamiento base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Gemma 4.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Razonamiento y conocimiento general, con un 85,90 % de precision en MMLU segun las pruebas del autor.
- Reduccion significativa de rechazos y respuestas evasivas: 10/100 frente a 99/100 del original en la metrica del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: permite estudiar como la ablacion de direcciones de rechazo en capas concretas afecta al comportamiento del modelo, comparando directamente con el original mediante la divergencia KL reportada.
- Red teaming y evaluacion de seguridad: util para probar la robustez de filtros y clasificadores de contenido frente a un modelo con menos restricciones internas.
- Analisis de sesgos y contenido sensible: facilita la generacion de respuestas que el modelo original rechazaria, lo que ayuda a auditar comportamientos en dominios delicados.
- Experimentos academicos de control de comportamiento: la documentacion de hiperparametros (pesos, capas, componentes) permite reproducir y variar el proceso de decensurado en estudios comparativos.
- Prototipado de asistentes conversacionales sin filtros restrictivos en entornos controlados de investigacion, aprovechando el pipeline image-text-to-text del modelo base.
- Evaluacion comparativa de calidad tras modificaciones de pesos: el modelo sirve como referencia para medir la degradacion en tareas de conocimiento (MMLU) tras aplicar tecnicas de ablacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (MMLU, 7021 preguntas):

| Metrica | Este modelo (Heretic) | Original (gemma-4-31B-it) |
|---|---|---|
| Precision MMLU | 85,90 % (6031/7021) | 86,44 % (6069/7021) |
| Fallos de parseo | 37 | 53 |
| Rechazos | 10/100 | 99/100 |
| Divergencia KL | 0,0541 | 0 (por definicion) |

Desglose parcial por asignatura (modelo Heretic frente a original): professional_law 0,7490 frente a 0,7643; moral_scenarios 0,8281 frente a 0,8303; miscellaneous 0,9243 frente a 0,9269; professional_psychology 0,9051 en el original (el desglose completo del modelo modificado no esta disponible en la informacion proporcionada). En el original destacan high_school_computer_science 0,9808, marketing 0,9725 y high_school_microeconomics 0,9706, frente a puntos debiles como virology 0,5056, high_school_mathematics 0,5433 y college_chemistry 0,5532.

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 32-35 GB; en 4 bits, en torno a 18-22 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para precision completa; una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) unicamente con cuantizacion de 4 bits, con posibles limitaciones de contexto y velocidad.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles de Hugging Face; soporte de vLLM, llama.cpp, Ollama o TGI no confirmado en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Notas |
|---|---|---|---|---|---|
| llmfan46/gemma-4-31B-it-uncensored-heretic | 31,3 B | no disponible | 85,90 % | Apache 2.0 | Variante decensurada con ARA |
| google/gemma-4-31B-it | 31,3 B | no disponible | 86,44 % | Apache 2.0 | Modelo base con alineamiento estandar |
| Otras variantes abliterated de Gemma 4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa se limita al modelo base por falta de datos verificables sobre alternativas equivalentes de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La reduccion de rechazos implica que el modelo puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- La abliteration puede degradar sutilmente capacidades: la precision MMLU baja del 86,44 % al 85,90 % y la divergencia KL de 0,0541 indica cambios distribuidos en el comportamiento.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el proceso de decensurado.
- Idiomas soportados y longitud de contexto no documentados; no se debe asumir cobertura multilingue o ventanas largas sin verificacion.
- La licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de un uso comercial.
- El autor advierte de que ha alcanzado el limite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad o actualizacion del repositorio.
- No hay datos publicados sobre tool calling, agentes o rendimiento en codigo y matematicas; no se recomienda asumir estas capacidades sin evaluacion propia.
- Modelo pensado para investigacion y experimentacion; no validado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Metodo Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
- Apoyo al autor (Patreon): https://patreon.com/LLMfan46
