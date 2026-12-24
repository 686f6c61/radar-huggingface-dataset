# AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA

## Resumen

Muse Glimmer 1.5 30B Hermes Agent LoRA es un adaptador LoRA de 58,8 MB desarrollado por AtomicChat sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo de 30.000 millones de parametros de Meta. El adaptador esta especializado en tareas de manejo de archivos y programacion dentro del agente Hermes Agent de Nous Research, con enfasis en tool calling y razonamiento multi-paso.

El problema que resuelve es la reduccion de pasos y consumo de tokens en sesiones de agente: en las pruebas publicadas por el autor, el adaptador reduce el numero de llamadas a herramientas (22 frente a 34 del modelo base en seis tareas) y el uso de tokens de salida (1.560 frente a 3.687 en la tirada inicial; 905 frente a 1.683 en tres repeticiones con instruccion de Python). El adaptador se distribuye en formato PEFT (safetensors) y tambien convertido a GGUF para su uso con llama.cpp, y su licencia es Apache 2.0.

Es relevante ahora porque muestra una via de bajo coste (un adaptador de menos de 60 MB) para especializar un modelo de 30B en flujos de agente sin reentrenar el modelo completo, y porque la evaluacion publicada es transparente sobre sus limitaciones: el adaptador no supera al base en tasa de exito en la prueba inicial (3/6 cada uno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base Muse-Glimmer-1.5-30B; arquitectura interna del base no disponible |
| Parametros totales | Adaptador de 58,8 MB en disco; numero de parametros entrenados no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se distribuye el adaptador en GGUF) y safetensors en precision del adaptador; cuantizaciones del modelo base disponibles externamente (GSQ-RCO 7950M, entre otras) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA.gguf) |

Notas adicionales de la ficha de modelo: libreria `peft`, pipeline `text-generation`, revision del modelo base `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, tamano del repositorio 0,2 GB, descargas y likes registrados en el momento de la consulta: 0.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se carga sobre el checkpoint base meta-models/Muse-Glimmer-1.5-30B (relacion `adapter`) y funciona como capa adicional de especializacion para el agente Hermes Agent. El adaptador se puede usar de dos formas: con las pesas PEFT y Transformers junto al checkpoint BF16 de Meta, o como GGUF combinado con una compilacion de llama.cpp que soporte Muse Glimmer 1.5 y LoRA.

En cuanto a los datos de entrenamiento, la model card cita como dataset del repositorio google-research-datasets/mbpp (benchmark de programacion Python). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO. La model card describe la existencia de un "prototipo interno" comparado en las evaluaciones, y menciona un conjunto de evaluacion propio de 250 tareas, del que se uso una porcion reservada (held-out) para dos de las seis tareas de la prueba inicial. No se documenta ninguna innovacion arquitectonica propia: la innovacion es de aplicacion (adaptador ligero para un agente concreto).

## Capacidades

- Generacion de texto en ingles y ruso.
- Tool calling y function calling, orientado a herramientas de manejo de archivos y ejecucion de codigo en Hermes Agent.
- Razonamiento multi-paso en sesiones de agente: busqueda en directorios, lectura de ficheros de entrada, calculo y escritura de resultados.
- Tareas de programacion Python, con dataset MBPP citado en la ficha.
- Ejecucion de Python como herramienta dentro del bucle del agente (documentado en las pruebas de calificacion de calendario, movimientos de stock y orden de dependencias).
- Capacidad de comprobar su propia salida leyendo el resultado, aunque la model card advierte de un fallo recurrente: relee su respuesta sin recalcularla desde las entradas.
- Capacidades de vision, audio o modo de pensamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentic coding en local: cargar el adaptador junto al modelo base en llama.cpp para tareas de inspeccion de repositorio, edicion de ficheros y ejecucion de scripts. El adaptador reduce llamadas a herramientas (22 frente a 34 en la prueba del autor) y tokens de salida, lo que abarata sesiones iterativas.
- Automatizacion de calculos sobre ficheros de entrada: las pruebas publicadas cubren suma minima de ventana sobre series de stock y solapamiento de intervalos de calendario. Es adecuado porque el adaptador dirige el agente directamente a los ficheros nombrados en lugar de explorar el directorio.
- Orquestacion de dependencias y ordenacion topologica: la tarea de "dependency ordering" paso con el adaptador usando 369 tokens de salida frente a 536 del base.
- Integracion en pipelines de verificacion: el adaptador se ha evaluado con un verificador externo que comprueba resultado JSON, entradas no objetivo sin modificar y finalizacion normal en menos de 365 segundos, lo que encaja con flujos CI validados por script.
- Despliegue en hardware de consumo: al usar un GGUF de calificacion baja (el ejemplo de la ficha es un GSQ-RCO 7950M, unos 7,95 GB) y un adaptador de 58,8 MB, el conjunto puede ejecutarse en un Mac o en GPU con VRAM limitada, como reporta el autor en sus pruebas.
- Adaptacion rapida de un agente existente: cargar y descargar adaptadores LoRA en tiempo de ejecucion con llama.cpp permite cambiar el comportamiento del agente (por ejemplo, modo Hermes frente a modelo base) sin duplicar el modelo de 30B en disco.
- Generacion de codigo asistida en entornos aislados: el uso de Python para calcular y comprobar resultados reduce el riesgo de respuestas no verificadas en tareas numericas, siempre que la instruccion del sistema lo exija.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluacion propia sobre seis tareas, una ejecucion por configuracion, mismo GGUF base, mismos mensajes iniciales, mismas definiciones de herramientas y misma semilla; adaptador a escala 1):

| Metrica (6 tareas) | Base | Prototipo interno | Hermes LoRA |
|---|---:|---:|---:|
| Sesiones completadas con exito | 3/6 | 4/6 | 3/6 |
| Ficheros correctos (incluye timeouts) | 3/6 | 5/6 | 3/6 |
| Timeouts | 1 | 2 | 0 |
| Llamadas a herramientas | 34 | 29 | 22 |
| Tokens de salida en todos los intentos | 3.687 | 2.753 | 1.560 |

Repeticiones con instruccion comun de calcular en Python (tres tareas seleccionadas tras revisar las trazas iniciales):

| Tarea | Tokens de salida base | Tokens de salida Hermes LoRA | Resultado |
|---|---:|---:|---|
| Solapamiento de calendario | 543 | 259 | Ambos aprueban |
| Movimientos de stock | 604 | 277 | Ambos aprueban |
| Orden de dependencias | 536 | 369 | Ambos aprueban |
| Total | 1.683 | 905 | 3/3 cada uno |

El autor aplica un 46,2% de reduccion de tokens de salida, matizada explicitamente a esas tres repeticiones. Aviso importante del propio autor: una sola semilla, tres tareas seleccionadas a posteriori, y el adaptador no se ha probado sobre el conjunto completo de 250 tareas; los totales no establecen una ventaja general en tasa de exito ni en uso de tokens.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador no anade requisitos propios apreciables: 58,8 MB en disco y una carga LoRA sobre el modelo base.
- El requisito real lo marca el modelo base de 30B. La model card menciona un checkpoint BF16 de Meta (aproximadamente 60 GB en pesos, calculo orientativo, no verificado en la informacion) y un GGUF de 7,95 GB en calificacion GSQ-RCO 7950M IQ2_XXS_S.
- Con el GGUF citado, el autor ejecuto las pruebas en un Mac, lo que indica viabilidad en hardware de consumo con memoria unificada suficiente.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el checkpoint BF16 serian necesarias GPU de clase A100/H100 de 80 GB o repartir el modelo entre varias; el GGUF de 7,95 GB es apto para tarjetas de 8-12 GB de VRAM, si bien esto es una estimacion y no un dato del autor.
- Opciones de despliegue documentadas: llama.cpp (con soporte de Muse Glimmer 1.5 y LoRA) y Transformers con PEFT.
- Throughput y latencia: no disponibles. La evaluacion imponia un limite de 365 segundos por sesion y se reporta un timeout en el base frente a ninguno con el adaptador, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la evaluacion del autor (6 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | 3/6 exitos, 3.687 tokens de salida | No disponible en la informacion (la del adaptador es Apache 2.0) | Hugging Face (meta-models), GGUF de AtomicChat |
| Prototipo interno de AtomicChat | Adaptador LoRA sobre el mismo base | No disponible | 4/6 exitos, 2.753 tokens, 2 timeouts | No disponible | No publicado |
| Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA (este) | Adaptador de 58,8 MB sobre 30B | No disponible | 3/6 exitos, 1.560 tokens, 0 timeouts | Apache 2.0 | Hugging Face (PEFT y GGUF) |

Otras alternativas de la misma categoria (adaptadores LoRA de tool calling sobre modelos de 30B) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El adaptador no mejora la tasa de exito inicial frente al base (3/6 en ambos); su ventaja observada esta en menos llamadas a herramientas (22 frente a 34) y menos tokens de salida (1.560 frente a 3.687).
- La comparativa de tokens se hizo sobre tres tareas seleccionadas tras revisar las trazas iniciales, con una sola semilla y sin evaluar el conjunto completo de 250 tareas; no debe tomarse como una ventaja general.
- Fallo recurrente documentado: el agente relee su propia salida sin recalcular desde las entradas. En las tres ejecuciones fallidas con el adaptador repitio el mismo patron y omitio el intervalo [35, 40] en la tarea de calendario.
- Sensibilidad al formato de salida: en un caso el adaptador escribio {"answer": 13} donde el verificador esperaba 13; el autor mantuvo la puntuacion original y recomienda definir el tipo JSON esperado.
- Cobertura linguistica limitada a ingles y ruso; sin documentacion para castellano.
- Dependencia estricta del modelo base: el adaptador no funciona solo y requiere llama.cpp con soporte de Muse Glimmer 1.5 o el checkpoint BF16 de Meta en Transformers.
- La model card esta truncada en la informacion disponible (el ejemplo de ejecucion con llama.cpp no aparece completo), lo que puede ocultar requisitos de version o de chat template.
- Licencia Apache 2.0 en el adaptador, pero la licencia del modelo base no consta en la informacion proporcionada y debe verificarse antes de uso comercial.
- Escaso uso comunitario en la fecha de consulta (0 descargas, 0 likes) y publicacion reciente (24 de diciembre de 2026); no hay validacion independiente.
- El tamano del repositorio (0,2 GB) es sensiblemente mayor que los 58,8 MB del adaptador, por lo que conviene revisar los ficheros realmente necesarios al descargar.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- GGUF base usado en las pruebas: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/blob/3ec0864baaf8e239f13e7801732d3edd099e5726/Muse-Glimmer-1.5-30B-GSQ-RCO-7950M-IQ2_XXS_S.gguf
- Arbol de ficheros GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/tree/3ec0864baaf8e239f13e7801732d3edd099e5726
- Perfil de AtomicChat en Hugging Face: https://huggingface.co/AtomicChat
- Modelos de AtomicChat: https://huggingface.co/AtomicChat/models
- Repositorio de Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- Proyecto Atomic Chat (GitHub): https://github.com/AtomicBot-ai/Atomic-Chat
- Web de Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_hermes_agent_lora&utm_content=btn_atomic
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de Atomic Chat en X: https://x.com/atomic_chat_hq
- Dataset MBPP citado: https://huggingface.co/datasets/google-research-datasets/mbpp
