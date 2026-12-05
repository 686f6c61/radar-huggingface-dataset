# Mast-LLM/Gargantua-2.5

## Resumen

Gargantua 2.5 es un modelo de lenguaje multimodal (texto, imagen y audio) desarrollado por Mast-LLM como motor principal del asistente local openTARS. Se trata de un ajuste fino (fine-tuning) supervisado del modelo base Gemma 4 E4B de Google, distribuido bajo licencia Apache-2.0, y orientado especificamente a tareas de uso de herramientas (tool-use) y acciones sobre texto dentro de un entorno de escritorio. El modelo mantiene el mismo contrato de 19 herramientas que las versiones anteriores de la familia Gargantua.

El modelo resuelve el problema de la automatizacion local de tareas cotidianas en un ordenador: abrir programas, escribir texto, buscar en la web, ejecutar comandos y leer imagenes, todo ello sin depender de servicios en la nube. Con 7.463.013.674 parametros totales (segun los pesos en safetensors), se distribuye principalmente en formato GGUF cuantizado Q4_K_M (4,9 GB) junto con un proyector multimodal F16 (0,99 GB), lo que permite ejecutarlo en GPUs de consumo como una RTX 3050 de 6 GB o incluso solo en CPU.

Es relevante ahora porque demuestra que un ajuste fino pequeno y muy especifico sobre un modelo base abierto puede cubrir tareas de agente local con latencias bajas (1,2 s por peticion en GPU, 3,1 s en CPU) y un coste de hardware minimo, en un momento en el que la mayoria de los asistentes agenticos dependen de modelos mucho mayores y de infraestructura remota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 E4B), con proyector para imagen y audio |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor usado en el comando de ejemplo de llama-server; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF) para el modelo; F16 (GGUF) para el proyector multimodal |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 11,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B, un transformer decoder-only multimodal de Google con capacidad de procesar texto, imagenes y audio. Mast-LLM realizo un ajuste fino supervisado de una sola epoca (1.949 pasos) sobre sus propios datos de tool-use y acciones de texto, manteniendo el contrato de 19 herramientas de las versiones previas de Gargantua. El entrenamiento se ejecuto en dos fases: los pasos 1 a 1.200 en una Colab T4 en fp16, y los ultimos 749 pasos en una RTX 3050 de 6 GB en bf16, con las capas del decoder en 4 bits y excluyendo el 1,8 % de ejemplos mas largos (por encima de 2.048 tokens) para que cupieran en 6 GB de VRAM.

No se documenta el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que es un fine-tuning supervisado sobre datos propios. La innovacion destacable no esta en la arquitectura sino en el enfoque: un ajuste fino muy compacto y especializado, con un proyector multimodal separado en F16, que prioriza la eficiencia y la ejecucion local sobre la escala.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Razonamiento y ejecucion de acciones sobre texto: reescritura, resumen, traduccion, preguntas sobre el texto e ignorar instrucciones ocultas en el mismo.
- Uso de herramientas (tool calling / function calling) con un contrato fijo de 19 herramientas.
- Comportamiento agentico: abre programas, escribe, busca en la web y ejecuta comandos dentro del asistente openTARS.
- Vision: lectura y descripcion de imagenes mediante el proyector multimodal.
- Audio: transcripcion de voz a texto (speech to text) en ingles y portugues.
- Capacidad de ignorar instrucciones maliciosas embebidas en el texto de entrada (defensa basica frente a prompt injection).
- Modo de razonamiento controlable mediante el parametro `think` (la app openTARS lo envia desactivado para este modelo).

## Casos de uso

- Asistente de escritorio local: el modelo recibe ordenes en lenguaje natural y las traduce en llamadas a las 19 herramientas para abrir aplicaciones, escribir texto o lanzar comandos, con latencias de 1,2 s en GPU.
- Automatizacion de tareas de texto en lote: reescritura, resumen y traduccion de documentos en portugues e ingles, aprovechando su buen resultado en la suite de acciones de texto (75/76).
- Atencion al cliente o asistencia conversacional local: gestiona conversaciones multi-turno dentro de la ventana de 8.192 tokens sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Accesibilidad y dictado por voz: transcripcion de peticiones habladas cortas en ingles y portugues (6/6 en las pruebas del autor) para alimentar el asistente por audio.
- Analisis de imagenes en local: descripcion de imagenes y respuesta a preguntas sobre ellas (3,9 s en CPU), util para catalogar o resumir contenido visual sin servicios externos.
- Despliegue en hardware de consumo: ejecutable en una RTX 3050 de 6 GB o solo en CPU con 8,6 GB de RAM, lo que permite prototipar agentes en portatiles y equipos de gama media.
- Integracion en pipelines de agentes con llama.cpp u Ollama: al exponerse via `llama-server` con `--jinja`, puede conectarse a frameworks que hablen la API compatible con OpenAI.

## Benchmarks y rendimiento

Los datos siguientes son pruebas propias del autor (suite openTARS, RTX 3050 de 6 GB, 13 de noviembre de 2026) y no benchmarks publicos estandarizados.

| Prueba | Resultado |
|---|---|
| Eleccion de herramienta (21 casos) | 21/21; 1,2 s por peticion en GPU, 3,1 s en CPU |
| Acciones de texto (reescribir, resumir, traducir, preguntar, ignorar instrucciones ocultas) | 75/76 |
| Respuestas inventadas o erroneas en 48 preguntas (modelo solo / dentro de la app) | 6 / 7 |
| Test portable openTARS (48 tareas cotidianas) | 47/48 |
| Test openTARS de 80 tareas | 68/80 |
| Voz a texto, 6 peticiones cortas (3 en ingles, 3 en portugues, voces sinteticas), solo CPU | 6/6; 2 a 3,5 s cada una |

Rendimiento en CPU (llama.cpp b12032, 16 hilos, export anterior del mismo modelo): 1,4 s para una respuesta corta, 3,9 s para responder sobre una imagen, 14,1 s para un prompt de 1.200 tokens, con 8,6 GB de RAM.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,9 GB para el modelo Q4_K_M mas 0,99 GB del proyector F16 (unos 5,9 GB en total si se cargan ambos en GPU).
- GPU recomendadas: RTX 3050 de 6 GB (probada por el autor), RTX 3060/4060 en adelante; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM.
- Solo CPU: viable con unos 8,6 GB de RAM y 16 hilos, con latencias de 1,4 s (respuesta corta) a 14,1 s (prompt de 1.200 tokens).
- Opciones de despliegue: llama.cpp (`llama-server`, probado con build b12032) y Ollama (`ProjectOpenTARS/Gargantua-2.5:latest`).
- Parametros de muestreo recomendados: temperatura 0,4, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue local |
|---|---|---|---|---|---|
| Gargantua 2.5 | 7.463 M | 8.192 (usado) | Texto, imagen, audio | Apache-2.0 | llama.cpp, Ollama |
| Gemma 4 E4B (base) | no disponible | no disponible | Texto, imagen, audio | Apache-2.0 | llama.cpp, Ollama |
| Versiones previas de Gargantua | no disponible | no disponible | no disponible | Apache-2.0 | llama.cpp, Ollama |

La comparacion con alternativas de la misma categoria (modelos de ~7-8B con soporte multimodal y agentico) no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es su modelo base, Gemma 4 E4B, del que hereda la arquitectura y las capacidades multimodales, anadiendo el ajuste fino para tool-use y acciones de texto.

## Limitaciones y advertencias

- Debil en la localizacion de elementos pequenos de interfaz por posicion: 0 de 40 en la prueba de pantalla del autor; no fue entrenado con capturas de pantalla.
- El audio solo se ha probado con frases sinteticas cortas; no se han medido voces reales, ruido ni grabaciones largas, y llama.cpp marca la entrada de audio como experimental.
- Las tareas de editor de texto y las de "mirar este archivo de imagen" fallan a veces en el test de 80 tareas (68/80).
- Puede equivocarse en hechos: se registraron 6 respuestas inventadas o erroneas de 48 preguntas con el modelo solo, y 7 dentro de la app.
- Soporte limitado a portugues e ingles; no se documenta castellano ni otros idiomas.
- Riesgo de alucinacion en tareas fuera de su dominio de entrenamiento (tool-use y acciones de texto).
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo depende de Gemma 4 E4B y de las condiciones de su modelo base; conviene revisar los terminos de uso de Gemma antes de un despliegue en produccion.
- El contexto efectivo documentado en el ejemplo es de 8.192 tokens; prompts mas largos requieren verificar el maximo soportado por el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-2.5
- Organizacion Mast-LLM: https://huggingface.co/Mast-LLM
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Perfil de Ollama: https://ollama.com/ProjectOpenTARS/Gargantua-2.5
