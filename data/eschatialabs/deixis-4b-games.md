# eschatialabs/Deixis-4B-Games

## Resumen

Deixis-4B-Games es un modelo de visión-lenguaje especializado en *grounding* de interfaz gráfica (GUI grounding) y de tableros de juego, desarrollado por Eschatia Labs. Se trata de un ajuste fino de Deixis-4B (a su vez basado en la arquitectura Qwen3.5) sobre cuatro juegos de tablero renderizados como pantallas de aplicación, manteniendo las capacidades originales de apuntado, encuadre, arrastre y rechazo sobre capturas de pantalla de aplicaciones reales. El modelo resuelve el problema de localizar elementos concretos en una imagen (un botón, una celda, una ficha) y devolver coordenadas precisas en una rejilla normalizada de 0 a 1.000, con la posibilidad de declarar que el objetivo no existe.

Con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB en safetensors, es un modelo pequeño pensado para ejecutarse en una sola GPU de consumo e incluso en el navegador en su variante de 0,8B. Su relevancia actual radica en que cubre el nicho de agentes de interfaz y automatización de escritorio (computer-use, RPA, testing de UI) con licencia Apache-2.0 y un conjunto completo de pesos, código y receta de entrenamiento abiertos, además de un benchmark propio (DeixisBench) bajo CC BY 4.0.

El ajuste sobre juegos mejora de forma notable las métricas de *grounding* sobre tableros respecto a su modelo padre: la precisión de punto sube del 62,5% al 92,6% y el IoU50 de caja del 20,7% al 69,5%, manteniendo las cuatro formas de respuesta (clic, caja, arrastre y rechazo) sobre pantallas de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformers, image-text-to-text) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se distribuye en safetensors; existen builds para Ollama y LM Studio) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 (benchmark DeixisBench bajo CC BY 4.0) |
| Formato de pesos | safetensors (libreria transformers); tambien disponible en Ollama, LM Studio, Docker Hub y ModelScope |

## Arquitectura y entrenamiento

El modelo parte de Deixis-4B, un vision-lenguaje de arquitectura transformer etiquetado como `qwen3_5` en el Hub, y se ajusta finamente sobre cuatro juegos de tablero: Fourfall (cuatro en raya, 7x6), Stickrows (Nim con filas de 1, 3, 5 y 7 palos), Threefold (tres en raya, 3x3) y Minefield (puzle de lógica de minas, 9x9 y 16x16). Cada juego se renderiza con el mismo estilo visual que las pantallas de aplicación y se empareja con un solucionador exacto, lo que permite generar datos de entrenamiento con etiquetas de coordenadas verificables en lugar de anotaciones humanas ruidosas.

La receta de entrenamiento completa (generadores de juegos, solucionadores exactos y pesos) se publica bajo Apache-2.0. El modelo conserva el mismo formato de instrucción y de respuesta que su padre: cada salida es un objeto JSON sobre una rejilla de 0 a 1.000 referida a la captura, con cuatro formas posibles (clic `{"x","y"}`, caja `{"box":[...]}`, arrastre `{"start","end"}` y rechazo `{"not_found": true}`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- *Grounding* de tableros de juego: apunta a celdas, palos, columnas y casillas de los cuatro juegos con alta precisión de punto (92,6% en el track de juegos de DeixisBench).
- *Grounding* de pantallas de aplicación: clic, encuadre (caja delimitadora) y arrastre sobre capturas de UI reales, con coordenadas normalizadas en rejilla 0-1.000.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no está en la imagen, con una tasa de rechazo correcto del 97,0% en tableros y del 81,1% en pantallas.
- Multilingüe: instrucciones en inglés, turco, alemán, japonés, coreano y chino.
- Capacidad conversacional y de agente: el modelo está etiquetado para agentes, web-agent, browser-agent y computer-use, lo que encaja con flujos de varios pasos donde cada acción se traduce en una coordenada.
- Capacidades de visión: interpretación de capturas de pantalla y tableros renderizados; no se declaran capacidades de audio ni de vídeo.
- No se documenta en la información disponible un modo de razonamiento explícito (etiquetas think) ni soporte nativo de *tool calling* más allá de la salida JSON estructurada.

## Casos de uso

- Automatización de escritorio y RPA: el modelo recibe una captura y una instrucción en lenguaje natural ("pulsa en test_api.py") y devuelve las coordenadas del clic, lo que permite construir agentes que operen aplicaciones sin API. Es adecuado por su tamaño contenido y su formato de salida JSON directamente consumible.
- Testing de interfaz de usuario: dado un mockup o una captura de la aplicación, el modelo localiza elementos para generar aserciones de posición o para verificar que un componente aparece donde se espera, usando la forma de caja.
- Agentes de navegador web: con instrucciones multilingües, puede señalar enlaces, pestañas y campos de formulario en capturas de páginas, integrándose en pipelines de automatización de navegación.
- Accesibilidad: descripción y localización de controles en pantalla para asistentes que guían a personas con dificultades visuales o motoras hacia el elemento correcto.
- Agentes que juegan a juegos de tablero: los cuatro juegos incluidos (Fourfall, Stickrows, Threefold, Minefield) permiten construir agentes que leen el tablero renderizado y eligen la celda o ficha a mover, con rechazo fiable cuando la jugada no está disponible.
- Automatización de pruebas de regresión visual: comparar capturas de distintas versiones y localizar mediante cajas los elementos que han cambiado de posición.
- Asistencia en flujos de trabajo con múltiples pasos: combinado con un planificador, el modelo actúa como módulo de "ojos y manos" que traduce cada paso del plan en una acción de clic, arrastre o rechazo sobre la pantalla actual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 | Click accuracy (refusal prompt) | 50,9 |
| GUI grounding | DeixisBench test v2 | Box IoU50 | 47,5 |
| GUI grounding | DeixisBench test v2 | Drag accuracy | 42,3 |
| GUI grounding | DeixisBench test v2 | Absent targets refused | 81,1 |
| GUI grounding | DeixisBench test v2 | Present targets refused (menor es mejor) | 12,9 |
| Game board grounding | DeixisBench games track | Point accuracy | 92,6 |
| Game board grounding | DeixisBench games track | Box IoU50 | 69,5 |
| Game board grounding | DeixisBench games track | Absent targets refused | 97,0 |

El autor indica además que, en un subconjunto compartido de DeixisBench, Deixis-4B alcanza 46,2% de box IoU50 y 37,0% de precisión de arrastre (el más alto de nueve modelos), con 70,6% de rechazo de objetivos ausentes y 4,3% de falsos rechazos, frente a Qwen3-VL-4B con 73,9% de rechazo y 34,2% de falsos rechazos. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54B parámetros, en fp16 requiere en torno a 9-10 GB de VRAM; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 o H100 para despliegues de producción con mayor throughput; RTX 4090, RTX 3090 o RTX A6000 como opciones de gama alta para consumo.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 8 y 4 bits; la variante Deixis-0.8B está diseñada para ejecutarse en el navegador.
- Opciones de despliegue: transformers, Ollama, LM Studio, Docker Hub y ModelScope; no se confirma soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-Games | 4,54B | no disponible | GUI grounding + tableros, multilingüe | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B (padre) | 4,54B | no disponible | GUI grounding | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | ~4B | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| UI-Venus-1.5 (variantes) | no disponible | no disponible | GUI grounding | no disponible en la informacion | no disponible en la informacion |

Según el autor, Deixis-4B supera en encuadre y arrastre a los modelos abiertos probados, incluidos modelos de hasta 32B, y presenta muchos menos falsos rechazos que Qwen3-VL-4B; sin embargo, dos variantes de UI-Venus-1.5 logran mayor precisión de clic. No se dispone de datos de contexto ni de parámetros de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; deben tomarse como orientativos hasta una evaluación independiente.
- La precisión de clic en pantallas de aplicación es moderada (50,9% en DeixisBench test v2), por lo que en producción conviene combinar el modelo con verificación posterior o reintentos.
- Tasa de falsos rechazos del 12,9% en pantallas: el modelo puede declarar que un elemento no existe aunque esté presente, lo que afecta a flujos automatizados que dependen del rechazo.
- El ajuste específico sobre juegos puede sesgar el comportamiento hacia tableros renderizados; el rendimiento en pantallas reales debe validarse por dominio.
- No se detalla el contexto máximo soportado, lo que limita el diseño de conversaciones multi-turno largas.
- Idiomas cubiertos: inglés, turco, alemán, japonés, coreano y chino; no se declara soporte de español.
- Licencia Apache-2.0 permite uso comercial, pero el benchmark DeixisBench está bajo CC BY 4.0 y requiere atribución.
- No se documentan sesgos específicos ni tasas de alucinación más allá de las métricas de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Modelo base Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Ollama: https://ollama.com/mertkayacs/deixis-4b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-Games
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
