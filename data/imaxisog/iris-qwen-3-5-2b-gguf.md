# ImAXISOG/iris-qwen-3.5-2b-gguf

## Resumen

Iris Qwen 3.5 2B (GGUF) es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por ImAXISOG para la aplicación Iris, una herramienta de escritorio de corrección gramatical y reescritura de tono que se ejecuta en local. El modelo resuelve dos tareas concretas y no está entrenado para ninguna otra: la función "Fix" corrige ortografía, gramática, mayúsculas y puntuación sin alterar el estilo ni las abreviaturas del usuario, y la función "Tones" reescribe un mensaje en tono profesional, amistoso, más corto, más claro o divertido. Se distribuye en formato GGUF cuantizado y está pensado para equipos con 4-8 GB de RAM.

El modelo parte de la arquitectura de Qwen 3.5 (transformador denso de aproximadamente 1.940 millones de parámetros) y se ha adaptado mediante LoRA. Lee inglés, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Su relevancia actual radica en que sustituye a modelos más pesados en el flujo por defecto de Iris: ocupa 1,21 GB en disco y entre 1,53 y 1,58 GB de memoria de trabajo en Windows 11, frente a los 2,8-3,8 GB del modelo Gemma 4 E2B que reemplaza.

La versión publicada corresponde a v0.8.0, con un GGUF `Q6_K` calibrado con una imatrix de 600 bloques específica de Iris. El modelo se ofrece como opción "Fast" dentro de la familia Iris, con variantes para Windows (GGUF) y Mac (MLX 4-bit). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.5), ajuste fino con LoRA |
| Parametros totales | 1.942.653.248 (1,94 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q6_K` (v0.8.0, imatrix de 600 bloques) y `Q4_K_S` (v0.8.0, 1,21 GB; v0.7.0 legacy, 1,25 GB); MLX 4-bit (1,08 GB) |
| Idiomas soportados | Entrada: ingles, hindi (devanagari) y hinglish; salida: solo ingles |
| Licencia | Apache 2.0 (version modificada de Qwen 3.5 2B) |
| Formato de pesos | GGUF (llama.cpp) y MLX (variante separada) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-2B, un transformador denso de 1,94 mil millones de parámetros. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card sí indica que el entrenamiento se centró en dos tareas acotadas (Fix y Tones) y que la v0.8.0 se entrenó con datos equilibrados de Fix de solo edición y de tono.

La innovación técnica destacable es el denominado "Hybrid Edit-only Fix" (`✓` + `§k`): los borradores limpios devuelven un único token `✓`, lo que acelera entre 4,0 y 4,7 veces el procesamiento de borradores largos sin errores en x86. Además, la cuantización GGUF se calibró con una imatrix de 600 bloques específica del dominio de Iris, y los pesos se generaron con `--no-mtp` en llama.cpp. Existe una variante MLX 4-bit para Mac con un pico de memoria de 1,4 GB.

## Capacidades

- Corrección de texto ("Fix"): ortografía, gramática, mayúsculas y puntuación sin alterar el vocabulario, las abreviaturas, el argot ni el registro del usuario.
- Detección de borradores limpios: devuelve el token `✓` cuando no hay errores, sin reescribir el mensaje.
- Reescritura de tono ("Tones"): profesional, amistoso, más corto, más claro y divertido, conservando todos los puntos, quién hace qué y las preguntas como preguntas.
- Comprensión multilingüe de entrada: inglés, hindi en devanagari y hinglish.
- Salida siempre en inglés, incluso cuando la entrada es hindi o hinglish.
- Ejecución en dispositivo (on-device) mediante llama.cpp y MLX.
- Compatible con endpoints (tag `endpoints_compatible`).
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento declarados en la información disponible.

## Casos de uso

- Corrección rápida de correos y mensajes en el escritorio: el modelo corrige ortografía y puntuación sin reescribir el texto, por lo que el usuario conserva su voz y sus abreviaturas; encaja en equipos de 4-8 GB de RAM con 1,21 GB de descarga.
- Reescritura de tono profesional para comunicaciones laborales: convierte un borrador informal en un mensaje profesional conservando cada punto y cada pregunta, útil en clientes de correo o chats de trabajo.
- Acortado de mensajes largos: la función "Shorter" reduce la longitud manteniendo la información esencial, adecuada para resúmenes de mensajes en herramientas de mensajería.
- Aclaración de textos ambiguos: la función "Clearer" reescribe frases confusas para que el destinatario las entienda a la primera, útil en soporte escrito o documentación interna.
- Adaptación de mensajes para usuarios de hindi e hinglish: acepta entradas en devanagari o hinglish y produce la versión en inglés corregida o reescrita, lo que sirve a equipos con personal multilingüe que redacta en inglés para terceros.
- Integración en editores de texto y extensiones de escritorio: al ser GGUF y funcionar con llama.cpp, puede embeberse en aplicaciones nativas ligeras que necesiten corrección y reescritura sin conexión a la nube.
- Filtro previo en pipelines de publicación: detecta borradores limpios con el token `✓` y evita reprocesarlos, lo que reduce el coste computacional en flujos con muchos mensajes correctos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Conjunto de prueba | Métrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 74 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 75 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 62 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 26 |
| Hindi and Hinglish, Fix (hacia inglés) | Iris blind test (82 borradores) | accepted (%) | 49 |
| Hindi and Hinglish, tones (hacia inglés) | Iris blind test (120 respuestas) | would send (%) | 16 |

El autor indica además que, en una comparación ciega de 250 elementos de Fix y tono en inglés, el modelo empató con Gemma 4 E2B (174/250 cada uno), superó a ese modelo en Shorter + Clearer (+5 puntos) y se ejecutó 1,4 veces más rápido en Windows 11 con la mitad de espacio en disco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,53-1,58 GB de memoria de trabajo en Windows 11 con el GGUF `Q4_K_S` de 1,21 GB; pico de 1,4 GB en Mac con la variante MLX 4-bit de 1,08 GB.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está diseñado para ejecución en CPU en equipos de 4-8 GB de RAM.
- Cabe en GPU de consumo: sí, por su tamaño (1,94 B de parámetros) puede residir en GPUs de consumo con al menos 2 GB de VRAM libre, aunque la información no detalla configuraciones probadas.
- Opciones de despliegue: llama.cpp (GGUF) y MLX (Mac). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: el autor reporta que la función Fix es entre 4,0 y 4,7 veces más rápida en borradores largos limpios en x86 gracias al token `✓`, y que el modelo es 1,4 veces más rápido que Gemma 4 E2B en Windows 11. No se ofrecen cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Qwen 3.5 2B (este modelo) | 1,94 B | No disponible | 74 % accepted en English Fix; empate 174/250 con Gemma 4 E2B en comparación ciega | Apache 2.0 | GGUF y MLX en Hugging Face |
| Iris Gemma 4 E2B (modelo anterior) | No disponible | No disponible | 174/250 en comparación ciega; consume 2,8-3,8 GB | No disponible en la información | GGUF y MLX en Hugging Face |
| Iris Gemma 4 E4B (mejor calidad) | No disponible | No disponible | No disponible | No disponible en la información | GGUF y MLX en Hugging Face |
| Iris Qwen 3.5 0.8B (versión tiny) | No disponible | No disponible | No disponible | No disponible en la información | GGUF y MLX en Hugging Face |

## Limitaciones y advertencias

- El modelo solo realiza dos tareas (Fix y Tones); no es un modelo de propósito general y no debe usarse para generación libre, código o razonamiento.
- La salida es siempre en inglés, aunque la entrada sea hindi o hinglish; no genera texto en hindi.
- El rendimiento en hindi y hinglish es notablemente inferior al inglés: 49 % accepted en Fix y 16 % would send en tonos, frente a 74 % y 75 % en inglés.
- El tono "Funny" obtiene solo un 26 % would send, por lo que no es fiable para reescrituras humorísticas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; los conjuntos de prueba son propios (Iris blind test) y de tamaño reducido (50-120 elementos).
- No se ha publicado información sobre sesgos, riesgo de alucinación o comportamiento fuera del dominio de escritura.
- La licencia Apache 2.0 se aplica a una versión modificada de Qwen 3.5 2B; conviene revisar los términos del modelo base para usos comerciales.
- No se dispone de datos sobre longitud de contexto, latencia absoluta ni throughput, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Aplicación Iris: https://iris.imabhishek.fyi/
- Variante MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Versión tiny (Qwen 3.5 0.8B, GGUF): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Versión tiny (Qwen 3.5 0.8B, MLX): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Mejor calidad (Gemma 4 E4B, GGUF): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Mejor calidad (Gemma 4 E4B, MLX): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo anterior (Gemma 4 E2B, GGUF): https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Colección de modelos de escritura Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
