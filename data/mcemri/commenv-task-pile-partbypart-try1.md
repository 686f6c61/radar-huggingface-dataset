# mcemri/commenv-task-pile-partbypart-try1

## Resumen

`mcemri/commenv-task-pile-partbypart-try1` es un checkpoint de investigación derivado de Qwen/Qwen3-4B, afinado mediante aprendizaje por refuerzo (GRPO) para una tarea concreta de lectura partida de un montón de 108 párrafos de Wikipedia (pila de HotpotQA y MuSiQue) repartida en seis llamadas de 36 párrafos cada una, con notas intermedias de hasta 96 tokens. El autor lo publica explícitamente como registro de un intento con un fallo en la configuración de entrenamiento, no como producto utilizable.

El fallo consiste en que la recompensa, asignada a la última llamada, se propagó a las llamadas anteriores solo sobre los primeros L tokens de cada una (siendo L la longitud de la respuesta final, unos 10 tokens), de modo que solo alrededor del 7 % de los tokens de las llamadas de redacción de notas recibió entrenamiento. En la evaluación sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue), el modelo no supera al Qwen3-4B sin entrenar en la configuración para la que fue entrenado (40,2 % frente a 41,4 % de respuestas correctas en seis llamadas) y rinde entre 7 y 12 puntos por debajo en modo de una sola llamada.

Es relevante ahora como control negativo y referencia metodológica en investigación de sistemas multiagente con comunicación: el autor publica también la ejecución corregida y el experimento de equipo de tres copias del modelo, con código y conversaciones puntuadas en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3-4B) |
| Parametros totales | no disponible (modelo base Qwen3-4B; el repo declara 8,8 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por llamada (límite declarado en el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) en `export/global_step_30/policy`; checkpoint del entrenador en `ckpt/global_step_30` (22,5 GB, pesos y estado del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se somete a un ajuste fino con aprendizaje por refuerzo mediante GRPO durante 30 pasos, con 32 preguntas y 8 muestreos por paso, y recompensa únicamente sobre la respuesta final. La tarea de entrenamiento presenta una pregunta de HotpotQA o MuSiQue junto a una pila de 108 párrafos de Wikipedia, de los cuales solo dos a cuatro son necesarios para responder; la pila excede los 8.192 tokens de contexto, por lo que se divide en seis llamadas de 36 párrafos cada una, mostrando cada tercio dos veces, con notas propias de hasta 96 tokens entre llamadas y una última llamada de respuesta.

La innovación metodológica del experimento es precisamente el esquema de lectura partida con memoria escrita por el propio agente, pero la ejecución contiene el fallo descrito: la recompensa terminal se aplicó a las llamadas previas solo sobre los primeros L tokens, con L igual a la longitud de la respuesta final (unos 10 tokens), frente a los aproximadamente 180 tokens de una llamada de notas. Medido con `commenv/calib/chain_cover.py` sobre los episodios registrados, solo el 7 % de los tokens de las llamadas de notas fue entrenado, mientras que la llamada de respuesta sí recibió entrenamiento completo.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas sobre documentos largos, en el formato específico de seis llamadas con notas intermedias.
- Escritura de notas intermedias breves (hasta 96 tokens) entre llamadas para mantener estado a lo largo de la lectura partida.
- Razonamiento multi-paso limitado al esquema de lectura por partes; no hay evidencia de mejora en razonamiento general.
- Respuestas cortas: el modelo aprendió a responder en unos 10 tokens, frente a los 70-140 tokens del modelo sin entrenar en la llamada de respuesta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Control negativo en investigación de RL para agentes: el checkpoint sirve para reproducir y auditar el efecto de una recompensa mal propagada en cadenas de llamadas, comparando directamente contra Qwen/Qwen3-4B sin entrenar y contra la ejecución corregida.
- Estudio de asignación de crédito en cadenas largas: permite medir cuánto se degrada el rendimiento cuando solo una fracción mínima de los tokens intermedios recibe gradiente, con métricas publicadas sobre 800 preguntas.
- Evaluación de sistemas multiagente con comunicación: el autor lo usa como control frente al experimento de equipo de tres copias del modelo sobre las mismas pilas (34,1 % de acierto el equipo frente a 40,2 % este agente en seis llamadas).
- Análisis de coste y presupuesto de tokens: el modelo consume 6 llamadas y unos 33.000 tokens por pregunta, frente a las 12 llamadas y 82.000 tokens del equipo, lo que permite estudiar compromisos entre precisión y coste.
- Docencia y divulgación sobre GRPO y fallos de diseño de recompensas: el caso documenta de forma cuantificada cómo un error en la ventana de aplicación de la recompensa produce un modelo que responde de forma telegráfica y pierde rendimiento en modo de una sola llamada.
- Reanudación de entrenamiento experimental: el repositorio incluye el checkpoint completo del entrenador (pesos y estado del optimizador, 22,5 GB) para continuar el ajuste o corregir la configuración de recompensa.
- Reproducción de experimentos de QA sobre HotpotQA y MuSiQue: el código y las conversaciones puntuadas están publicados, lo que permite reutilizar el protocolo de evaluación con 800 preguntas reservadas.

## Benchmarks y rendimiento

Evaluación sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue), porcentaje de respuestas correctas, con intervalo de confianza del 95 % obtenido remuestreando las 800 preguntas 10.000 veces:

| Modo de uso | Sin entrenar | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|
| Un agente, por partes, 6 llamadas (configuración de entrenamiento) | 41,4 % | 40,2 % | -1,1 puntos (-4,2 a 2,1) |
| Un agente, por partes, 3 llamadas | 35,5 % | 33,1 % | -2,4 puntos (-5,2 a 0,4) |
| Un agente, una llamada, la pila completa | 43,0 % | 31,1 % | -11,9 puntos (-15,1 a -8,6) |
| Un agente, una llamada, solo la parte que cabe | 30,1 % | 23,3 % | -6,9 puntos (-9,8 a -4,2) |
| Equipo de tres agentes | 29,6 % | 30,3 % | +0,7 puntos (-1,8 a 3,2) |

Datos adicionales: el equipo entrenado sobre estas pilas (media de dos semillas) acierta el 34,1 %, 6,2 puntos por debajo de este agente en seis llamadas (IC 95 % de 3,5 a 8,8). El modelo sin entrenar escribe entre 70 y 140 tokens en la llamada de respuesta de las seis, y entre 200 y 370 tokens cuando dispone de una sola llamada. Resultados de un único entrenamiento y una única semilla.

## Requisitos de hardware

- VRAM para inferencia: el export en safetensors ocupa 8,8 GB en precisión nativa; en cuantización de 8 bits rondaría 4-5 GB y en 4 bits unos 2,5-3 GB (estimación, no publicada por el autor).
- El checkpoint del entrenador ocupa 22,5 GB (pesos y estado del optimizador) y solo es necesario para continuar el entrenamiento.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo en precisión nativa cabe en GPU de 16 GB o más (RTX 4090, A100 40 GB, H100) y en cuantizado cabe en GPU de consumo de 8-12 GB.
- Opciones de despliegue: carga mediante Transformers con `AutoModelForCausalLM` y `AutoTokenizer` desde el subdirectorio `export/global_step_30/policy`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia de coste, el autor indica 6 llamadas y unos 33.000 tokens por pregunta en el modo de seis llamadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`commenv-task-pile-partbypart-try1`) | base Qwen3-4B | 8.192 tokens por llamada | 40,2 % (6 llamadas); 31,1 % (1 llamada) | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3-4B sin entrenar | 4B | 8.192 tokens por llamada en este protocolo | 41,4 % (6 llamadas); 43,0 % (1 llamada) | Apache-2.0 | Hugging Face |
| `mcemri/commenv-task-pile-partbypart` (ejecución corregida) | base Qwen3-4B | 8.192 tokens por llamada | no disponible en la información proporcionada | Apache-2.0 (heredada) | Hugging Face |
| `mcemri/commenv-task-pile` (equipo de tres agentes) | 3 × Qwen3-4B | 8.192 tokens por llamada | 34,1 % (media de dos semillas) | Apache-2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- Checkpoint con fallo conocido de entrenamiento: el autor lo declara explícitamente como registro de un intento defectuoso, no como producto. Solo el 7 % de los tokens de las llamadas de notas recibió entrenamiento.
- No mejora al modelo base en la configuración para la que se entrenó (diferencia de -1,1 puntos, con intervalo que incluye el cero) y empeora entre 7 y 12 puntos en modo de una sola llamada.
- Degeneración de la longitud de respuesta: aprende a contestar en unos 10 tokens, lo que reduce la calidad en usos fuera del protocolo de seis llamadas.
- Resultados de un único entrenamiento y una única semilla; no hay validación cruzada de semillas para este checkpoint.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-4B hereda los del modelo base, que no se documentan en esta ficha.
- Riesgo de alucinación: no evaluado de forma específica; la tarea es de respuesta extractiva con recompensa binaria sobre la respuesta final.
- Limitaciones de idioma: no se declaran idiomas soportados; la tarea de entrenamiento es en inglés (HotpotQA y MuSiQue).
- Restricciones de licencia: Apache-2.0, uso comercial permitido con las obligaciones de la licencia; el modelo base Qwen3-4B es también Apache-2.0.
- Caveat para producción: no debe desplegarse como sistema de QA documental; su valor es exclusivamente como control experimental y material de reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-pile-partbypart-try1
- Ejecución corregida: https://huggingface.co/mcemri/commenv-task-pile-partbypart
- Experimento de equipo de tres agentes: https://huggingface.co/mcemri/commenv-task-pile
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
