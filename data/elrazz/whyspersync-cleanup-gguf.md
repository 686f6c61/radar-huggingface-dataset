# ELRazz/whyspersync-cleanup-GGUF

## Resumen

WhysperSync Cleanup v1 (GGUF) es un ajuste fino de Spokenly Cleanup 1, un modelo de 596 millones de parámetros desarrollado por Spokenly, orientado a la limpieza de texto dictado. El ajuste lo publica ELRazz como parte de WhysperSync, una aplicación de dictado push-to-talk para Windows, y añade una capacidad concreta: resolver autocorrecciones habladas del tipo "el lunes a las 4... perdón, el martes a las 6", quedándose con la versión final. Resuelve un problema muy específico del dictado por voz: el habla espontánea contiene reformulaciones, muletillas y reinicios que un transcriptor literal arrastra al texto final.

El modelo se distribuye únicamente en formato GGUF (Q8_0, 639 MB) para su uso con llama.cpp, con decodificación greedy y un formato de prompt muy simple (`text: ...\nout:`). Su relevancia es práctica más que generalista: es un componente de postprocesado de bajo coste (0,93 GB de VRAM, decodificación en torno a 85 ms de mediana en una GTX 1060) que puede integrarse en pipelines de dictado o transcripción donde la latencia y el consumo de memoria importan.

No es un modelo conversacional ni un asistente: no razona, no programa y no responde preguntas. Es una herramienta de normalización textual entrenada específicamente para eliminar muletillas, corregir números y aplicar autocorrecciones, y debe evaluarse como tal. La model card advierte que solo se ha probado con líneas escritas, no con dictados reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Spokenly Cleanup 1; no se detalla en la informacion disponible) |
| Parametros totales | 596.049.920 (unos 596 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Ingles (las autocorrecciones se entrenaron solo en ingles; otros idiomas de Spokenly Cleanup 1 no se probaron tras el ajuste) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b13043) |

## Arquitectura y entrenamiento

El modelo parte de Spokenly Cleanup 1, un transformer de unos 596 M de parametros, y se ajusta mediante un LoRA de rango 32 aplicado a todas las capas lineales, en fp32, con dos pasadas y tasa de aprendizaje 2e-4; el adaptador de la primera pasada se fusiona antes de la segunda. El conjunto de entrenamiento suma 7.645 lineas: autocorrecciones escritas y etiquetadas por Qwen3-4B-Instruct-2507, correcciones generadas por plantilla, 1.842 lineas del conjunto `train.json` de Disfl-QA, lineas limpias que contienen palabras de correccion (para que el modelo aprenda a no tocarlas) y las propias respuestas de Spokenly Cleanup 1 sobre lineas con muletillas y numeros, de modo que conserva su tarea original de limpieza. Las lineas de test y todo el conjunto de desarrollo de Disfl-QA quedaron fuera del entrenamiento.

La innovacion tecnica no esta en la arquitectura sino en el flujo de inferencia: el modelo se invoca solo cuando el texto contiene una senal de correccion ("sorry", "I mean", "no wait", "actually", "scratch that", "make that"), y la aplicacion descarta la respuesta si anade palabras, conserva todas las senales o cambia de longitud en exceso. La decodificacion es greedy y el formato de prompt es `text: {texto dictado}\nout:`, con la respuesta terminada en el token de fin de texto correspondiente.

## Capacidades

- Limpieza de texto dictado: elimina muletillas y palabras de relleno manteniendo el contenido.
- Aplicacion de autocorrecciones habladas: sustituye la version descartada por la corregida ("el lunes a las 4... perdon, el martes a las 6" pasa a "el martes a las 6").
- Normalizacion de numeros dictados (conversion de palabras a cifras en parte de los casos; deja palabras de numero en 17 de 114 lineas de prueba).
- Conservacion de lineas limpias que contienen palabras de correccion, sin alterarlas.
- No dispone de tool calling, function calling, modo agente, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue no disponible: solo ingles validado.
- Salida de una sola linea de texto; no es un modelo conversacional multi-turno.

## Casos de uso

- Postprocesado en aplicaciones de dictado push-to-talk: tras la transcripcion, el modelo limpia muletillas y aplica autocorrecciones antes de insertar el texto en el campo activo; encaja por su baja latencia (85 ms de mediana, 110 ms p95) y su consumo de 0,93 GB de VRAM.
- Integracion en pipelines de transcripcion de reuniones: limpiar las intervenciones dictadas o transcritas antes de generar actas, eliminando reinicios y reformulaciones sin reescribir el contenido.
- Correccion de notas de voz en movil o escritorio: procesar el texto transcrito de mensajes de voz para que el destinatario reciba la version final de la idea, no el proceso de reformulacion.
- Preprocesado de entradas para asistentes o chatbots: normalizar la consulta del usuario antes de enviarla a un LLM mayor, reduciendo ruido y ambiguedad en la intencion final.
- Automatizacion de formularios por voz: convertir un dictado con correcciones ("el CIF es B123... no, B132") en un valor limpio antes de validarlo contra un backend.
- Filtrado y enriquecimiento de datasets de habla: usar el modelo para normalizar transcripciones de Disfl-QA u otros corpus de habla espontanea antes de entrenar otros sistemas, dado su rendimiento en ese dominio (16 de 40 exactos frente a 8 del modelo base).
- Herramientas de accesibilidad: asistencia a usuarios con dificultades motoras que dictan con pausas y reformulaciones frecuentes, donde el coste de corregir manualmente es alto.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos a traves del codigo de correccion de la aplicacion (comprobacion de senales y de la respuesta) en una GTX 1060:

| Metrica | Spokenly Cleanup 1 | WhysperSync Cleanup v1 | Qwen3-4B-Instruct-2507 (con prompt) |
|---|---|---|---|
| Correcciones exactas (de 60) | 50 | 59 | 58 |
| Lineas limpias modificadas (de 50) | 1 | 2 | 2 |
| Disfl-QA exactas (de 40) | 8 | 16 | 10 |
| GPU, por llamada p50 / p95 | 83 / 121 ms | 85 / 110 ms | 235 / 393 ms |
| Memoria grafica | 0,93 GB | 0,93 GB | 2,8 GB |

En 114 lineas reservadas de muletillas y numeros, no deja ninguna palabra de relleno (igual que Spokenly Cleanup 1) y deja palabras de numero en 17 lineas frente a 20 del modelo base. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,93 GB en Q8_0, segun la medicion del autor en una GTX 1060.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre; el autor lo ejecuta en una GTX 1060. Para produccion con concurrencia, una RTX 3060 o superior ofrece margen sobrado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (version b13043 o posterior, usada para la conversion); Ollama y otros runners basados en llama.cpp pueden cargar el GGUF, aunque el formato de prompt y el flujo de comprobacion deben implementarse aparte.
- Latencia y throughput: 85 ms de mediana y 110 ms p95 por llamada en GTX 1060 con decodificacion greedy; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Correcciones exactas (de 60) | Disfl-QA exactas (de 40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WhysperSync Cleanup v1 | 596 M | no disponible | 59 | 16 | Apache-2.0 | GGUF en HF |
| Spokenly Cleanup 1 | no disponible (modelo base) | no disponible | 50 | 8 | Apache-2.0 | HF |
| Qwen3-4B-Instruct-2507 (con prompt) | 4 B | no disponible | 58 | 10 | no disponible en la informacion | HF |

La comparacion con Qwen3-4B-Instruct-2507 es la mas ilustrativa: un modelo generalista siete veces mayor, guiado por prompt, queda por detras en Disfl-QA (10 frente a 16) y consume casi el triple de VRAM (2,8 GB frente a 0,93 GB), con una latencia p95 casi cuatro veces mayor. Para la tarea concreta de limpieza con autocorrecciones, el modelo especializado es la opcion mas eficiente.

## Limitaciones y advertencias

- Las autocorrecciones solo se entrenaron en ingles; el resto de idiomas de Spokenly Cleanup 1 no se probaron tras el ajuste fino.
- Puede eliminar una palabra de correccion que no era una autocorreccion real: "Actually, never mind, I'll handle it." pasa a "Actually, I'll handle it.".
- Solo se ha probado con lineas escritas, no con dictados reales; el rendimiento en habla espontanea con ruido, acentos o pausas puede diferir.
- Sin las comprobaciones de la aplicacion (senal de correccion, longitud, palabras anadidas), el modelo puede degradar texto limpio; el autor recomienda probarlo con texto propio antes de usarlo en produccion.
- Riesgo de alucinacion acotado por la tarea, pero presente: al ser un modelo generativo puede introducir o perder palabras fuera de las comprobaciones de la aplicacion.
- No es un modelo conversacional ni un asistente: no admite instrucciones generales, tool calling ni razonamiento.
- Licencia Apache-2.0, compatible con uso comercial; el aviso NOTICE debe conservarse. Disfl-QA, usado en el entrenamiento, es de Google Research bajo CC BY 4.0.
- El autor declara que Spokenly no participo ni respalda este ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ELRazz/whyspersync-cleanup-GGUF
- Modelo base: https://huggingface.co/spokenly/cleanup-1
- Disfl-QA (Google Research): https://github.com/google-research-datasets/Disfl-QA
- llama.cpp: https://github.com/ggml-org/llama.cpp
