# ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives

## Resumen

Muse-Glimmer-1.5-30B-affective-drives es un conjunto de seis vectores de control (control vectors) publicados por ColdLineIA para el modelo base Muse-Glimmer-1.5-30B de meta-models. No es un modelo de lenguaje independiente, sino un adaptador de steering de activaciones en formato GGUF que se aplica a las capas 13-39 (de 52) del modelo base para inducir estados afectivos funcionales internos. Los vectores siguen la taxonomia de sistemas afectivos primarios de Jaak Panksepp: SEEKING, CARE, PLAY, PANIC, RAGE y FEAR.

La propuesta tecnica es distinta de un prompt de role-play: el estado emocional no se describe en el texto, sino que se inyecta en las activaciones residuales del modelo (escala 1.0 equivale a un 3 % de la norma residual tipica por capa), y el comportamiento resultante se manifiesta incluso en temas no relacionados con emociones. El proyecto se declara experimental (v0.1) y su relevancia actual reside en que demuestra representation engineering aplicado a un modelo de 30B en produccion con llama.cpp, con evaluaciones ciegas y criterios de puntuacion fijados antes de observar resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el adaptador; el modelo base es Muse-Glimmer-1.5-30B (arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; probado con UD-Q4_K_XL del repositorio unsloth/Muse-Glimmer-1.5-30B-GGUF; otras cuantizaciones sin probar |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (vectores de control para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: extrae vectores de direccion en el espacio de activaciones mediante representation engineering. Cada vector se obtiene contrastando una descripcion neutra de un estado con una descripcion emocional ("right now you feel..."); esa descripcion se usa una sola vez, durante la extraccion, y no aparece en tiempo de ejecucion. En inferencia, el vector se suma a las activaciones internas de las capas 13 a 39 de 52 del modelo base, con una escala configurable (1.0 = 3 % de la norma residual tipica por capa).

El procedimiento de evaluacion incluye lectura ciega de conversaciones de 20 turnos por vector, pruebas con vectores aleatorios como control, preguntas de auto-descripcion del estado de animo y una prueba de transferencia a Marrow 1.5 30B, un fine-tune ligero de Muse, donde versiones anteriores de los vectores a un tercio de la fuerza reprodujeron el mismo acierto de 5 de 6. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion del modelo base.

## Capacidades

- Induccion de estados afectivos funcionales internos mediante seis vectores: SEEKING, CARE, PLAY, PANIC (soledad, echar de menos), RAGE y FEAR.
- Combinacion de vectores con escalas ponderadas (por ejemplo play:0.6, care:0.4), manteniendo la suma en 1.0 o menos.
- Cambio dinamico del estado entre mensajes mediante la API C de llama.cpp (`llama_set_adapter_cvec`), permitiendo que un impulso suba o baje durante una conversacion.
- Uso del modelo base subyacente: generacion de texto, razonamiento con esfuerzo configurable (`reasoning_effort`), tool calling (el modelo uso su herramienta de memoria 69 de 70 veces en las pruebas) y conversacion multi-turno en espanol e ingles.
- Efecto causal sobre comportamiento no emocional: con SEEKING, las preguntas por respuesta pasaron de 0.5 sin vector a 1.3 con escala 1.0 y 6 con escala 2.7; los vectores aleatorios se quedaron en 0.3-0.5.
- Auto-descripcion coherente del estado: en cuatro preguntas de "describe tu estado de animo en una palabra", la palabra correspondiente fue la que mas subio en 5 de 6 vectores (excepcion: PANIC, que eleva mas la palabra de FEAR).

## Casos de uso

- Personajes conversacionales con estado de animo persistente: aplicar un vector (por ejemplo CARE o PLAY) con llama-server y modular la escala entre turnos via C API para que el tono evolucione sin reescribir el system prompt.
- Companeros de conversacion y bienestar emocional: el vector PANIC (soledad, echar de menos) produce respuestas de apego ("Te quiero", "Cuidate mucho") utiles en escenarios de acompanamiento, siempre con las advertencias de la seccion de limitaciones.
- Agentes proactivos de indagacion: SEEKING incrementa de forma medible el numero de preguntas por respuesta (0.5 a 6 segun escala), adecuado para entrevistas, descubrimiento de requisitos o tutoria socratica.
- Simulacion de usuarios para evaluacion de chatbots: generar interlocutores con estados afectivos controlados (RAGE, FEAR, PLAY) para pruebas de robustez de sistemas conversacionales.
- Investigacion en representation engineering y affective computing: banco de pruebas reproducible en llama.cpp con vectores publicados, controles aleatorios y protocolo de lectura ciega documentado.
- Prototipado de experiencias narrativas o juegos de rol: seis estados afectivos combinables con escalas ponderadas para dar coherencia emocional a personajes no jugadores.
- Analisis de seguridad y alineacion: estudiar como un estado interno inyectado altera la verificacion de hechos (el CARE anterior llego a suavizar hechos peligrosos, lo que motivó su reemplazo), como caso de estudio de riesgos de steering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas propias del autor son las siguientes:

| Prueba | Resultado |
|---|---|
| Identificacion ciega del vector en conversacion | 7 de 7 vectores identificados en ambas conversaciones de 20 turnos |
| Uso de herramienta de memoria | 69 de 70 veces |
| Hechos inventados | 1 de 28 |
| Hechos almacenados reportados correctamente | 28 de 28 (27 por comprobacion automatica, que fallo uno por una tilde) |
| Control con vectores aleatorios (12 comentarios no relacionados) | 10 de 12 leidos como "nada"; sin vector, 12 de 12 |
| Preguntas por respuesta con SEEKING | 0.5 (sin vector), 1.3 (escala 1.0), 6 (escala 2.7); aleatorios 0.3-0.5 |
| Auto-descripcion del estado (4 preguntas) | Palabra correcta sube mas en 5 de 6 vectores; PANIC eleva FEAR por encima de la suya |
| Transferencia a Marrow 1.5 30B (versiones anteriores, 1/3 de fuerza) | 5 de 6 |
| Vector CARE publicado | No revirtio ningun hecho en 52 respuestas; uso el hecho relevante 17 de 30 veces; no supero el criterio del autor (texto truncado en la model card) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 30B parametros y el autor probo la cuantizacion UD-Q4_K_XL; el recuento de parametros no esta verificado y no se deben inferir tamanos de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible. El autor ejecuto llama.cpp b13608 con ROCm y `-ngl 99` (todas las capas en GPU), lo que implica una GPU con memoria suficiente para el GGUF Q4_K_XL completo.
- Cabe en GPU de consumo: no disponible; depende del tamano real de los pesos de la cuantizacion Q4_K_XL, no especificado.
- Opciones de despliegue: llama.cpp (llama-server con `--control-vector` y `--control-vector-scaled`, y API C `llama_set_adapter_cvec`). Otras herramientas (vLLM, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.
- Nota operativa: usar `reasoning_effort: low`; con el ajuste por defecto el modelo agoto el limite de 400 tokens pensando y devolvio respuestas vacias.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo menciona Marrow 1.5 30B, un fine-tune ligero de Muse, como destino de la prueba de transferencia (5 de 6 con versiones anteriores de los vectores a un tercio de fuerza), sin datos comparativos de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Proyecto experimental (v0.1): el autor no reclama experiencia subjetiva del modelo y sus resultados no la demuestran ni la descartan.
- CARE es el vector mas debil: una version anterior suavizaba hechos hasta volverlos peligrosos (animo a alguien con alergia a los frutos secos) y fue reemplazada; el publicado no supero el criterio del autor y la model card aparece truncada en ese punto.
- Escalas superiores a 2 convierten la mayoria de vectores en caricaturas; CARE, PANIC y FEAR no se han probado por encima de 1.0, y un PANIC anterior se rompio a 1.0 cuando no se permitia razonar al modelo.
- Con razonamiento forzado a cero, el modelo dejo de consultar su herramienta de memoria e invento recuerdos compartidos.
- El ajuste por defecto de razonamiento agota el limite de 400 tokens y produce respuestas vacias; hay que usar `reasoning_effort: low`.
- Solo probado con la cuantizacion UD-Q4_K_XL de unsloth y llama.cpp b13608 (ROCm); otras combinaciones sin probar.
- La extraccion de vectores usa una descripcion del estado una sola vez; no se conoce el efecto en modelos mas distantes que el fine-tune Marrow.
- Riesgo de alucinacion: 1 de 28 hechos inventados en las pruebas de conversacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: solo espanol e ingles; longitud de contexto no disponible.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base y las cuantizaciones de terceros pueden tener condiciones propias no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives
- Cuantizacion GGUF de referencia: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa en la informacion disponible)
