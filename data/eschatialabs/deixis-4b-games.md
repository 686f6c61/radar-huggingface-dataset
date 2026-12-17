# eschatialabs/Deixis-4B-Games

## Resumen

Deixis-4B-Games es un modelo de vision-lenguaje de 4,54 mil millones de parametros desarrollado por Eschatia Labs, especializado en grounding de interfaz grafica (GUI grounding) y, en esta variante, en tableros de juegos. Se trata de un ajuste fino de Deixis-4B sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield), manteniendo las capacidades originales de apuntar, dibujar cajas, arrastrar y rechazar objetivos ausentes sobre capturas de pantalla de aplicaciones.

El modelo resuelve un problema concreto de los agentes de ordenador: localizar elementos en una imagen y devolver coordenadas precisas en una rejilla de 0 a 1.000, con la posibilidad de declarar que un objetivo no existe. Su relevancia radica en que ofrece estas capacidades en un tamano reducido (apto para una GPU de consumo e incluso para ejecucion en navegador en la variante de 0,8B), con pesos, codigo y receta de entrenamiento bajo licencia Apache-2.0.

La arquitectura se etiqueta como `qwen3_5` en los metadatos del Hub, con pipeline `image-text-to-text` y soporte para seis idiomas: ingles, turco, aleman, japones, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (etiqueta `qwen3_5` en el Hub) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existen builds en Ollama, LM Studio y Docker Hub) |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de), japones (ja), coreano (ko), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers); builds adicionales en Ollama, LM Studio, Docker Hub y ModelScope |

## Arquitectura y entrenamiento

Deixis-4B-Games es un ajuste fino de Deixis-4B (a su vez derivado de Deixis-4B/0.5) sobre cuatro juegos de tablero: Fourfall (cuatro en raya, tablero de 7x6), Stickrows (Nim con filas de 1, 3, 5 y 7 palos), Threefold (tres en raya, 3x3) y Minefield (puzzle de logica tipo buscaminas, 9x9 y 16x16). Cada juego se renderiza con el mismo estilo visual que las pantallas de aplicaciones y se empareja con un solucionador exacto, lo que permite generar supervision de alta precision para las tareas de apuntado.

El modelo conserva el formato de respuesta de la familia Deixis: un objeto JSON sobre una rejilla de 0 a 1.000 con cuatro formas de respuesta (click, box, drag y rechazo mediante `{"not_found": true}`). Para obtener pixeles se multiplica x por el ancho y se divide entre 1.000, y de forma analoga para y con la altura. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Grounding de tableros de juegos: apuntado a celdas, palos, columnas y casillas con precision de punto (92,6% en el track de juegos de DeixisBench).
- Grounding de interfaz grafica: click, box y drag sobre capturas de pantalla de aplicaciones, con el mismo prompt y formato de respuesta que Deixis-4B.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no esta en la imagen (81,1% de rechazo correcto en el test general y 97,0% en el track de juegos).
- Salida estructurada en JSON sobre rejilla normalizada 0-1.000, facil de parsear por un agente.
- Capacidades multilingues en seis idiomas (en, tr, de, ja, ko, zh) para las instrucciones.
- Vision-lenguaje conversacional (pipeline `image-text-to-text`).
- Integracion en flujos de agentes de ordenador: el modelo actua como modulo de percepcion y localizacion dentro de un bucle de automatizacion.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo localiza botones, entradas de menu y campos de texto en capturas de pantalla y devuelve coordenadas en la rejilla 0-1.000, que el agente convierte a pixeles para ejecutar clicks reales.
- RPA y pruebas de interfaz: en pipelines de test automatizado, el modelo puede apuntar a elementos por descripcion en lenguaje natural ("el icono de Tests") en lugar de depender de selectores fragiles, y rechazar objetivos inexistentes para evitar falsos positivos.
- Agentes de navegador web: integrado en un bucle de captura de pantalla y accion, permite hacer click, arrastrar y encuadrar elementos de paginas renderizadas, con soporte de rechazo cuando el elemento no esta visible.
- Agentes de juego: con 92,6% de precision de punto en el track de juegos, el modelo puede seleccionar casillas y piezas en Fourfall, Threefold, Stickrows y Minefield, habilitando bots que juegan a partir de la imagen del tablero.
- Accesibilidad: descripcion y localizacion de controles de interfaz para usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a coordenadas de accion.
- Ejecucion en el borde (edge): al ser un modelo de 4,54B y existir builds para Ollama, LM Studio y Docker Hub, puede desplegarse en un portatil con GPU de consumo para automatizacion local sin envio de capturas a la nube.
- Automatizacion de escritorio multilingue: instrucciones en turco, aleman, japones, coreano o chino para equipos y usuarios de esas comunidades.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 (test) | Click accuracy (refusal prompt) | 50,9 |
| GUI grounding | DeixisBench test v2 (test) | Box IoU50 | 47,5 |
| GUI grounding | DeixisBench test v2 (test) | Drag accuracy | 42,3 |
| GUI grounding | DeixisBench test v2 (test) | Absent targets refused | 81,1 |
| GUI grounding | DeixisBench test v2 (test) | Present targets refused (menor es mejor) | 12,9 |
| Game board grounding | DeixisBench games track (games) | Point accuracy | 92,6 |
| Game board grounding | DeixisBench games track (games) | Box IoU50 | 69,5 |
| Game board grounding | DeixisBench games track (games) | Absent targets refused | 97,0 |

La model card indica ademas que, respecto a su modelo padre Deixis-4B/0.5, la precision de punto en los cuatro juegos sube del 62,5% al 92,6% y el box IoU50 del 20,7% al 69,5%; el rechazo de objetivos ausentes en tableros pasa del 37,0% al 97,0% sobre 600 items. En el subconjunto compartido de DeixisBench, el padre Deixis-4B alcanza 46,2% de box IoU50 y 37,0% de drag accuracy, el mejor de nueve modelos comparados, con 70,6% de rechazo de ausentes y 4,3% de falsos rechazos, frente a Qwen3-VL-4B con 73,9% de rechazo y 34,2% de falsos rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano, un modelo de 4,54B en FP16 requiere del orden de 9-10 GB de VRAM solo para pesos; en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a 5-6 GB y 3-4 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion. El autor indica que el modelo es "lo bastante pequeno para ejecutarse en una sola GPU de consumo"; la variante Deixis-0.8B esta pensada para ejecutarse en navegador.
- Cabe en GPU de consumo: si, segun la model card; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: transformers (libreria declarada), Ollama (`mertkayacs/deixis-4b-games`), LM Studio (`mertkayaai/deixis-4b-games`), Docker Hub (`mertkayacs/deixis-4b-games`) y ModelScope (`mertkayaai/Deixis-4B-Games`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding GUI (DeixisBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-Games | 4,54B | No disponible | 50,9 click acc.; 47,5 box IoU50; 42,3 drag acc. (test v2); 92,6 point acc. en juegos | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B (padre) | No disponible | No disponible | 46,2 box IoU50; 37,0 drag acc. en subconjunto compartido; 70,6% rechazo ausentes; 4,3% falsos rechazos | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | 4B (aprox.) | No disponible | 73,9% rechazo ausentes; 34,2% falsos rechazos | No disponible | No disponible |
| UI-Venus-1.5 | No disponible | No disponible | Mayor precision de click que Deixis, segun la model card | No disponible | No disponible |

La model card senala que Deixis-4B supera en box y drag a todos los modelos abiertos probados, incluidos modelos de hasta 32B, y que dos modelos UI-Venus-1.5 tienen mayor precision de click. No se dispone de mas datos numericos de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- La precision de click en el test general es del 50,9%, y la de drag del 42,3%: insuficiente para automatizacion sin supervision o sin mecanismos de recuperacion.
- Tasa de falsos rechazos del 12,9% sobre objetivos presentes en el test general: el agente puede negarse a actuar sobre elementos que si existen.
- El rendimiento en juegos (92,6% de precision de punto) no es extrapolable a interfaces de aplicaciones reales.
- No se han publicado datos sobre sesgos, riesgo de alucinacion fuera del dominio de grounding, ni sobre el comportamiento con imagenes fuera de distribucion.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- El soporte multilingue se limita a los seis idiomas declarados; no hay datos sobre calidad por idioma.
- La licencia Apache-2.0 permite uso comercial, pero el benchmark DeixisBench se distribuye bajo CC BY 4.0, con obligacion de atribucion.
- No se especifican requisitos de hardware oficiales ni latencias, por lo que el dimensionamiento en produccion debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Modelo base Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Ollama: https://ollama.com/mertkayacs/deixis-4b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-Games
- Sitio del proyecto: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
