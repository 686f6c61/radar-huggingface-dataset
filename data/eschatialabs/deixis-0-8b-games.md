# eschatialabs/Deixis-0.8B-Games

## Resumen

Deixis-0.8B-Games es un modelo de vision-lenguaje de 852.985.920 parametros (aproximadamente 0,85B) desarrollado por Eschatia Labs, especializado en grounding de interfaz grafica y, en esta variante concreta, en apuntar sobre tableros de juegos. Se trata de un fine-tune de Deixis-0.8B/0.5 sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield), manteniendo las capacidades de click, box, drag y rechazo de objetivos ausentes sobre pantallas de aplicaciones. La instruccion puede darse en ingles, turco, aleman, japones, coreano o chino.

El modelo resuelve un problema muy concreto: dado un screenshot y una instruccion en lenguaje natural, devolver coordenadas en una rejilla normalizada de 0 a 1000 para hacer click, dibujar una caja, arrastrar o rechazar cuando el objetivo no existe. Es relevante porque los modelos de grounding de UI suelen ser grandes (4B o mas) y este cabe en un unico GPU de consumo e incluso esta pensado para ejecutarse en navegador. Su licencia Apache-2.0 y la publicacion abierta de pesos, generadores de juegos y benchmark (DeixisBench, CC BY 4.0) lo hacen util para agentes de computer-use, automatizacion de UI y evaluacion reproducible.

La arquitectura base es Qwen3.5 (tag `qwen3_5` en el Hub), con pipeline `image-text-to-text` y pesos en safetensors. El repositorio ocupa 1,7 GB y el modelo se distribuye tambien via Ollama, LM Studio, Docker Hub y ModelScope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (tag `qwen3_5`), transformer multimodal |
| Parametros totales | 852.985.920 (aproximadamente 0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Deixis-0.8B/0.5, que a su vez se apoya en la familia Qwen3.5 segun el tag del Hub. El pipeline declarado es `image-text-to-text`, es decir, un modelo vision-lenguaje que recibe una imagen (screenshot) y una instruccion textual, y produce una respuesta JSON con coordenadas. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica destacable es el formato de salida: cuatro formas de respuesta (click, box, drag y rechazo con `{"not_found": true}`) expresadas como un objeto JSON sobre una rejilla normalizada de 0 a 1000. Para obtener pixeles se multiplica x por el ancho dividido entre 1000 e y por la altura dividida entre 1000. El entrenamiento especifico de esta variante se realizo sobre cuatro juegos de tablero (Fourfall, cuatro en raya 7x6; Stickrows, Nim con filas de 1, 3, 5 y 7 palos; Threefold, tres en raya 3x3; Minefield, buscamines 9x9 y 16x16), cada uno renderizado como pantalla de aplicacion y emparejado con un solver exacto. Los generadores de juegos y los solvers exactos se publican bajo Apache-2.0.

## Capacidades

- Grounding de pantalla: click, box y drag sobre elementos de UI de aplicaciones, con coordenadas normalizadas en rejilla 0-1000.
- Grounding de tableros de juegos: apuntado a celdas, palos, columnas y casillas en Fourfall, Stickrows, Threefold y Minefield.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no existe en la imagen.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Vision-lenguaje: entrada image-text-to-text con screenshot e instruccion textual.
- Formato de salida estructurado: un unico objeto JSON por respuesta, con las mismas formas de respuesta que la familia Deixis.
- Pensado para agentes de computer-use, web-agent, browser-agent y automatizacion de UI.

## Casos de uso

- Agentes de computer-use en local: el modelo recibe el screenshot del escritorio y la instruccion del usuario y devuelve las coordenadas de click o drag, permitiendo controlar aplicaciones sin enviar capturas a la nube gracias a su tamano de 0,85B.
- Automatizacion RPA de escritorio: integrado en pipelines de robotica de procesos, el modelo localiza botones, campos y entradas de menu en pantallas cambiantes y devuelve cajas o puntos en rejilla 0-1000, evitando selectores fragiles basados en DOM.
- Testing de interfaz de usuario: en un pipeline de CI, el modelo puede verificar que un elemento aparece en la pantalla renderizada y devolver su bounding box para comparar con la posicion esperada.
- Accesibilidad: dado un screenshot y una peticion en lenguaje natural, el modelo apunta al control solicitado, sirviendo como capa de asistencia para usuarios con dificultades motoras o visuales.
- Agentes de navegador web: el modelo localiza enlaces, botones y campos de formulario en capturas de paginas y devuelve coordenadas para que un agente ejecute la accion, con rechazo explicito cuando el elemento no esta presente.
- Automatizacion de juegos de tablero: en Fourfall, Stickrows, Threefold o Minefield, el modelo apunta a la casilla o palo correcto a partir de la captura del tablero, habilitando agentes de juego que no necesitan acceso al estado interno del juego.
- Ejecucion en navegador o dispositivo edge: al estar disenado para correr en el navegador y en un unico GPU de consumo, puede desplegarse como asistente de UI en entornos sin conectividad o con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 | Click accuracy (refusal prompt) | 36,6 |
| GUI grounding | DeixisBench test v2 | Box IoU50 | 31,8 |
| GUI grounding | DeixisBench test v2 | Drag accuracy | 31,7 |
| GUI grounding | DeixisBench test v2 | Absent targets refused | 83,9 |
| GUI grounding | DeixisBench test v2 | Present targets refused (menor es mejor) | 20,0 |
| Game board grounding | DeixisBench games track | Point accuracy | 83,0 |
| Game board grounding | DeixisBench games track | Box IoU50 | 41,3 |
| Game board grounding | DeixisBench games track | Absent targets refused | 91,7 |

Segun la model card, en el track de juegos la point accuracy sube del 47,2% de su modelo padre Deixis-0.8B/0.5 al 83,0%, y el box IoU50 del 9,2% al 41,3%. El rechazo de objetivos ausentes en tableros pasa del 12,3% del padre al 91,7%, sobre 600 items de objetivo ausente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en fp16 rondaria 1,7 GB de pesos mas overhead de activaciones y vision encoder, y en cuantizacion de 4 bits podria bajar por debajo de 1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor indica que el modelo esta construido para ejecutarse en un unico GPU de consumo y en el navegador.
- Cabe en GPU de consumo: si, segun la model card, al estar disenado para un unico GPU de consumo y para ejecucion en navegador.
- Opciones de despliegue: transformers (libreria declarada), Ollama, LM Studio, Docker Hub y ModelScope, con enlaces publicados por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card menciona comparaciones de la familia Deixis-4B frente a siete modelos externos, pero no proporciona una tabla de comparacion directa para Deixis-0.8B-Games. Los datos disponibles sobre modelos comparables son limitados:

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-Games | 852.985.920 | no disponible | Point accuracy 83,0 en games track; box IoU50 41,3 | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-0.8B/0.5 (padre) | no disponible | no disponible | Point accuracy 47,2 en games track; box IoU50 9,2 | Apache-2.0 | Hugging Face |
| Deixis-4B | no disponible | no disponible | 46,2% box IoU50 y 37,0% drag accuracy en subconjunto DeixisBench; rechaza 70,6% de ausentes con 4,3% de falsos rechazos | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | no disponible | no disponible | Rechaza 73,9% de ausentes con 34,2% de falsos rechazos | no disponible | no disponible |
| UI-Venus-1.5 | no disponible | no disponible | Dos variantes con mayor precision de click que Deixis | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede devolver coordenadas para elementos que no existen; la model card reporta un 20,0% de falsos rechazos (objetivos presentes rechazados) en el test de GUI grounding, lo que indica que tambien falla en la direccion opuesta.
- Precision moderada en GUI grounding: click accuracy 36,6, box IoU50 31,8 y drag accuracy 31,7 en DeixisBench test v2, valores bajos para produccion sin validacion posterior.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a en, tr, de, ja, ko y zh segun los metadatos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; el benchmark DeixisBench se distribuye bajo CC BY 4.0.
- Caveats para produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados; el modelo esta especializado en cuatro juegos concretos y en grounding de UI, no es un modelo generalista de conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Modelo Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-Games
- GitHub: https://github.com/EschatiaLabs/Deixis
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio localdive: https://localdive.mertkayacs.com
- Sitio Deixis: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (ICAIIC 2027 submission): https://deixisai.com/research
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
