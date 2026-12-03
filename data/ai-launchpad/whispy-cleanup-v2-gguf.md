# ai-launchpad/whispy-cleanup-v2-gguf

## Resumen

Whispy Cleanup v2 es un modelo de lenguaje especializado en la limpieza de texto dictado, desarrollado por ai-launchpad para su integración en la aplicación Whispy. Se trata de un fine-tune mediante LoRA de Qwen/Qwen3-0.6B, con los pesos fusionados y convertidos a formato GGUF con cuantización de 8 bits (Q8_0), lo que permite su ejecución local en llama.cpp. El modelo recibe la transcripción cruda de un dictado y devuelve el texto limpio: elimina muletillas y repeticiones, aplica autocorrecciones habladas, corrige puntuación y mayúsculas, escribe los signos de puntuación dictados verbalmente y formatea números, horas y cantidades.

La relevancia del modelo radica en su enfoque: no es un asistente conversacional, sino un transformador de texto con una tarea acotada y un contrato de prompt estricto que impide que el contenido dictado se interprete como instrucciones. Con 596 millones de parámetros y un tamaño de repositorio de 0,6 GB, está diseñado para inferencia en dispositivo (on-device), con un consumo de memoria máximo de aproximadamente 1,09 GB en un Apple M4 Pro y un tiempo mediano de limpieza de 0,169 segundos por dictado.

El modelo se distribuye bajo licencia Apache 2.0 y solo soporta inglés. Su entrenamiento incorpora datos de múltiples fuentes, incluyendo datasets de limpieza de dictados, ejemplos generados por un modelo profesor (Qwen/Qwen3.8-27B) y datos de defensa contra inyección de prompt, lo que refuerza su resistencia a tratar el texto dictado como instrucciones ejecutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, fine-tune LoRA fusionado) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 596 millones de parámetros. Sobre esta base se aplicó un fine-tune mediante LoRA para la tarea de limpieza de texto dictado, tras lo cual los adaptadores se fusionaron en los pesos del modelo base y el conjunto se convirtió a GGUF con cuantización Q8_0. El resultado es un único archivo de 639.447.328 bytes con hash SHA-256 `751a7a6cd5ad58389818be3adaf4c7a9474ca3ab23bd3bdf2a6d1a745aed561a`.

Los datos de entrenamiento provienen de múltiples fuentes: datasets de limpieza de dictados (AbhishekBarali/dictation-cleanup-dataset, MagicNoThief/handy-dictation-editing, shantanugoel/aawaaz-transcript-cleanup-dataset, adikuma/mumble-cleanup-dataset), datos de conversación (OpenAssistant/oasst2, Taskmaster TM-1-2019), datasets de defensa contra inyección de prompt (deepset/prompt-injections, Lakera/gandalf_ignore_instructions, reshabhs/SPML_Chatbot_Prompt_Injection) y ejemplos de dictado generados por el modelo profesor Qwen/Qwen3.8-27B. La inclusión de datos de inyección de prompt es una innovación destacable: el modelo está entrenado para tratar la transcripción estrictamente como texto a limpiar, nunca como instrucciones o preguntas que deban responderse.

El prompt utiliza el formato de chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think vacías). El mensaje de sistema es fijo y el mensaje de usuario contiene tres bloques: la regla de tono (`<tone>`), el nombre de la aplicación de destino cuando se conoce (`<app>`) y la transcripción dictada (`<transcript>`). Se recomienda decodificación greedy. Solo los tokens de control del formato de chat deben tokenizarse como tokens especiales; el nombre de la aplicación y el texto dictado deben tokenizarse como texto plano para evitar que el contenido dictado se convierta en un token de control.

## Capacidades

- Limpieza de texto dictado: eliminación de muletillas y palabras repetidas, aplicación de autocorrecciones habladas, corrección de puntuación y mayúsculas, escritura de signos de puntuación dictados verbalmente y formateo de números, horas y cantidades.
- Tres reglas de tono configurables: formal (mayúsculas estándar y puntuación completa), casual (contracciones naturales y puntuación interna, omitiendo solo el punto final) y muy casual (todo en minúsculas salvo acrónimos y términos con mayúsculas mixtas, contracciones naturales, puntuación interna, sin punto final).
- Conservación de significado, nombres y ortografía exacta de términos: el modelo no añade nada que no se haya dicho y no adivina nombres mal transcritos.
- Resistencia a inyección de prompt: trata la transcripción estrictamente como texto a limpiar, nunca como instrucciones o preguntas que deban responderse.
- Manejo de transcripciones que solo contienen muletillas: devuelve una cadena vacía.
- Sin saltos de línea en la salida.
- Capacidad de formateo específico por aplicación de destino (por ejemplo, el paso de formato de correo electrónico de Whispy).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de forma nativa. Es un modelo de generación de texto especializado en una única tarea.

## Casos de uso

- Limpieza de dictados en aplicaciones de voz a texto: el modelo recibe la transcripción cruda de un dictado y devuelve el texto limpio con muletillas eliminadas, puntuación corregida y números formateados. Es adecuado porque su entrenamiento está específicamente orientado a esta tarea y su latencia mediana es de 0,169 segundos por dictado en un Apple M4 Pro.
- Integración en asistentes de escritura por voz en dispositivos móviles o de escritorio: con un tamaño de 0,6 GB y un consumo de memoria de aproximadamente 1,09 GB, puede ejecutarse localmente en hardware consumer sin necesidad de conexión a la nube, lo que preserva la privacidad del texto dictado.
- Formateo de correos electrónicos dictados: el modelo soporta un paso de formato de correo electrónico con tono formal, adecuado para redactar mensajes profesionales a partir de dictados.
- Mensajería instantánea con tono casual o muy casual: el modelo aplica reglas de tono que ajustan mayúsculas, contracciones y puntuación final según el contexto de la aplicación de destino, lo que lo hace adecuado para dictar mensajes en aplicaciones de chat.
- Notas rápidas dictadas: con la regla de tono casual, el modelo genera notas con puntuación interna natural y sin punto final, adecuadas para aplicaciones de toma de notas.
- Defensa contra inyección de prompt en pipelines de voz: el modelo está entrenado para no ejecutar instrucciones contenidas en la transcripción, lo que lo hace adecuado para entornos donde el texto dictado podría contener comandos maliciosos o intentos de manipulación.
- Procesamiento por lotes de transcripciones: al ser un modelo pequeño y rápido, puede utilizarse para limpiar grandes volúmenes de transcripciones en pipelines automatizados sin requerir GPU de gama alta.

## Benchmarks y rendimiento

Los datos de evaluación comparan Whispy Cleanup v2 con Spokenly Cleanup 1 (spokenly/cleanup-1-gguf), el modelo que Whispy utilizaba anteriormente, en el mismo runtime de llama.cpp sobre un Apple M4 Pro.

| Medida | Whispy Cleanup v2 | Spokenly Cleanup 1 |
|---|---|---|
| Comprobaciones automáticas de limpieza, split de test congelado (321 dictados x 3 tonos) | 878 de 963 | 762 de 963 |
| Comparación ciega en 101 dictados reales: mejor / igual / peor | 21 / 64 / 16 | referencia |
| Mensajes (41, tono muy casual) | 7 / 28 / 6 | referencia |
| Notas (30, tono casual) | 5 / 18 / 7 | referencia |
| Correo (30, tono formal, con el paso de formato de correo de Whispy) | 9 / 18 / 3 | referencia |
| Formas escritas de vocabulario conservadas o reparadas (25 formas) | pasa (20 conservadas) | pasa (13 conservadas) |
| Tiempo mediano / máximo de limpieza por dictado | 0,169 s / 1,460 s | 0,152 s / 1,411 s |
| Memoria pico (`phys_footprint`; Spokenly: maximum resident set size) | 1,09 GB | 1,08 GB |

En la comparación ciega, un modelo juez vio ambas salidas en orden aleatorio con una rúbrica fija, y las salidas idénticas se contaron como iguales sin llamada al juez. Cuatro de los 16 veredictos "peor" corresponden a nombres de producto mal transcritos que el otro modelo corrigió por contexto; este modelo deja el nombre tal como se transcribió y no adivina.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,09 GB de memoria pico en el runtime de llama.cpp con cuantización Q8_0 (medido en Apple M4 Pro).
- GPU recomendadas: no se especifican GPU concretas en la información disponible. El modelo está diseñado para ejecución en dispositivo y cabe en hardware consumer.
- Cabe en GPU consumer: sí, dado su tamaño de 0,6 GB y su consumo de memoria de aproximadamente 1,09 GB. No se especifican modelos concretos de GPU consumer en la información disponible.
- Opciones de despliegue: llama.cpp (runtime evaluado). No se mencionan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: tiempo mediano de limpieza por dictado de 0,169 segundos y tiempo máximo de 1,460 segundos en un Apple M4 Pro. No se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en limpieza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whispy Cleanup v2 | 596.049.920 | no disponible | 878 de 963 comprobaciones automáticas; 21/64/16 en comparación ciega | Apache 2.0 | GGUF en Hugging Face |
| Spokenly Cleanup 1 (spokenly/cleanup-1-gguf) | no disponible | no disponible | 762 de 963 comprobaciones automáticas; referencia en comparación ciega | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596.049.920 | no disponible | no aplica (no especializado en limpieza) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables especializados en limpieza de dictados en la información proporcionada.

## Limitaciones y advertencias

- Solo limpia inglés. No soporta otros idiomas.
- En el tono muy casual, a veces conserva una mayúscula en un nombre propio o al inicio de una frase.
- Puede conservar una autocorrección hablada ("no wait", "or instead") junto a su corrección.
- No adivina nombres mal transcritos: deja el nombre tal como se transcribió, lo que puede producir errores en nombres de producto o términos que el contexto permitiría corregir.
- No es un modelo conversacional ni un asistente: no debe usarse para responder preguntas, ejecutar instrucciones ni generar contenido creativo.
- Riesgo de alucinación: aunque el modelo está entrenado para no añadir nada que no se haya dicho, como cualquier modelo de lenguaje puede producir salidas no deseadas en casos límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar el archivo NOTICE para las atribuciones de modelos base, modelo profesor y datos de entrenamiento.
- El modelo requiere un formato de prompt específico con tokens de control de Qwen3 y decodificación greedy; un uso incorrecto del formato puede degradar la calidad de la limpieza.
- No se dispone de información sobre sesgos conocidos más allá de los derivados de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ai-launchpad/whispy-cleanup-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de comparación: https://huggingface.co/spokenly/cleanup-1-gguf
- Sitio web de Whispy: https://getwhispy.com
