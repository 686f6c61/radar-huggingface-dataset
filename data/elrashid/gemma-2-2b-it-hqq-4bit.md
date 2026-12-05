# elrashid/gemma-2-2b-it-HQQ-4bit

## Resumen

`elrashid/gemma-2-2b-it-HQQ-4bit` es una version cuantizada a 4 bits del modelo `google/gemma-2-2b-it` de Google DeepMind, generada por el usuario elrashid mediante la libreria HQQ (Half-Quadratic Quantization) en su version 0.2.8.post1. El modelo base es un transformer decoder-only de 2.600 millones de parametros, disenado para instrucciones y conversacion, que forma parte de la familia Gemma 2 publicada por Google en 2024. Esta publicacion no introduce cambios arquitectonicos ni de entrenamiento: es unicamente una copia de los pesos originales comprimidos con cuantizacion de 4 bits y tamano de grupo 64, con aritmetica en bfloat16.

La relevancia de esta ficha es practica: permite ejecutar un modelo de la familia Gemma 2 en hardware con recursos limitados, reduciendo el peso en disco del repositorio a 2,4 GB. HQQ es una tecnica de cuantizacion post-entrenamiento que no requiere calibracion con datos, lo que facilita la reproducibilidad del proceso: el autor indica que los pesos pueden regenerarse a partir del modelo fuente con la misma herramienta y configuracion.

Cabe senalar que la model card es extremadamente escueta y no aporta informacion sobre rendimiento, benchmarks, idiomas ni casos de uso especificos de esta variante. Todos los datos tecnicos de fondo (arquitectura, contexto, entrenamiento) provienen del modelo base `google/gemma-2-2b-it` y deben tratarse como heredados, no como verificados en esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2) |
| Parametros totales | 2.600 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con HQQ, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (repo de 2,4 GB, sin confirmacion explicita en la model card) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `google/gemma-2-2b-it`, un transformer decoder-only de la familia Gemma 2. La model card de esta variante no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo original; esa informacion debe consultarse en la model card oficial de Google.

Lo que si documenta esta publicacion es el proceso de cuantizacion: se empleo HQQ 0.2.8.post1 con group size 64, torch 2.13.0 y transformers 5.20.2, con aritmetica en bfloat16. HQQ es una tecnica de cuantizacion post-entrenamiento sin calibracion que minimiza el error de cuantizacion mediante una solucion de forma cerrada al problema de cuantizacion por minimos cuadrados. El autor indica que la cuantizacion se realiza en memoria en cada carga y que los archivos publicados son una copia guardada de los pesos cuantizados, regenerables con la misma herramienta y ajustes.

## Capacidades

Las capacidades listadas son las del modelo base `google/gemma-2-2b-it`, heredadas por esta variante cuantizada. No se han verificado de forma independiente sobre los pesos HQQ:

- Generacion de texto y conversacion multi-turno en modo instrucciones.
- Razonamiento basico y respuesta a preguntas.
- Generacion de codigo y tareas de matematicas de complejidad moderada.
- Capacidades multilingues (el modelo base soporta varios idiomas, aunque la model card de esta variante no los enumera).
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta vision ni audio (Gemma 2 2B es un modelo de texto).
- No se documenta modo thinking ni etiquetas think en esta variante.

## Casos de uso

- Prototipado local en equipos de desarrollo: al ocupar 2,4 GB en disco y requerir poca VRAM, permite probar flujos de instrucciones y conversacion en portatiles con GPU consumer antes de escalar a modelos mayores.
- Generacion de texto asistida en entornos con recursos limitados: redaccion de borradores, resumenes y reformulaciones donde no se requiere maxima calidad pero si baja latencia y coste nulo por token.
- Educacion e investigacion: estudio del impacto de la cuantizacion HQQ 4-bit frente al modelo original, comparando salidas y midiendo degradacion en tareas concretas.
- Chatbots de soporte de baja concurrencia: despliegue en una unica GPU para atender conversaciones multi-turno en pequenos volumenes, aprovechando el modo instrucciones del modelo base.
- Generacion de codigo en entornos de desarrollo integrado: autocompletado y explicacion de fragmentos en herramientas locales, sin depender de APIs externas.
- Filtrado y clasificacion de texto: etiquetado de documentos, deteccion de intenciones o extraccion de informacion en pipelines por lotes donde el coste por inferencia es critico.
- Base para experimentos de fine-tuning con QLoRA: al estar cuantizado en 4 bits, puede servir como punto de partida para adaptaciones de bajo rango en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 a 3 GB en 4 bits, mas el overhead de activaciones y cache KV, que depende de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para margen comodo; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque las de gama alta estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas, incluida la gama RTX xx60.
- Opciones de despliegue: al ser pesos HQQ, el soporte nativo esta en la libreria `hqq` junto con `transformers`; no se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM en el momento de la publicacion, por lo que debe verificarse antes de usarlos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-HQQ-4bit | 2.600 M | no disponible | 4 bits HQQ | Gemma | Hugging Face |
| google/gemma-2-2b-it | 2.600 M | no disponible en esta ficha | bfloat16 original | Gemma | Hugging Face |
| Otras variantes cuantizadas de Gemma 2 2B (GPTQ, AWQ, GGUF) | 2.600 M | segun variante | 4 u 8 bits | Gemma | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con familias alternativas. No se dispone de metricas para afirmar diferencias de calidad entre esta variante HQQ y otras cuantizaciones.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento, no evaluados en esta variante.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion a 4 bits, que puede degradar la fidelidad en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: no documentadas en esta publicacion; deben consultarse en la model card oficial de `google/gemma-2-2b-it`.
- Restricciones de licencia: se aplica la licencia Gemma de Google, que impone condiciones de uso, obligaciones de atribucion y restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- La cuantizacion HQQ 4-bit con group size 64 puede introducir perdida de calidad frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El soporte de herramientas de inferencia es limitado: al no ser un formato GGUF ni un formato estandar de vLLM, la integracion requiere usar la libreria `hqq` o convertir los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-05) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio y aconseja precaucion sobre la trazabilidad de la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-HQQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Libreria HQQ: https://github.com/mobiusml/hqq
- Documentacion de Gemma 2: https://ai.google.dev/gemma/docs/gemma-2
