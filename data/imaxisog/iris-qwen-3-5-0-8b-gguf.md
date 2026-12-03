# ImAXISOG/iris-qwen-3.5-0.8b-gguf

## Resumen

Iris Qwen 3.5 0.8B es un modelo de lenguaje especializado en corrección gramatical y reescritura de tono, desarrollado por ImAXISOG como parte de la aplicación de escritura on-device Iris. Se trata de un fine-tuning mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, con 752 millones de parámetros totales, orientado exclusivamente a dos tareas: "Fix" (corregir ortografía, gramática, mayúsculas y puntuación sin alterar el contenido) y "Tones" (reescribir mensajes en tono profesional, amigable, más corto, más claro o divertido).

El modelo está diseñado para ejecutarse en hardware muy limitado: PCs con 4 GB de RAM, CPUs antiguas de doble o cuádruple núcleo y portátiles de gama baja, con un peso de tan solo 471 MB en cuantización Q4_K_S y un uso de memoria en torno a 0,8 GB. Su enfoque es English-first, con soporte secundario de hindi y hinglish, y no está entrenado para ninguna otra tarea fuera de la corrección y reescritura de textos.

La relevancia actual del modelo radica en su propuesta de inferencia local ultrarrápida (latencia sub-segundo en CPU) para tareas de escritura cotidiana, sin dependencia de la nube. La versión 0.8.0 introduce un modo híbrido de "Fix" que devuelve un único token de confirmación cuando el borrador está limpio y solo emite las líneas modificadas cuando hay errores localizados, lo que acelera la inferencia entre 2,2 y 4,7 veces en CPUs x86 con AVX2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, fine-tuning LoRA) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K, Q4_K_S (v0.8.0 471 MB; v0.7.0 legacy 505 MB); MLX 4-bit (444 MB) |
| Idiomas soportados | en, hi (hindi y hinglish con calidad limitada) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parámetros, y se ha fine-tuneado mediante LoRA para dos tareas concretas de escritura: corrección ("Fix") y reescritura de tono ("Tones"). El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que la versión 0.8.0 se entrenó con datos equilibrados de Fix de solo edición y de tonos, y que la cuantización GGUF Q5_K se calibró con una imatrix de 600 bloques específica de Iris.

La innovación técnica destacable es el modo híbrido "Edit-only Fix": cuando un borrador no contiene errores, el modelo devuelve un único token de confirmación (representado como una marca de verificación), y cuando hay errores localizados emite solo las líneas del fragmento modificado (prefijadas con §k), con un fallback automático al modo Fix plano. Según el autor, esto acelera la inferencia entre 4,0 y 4,7 veces en borradores largos limpios y entre 2,2 y 2,3 veces en borradores largos con un solo error (por ejemplo, de 83 a 19 tokens). Los pesos se distribuyen en formato GGUF para llama.cpp y en MLX 4-bit para Macs.

## Capacidades

- Corrección de ortografía, gramática, mayúsculas y puntuación sin alterar el contenido original, las abreviaturas, el argot ni el registro del usuario.
- Devolución del texto sin cambios cuando el borrador no contiene errores (token único de confirmación en modo híbrido).
- Reescritura de tono en cinco estilos: Professional, Friendly, Shorter, Clearer y Funny, preservando todos los puntos, quién hace qué y las preguntas como preguntas.
- Modo de edición selectiva que emite solo los fragmentos modificados en borradores con errores localizados.
- Soporte de hindi y hinglish para corrección y tonos (con calidad notablemente inferior al inglés, según los benchmarks del autor).
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking según la información disponible.

## Casos de uso

- Corrección de correos y mensajes en tiempo real en portátiles antiguos: el modelo cabe en 0,8 GB de RAM y ofrece latencia sub-segundo en CPU, por lo que puede integrarse en un cliente de correo o mensajería que corrija el texto mientras el usuario escribe sin conexión a la nube.
- Reescritura de tono para comunicación profesional: un usuario redacta un mensaje informal y el modelo lo convierte a tono Professional o Friendly conservando todos los puntos y preguntas, útil en herramientas de atención al cliente o comunicación interna.
- Acortado y clarificación de textos largos: el modo Shorter reduce la longitud de un mensaje manteniendo la información esencial, adecuado para resúmenes de correos o mensajes en chats de equipo.
- Aplicaciones de escritura asistida on-device: integración en editores de texto o apps de notas para Windows de 4 GB o Macs con poca memoria, usando el formato GGUF con llama.cpp o el formato MLX en Apple Silicon.
- Corrección de borradores en inglés para hablantes no nativos: el modo Fix corrige gramática y puntuación sin reescribir el estilo del usuario, lo que resulta útil en herramientas de aprendizaje de idiomas o de revisión de documentación.
- Procesamiento por lotes de textos en entornos con recursos limitados: al ser un modelo de 471 MB y con un modo de edición selectiva que reduce el número de tokens generados, puede ejecutarse en servidores modestos o en contenedores sin GPU para tareas de normalización de textos.
- Reescritura con tono divertido para contenido informal: el modo Funny permite generar versiones desenfadadas de mensajes, aunque con una tasa de aceptación baja según los benchmarks del autor, por lo que se recomienda como sugerencia y no como salida automática.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (test ciego de Iris, no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 drafts) | accepted (%) | 72 |
| Professional and Friendly | Iris blind test, Professional and Friendly (100 answers) | would send (%) | 67 |
| Shorter and Clearer | Iris blind test, Shorter and Clearer (100 answers) | would send (%) | 49 |
| Funny | Iris blind test, Funny (50 answers) | would send (%) | 20 |
| Hindi and Hinglish, Fix (into English) | Iris blind test (82 drafts) | accepted (%) | 21 |
| Hindi and Hinglish, tones (into English) | Iris blind test (120 answers) | would send (%) | 3 |

El autor reporta además métricas de rendimiento en hardware: 1,47 s de Fix en caliente en una VM Windows 11 de 2 vCPU y 4 GB de RAM, y 0,08 s de mediana en Mac con MLX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,79–0,85 GB de working set en Windows 11 con la cuantización Q4_K_S de 471 MB; 836 MB de pico dejando 1,56 GB de RAM libre en una VM de 4 GB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. En Mac puede ejecutarse con MLX 4-bit (444 MB, 0,87 GB de pico).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM libre, aunque su uso previsto es CPU.
- Opciones de despliegue: llama.cpp (formato GGUF), MLX en Apple Silicon; compatible con endpoints según los tags del repositorio.
- Latencia y throughput: Fix en caliente de 1,47 s en VM Windows 11 de 2 vCPU y 4 GB; 0,08 s de mediana en Mac con MLX; aceleraciones de 2,2–4,7 veces en modo híbrido sobre CPUs x86 con AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Iris Qwen 3.5 0.8B (Tiny) | 752 M | no disponible | en, hi | apache-2.0 | Corrección y tono on-device |
| Iris Qwen 3.5 2B (Fast) | no disponible | no disponible | en, hi | apache-2.0 | Corrección y tono, mayor calidad en hindi/hinglish |
| Iris Gemma 4 E4B (Best quality) | no disponible | no disponible | en, hi | no disponible | Corrección y tono, máxima calidad |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo las recomendaciones del autor por hardware: Tiny para 4 GB de RAM, Fast para 8 GB o más y Best quality para 16 GB o más cuando el hindi o el hinglish son prioritarios.

## Limitaciones y advertencias

- Modelo English-first: el rendimiento en hindi y hinglish es bajo según los propios benchmarks del autor (21 % de aceptación en Fix y 3 % en tonos), por lo que no es adecuado para producción en esos idiomas.
- El modo Funny tiene una tasa de aceptación del 20 %, lo que indica alta probabilidad de que la reescritura no sea satisfactoria; conviene usarlo como sugerencia editable.
- Riesgo de alucinación y de alteración del contenido: aunque el modelo está entrenado para no cambiar el significado, no hay garantía de que preserve todos los matices en textos ambiguos o muy informales.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; su uso fuera de corrección y reescritura de tono no está previsto ni validado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el test ciego de Iris es un conjunto propio, no un benchmark estándar.
- Licencia Apache 2.0: permite uso comercial, pero al ser una versión modificada de Qwen 3.5 0.8B conviene revisar los términos de la licencia del modelo base y las obligaciones de atribución.
- La longitud de contexto no está documentada, lo que limita la planificación de cargas con textos largos.
- El modelo está pensado para ejecución local en hardware muy limitado; su calidad en tareas generales de generación de texto no está evaluada y probablemente sea baja.

## Enlaces

- Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Variante Best quality (Gemma 4 E4B): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Variante MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Colección de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
