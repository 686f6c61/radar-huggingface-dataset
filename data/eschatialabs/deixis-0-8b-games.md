# eschatialabs/Deixis-0.8B-Games

## Resumen

Deixis-0.8B-Games es un modelo vision-lenguaje de 0,85 mil millones de parametros desarrollado por Eschatia Labs (eschatialabs), especializado en grounding de interfaz grafica (GUI grounding) y, en esta variante, en tableros de juegos. Se trata de un fine-tuning de Deixis-0.8B/0.5 sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield) que conserva las capacidades de senalizacion, encuadre, arrastre y rechazo sobre pantallas de aplicaciones.

El modelo resuelve un problema concreto: dado un screenshot y una instruccion en lenguaje natural, devolver coordenadas precisas en una rejilla normalizada de 0 a 1000 (clic, caja delimitadora, arrastre o rechazo explicito cuando el objetivo no existe). Es relevante porque demuestra que un modelo de menos de 1B de parametros puede ejecutar tareas de computer-use de forma local, en una GPU de consumo e incluso en el navegador, con licencia Apache-2.0 y pesos, codigo y receta de entrenamiento abiertos.

La arquitectura se etiqueta como `qwen3_5` en los metadatos del Hub, con pipeline `image-text-to-text`, y soporta instrucciones en ingles, turco, aleman, japones, coreano y chino. El modelo base es `eschatialabs/Deixis-0.8B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en `qwen3_5` (etiqueta del Hub); detalles internos no disponibles |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors; distribuciones en Ollama, LM Studio y Docker Hub) |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de), japones (ja), coreano (ko), chino (zh) |
| Licencia | Apache-2.0 (benchmark DeixisBench bajo CC BY 4.0) |
| Formato de pesos | Safetensors (libreria `transformers`); repo de 1,7 GB |

## Arquitectura y entrenamiento

La model card identifica el modelo como un vision-lenguaje de la familia `qwen3_5` y lo describe como un fine-tuning de Deixis-0.8B/0.5 sobre cuatro juegos de tablero: Fourfall (cuatro en raya, 7x6), Stickrows (Nim con filas de 1, 3, 5 y 7 palos), Threefold (tres en raya, 3x3) y Minefield (puzle de logica tipo buscaminas, 9x9 y 16x16). Cada juego se renderiza con el mismo estilo que las pantallas de aplicaciones y se empareja con un solver exacto, lo que permite generar datos de entrenamiento con respuestas verificables.

El modelo mantiene las cuatro formas de respuesta del modelo padre: clic (`{"x": ..., "y": ...}`), caja (`{"box": [...]}`), arrastre (`{"start": {...}, "end": {...}}`) y rechazo (`{"not_found": true}`), siempre sobre una rejilla normalizada de 0 a 1000. La innovacion principal de esta variante es la transferencia de las habilidades de senalizacion en pantallas al dominio de tableros de juegos, con un aumento notable en precision de punto y de caja, y una mejora muy marcada en la tasa de rechazo de objetivos ausentes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Grounding de interfaz grafica: devuelve coordenadas de clic, cajas delimitadoras y trayectorias de arrastre sobre capturas de pantalla.
- Grounding en tableros de juegos: senala casillas, palos, columnas y cuadrados en los cuatro juegos entrenados.
- Rechazo explicito de objetivos ausentes mediante la respuesta `{"not_found": true}`.
- Instrucciones multilingues en ingles, turco, aleman, japones, coreano y chino.
- Formato de salida JSON estructurado sobre rejilla 0-1000, facil de parsear e integrar en pipelines.
- Capacidad de agente GUI de un solo paso (senalar y actuar), pensada para computer-use, automatizacion web y de escritorio.
- No se documentan capacidades de generacion de texto libre extensa, razonamiento general, codigo, matematicas ni tool calling/function calling en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz (UI testing): el modelo recibe un screenshot y una instruccion como "pulsa el boton Guardar" y devuelve las coordenadas exactas en la rejilla 0-1000, lo que permite a un runner de tests generar clics reales sin selectores fragiles.
- Agentes de navegador y computer-use: integrado en un bucle de agente que captura la pantalla, pide una accion al modelo y ejecuta clic, caja o arrastre; su tamano de 0,85B permite ejecutarlo en local junto al resto del pipeline.
- RPA (automatizacion robotica de procesos): sustituye scripts basados en coordenadas fijas por senalizacion guiada por lenguaje natural, con deteccion de objetivos ausentes para evitar acciones erroneas.
- Accesibilidad: dada una captura de pantalla, el modelo localiza elementos descritos en lenguaje natural y facilita la interaccion de usuarios con dificultades motoras o visuales mediante instrucciones habladas o escritas.
- Agentes de juegos de tablero: para Fourfall, Stickrows, Threefold y Minefield, el modelo senala la casilla o pieza objetivo a partir de la descripcion de la jugada, habilitando bots que juegan a partir de la imagen del tablero.
- Despliegue en el borde (edge) y en el navegador: por su tamano reducido y su formato safetensors, puede ejecutarse en una GPU de consumo o en un entorno web local para asistentes de escritorio que senalan elementos de la pantalla sin enviar capturas a la nube.
- Automatizacion de escritorio multilingue: al soportar instrucciones en seis idiomas, permite construir asistentes que interpretan ordenes en turco, aleman, japones, coreano o chino sobre interfaces en esos mismos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 (split test) | Click accuracy (refusal prompt) | 36,6 |
| GUI grounding | DeixisBench test v2 (split test) | Box IoU50 | 31,8 |
| GUI grounding | DeixisBench test v2 (split test) | Drag accuracy | 31,7 |
| GUI grounding | DeixisBench test v2 (split test) | Absent targets refused | 83,9 |
| GUI grounding | DeixisBench test v2 (split test) | Present targets refused (false-refusal-rate, menor es mejor) | 20,0 |
| Game board grounding | DeixisBench games track (split games) | Point accuracy | 83,0 |
| Game board grounding | DeixisBench games track (split games) | Box IoU50 | 41,3 |
| Game board grounding | DeixisBench games track (split games) | Absent targets refused | 91,7 |

La model card compara ademas con el modelo padre Deixis-0.8B/0.5: la precision de punto en los cuatro juegos sube del 47,2% al 83,0%, el box IoU50 del 9,2% al 41,3% y el rechazo de objetivos ausentes en tableros del 12,3% al 91,7% (sobre 600 items de objetivo ausente). No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, los pesos en safetensors ocupan aproximadamente 1,7 GB en el repo, por lo que en fp16 se situarian en torno a 1,7 GB y en cuantizaciones de 4 bits por debajo de 1 GB (estimacion a partir del tamano de parametros, no confirmada por el autor).
- GPU recomendadas: no disponible en la model card; por tamano, el modelo esta disenado para ejecutarse en una unica GPU de consumo y en el navegador.
- Cabe en GPU de consumo: si, segun la model card ("small enough to run on one consumer GPU; the 0.8B model is built to run in the browser").
- Opciones de despliegue: `transformers` (libreria declarada), Ollama (`ollama.com/mertkayacs/deixis-0.8b-games`), LM Studio (`lmstudio.ai/mertkayaai/deixis-0.8b-games`), Docker Hub (`hub.docker.com/r/mertkayacs/deixis-0.8b-games`) y ModelScope (`modelscope.ai/models/mertkayaai/Deixis-0.8B-Games`). No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion disponible no incluye una tabla comparativa directa para Deixis-0.8B-Games frente a modelos de su misma categoria. La model card si menciona comparaciones de la familia Deixis (Deixis-4B) frente a modelos externos en un subconjunto de DeixisBench:

| Modelo | Box IoU50 | Drag accuracy | Rechazo de ausentes | Falsos rechazos |
|---|---|---|---|---|
| Deixis-4B | 46,2% | 37,0% | 70,6% | 4,3% |
| Qwen3-VL-4B | No disponible | No disponible | 73,9% | 34,2% |

El texto indica que Deixis-4B obtiene el mayor box IoU50 y drag accuracy de nueve modelos evaluados, y que dos modelos UI-Venus-1.5 logran mayor precision de clic. Para Deixis-0.8B-Games en concreto no se proporcionan comparativas con alternativas de 0,8B; se indica como "no disponible".

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y aparecen como no verificados (`verified: false`) en el `model-index`.
- La precision de clic en GUI grounding es baja (36,6%) y la tasa de falsos rechazos es del 20,0%: uno de cada cinco objetivos presentes se rechaza erroneamente, lo que puede romper flujos automatizados.
- El box IoU50 en GUI grounding (31,8%) y en tableros (41,3%) es moderado; no es adecuado para tareas que exijan encuadres precisos sin validacion posterior.
- El modelo esta especializado en senalizacion y rechazo sobre capturas de pantalla; no se documentan capacidades de razonamiento general, generacion de texto extensa ni tool calling, por lo que no debe usarse como modelo conversacional general.
- La longitud de contexto no esta documentada, lo que impide planificar conversaciones multi-turno largas o pantallas con muchas instrucciones acumuladas.
- El soporte multilingue se limita a seis idiomas (en, tr, de, ja, ko, zh); no hay datos sobre el rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el benchmark DeixisBench se distribuye bajo CC BY 4.0, con obligacion de atribucion si se reutiliza.
- El modelo esta entrenado sobre cuatro juegos concretos; su generalizacion a otros juegos de tablero no esta documentada.
- Riesgo de alucinacion de coordenadas: al devolver siempre un JSON sobre rejilla 0-1000, un objetivo mal localizado puede producir una accion erronea sin senal de error si no se activa el rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (ICAIIC 2027 submission): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-Games
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
