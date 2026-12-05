# Mast-LLM/Gargantua-2.5-Lite

## Resumen

Gargantua-2.5-Lite es un modelo de lenguaje multimodal (texto, imagen y audio) desarrollado por Mast-LLM como componente central del asistente openTARS. Se trata de un ajuste fino de Gemma 4 E2B de Google, orientado especificamente a la ejecucion local de tareas de agente: abrir programas, escribir texto, buscar en la web, ejecutar comandos y leer imagenes. Su propuesta diferencial es funcionar en equipos sin tarjeta grafica dedicada, con un peso cuantizado de 3,4 GB.

El modelo parte de la arquitectura Gemma 4 E2B (licencia Apache-2.0) y ha sido entrenado por MastLLM sobre sus propios datos de tool-use y acciones de texto, manteniendo un contrato fijo de 19 herramientas heredado de las versiones anteriores de la familia Gargantua. Cuenta con 4.628.569.635 parametros totales segun los pesos en safetensors del repositorio, y se distribuye exclusivamente en formato GGUF para llama.cpp y Ollama.

Es relevante en el contexto actual porque demuestra que un modelo de menos de 5.000 millones de parametros, cuantizado a Q4_K_M, puede cubrir tareas de agente de escritorio con latencias de menos de un segundo en GPU de gama baja (RTX 3050 de 6 GB) y de 0,7 s en CPU para respuestas cortas. El modelo se publico el 11 de noviembre de 2026 y se actualizo el 22 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), multimodal con proyector de imagen y audio |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en el comando de ejemplo de llama-server) |
| Tipos de cuantizacion | GGUF Q4_K_M (3,4 GB); proyector multimodal en F16 (0,99 GB) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E2B, un transformer multimodal de Google que incorpora un proyector para entrada de imagen y audio. MastLLM realiza un ajuste fino supervisado sobre datos propios de tool-use y acciones de texto, manteniendo el mismo contrato de 19 herramientas que las versiones previas de Gargantua. El entrenamiento se completo en una sola epoca sobre Google Colab.

La model card documenta un experimento con una segunda epoca entrenada y medida el 13 de noviembre de 2026: el resultado no mejoro en acciones de texto ni en tareas, y aumento las respuestas inventadas de 4 a 11 sobre 48 preguntas, por lo que el repositorio conserva la version de una sola epoca. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset. La sampling recomendada es temperature 0,4, top_p 0,95 y top_k 64, y la aplicacion openTARS envia `think=false` para este modelo, es decir, opera sin modo de razonamiento extendido.

## Capacidades

- Generacion de texto y acciones de texto: reescritura, resumen, traduccion y respuesta sobre un texto dado, con capacidad de ignorar instrucciones ocultas en el contenido de entrada (75/76 en las pruebas del autor).
- Tool calling con un contrato fijo de 19 herramientas, orientado a acciones de escritorio: abrir programas, escribir, buscar en la web y ejecutar comandos.
- Razonamiento multi-paso dentro de tareas cotidianas del asistente (48/48 en el test portable de openTARS).
- Vision: lectura y descripcion de imagenes mediante el proyector multimodal F16.
- Audio: soporte experimental a traves del proyector; llama.cpp marca la entrada de audio como experimental.
- Capacidades multilingues limitadas a portugues e ingles.
- Integracion con llama.cpp (`llama-server`) y Ollama; etiquetas compatibles con endpoints.
- Sin modo de razonamiento extendido: la aplicacion envia `think=false`.

## Casos de uso

- Asistente de escritorio local sin GPU: el modelo puede abrir programas, escribir texto y ejecutar comandos en equipos sin tarjeta grafica, con 5,6 GB de RAM en CPU y 0,7 s para una respuesta corta en llama.cpp con 16 hilos.
- Automatizacion de tareas cotidianas en el escritorio: el test portable de openTARS cubre 48 tareas del dia a dia con un resultado de 48/48, lo que lo hace adecuado para flujos de productividad personal.
- Busqueda web asistida y sintesis: el modelo elige la herramienta de busqueda web en la mayoria de los casos (18/21 en la prueba directa de eleccion de herramienta) y puede resumir y responder sobre los resultados.
- Procesamiento de imagenes en local: con el proyector F16 puede describir y responder preguntas sobre imagenes en 1,8 s en CPU, util para clasificar o interpretar capturas y documentos escaneados.
- Edicion y reescritura de texto: las tareas de reescritura, resumen y traduccion alcanzan 75/76 en las pruebas del autor, apropiadas para asistentes de redaccion integrados en el escritorio.
- Despliegue en entornos con recursos limitados: al ocupar 3,4 GB en Q4_K_M y funcionar con llama.cpp u Ollama, encaja en portatiles y mini-PC sin GPU dedicada.
- Prototipado de agentes con tool-use: el contrato fijo de 19 herramientas y la compatibilidad con endpoints permiten integrarlo en pipelines de agentes locales para pruebas de concepto.

## Benchmarks y rendimiento

Los resultados siguientes son pruebas propias de MastLLM ejecutadas con la aplicacion openTARS en una RTX 3050 de 6 GB el 10 de noviembre de 2026, con los atajos de la aplicacion desactivados. No son benchmarks publicos.

| Prueba | Resultado |
|---|---|
| Acciones de texto (reescribir, resumir, traducir, preguntar sobre el texto, ignorar instrucciones ocultas) | 75/76 |
| Respuestas inventadas o erroneas en 48 preguntas (modelo solo / dentro de la app) | 4 / 6 |
| Eleccion de herramienta (21 casos) | 18/21 en prueba directa; 0,6 s por peticion en GPU |
| Test portable openTARS (48 tareas cotidianas) | 48/48 |
| Test openTARS de 80 tareas | 70/80 |

Rendimiento en CPU exclusivamente (llama.cpp b12032, 16 hilos, una medicion por caso): 0,7 s para una respuesta corta, 1,8 s para responder sobre una imagen, 7,8 s para un prompt de 1.200 tokens y 5,6 GB de RAM.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,4 GB en total para el modelo Q4_K_M (3,4 GB) mas el proyector F16 (0,99 GB); probado en una RTX 3050 de 6 GB.
- RAM en CPU: 5,6 GB medidos con llama.cpp b12032 y 16 hilos.
- GPU recomendadas: RTX 3050 de 6 GB o superior para inferencia en GPU; el modelo esta disenado para equipos sin GPU dedicada.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, probado con build b12032) y Ollama (`ProjectOpenTARS/Gargantua-2.5:lite`).
- Latencia: 0,6 s por peticion de tool-call en GPU; 0,7 s para respuesta corta en CPU; 7,8 s para prompt de 1.200 tokens en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gargantua-2.5-Lite | 4.628.569.635 | 8192 | Apache-2.0 | GGUF | Multimodal (imagen y audio), tool-use de 19 herramientas, orientado a escritorio |
| Gemma 4 E2B (base) | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base sin ajuste de tool-use de MastLLM |
| Gargantua 2.5 (completo) | no disponible | no disponible | no disponible | no disponible | Version mayor de la familia; usada por openTARS para voz |
| Gargantua Lite anterior | no disponible | no disponible | no disponible | GGUF | Version previa que este modelo reemplaza; el nuevo es mas grande (3,4 GB) |

No se dispone de datos de benchmarks publicos comparables para establecer una comparativa de rendimiento con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Alucinacion: 4 respuestas inventadas o erroneas sobre 48 preguntas con el modelo solo, y 6 dentro de la aplicacion; la segunda epoca de entrenamiento empeoro este indicador (11 de 48).
- Vision limitada: lee y describe imagenes, pero no puede senalar elementos de interfaz por posicion (0 de 40 en la prueba de pantalla); no fue entrenado con capturas de pantalla.
- Audio experimental: llama.cpp marca la entrada de audio como experimental; para voz, openTARS recurre a Gargantua 2.5 o a Whisper como respaldo.
- Fallos documentados: las tareas de editor de texto (4 de 80) y las de "mirar este archivo de imagen" (4 de 80) fallan en las pruebas del autor.
- Eleccion de herramienta: en la prueba directa falla un caso, "usar la calculadora", que convierte en busqueda web; la aplicacion openTARS lo corrige con una pista adicional.
- Idiomas: solo portugues e ingles; no hay soporte declarado de castellano.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos de ajuste de MastLLM deben verificarse por separado.
- Contexto limitado a 8192 tokens en la configuracion de ejemplo, insuficiente para documentos largos.
- Entrenado en una sola epoca sobre Colab; no se documentan tamanos de dataset ni procesos de RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-2.5-Lite
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Perfil del autor: https://huggingface.co/Mast-LLM
- Modelo en Ollama: https://ollama.com/ProjectOpenTARS/Gargantua-2.5
