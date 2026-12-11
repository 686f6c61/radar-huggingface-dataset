# eschatialabs/Deixis-0.8B-Games

## Resumen

Deixis-0.8B-Games es un modelo vision-language de 853 millones de parametros desarrollado por Eschatia Labs (Mert Kaya, en colaboracion con Berk Demirci de la Universidad TED) especializado en grounding de pantallas y tableros de juego. Se trata de un fine-tune de Deixis-0.8B/0.5 (rama `alpha-0.5`), que a su vez deriva de Hcompany/Holo-3.1-0.8B y emplea la arquitectura Qwen3.5. El modelo resuelve un problema concreto: dada una captura de pantalla y una instruccion en lenguaje natural, devolver coordenadas precisas para hacer clic, dibujar una caja, arrastrar o rechazar el objetivo cuando no esta presente.

La relevancia de esta variante "Games" radica en que anade cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield) renderizados como pantallas de aplicacion y emparejados con solvers exactos. El modelo mejora drasticamente a su predecesor en estas tareas: la precision de punto sube del 47,2% al 83,0% y el IoU50 de caja del 9,2% al 41,3%. Ademas, el rechazo de objetivos ausentes en tableros alcanza el 91,7%, frente al 12,3% del modelo padre.

Con solo 0,8B de parametros, el modelo esta disenado para ejecutarse en una unica GPU de consumo e incluso en el navegador, lo que lo hace adecuado para agentes de automatizacion de interfaz en el borde. La licencia Apache-2.0 cubre pesos, generadores de juegos y solvers, y el benchmark DeixisBench se publica bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3.5) |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 1,7 GB) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5, un transformer vision-language que procesa pares imagen-texto y genera respuestas estructuradas en JSON. Se inicializa desde Deixis-0.8B/0.5 (rama `alpha-0.5`), que a su vez procede de Hcompany/Holo-3.1-0.8B. El fine-tune especifico de esta variante se realiza sobre cuatro juegos de tablero, cada uno renderizado con la misma estetica que las pantallas de aplicacion y emparejado con un solver exacto que genera las respuestas de referencia.

El entrenamiento conserva las cuatro formas de respuesta del modelo padre sobre una rejilla de 0 a 1.000: clic (`{"x": ..., "y": ...}`), caja (`{"box": [x0, y0, x1, y1]}`), arrastre (`{"start": {...}, "end": {...}}`) y rechazo (`{"not_found": true}`). Las instrucciones pueden formularse en ingles, turco, aleman, japones, coreano o chino. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card menciona que la receta de entrenamiento completa esta abierta bajo Apache-2.0.

## Capacidades

- Grounding de pantalla: localizacion de elementos de interfaz mediante clic, caja delimitadora o arrastre sobre capturas de pantalla.
- Grounding de tableros de juego: apuntado preciso a celdas, palos, columnas y casillas en Fourfall, Stickrows, Threefold y Minefield.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no esta en pantalla, con una tasa de rechazo correcto del 83,9% en GUI y del 91,7% en tableros.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Salida estructurada: respuestas JSON sobre rejilla normalizada de 0 a 1.000, convertibles a pixeles multiplicando por ancho/1000 y alto/1000.
- Soporte para agentes de interfaz: pensado para pipelines de computer-use, automatizacion web y RPA.
- Modelo pequeno orientado a edge: 0,85B de parametros, ejecutable en una GPU de consumo y disenado para correr en el navegador.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo interpreta una captura de pantalla y devuelve las coordenadas de clic sobre botones o menus, permitiendo construir agentes que operen aplicaciones nativas sin API.
- Testing de interfaz automatizado: integrado en pipelines de CI/CD, localiza elementos por instruccion en lenguaje natural y genera acciones de clic o arrastre para validar flujos de UI en multiples idiomas.
- Accesibilidad: dado un screenshot, describe y localiza elementos para asistentes que guian a usuarios con discapacidad visual a traves de la interfaz.
- Automatizacion de procesos roboticos (RPA): sustituye selectores fragiles por grounding visual, resistente a cambios de layout, en tareas de rellenado de formularios y navegacion web.
- Agentes de juego: el modelo apunta a casillas de tableros (Fourfall, Minefield, etc.) a partir de la captura del estado de la partida, habilitando bots que juegan desde screenshots.
- Asistentes de navegador: localiza enlaces, campos y controles en paginas renderizadas para agentes que navegan la web de forma autonoma.
- Despliegue en el borde: al caber en una GPU de consumo y estar pensado para el navegador, permite ejecutar grounding de UI en local sin enviar capturas a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 | Click accuracy (refusal prompt) | 36,6% |
| GUI grounding | DeixisBench test v2 | Box IoU50 | 31,8% |
| GUI grounding | DeixisBench test v2 | Drag accuracy | 31,7% |
| GUI grounding | DeixisBench test v2 | Absent targets refused | 83,9% |
| GUI grounding | DeixisBench test v2 | Present targets refused (menor es mejor) | 20,0% |
| Game board grounding | DeixisBench games track | Point accuracy | 83,0% |
| Game board grounding | DeixisBench games track | Box IoU50 | 41,3% |
| Game board grounding | DeixisBench games track | Absent targets refused | 91,7% |

Mejoras declaradas frente al modelo padre Deixis-0.8B/0.5 en tableros: point accuracy de 47,2% a 83,0%, box IoU50 de 9,2% a 41,3% y rechazo de objetivos ausentes de 12,3% a 91,7%. No se proporcionan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 0,85B de parametros en safetensors (repo de 1,7 GB), la inferencia en fp16 requiere aproximadamente 1,7-2 GB de VRAM, mas el overhead del encoder visual y del contexto.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, con margen amplio; el modelo esta disenado explicitamente para ejecutarse en el navegador y en el borde.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; no se confirman en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-Games | 0,85B | no disponible | 36,6% click, 31,8% box IoU50 | Apache-2.0 | Hugging Face |
| Deixis-0.8B (padre) | 0,85B | no disponible | point 47,2% en tableros (peor que Games) | Apache-2.0 | Hugging Face |
| Deixis-4B | ~4B | no disponible | 46,2% box IoU50, 37,0% drag | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | ~4B | no disponible | rechaza 73,9% ausentes con 34,2% falsos rechazos | no disponible | no disponible |

La model card cita ademas dos modelos UI-Venus-1.5 con mayor precision de clic que Deixis-4B, pero no se detallan sus especificaciones en la informacion disponible. Deixis-0.8B-Games se posiciona como la opcion mas pequena de la familia, con mejor rendimiento en tableros que su padre pero menor que Deixis-4B en GUI general.

## Limitaciones y advertencias

- Precision de clic en GUI moderada (36,6%): no es adecuado como unico mecanismo de grounding en produccion sin verificacion posterior.
- Tasa de falsos rechazos del 20,0% en GUI: uno de cada cinco objetivos presentes se rechaza incorrectamente, lo que puede romper flujos automatizados.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El fine-tune esta orientado a cuatro juegos concretos; su rendimiento en tableros fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion en coordenadas: el modelo puede devolver posiciones plausibles pero incorrectas, especialmente en pantallas densas o con elementos similares.
- Cobertura linguistica limitada a seis idiomas (en, tr, de, ja, ko, zh); el castellano no figura entre los idiomas soportados.
- No se detalla la longitud de contexto maxima, lo que dificulta planificar despliegues con capturas de alta resolucion o historicos largos.
- Licencia Apache-2.0 permite uso comercial, pero el benchmark DeixisBench se distribuye bajo CC BY 4.0, con obligacion de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo de origen: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
