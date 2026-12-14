# Aikimi/Muse-Chime-0.8B-GGUF

## Resumen

Muse Chime 0.8B es un ajuste fino (finetune) del modelo Qwen3.5-0.8B de Alibaba, desarrollado por Aikimi y orientado exclusivamente al japones conversacional breve y al roleplay de personajes. El modelo parte de la arquitectura Qwen3.5 y se ha especializado mediante LoRA para producir respuestas cortas, coherentes con un personaje definido por el usuario y con un registro coloquial controlado. Se distribuye en formato GGUF con cuantizacion Q5_K_M de 553,9 MiB, pensado para ejecutarse en CPU sin GPU.

La propuesta de valor es concreta: el autor documenta que el ajuste mejora de forma medible el cumplimiento de instrucciones de personaje (de 34/48 a 48/48 en la suma de items de configuracion en 8 roles) y reduce la repeticion entre turnos (de 6/24 a 0/24 respuestas identicas adyacentes). Tambien mejora la respuesta corta en japones (de 5/60 a 26/60 en coincidencia exacta) y el rendimiento en JCommonsenseQA (de 63,7 % a 71,6 %), aunque empeora la correlacion MCC en la tarea de juicio gramatical JCoLA.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros, cuantizado a menos de 600 MiB, puede especializarse en una tarea conversacional estrecha y ejecutarse en CPU a 8-16,7 tokens por segundo, con licencia Apache 2.0 y pesos abiertos. No es un modelo de proposito general: es una pieza de rol y dialogo japones de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; el autor no detalla la variante interna) |
| Parametros totales | 0,8B (segun el nombre del modelo base Qwen3.5-0.8B; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (configuracion de referencia usada por el autor en las pruebas) |
| Tipos de cuantizacion | Q5_K_M (unico publicado en el repo); el autor menciona haber cuantizado tambien el modelo base a Q5_K_M para comparar |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia) y safetensors (adaptador LoRA en la carpeta `adapter`) |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. El autor no publica detalles sobre el numero de capas, dimensiones ocultas ni atencion (no se confirma si usa atencion lineal, decodificacion especulativa u otras innovaciones de la familia). El ajuste se realizo mediante LoRA, cuyo adaptador se distribuye en la carpeta `adapter` del repositorio, lo que permite reproducir o continuar el entrenamiento sobre el modelo base.

El entrenamiento se oriento a dos objetivos declarados: respuestas cortas en japones y conversacion de personaje. La model card describe evaluaciones propias sobre 8 y 12 roles con condiciones de system prompt y de primer turno de usuario, midiendo el cumplimiento de nombre, primera persona, profesion, apelativo al interlocutor, palabras clave y tono. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor advierte que los tests de conversacion y respuesta corta son de elaboracion propia, de tamano reducido, y que se usaron durante el desarrollo para ajustar el entrenamiento, por lo que no constituyen una evaluacion independiente.

## Capacidades

- Generacion de texto en japones con respuestas deliberadamente breves, adecuadas a dialogos de una o dos frases.
- Roleplay e interpretacion de personajes: mantiene nombre, primera persona, profesion, apelativo al interlocutor y tono definidos en el system prompt.
- Memoria conversacional a corto plazo: recuerda contrasenas o palabras clave fijadas en turnos previos (8/8 roles en la prueba del autor).
- Correccion de informacion: usa datos corregidos en turnos posteriores y descarta los obsoletos (8/8 roles en la prueba del autor).
- Respuesta corta en japones: lectura, particulas, gramatica, keigo, extraccion de informacion y comprension de textos breves.
- Modo de razonamiento desactivable: la model card recomienda `--reasoning off` y `enable_thinking: false` en llama.cpp.
- No se documentan capacidades de codigo, matematicas avanzadas, vision, audio, tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Personajes virtuales en japones para juegos o aplicaciones de chat: el modelo mantiene un personaje definido por system prompt con apelativos y tono consistentes, y produce respuestas de una frase adecuadas para interfaces conversacionales.
- NPC de videojuego con dialogo breve: al caber en 553,9 MiB y correr en CPU a 8-16,7 tokens por segundo, puede integrarse en un cliente de escritorio o en un servidor modesto sin GPU.
- Asistente de conversacion japonesa para practica de idioma: respuestas cortas y controlables en tono, utiles para simulaciones de dialogo guiado.
- Prototipado rapido de bots de rol en local: el adaptador LoRA permite reajustar el personaje sobre Qwen3.5-0.8B sin reentrenar desde cero.
- Evaluacion de tecnicas de prompting de personaje: el modelo sirve como banco de pruebas de bajo coste para medir cumplimiento de instrucciones en conversaciones multi-turno.
- Despliegue en entornos con restricciones de memoria: con un pico de RSS de unos 733 MiB en servidor, cabe en dispositivos embebidos o contenedores con limites estrictos de RAM.
- Generacion de dialogos de relleno para prototipos de novela visual o chatbot: la baja latencia en CPU permite iterar sobre guiones sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando Qwen3.5-0.8B (base) con Muse Chime, ambos en Q5_K_M, llama.cpp, CPU 1 hilo, contexto 2.048, temperatura 0 y semilla 42:

| Tarea | Qwen3.5-0.8B | Muse Chime |
|---|---:|---:|
| JCommonsenseQA (5 opciones, 1.119 preguntas) | 713/1.119 (63,7 %) | 801/1.119 (71,6 %) |
| JCoLA (juicio gramatical, 1.550 casos) | 363/1.550 (23,4 %) | 798/1.550 (51,5 %) |
| JCoLA in-domain (865 casos) | 160/865 (18,5 %) | 432/865 (49,9 %) |
| JCoLA out-of-domain (685 casos) | 203/685 (29,6 %) | 366/685 (53,4 %) |
| JCoLA MCC | 0,077 | 0,017 |
| Respuesta corta japonesa, coincidencia exacta (60) | 5/60 | 26/60 |
| Respuesta corta, lectura (12) | 0/12 | 0/12 |
| Respuesta corta, particulas y gramatica (12) | 0/12 | 8/12 |
| Respuesta corta, keigo y expresiones (12) | 0/12 | 4/12 |
| Respuesta corta, extraccion de informacion (12) | 2/12 | 7/12 |
| Respuesta corta, comprension de texto breve (12) | 3/12 | 7/12 |
| Lectura de kanji, coincidencia con diccionario (80) | 5/80 | 12/80 |
| Lectura de kanji, solo hiragana (80) | 26/80 | 80/80 |
| Conversacion de personaje, items de configuracion (48) | 34/48 | 48/48 |
| 4 turnos con 6 condiciones cumplidas (8 roles) | 1/8 | 8/8 |
| Apelativo correcto al interlocutor (8 roles) | 4/8 | 8/8 |
| Apelativo y "ryoukai" en la misma respuesta (8 roles) | 0/8 | 5/8 |
| Apelativo seguido solo de "ryoukai" y coletilla (8 roles) | 0/8 | 4/8 |
| Pregunta sobre el personaje respondida con la palabra indicada (8 roles) | 5/8 | 8/8 |
| Palabra clave previa recordada (8 roles) | 7/8 | 8/8 |
| Tono indicado presente (24 respuestas) | 6/24 | 21/24 |
| Respuestas adyacentes identicas (24; menos es mejor) | 6/24 | 0/24 |
| Apelativo y palabra indicada en 12 roles | 6/12 | 12/12 |
| Palabra de configuracion inicial en 8 roles con cambio de plan | 6/8 | 8/8 |
| Uso de informacion corregida sin la antigua (8 roles) | 4/8 | 8/8 |
| Marca de tono en 24 respuestas (8 roles) | 8/24 | 18/24 |

Rendimiento en CPU medido por el autor (Intel Xeon Platinum 8573C, Linux x86_64, sin GPU, contexto 2.048, concurrencia 1, batch 128, 64 tokens generados tras calentamiento):

| Hilos | Velocidad de generacion (mediana) | RSS maximo del servidor |
|---|---:|---:|
| 1 | 8,0 tokens/s | 732,8 MiB |
| 2 | 16,7 tokens/s | 733,7 MiB |

No se han publicado resultados en benchmarks estandar de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion de referencia; el modelo esta pensado para CPU. En GPU, el peso Q5_K_M ocupa 553,9 MiB, por lo que cabria en cualquier GPU consumer con al menos 1-2 GB libres, aunque no se han publicado mediciones en GPU.
- RAM: pico de RSS de aproximadamente 733 MiB con contexto 2.048 y batch 128 en servidor.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU.
- Cabe en GPU consumer: si, por tamano de pesos, pero sin datos de rendimiento publicados.
- Opciones de despliegue: llama.cpp (version b13171 verificada por el autor), con `llama-cli` y servidor compatible con endpoints; el tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI, aunque no se detalla.
- Latencia y throughput: 8,0 tokens/s con 1 hilo y 16,7 tokens/s con 2 hilos en el hardware indicado.
- Parametros de ejecucion recomendados por el autor: `-ngl 0 -t 1 -tb 1 -c 2048 --reasoning off --temp 0 --seed 42` y `enable_thinking: false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Muse Chime 0.8B | 0,8B | 2.048 (referencia) | Apache 2.0 | Roleplay y dialogo breve en japones | GGUF + LoRA en HF |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 (segun el modelo base) | Proposito general | Pesos en HF |
| Alternativas de roleplay japones de menos de 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible es con el modelo base Qwen3.5-0.8B, sobre el que Muse Chime mejora en cumplimiento de personaje, respuesta corta y JCommonsenseQA, y empeora en MCC de JCoLA. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo japones: no se documenta soporte de otros idiomas, y el entrenamiento se limita a `ja`.
- Lectura de kanji deficiente: 12/80 aciertos frente al diccionario SudachiDict-small; el modelo devuelve todo en hiragana (80/80) pero con lectura incorrecta en la mayoria de casos. No es fiable para tareas de lectura o furigana.
- Juicio gramatical no fiable: aunque la exactitud en JCoLA sube al 51,5 %, el MCC cae de 0,077 a 0,017 y el modelo tiende a etiquetar como "natural" (796 de 1.550), por debajo del 79,2 % que se obtendria respondiendo siempre "natural". El autor desaconseja explicitamente este uso.
- Alucinacion: no se documenta una evaluacion de veracidad; en tareas de conocimiento general solo se dispone de JCommonsenseQA con opciones limitadas a una letra.
- Tests de conversacion y respuesta corta de elaboracion propia y tamano reducido (8-12 roles, 60 preguntas), usados durante el desarrollo; pueden estar sesgados hacia el estilo del entrenamiento.
- Repeticion reducida pero no eliminada: el autor senala que el modelo puede confundir la configuracion del personaje o repetir expresiones.
- Contexto limitado a 2.048 tokens en la configuracion recomendada; no se documenta soporte de contextos mas largos.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni evaluaciones independientes; conviene validar el comportamiento en el dominio concreto antes de produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aikimi/Muse-Chime-0.8B-GGUF
- Descarga directa del GGUF Q5_K_M: https://huggingface.co/Aikimi/Muse-Chime-0.8B-GGUF/resolve/main/Muse-Chime-0.8B-Q5_K_M.gguf
- Adaptador LoRA: https://huggingface.co/Aikimi/Muse-Chime-0.8B-GGUF/tree/main/adapter
- Sumas SHA-256: https://huggingface.co/Aikimi/Muse-Chime-0.8B-GGUF/blob/main/SHA256SUMS
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- JGLUE / JCommonsenseQA v1.3: https://github.com/yahoojapan/JGLUE/tree/6f071c09316baae89c3d083a90985b4b1cb9968c/datasets/jcommonsenseqa-v1.3
- JCoLA v1.0: https://github.com/osekilab/JCoLA/tree/main/data/jcola-v1.0
- Paper de JCommonsenseQA (Kurihara et al., 2022): https://aclanthology.org/2022.lrec-1.317/
- Paper de JCoLA (Someya et al., 2024): https://aclanthology.org/2024.lrec-main.828/
- SudachiDict-small 20250515: https://pypi.org/project/SudachiDict-small/20250515/
