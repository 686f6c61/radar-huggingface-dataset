# eschatialabs/Deixis-4B-Games

## Resumen

Deixis-4B-Games es un modelo vision-lenguaje de 4,54 mil millones de parametros desarrollado por Eschatia Labs, especializado en grounding de interfaz grafica (GUI grounding) y, en esta variante, en tableros de juegos. Se trata de un fine-tune de eschatialabs/Deixis-4B sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield), manteniendo las capacidades de senalizacion, encuadre, arrastre y rechazo de objetivos inexistentes sobre pantallas de aplicaciones.

El modelo resuelve un problema concreto: localizar elementos visuales en capturas de pantalla y devolver coordenadas normalizadas en una rejilla de 0 a 1.000, en cuatro formatos de respuesta JSON (click, box, drag y rechazo con `{"not_found": true}`). Es relevante porque cubre agentes de ordenador, automatizacion de navegador, RPA y pruebas de interfaz con un modelo lo bastante pequeno para ejecutarse en una GPU de consumo, y porque la variante Games amplia su uso a agentes que juegan en tableros.

La arquitectura se etiqueta como `qwen3_5` en los metadatos del Hub, lo que indica una base de tipo vision-lenguaje de la familia Qwen 3.5, con licencia Apache-2.0 y pesos en safetensors. El modelo declara soporte para ingles, turco, aleman, japones, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje, etiquetada `qwen3_5` en el Hub |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en Ollama, LM Studio y Docker Hub) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de eschatialabs/Deixis-4B (y de su version 0.5), segun la model card, sobre cuatro juegos de tablero: Fourfall (cuatro en raya, 7x6), Stickrows (Nim con filas de 1, 3, 5 y 7 palos), Threefold (tres en raya, 3x3) y Minefield (busca minas, 9x9 y 16x16). Cada juego se renderiza como si fuera una pantalla de aplicacion y se empareja con un solucionador exacto, de modo que las etiquetas de entrenamiento son deterministas. Los generadores de juegos y los solucionadores exactos se publican bajo Apache-2.0.

El entrenamiento conserva las habilidades del modelo padre en pantallas de aplicaciones: senalizacion, encuadre, arrastre y rechazo de objetivos ausentes. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. El modelo base (Deixis-4B) se presenta como una de las referencias abiertas mas fuertes en grounding de pantalla de tamano reducido, con capacidad de ejecucion en una GPU de consumo y una variante de 0,8 B pensada para navegador.

## Capacidades

- Grounding de pantalla: devuelve puntos de clic, cajas delimitadoras y pares de inicio/fin de arrastre sobre capturas de pantalla.
- Grounding de tableros de juegos: localiza celdas, palos, columnas y casillas en los cuatro juegos entrenados.
- Rechazo de objetivos ausentes: emite `{"not_found": true}` cuando el elemento solicitado no esta en la imagen.
- Cuatro formas de respuesta JSON sobre rejilla 0-1.000: click (`{"x":..., "y":...}`), box (`{"box":[x1,y1,x2,y2]}`), drag (`{"start":..., "end":...}`) y rechazo.
- Multilingue en instrucciones: ingles, turco, aleman, japones, coreano y chino.
- Orientado a agentes: pensado para bucles de agente de ordenador, navegador y escritorio.
- Capacidades conversacionales basicas segun los tags del Hub (`conversational`).
- No se declara soporte explicito de tool calling ni de modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Agentes de ordenador y navegador: el modelo recibe una captura y una instruccion en lenguaje natural y devuelve coordenadas normalizadas que el agente traduce a clics, encuadres o arrastres, lo que permite automatizar flujos web sin depender de selectores DOM.
- Automatizacion de escritorio y RPA: para tareas repetitivas sobre aplicaciones nativas, el modelo localiza botones, campos y entradas a partir de la captura, con la ventaja de que el rechazo de objetivos ausentes evita acciones erroneas cuando un elemento no esta visible.
- Pruebas de interfaz (UI testing): generacion de acciones de prueba a partir de capturas, comprobando que los elementos esperados aparecen en la posicion correcta y que los ausentes se detectan como tales.
- Accesibilidad: descripcion y localizacion de controles en pantalla para usuarios con dificultades motoras o visuales, traduciendo ordenes verbales en coordenadas de interaccion.
- Agentes de juegos de tablero: analisis de posiciones en Fourfall, Stickrows, Threefold y Minefield para sugerir o ejecutar movimientos, con los solucionadores exactos como referencia de evaluacion.
- Ejecucion en dispositivo (edge/on-device): con 4,54 B de parametros y distribucion en Ollama, LM Studio y Docker Hub, puede desplegarse en un portatil con GPU de consumo para asistentes locales que interpretan la pantalla sin enviar capturas a la nube.
- Evaluacion de modelos de grounding: DeixisBench (CC BY 4.0) permite comparar este modelo con otras alternativas en tareas de clic, encuadre, arrastre y rechazo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| GUI grounding (DeixisBench test v2) | Click accuracy (refusal prompt) | 50,9 % |
| GUI grounding (DeixisBench test v2) | Box IoU50 | 47,5 % |
| GUI grounding (DeixisBench test v2) | Drag accuracy | 42,3 % |
| GUI grounding (DeixisBench test v2) | Absent targets refused | 81,1 % |
| GUI grounding (DeixisBench test v2) | Present targets refused (menor es mejor) | 12,9 % |
| Game board grounding (DeixisBench games track) | Point accuracy | 92,6 % |
| Game board grounding (DeixisBench games track) | Box IoU50 | 69,5 % |
| Game board grounding (DeixisBench games track) | Absent targets refused | 97,0 % |

La model card indica ademas que, en el salto desde el modelo padre Deixis-4B/0.5, la precision de punto en los cuatro juegos pasa del 62,5 % al 92,6 %, el box IoU50 del 20,7 % al 69,5 % y el rechazo de objetivos ausentes en tableros del 37,0 % al 97,0 % (sobre 600 items de objetivo ausente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (4,54 B de parametros), en FP16 rondaria los 9-10 GB de pesos mas el coste de la vision y del contexto; en cuantizaciones de 8 y 4 bits se reduciria aproximadamente a la mitad y a un cuarto, respectivamente.
- GPU recomendadas: no se especifican en la model card. Por tamano, encaja en GPUs de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de centro de datos (A100, H100) para despliegues concurrentes.
- Cabe en GPU de consumo: si, segun la model card el modelo esta pensado para ejecutarse en una unica GPU de consumo; la variante de 0,8 B esta disenada para navegador.
- Opciones de despliegue: transformers (libreria declarada), Ollama (`mertkayacs/deixis-4b-games`), LM Studio (`mertkayaai/deixis-4b-games`), Docker Hub (`mertkayacs/deixis-4b-games`) y ModelScope (`mertkayaai/Deixis-4B-Games`). No se mencionan vLLM, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparacion del modelo padre Deixis-4B frente a nueve modelos en un subconjunto compartido de DeixisBench. Los datos concretos citados son:

| Modelo | Box IoU50 | Drag accuracy | Objetivos ausentes rechazados | Falsos rechazos |
|---|---|---|---|---|
| Deixis-4B (padre) | 46,2 % | 37,0 % | 70,6 % | 4,3 % |
| Qwen3-VL-4B | no disponible | no disponible | 73,9 % | 34,2 % |

La model card senala que Deixis-4B obtiene el mayor box IoU50 y la mayor precision de arrastre de los nueve modelos evaluados, que dos modelos UI-Venus-1.5 tienen mayor precision de clic, y que Deixis-4B supera a modelos de hasta 32 B en encuadre y arrastre. No se ofrecen cifras completas del resto de modelos comparados en la informacion disponible.

| Aspecto | Deixis-4B-Games | Deixis-4B (padre) | Qwen3-VL-4B |
|---|---|---|---|
| Parametros | 4,54 B | 4 B (aprox.) | 4 B (aprox.) |
| Contexto | no disponible | no disponible | no disponible |
| Enfoque | GUI grounding + tableros de juegos | GUI grounding | vision-lenguaje general |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible en esta ficha |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; deben interpretarse con cautela hasta disponer de evaluaciones independientes.
- La tasa de falsos rechazos en GUI grounding es del 12,9 %: en casi una de cada ocho instrucciones con objetivo presente el modelo responde `{"not_found": true}`, lo que puede romper flujos automatizados.
- La precision de clic en GUI grounding es del 50,9 % y la de arrastre del 42,3 %; para produccion conviene validar con datos propios y considerar un modelo mayor o un pipeline de verificacion.
- El ajuste a juegos es especifico de cuatro titulos (Fourfall, Stickrows, Threefold y Minefield); no hay garantia de generalizacion a otros juegos o tableros.
- El modelo devuelve coordenadas en una rejilla 0-1.000 que hay que escalar por el ancho y alto de la captura; errores de resolucion o recortes de pantalla degradan la precision.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez frente a capturas adversarias.
- El soporte multilingue se limita a los seis idiomas declarados (en, tr, de, ja, ko, zh); el rendimiento fuera de ese conjunto no esta documentado.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de los modelos base y de los datasets empleados antes de un despliegue comercial.
- No se especifican la longitud de contexto ni los requisitos de hardware, lo que dificulta dimensionar despliegues concurrentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- localdive (alternativa local a OpenAI Skydive): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Ollama: https://ollama.com/mertkayacs/deixis-4b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-Games
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
