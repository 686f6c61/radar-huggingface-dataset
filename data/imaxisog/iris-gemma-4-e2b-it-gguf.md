# ImAXISOG/iris-gemma-4-e2b-it-gguf

## Resumen

Iris Gemma 4 E2B es un ajuste fino con LoRA del modelo google/gemma-4-E2B-it de Google, desarrollado por ImAXISOG como el motor de escritura de Iris, una aplicación de corrección gramatical y de tono que se ejecuta en local. El modelo está especializado en dos tareas concretas: "Fix", que corrige ortografía, gramática, mayúsculas y puntuación sin alterar el registro ni el vocabulario del usuario, y "Tones", que reescribe un mensaje en estilo profesional, amable, más corto, más claro o divertido. Lee inglés, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés.

Con 4.628.569.635 parámetros totales y un peso GGUF de 2,81 GB en cuantización Q4_K_M, el modelo está pensado para inferencia en dispositivo (on-device) en ordenadores de consumo. En la aplicación Iris ha sido sustituido como modelo ligero por defecto por Fast (Qwen 3.5 2B) a partir de la versión 0.7.0, que iguala su rendimiento en inglés con menos de la mitad del tamaño de descarga; este repositorio se mantiene por compatibilidad y para uso directo.

La relevancia actual del modelo radica en su enfoque acotado: no es un asistente generalista, sino un reescritor de textos con instrucciones de tono, empaquetado en GGUF para llama.cpp y con licencia Apache 2.0 sobre una versión modificada de Gemma 4. Su interés para desarrolladores está en el patrón de especialización mediante LoRA sobre un modelo base pequeño y en los datos de evaluación que publica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con ajuste fino LoRA |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), con tabla de palabras por capa (`per_layer_token_embd`) en Q4_K |
| Idiomas soportados | en, hi (entrada también en hinglish); salida solo en inglés |
| Licencia | apache-2.0 (versión modificada de Gemma 4) |
| Formato de pesos | GGUF (2,81 GB) y MLX (3,72 GB en el repo hermano) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con 4.628.569.635 parámetros, y se ha ajustado mediante LoRA para dos tareas de reescritura: corrección (Fix) y cambio de tono (Tones). El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. La model card describe el comportamiento esperado: en Fix, un mensaje sin errores debe devolverse sin cambios y se preservan las formas cortas, la jerga y la voz casual del usuario; en Tones, se mantienen todos los puntos, quién hace qué y las preguntas formuladas como preguntas.

La innovación técnica destacable no está en la arquitectura, sino en el empaquetado: el GGUF incluye una tabla de palabras por capa (`per_layer_token_embd`) cuantizada en Q4_K, lo que permite reducir el peso total a 2,81 GB manteniendo el resto de pesos en Q4_K_M. Existe también una versión MLX de 3,72 GB para Macs, lo que confirma el objetivo de despliegue local en hardware de consumo.

## Capacidades

- Corrección de textos en inglés (Fix): ortografía, gramática, mayúsculas y puntuación sin alterar el contenido ni el registro.
- Reescritura con tono controlado: Professional, Friendly, Shorter, Clearer y Funny.
- Preservación de la intención: mantiene los puntos del mensaje, los roles de cada sujeto y la forma interrogativa de las preguntas.
- Entrada multilingüe: inglés, hindi en devanagari y hinglish; la salida es siempre en inglés.
- Conversación de un solo turno orientada a reescritura; no se documenta soporte de tool calling ni de function calling.
- No se documentan capacidades de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta un modo de etiquetas think.

## Casos de uso

- Corrección de correos electrónicos en inglés: el modelo aplica Fix sobre el borrador y devuelve el texto con la ortografía y puntuación corregidas, conservando el tono informal del autor; es adecuado porque su entrenamiento prioriza no reescribir más allá de los errores.
- Adaptación de mensajes a registro profesional: un equipo de soporte puede pasar un borrador por el tono Professional antes de enviarlo, manteniendo los puntos y las preguntas intactos, tal como exige el entrenamiento del modelo.
- Acortado de respuestas para chat: el tono Shorter reduce la longitud de un mensaje conservando cada punto, útil en interfaces de mensajería con espacio limitado.
- Normalización de mensajes de usuarios indios: con entrada en hindi o hinglish y salida en inglés, el modelo permite a un equipo angloparlante entender y responder borradores escritos en esos registros.
- Integración en aplicaciones de escritura on-device: con 2,81 GB en Q4_K_M y despliegue vía llama.cpp, puede ejecutarse en un portátil Windows sin GPU dedicada, lo que encaja en apps de productividad que no envían texto a la nube.
- Reescritura para claridad en documentación interna: el tono Clearer reformula frases confusas de notas o tickets manteniendo la información original, adecuado para equipos que redactan en inglés de forma no nativa.
- Preprocesado de textos antes de su publicación: como paso previo a un CMS, el modelo corrige borradores en inglés sin cambiar el estilo del autor, reduciendo la carga de edición manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Conjunto de prueba | Métrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 86 |
| Professional and Friendly | Iris blind test, Professional and Friendly (100 respuestas) | would send (%) | 88 |
| Shorter and Clearer | Iris blind test, Shorter and Clearer (100 respuestas) | would send (%) | 86 |
| Funny | Iris blind test, Funny (50 respuestas) | would send (%) | 56 |
| Hindi and Hinglish, Fix (into English) | Iris blind test (82 borradores) | accepted (%) | 71 |
| Hindi and Hinglish, tones (into English) | Iris blind test (240 respuestas) | would send (%) | 47 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye además una gráfica comparativa frente a Gemma 4 E4B-it sin entrenar e Iris Best quality (E4B), pero los valores numéricos de esa comparación no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2,81 GB; el conjunto de trabajo en Windows 11 para el modelo E4B superior es de ~5,5 GB, por lo que para E2B se puede esperar un consumo algo inferior, aunque el dato exacto para este modelo no está disponible.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en CPU y en GPU de consumo.
- Cabe en GPU de consumo: sí, por tamaño (2,81 GB) es compatible con tarjetas de 4 GB o más; el autor no publica una lista de GPUs validadas.
- Opciones de despliegue: llama.cpp (formato GGUF), MLX en Mac (repo iris-gemma-4-e2b-it-mlx, 3,72 GB), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. El autor indica que el modelo sustituto Fast (Qwen 3.5 2B) es aproximadamente 1,4 veces más rápido en Windows 11, pero no publica cifras absolutas de E2B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Gemma 4 E2B (este) | 4.628.569.635 | no disponible | 86 % accepted en English Fix; 88 % would send en Professional/Friendly | Apache 2.0 (Gemma 4 modificada) | GGUF 2,81 GB y MLX 3,72 GB |
| Iris Fast (Qwen 3.5 2B) | no disponible | no disponible | Iguala a E2B en inglés según el autor; ~1,4× más rápido en Windows 11 | no disponible | GGUF 1,25 GB y MLX 1,08 GB |
| Iris Best quality (Gemma 4 E4B) | no disponible | no disponible | Superior según la gráfica del autor, sin cifras en el texto | no disponible | GGUF 4,58 GB y MLX 3,6 GB |
| Iris Tiny (Qwen 3.5 0.8B) | no disponible | no disponible | No disponible | no disponible | GGUF 505 MB y MLX 444 MB |

## Limitaciones y advertencias

- Modelo especializado: solo realiza Fix y Tones; no es un asistente general y no se documentan capacidades de razonamiento, código o matemáticas.
- Salida monolingüe: aunque acepta hindi y hinglish, siempre responde en inglés, lo que limita su uso en flujos que requieran respuesta en hindi.
- Rendimiento limitado en tono Funny: solo el 56 % de las respuestas se consideran enviables en la prueba del autor, frente al 86-88 % de los tonos profesional y corto.
- Rendimiento bajo en tonos sobre hindi/hinglish: 47 % would send en la prueba de 240 respuestas, muy por debajo del 88 % en inglés.
- Riesgo de alucinación y de reescritura no deseada: aunque el entrenamiento busca preservar el contenido, no hay garantía formal de que no se introduzcan cambios en mensajes ambiguos; conviene revisión humana en producción.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia: Apache 2.0 sobre una versión modificada de Gemma 4; el autor enlaza a la licencia de Gemma 4, por lo que conviene revisar sus términos para uso comercial.
- Modelo sustituido: en Iris 0.7.0 fue reemplazado por Fast (Qwen 3.5 2B) como opción ligera por defecto, lo que sugiere que no recibirá mejoras futuras.
- Datos de benchmarks no verificados: todas las métricas proceden de pruebas internas del autor con conjuntos propios, no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Versión MLX: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Modelo sustituto Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Versión MLX de Fast: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Modelo Best quality (Gemma 4 E4B): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Versión MLX de Best quality: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Versión MLX de Tiny: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Colección de modelos de escritura Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
