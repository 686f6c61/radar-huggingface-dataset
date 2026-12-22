# guaran-ia/haikuaa-llama3.1-8b

## Resumen

haikuaa-llama3.1-8b es un modelo de lenguaje base para guarani (gn) desarrollado por guaran-ia, obtenido mediante preentrenamiento continuado (continued pretraining) a partir de meta-llama/Meta-Llama-3.1-8B. El objetivo es dotar al guarani, una lengua de bajos recursos, de un modelo generativo competitivo partiendo de un backbone ya entrenado en multitud de idiomas.

La adaptacion combina dos tecnicas: una extension del vocabulario con 100 tokens nuevos aprendidos de texto en guarani (con las filas de embedding y de salida inicializadas a partir de las piezas que sustituyen) y un preentrenamiento selectivo en el que solo se actualizan los embeddings de entrada, la capa de salida, los dos primeros y los dos ultimos bloques del transformer y la normalizacion final (aproximadamente el 24 % de los parametros), mientras los bloques intermedios permanecen congelados. Se entreno sobre unos 39 millones de palabras, con un corpus nuclear de guarani de unos 26 millones de palabras.

Es relevante porque demuestra que el preentrenamiento continuado selectivo sobre un modelo de 8.000 millones de parametros puede mejorar de forma sustancial el rendimiento en una lengua de bajos recursos sin reentrenar el modelo completo, y porque publica evaluaciones comparativas frente al Llama 3.1 8B original en tareas especificas de guarani. Se distribuye como modelo base, sin ajuste de instrucciones ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con vocabulario extendido en 100 tokens |
| Parametros totales | 8.031.113.216 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el backbone Llama 3.1 8B soporta 128.000 tokens, pero la model card no lo confirma para este modelo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; se recomienda cargar en bfloat16, que es como se evaluo |
| Idiomas soportados | Guarani (gn), espanol (es), ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3.1-8B, un transformer decoder-only de 8.000 millones de parametros. La adaptacion al guarani se realizo en dos pasos. Primero se extendio el tokenizador con 100 tokens nuevos aprendidos de texto en guarani, inicializando las filas correspondientes del embedding de entrada y de la capa de salida a partir de las piezas que reemplazan. Segundo, se aplico un preentrenamiento continuado selectivo: solo se entrenaron los embeddings de entrada, la capa de salida, los dos primeros y los dos ultimos bloques del transformer y la normalizacion final (en torno al 24 % de los parametros), dejando congelados los bloques intermedios.

Los datos de entrenamiento suman aproximadamente 39 millones de palabras. De ellas, unos 26 millones provienen de un corpus nuclear de guarani que incluye FineWeb2, HPLT, MADLAD-400, noticias paraguayas, la Wikipedia en guarani, el lado guarani de corpus paralelos, transcripciones de voz, libros y otros textos. Se anadio una muestra del 25 % de un pool sintetico de guarani (traducciones automaticas, texto generado por gramatica y texto generado por LLM), asi como ejemplos extractivos de question answering en espanol (SQAC, 5 % de las palabras) y en ingles (SQuAD, 10 %). El entrenamiento consistio en una epoca, con bloques de 512 tokens, learning rate pico de 5e-5 con warmup y decaimiento coseno.

## Capacidades

- Generacion de texto en guarani, espanol e ingles, en modo continuacion de texto (es un modelo base, no instruct).
- Modelado de lenguaje y completado de secuencias en guarani, con un vocabulario adaptado a la morfologia de la lengua.
- Respuesta a preguntas extractivas, reforzada por la inclusion de SQAC y SQuAD en el entrenamiento.
- Razonamiento basico y conocimiento del mundo en guarani, medido con gn-Global-MMLU-Lite y gn-MGSM.
- Inferencia de relaciones textuales (NLI) en guarani, medido con gn-WNLI.
- Capacidades multilingues heredadas del backbone Llama 3.1 8B, aunque el foco del ajuste es el guarani.
- No dispone de ajuste de instrucciones, tool calling, modo de razonamiento explicito ni capacidades multimodales.

## Casos de uso

- Continuacion y generacion de texto en guarani: el modelo puede completar frases, parrafos y documentos en guarani gracias a su vocabulario extendido y al preentrenamiento sobre 26 millones de palabras de corpus nuclear; es adecuado como base para tareas de redaccion asistida y generacion de contenido.
- Punto de partida para fine-tuning instructivo en guarani: al ser un modelo base, puede ajustarse con datasets de instrucciones en guarani para construir un asistente conversacional; el backbone Llama 3.1 8B facilita reutilizar recetas de fine-tuning existentes.
- Traduccion y procesamiento de corpus paralelos: el modelo puede emplearse en tareas de traduccion automatica o alineacion cuando se le da un contexto few-shot, aprovechando que el lado guarani de corpus paralelos formo parte del entrenamiento.
- Respuesta a preguntas extractivas en guarani: el entrenamiento con SQAC y SQuAD refuerza la capacidad de localizar respuestas en un pasaje; es util para sistemas de QA documental en guarani.
- Investigacion en lenguas de bajos recursos: el modelo sirve como referencia reproducible para estudiar el impacto de la extension de vocabulario y del preentrenamiento selectivo en lenguas con pocos datos.
- Evaluacion comparativa de modelos multilingues: los benchmarks publicados (MultiWikiQA, Belebele, gn-PIQA, gn-Global-MMLU-Lite, gn-MGSM, gn-WNLI) permiten usarlo como baseline frente a otros modelos en guarani.
- Generacion de datos sinteticos en guarani: al ser un modelo base, puede producir texto en guarani para aumentar corpus de entrenamiento de otros sistemas, con la cautela de que el propio modelo se entreno parcialmente con datos sinteticos.

## Benchmarks y rendimiento

Resultados en porcentaje; mayor es mejor. Comparacion con Meta-Llama-3.1-8B sin modificar, segun la model card:

| Tarea | Este modelo | Meta-Llama-3.1-8B (sin tocar) |
|---|---:|---:|
| Media de MultiWikiQA F1 y Belebele accuracy | 54.9 | 34.7 |
| MultiWikiQA F1 | 55.3 | 30.6 |
| Belebele accuracy | 54.6 | 38.7 |
| gn-PIQA | 57.0 | 59.0 |
| gn-Global-MMLU-Lite | 43.2 | 38.2 |
| gn-MGSM (traduccion nueva, aun no publica) | 26.4 | 13.0 |
| gn-WNLI | 42.9 | 40.8 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB para los pesos (8.031 millones de parametros a 2 bytes por parametro) mas el overhead de activaciones y cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; en GPUs consumer de 16 GB seria necesario cuantizar, aunque la model card no documenta cuantizaciones probadas.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) en bfloat16; en tarjetas de 16 GB requeriria cuantizacion a 8 o 4 bits, no validada por el autor.
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (el modelo esta etiquetado como endpoints_compatible) y, en general, cualquier runtime compatible con Llama 3.1 8B; no se documentan recetas especificas para vLLM, llama.cpp u Ollama, aunque al conservar la arquitectura Llama 3.1 deberian ser adaptables con el tokenizador extendido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en guarani | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haikuaa-llama3.1-8b | 8.031 M | No disponible | Media MultiWikiQA/Belebele 54.9; gn-MGSM 26.4 | Llama 3.1 Community License | Hugging Face (guaran-ia) |
| Meta-Llama-3.1-8B | 8.031 M | 128.000 tokens (segun Llama 3.1) | Media MultiWikiQA/Belebele 34.7; gn-MGSM 13.0 | Llama 3.1 Community License | Hugging Face (meta-llama) |
| Otros modelos especificos para guarani | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible es con el backbone original: haikuaa-llama3.1-8b mejora la media de MultiWikiQA y Belebele en 20,2 puntos, MultiWikiQA F1 en 24,7 puntos, Belebele en 15,9 puntos, gn-Global-MMLU-Lite en 5,0 puntos, gn-MGSM en 13,4 puntos y gn-WNLI en 2,1 puntos, mientras retrocede 2,0 puntos en gn-PIQA. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado a instrucciones ni tiene ajuste de seguridad, por lo que no debe usarse directamente como asistente sin fine-tuning adicional.
- Riesgo de alucinacion propio de un modelo de 8.000 millones de parametros sin alineacion; en una lengua de bajos recursos el riesgo aumenta por la menor cobertura de datos.
- El rendimiento en guarani es desigual: mejora claramente en QA y razonamiento, pero empeora ligeramente en gn-PIQA (57,0 frente a 59,0 del backbone).
- Parte del entrenamiento uso datos sinteticos (traducciones automaticas y texto generado por LLM), lo que puede introducir sesgos y artefactos en la generacion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta; es necesario revisar LICENSE, USE_POLICY.md y NOTICE del repositorio.
- La longitud de contexto efectiva no esta documentada para este modelo; no se debe asumir que conserva los 128.000 tokens del backbone sin verificacion.
- El tokenizador debe cargarse desde este repositorio (incluye los 100 tokens nuevos); usar el tokenizador original de Llama 3.1 produciria resultados incorrectos.
- El modelo se evaluo en bfloat16; no hay datos publicados sobre el impacto de la cuantizacion en su rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guaran-ia/haikuaa-llama3.1-8b
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B
