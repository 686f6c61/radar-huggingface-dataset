# Convergent-ch/Quasar-3.2-Coder-6.9M

## Resumen

Quasar 3.2-Coder-6.9M es un modelo de lenguaje de 6,9 millones de parámetros desarrollado por Convergent, un laboratorio independiente con sede en Suiza, especializado en modelos pequenos para ejecución local. Se trata de un fine-tune completo de Pico 1.3 Coding Large orientado a la generación de funciones cortas de Python y páginas HTML sencillas, con un mecanismo de activación explícito: solo produce código cuando el mensaje del usuario contiene la palabra clave `codingPico`.

El modelo emplea una arquitectura decoder de estilo Llama con 6 capas, dimensión oculta de 256, 4 cabezas de atención y 4 cabezas KV, FFN SwiGLU de 704 unidades y RoPE, con embeddings de entrada y salida compartidos y un vocabulario de 8.192 tokens. Su ventana de contexto es de 1.024 tokens, suficiente para instrucciones y snippets breves pero insuficiente para tareas de razonamiento extenso.

Es relevante ahora porque demuestra que un modelo entrenado desde cero de menos de 7M de parámetros puede ejecutarse íntegramente en CPU y en dispositivos con recursos muy limitados (el GGUF en F16 ocupa 14,1 MB), manteniendo una tasa de acierto del 82 % en tareas de Python y del 96,7 % en estructura HTML válida dentro de su conjunto de evaluación propio. Su licencia Apache 2.0 facilita la integración comercial y la experimentación educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer denso), 6 capas, hidden 256, 4 cabezas / 4 KV heads, SwiGLU 704, RoPE |
| Parametros totales | 6.917.376 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | bf16 (safetensors), F16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (F16, 14,1 MB) |

Datos adicionales: vocabulario de 8.192 tokens (mismo tokenizer que Pico-1.3-Coding-Large), fecha de publicación 2026-12-08, modelo base Convergent-ch/Pico-1.3-Coding-Large.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de 6 capas con dimensión oculta 256, 4 cabezas de atención con 4 cabezas KV (sin GQA, al ser iguales), FFN SwiGLU con dimensión intermedia 704, RoPE para codificación posicional y embeddings de entrada y salida atados. Con 6,9M de parámetros y un vocabulario de 8.192 tokens, el diseño prioriza huella mínima sobre capacidad generalista.

El entrenamiento parte de Pico 1.3 Coding Large y consiste en un fine-tune de todos los pesos durante 567 pasos y 16,7M de tokens, con secuencias de 1.024 tokens. El mix de datos original (tareas de Python y HTML con el trigger `codingPico`, pistas de trigger y chats generales) se mantuvo con el nuevo nombre, y se amplió con una pequeña proporción de chats de Quasar 3.2 sin código y con los chats de identidad 3.2 reescritos para este modelo. La pérdida de validación sobre el conjunto original bajó de 1,322 a 1,263. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de código Python: funciones cortas con firmas y lógica sencilla, activadas únicamente cuando el prompt incluye `codingPico`.
- Generación de HTML: páginas simples con estructura válida (tablas, listas, encabezados), también bajo el trigger `codingPico`.
- Conversación general breve: responde a chats cotidianos sin producir código cuando no se usa el trigger.
- Identidad propia del modelo: responde correctamente a preguntas sobre su identidad en 6 de 6 comprobaciones del test interno.
- Instrucciones con restricciones verificables: resuelve algunas tareas de instrucción y problemas verbales sencillos dentro de su conjunto de evaluación.
- Edición de texto: capacidad limitada documentada en el test de chat (2 de 15 comprobaciones superadas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Multilingüe: solo inglés.

## Casos de uso

- Autocompletado de utilidades Python en entornos educativos: el modelo genera funciones cortas (por ejemplo, comprobar paridad, invertir cadenas) en menos de 1.024 tokens de contexto y puede ejecutarse en CPU, lo que lo hace viable en aulas con equipos sin GPU.
- Generación de fragmentos HTML para prototipos estáticos: produce páginas sencillas con estructura válida (96,7 % en su evaluación interna) útil para maquetas rápidas o formularios básicos.
- Asistente local de código en editores ligeros: integrable mediante llama.cpp u Ollama en un portátil sin GPU, ofreciendo sugerencias de funciones Python bajo demanda con el trigger `codingPico`.
- Chatbot de propósito restringido en dispositivos embebidos: con 6,9M de parámetros y pesos F16 de 14,1 MB, puede embeberse en Raspberry Pi o microcontroladores con memoria suficiente para diálogos conversacionales cortos en inglés.
- Filtro de fragmentos Python válidos en pipelines de procesamiento de datos: permite clasificar o completar snippets breves dentro de flujos de trabajo sin conexión a servicios en la nube.
- Banco de pruebas para investigación en modelos pequeños: sirve como línea base reproducible (entrenado desde cero, licencia Apache 2.0) para estudiar efectos de fine-tuning, trigger tokens y evaluación automatizada en el rango de millones de parámetros.
- Generación de ejemplos sintéticos de código para datasets de entrenamiento: puede producir pares instrucción-función breves en Python y HTML, revisables manualmente antes de su uso.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación propia):

| Prueba | Pico 1.3 Coding Large | Quasar 3.2-Coder-6.9M |
|---|---:|---:|
| Tareas Python que pasan sus tests | 76 % | 82 % |
| Páginas HTML con estructura válida | 90 % | 96,7 % |
| Comprobaciones de chat superadas (de 111) | 14 | 21 |
| Identidad | 3/6 | 6/6 |
| Respuestas con bucles (de 180) | 5 | 11 |
| Conocimiento | 0/36 | 1/36 |
| Problemas verbales | 3/24 | 6/24 |
| Instrucciones | 6/30 | 6/30 |
| Edición | 2/15 | 2/15 |
| Palabras medias por respuesta | 38 | 42 |

El test de chat de Convergent consta de 60 prompts escritos a mano, cada uno respondido tres veces (semillas 7, 1 y 2), con 37 prompts provistos de comprobación automática (111 comprobaciones en total). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 50 MB en bf16 (aproximadamente 13,8 MB para los pesos más activaciones mínimas); en GGUF F16, 14,1 MB de pesos.
- GPU recomendadas: irrelevante para el tamaño del modelo; funciona en cualquier GPU, incluida una GTX 1050 o iGPU integrada.
- Cabe holgadamente en GPU consumer y en CPU: puede ejecutarse en Raspberry Pi y dispositivos embebidos con más de ~50 MB de RAM libre.
- Opciones de despliegue: Transformers (llama_cpp), Ollama mediante `ollama run hf.co/Convergent-ch/Quasar-3.2-Coder-6.9M`, llama.cpp con el GGUF, y text-generation-inference por compatibilidad de pipeline.
- Configuración de muestreo recomendada por el autor: `temperature 0.2`, `top_k 40`, `repeat_penalty 1.05`, `num_ctx 1024`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Quasar 3.2-Coder-6.9M | 6,9M | 1.024 | Apache 2.0 | Hugging Face, Ollama, GGUF |
| Pico 1.3 Coding Large (modelo base) | 6,9M (no disponible el detalle) | no disponible | no disponible | Hugging Face |
| Quasar 3.2 Max | 800M | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks frente a modelos externos (por ejemplo, TinyStories, Phi-1 o CodeGen) en la información proporcionada. La única comparación publicada es la del propio modelo frente a su base, con mejoras de +6 puntos en Python y +6,7 puntos en estructura HTML.

## Limitaciones y advertencias

- Instrucciones en el prompt: tiende a escribir un snippet estándar en lugar de lo pedido (por ejemplo, una página de tareas en vez de una página con un encabezado concreto). Hay que testear cada programa generado.
- Solo Python y HTML, y solo programas cortos: no escribe JavaScript, SQL, C ni código de mayor extensión.
- Bucles de repetición: 11 de 180 respuestas de chat repiten una secuencia de 6 palabras al menos tres veces (frente a 5 en la versión anterior).
- Conocimiento factual muy limitado: 1 de 36 comprobaciones de conocimiento; en chat responde de forma breve y con escasa base de hechos.
- Contexto reducido de 1.024 tokens: insuficiente para archivos largos, múltiples turnos extensos o razonamiento encadenado.
- Solo inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en código: como cualquier modelo pequeño, puede producir funciones sintácticamente válidas pero incorrectas; el 18 % de las tareas Python de su propia evaluación no pasan sus tests.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; el training data proviene del mix de chat de Quasar 3.2 cuyas fuentes están listadas en la card de Quasar 3.2 Max 800M, cada una bajo su propia licencia, por lo que conviene revisar dicha card antes de usos sensibles.
- Trigger obligatorio: sin la palabra `codingPico` en el prompt, el modelo no genera código y responde pidiendo que se añada.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-Coder-6.9M
- Modelo base Pico 1.3 Coding Large: https://huggingface.co/Convergent-ch/Pico-1.3-Coding-Large
- Página del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-2-coder-6-9m
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Ejecutar modelos localmente: https://convergent-web.vercel.app/run-locally
- Todos los modelos: https://convergent-web.vercel.app/models
- Descarga de Ollama: https://ollama.com/download
- Model card del mix de datos (Quasar 3.2 Max 800M): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
