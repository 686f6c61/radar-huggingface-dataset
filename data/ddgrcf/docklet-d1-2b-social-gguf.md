# DDGRCF/Docklet-d1-2B-Social-GGUF

## Resumen

Docklet-d1-2B-Social es un ajuste fino en GGUF del modelo LiquidAI/d1-2B, desarrollado por el usuario DDGRCF, diseñado para seleccionar acciones de companero en la aplicacion Android Docklet. No genera respuestas de chat: resuelve dos tareas de seleccion multiple (intencion y expresion) a partir de las ultimas ocho intervenciones visibles de una conversacion, incluyendo la orientacion hacia un objetivo y la magnitud de la expresion.

El modelo deriva de una continuacion de entrenamiento con LoRA sobre el tronco de texto de d1-2B, con 3.380 vistas sinteticas (838 de chat individual y 2.542 de chat grupal) y 6.760 etiquetas de supervisión. La inferencia se ejecuta en llama.cpp con el mecanismo d1 System One, requiere ctx de 1.024 tokens y funciona con un único archivo de 1,18 GB sin adaptadores adicionales.

Es relevante porque ilustra un uso restringido y eficiente de un modelo de 1,7.000 millones de parametros para toma de decisiones discretas en dispositivos, con una licencia lfm1.0 y soporte exclusivo para chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base LiquidAI/d1-2B, mecanismo System One de d1) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens por pregunta (incluye plantilla y opciones); máximo 8 mensajes visibles |
| Tipos de cuantizacion | Q4_K_M base, con las 22 matrices de la LoRA fusionada en FP16 |
| Idiomas soportados | zh |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (llama.cpp b13718+, sin mmproj) |

## Arquitectura y entrenamiento

El tronco es LiquidAI/d1-2B, un transformer de aproximadamente 1,7.000 millones de parametros sobre el que se ha aplicado un LoRA rank 8 con alpha 16 en las matrices Q y V de las 11 capas de atencion. La salida se empaqueta en un único GGUF Q4_K_M en el que las 22 matrices fusionadas se conservan en FP16 y el resto mantiene la precision del modelo base. El modelo utiliza el protocolo System One de d1, que permite plantear preguntas de opcion multiple por el endpoint `/v1/systemone` de llama-server.

El ajuste se realizo con Unsloth a partir de la LoRA Docklet Daily; se entrenaron 3.380 vistas sinteticas (838 individuales y 2.542 grupales) con dos preguntas de seleccion unica por vista, totalizando 6.760 ejemplos supervisados. No se emplearon chats reales. Los metadatos de las preguntas (`intent` con 24 opciones incluyendo `quiet`; `expression` con 13 opciones incluyendo `none` y combinaciones de `user`, `self`, `peer1`, `peer2` con `soft`, `normal`, `strong`) se incrustan en el GGUF y se leen con `gguf==0.19.0`.

## Capacidades

- Seleccion de intencion en 24 categorias (incluyendo la opcion de silencio `quiet`).
- Seleccion de expresion en 13 opciones, con direccion (`user`, `self`, `peer1`, `peer2`) y magnitud (`soft`, `normal`, `strong`), o `none`.
- Soporte de chat individual (`scene: direct`) y grupal (`scene: group`) con hasta dos companeros en `peers`.
- Manejo de audiencia explícita (`audience` con nombres de herramientas) y puntos de vista por agente.
- Ventana de contexto de 1.024 tokens por pregunta; recorte de los mensajes más antiguos cuando se excede.
- Inferencia offline con llama.cpp (b13718 o superior) y JNI en Android.
- Capacidad multilingüe limitada: únicamente chino.
- No realiza generacion de texto libre, ejecucion de instrucciones ni procesamiento de imagenes.

## Casos de uso

- Aplicaciones de companero virtual en Android: el modelo selecciona la accion y la direccion del personaje en funcion de las ultimas intervenciones, permitiendo animaciones reactivas sin generacion de texto.
- Chat grupal con varios agentes: cada agente mantiene su propia vista y el modelo determina hacia que miembro dirigir la reaccion y con que intensidad.
- Asistentes con moderacion de silencio: la opcion `quiet` permite decidir cuando no intervenir, reduciendo turnos innecesarios.
- Sistemas embebidos con recursos limitados: el GGUF de 1,18 GB se ejecuta en CPU (por ejemplo `-ngl 0`, 4 hilos) en servidor local o via JNI en un movil.
- Investigacion sobre politicas discretas: el formato de pregunta y opciones fijas facilita evaluar modelos de toma de decisiones sin generacion libre.
- Integración en pipelines React/Tauri/Electron mediante `llama-server` local en `127.0.0.1:8080` con el endpoint `/v1/systemone`.
- Evaluacion comparativa de entrenamiento sintetico: el modelo documenta tasas de acierto sobre conjuntos sinteticos y permite reproducir el mismo protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos propios del autor sobre muestras sinteticas, ejecutadas con el mismo GGUF, son:

| Prueba sintetica | llama-server independiente | JNI Android (CPU de escritorio) |
|---|---:|---:|
| Intencion diaria | 93/105 | 92/105 |
| Intencion diaria correcta y ejecutable | 82/105 | 80/105 |
| Intencion multijugador | 156/212 | 155/212 |
| Intencion multijugador correcta y ejecutable | 137/212 | 137/212 |
| Multijugador: intencion, objetivo y magnitud correctos | 89/212 | 89/212 |
| Objetivo correcto cuando debe apuntar a un companero | 23/64 | 21/64 |

El modelo Daily previo acerto 96/105 en la misma tanda diaria. El autor advierte que estas cifras corresponden a selecciones brutas sobre datos sinteticos y no midieron velocidad ni memoria en dispositivo real.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el archivo GGUF ocupa 1,18 GB y cabe íntegramente en RAM o VRAM de un entorno básico.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM si se descargan todas las capas; el ejemplo oficial usa `-ngl 0` (inferencia en CPU).
- Cabe en GPU de consumo bajo como GTX 1050 Ti, RTX 3050 o integradas con memoria compartida suficiente, siempre que se ejecute llama.cpp compatible.
- Opciones de despliegue: llama.cpp b13718 con soporte d1 System One (`llama-server --offline -m ... --no-mmproj -c 1024 -b 1024 -ub 1024 -np 1 -ngl 0 -t 4`); Android mediante el JNI propio de Docklet; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y rendimiento: no disponibles (no hay mediciones en dispositivo real). La ventana de contexto y el presupuesto de una pregunta son 1.024 tokens, lo que limita el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---|---|---|
| Docklet-d1-2B-Social | 1,73 B | 1.024 tokens | lfm1.0 | zh | GGUF en HF |
| LiquidAI/d1-2B | 1,73 B | no disponible | lfm1.0 | no disponible | HF |
| LiquidAI/d1-2B-GGUF | 1,73 B | no disponible | lfm1.0 | no disponible | GGUF Q4_K_M en HF |
| Docklet-d1-2B-Daily-LoRA | 1,73 B | no disponible | lfm1.0 (heredada) | zh | LoRA publicada en HF |

La alternativa más directa es el propio tronco d1-2B, que ofrece generacion de texto sin el ajuste de seleccion; el modelo Social restringe el uso a preguntas de opcion multiple y reduce el espacio de salida a decisiones disponibles.

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con datos sinteticos en chino; no hay garantia de generalizacion a conversaciones reales ni a otros idiomas.
- Alucinacion/errores logicos: el autor reporta que el modelo puede elegir un objetivo vacio en la segunda pregunta tras haber seleccionado accion en la primera, o apuntar al companero equivocado al cambiar de posicion.
- Rendimiento limitado: 23/64 aciertos al señalar companero correcto en pruebas multijugador, lejos de ser fiable en chat grupal.
- Contexto mínimo: 1.024 tokens por pregunta y maximo 8 mensajes visibles; las respuestas mas alla de ese limite se descartan.
- Licencia: LFM Open License v1.0, con posibles restricciones para uso comercial derivadas del modelo base LiquidAI; revisar el enlace de la licencia antes de distribuir.
- Compatibilidad: requiere llama.cpp b13718 o superior con soporte d1 System One; versiones anteriores no leen la decision completa.
- No genera respuestas de chat ni ejecuta instrucciones; se limita a seleccionar opciones.
- No hay mediciones de velocidad ni de memoria en telefono real, por lo que el rendimiento en produccion es incierto.
- Los pesos se sirven como un unico GGUF Q4_K_M con LoRA fusionada; añadir adaptadores adicionales no está soportado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/DDGRCF/Docklet-d1-2B-Social-GGUF
- GGUF directo: https://huggingface.co/DDGRCF/Docklet-d1-2B-Social-GGUF/resolve/main/Docklet-d1-2B-Social.gguf
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Base GGUF Q4_K_M: https://huggingface.co/LiquidAI/d1-2B-GGUF/tree/929bede74eacc1f46df9785207e979717818c639
- LoRA Daily: https://huggingface.co/DDGRCF/Docklet-d1-2B-Daily-LoRA
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-2B-GGUF/blob/929bede74eacc1f46df9785207e979717818c639/LICENSE
- llama.cpp b13718: https://github.com/ggml-org/llama.cpp/releases/tag/b13718
