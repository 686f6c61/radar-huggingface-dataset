# eschatialabs/Deixis-0.8B-Games

## Resumen

Deixis-0.8B-Games es un modelo de visión-lenguaje especializado en *grounding* de interfaz gráfica (GUI grounding) y tableros de juego, desarrollado por Eschatia Labs. Se trata de un ajuste fino de Deixis-0.8B sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield), manteniendo la capacidad de apuntar, dibujar cajas, arrastrar y rechazar objetivos ausentes sobre pantallas de aplicaciones. El modelo resuelve el problema de localizar elementos concretos en capturas de pantalla y devolver coordenadas precisas en un formato JSON estandarizado, algo crítico para agentes de automatización de escritorio, RPA y testing de UI.

Con 852.985.920 parámetros (aproximadamente 0,85B) y una arquitectura basada en Qwen3.5, el modelo está diseñado para ejecutarse en el borde (edge) e incluso en el navegador, lo que lo hace atractivo para despliegues con recursos limitados. Su ventana de contexto y detalles de cuantización no están disponibles en la información proporcionada.

La relevancia actual del modelo radica en su enfoque en el rechazo de objetivos ausentes (83,9% en el track GUI y 91,7% en el track de juegos), una capacidad poco común en modelos pequeños que reduce las alucinaciones en tareas de automatización. Además, su licencia Apache-2.0 y la apertura de los generadores de juegos y solucionadores exactos lo convierten en una solución completa para investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (vision-language, transformer multimodal) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal de visión-lenguaje. Se trata de un ajuste fino de Deixis-0.8B (que a su vez deriva de Deixis-0.8B/0.5) sobre cuatro juegos de tablero renderizados de forma similar a pantallas de aplicación y emparejados con solucionadores exactos. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se menciona el uso de DeixisBench como benchmark de evaluación.

La innovación técnica principal es la capacidad de rechazo explícito mediante la respuesta `{"not_found": true}` cuando el objetivo no está presente, junto con la conservación de las cuatro formas de respuesta del modelo padre: click, box, drag y refusal, todas sobre una rejilla normalizada de 0 a 1.000. El entrenamiento incluye instrucciones en seis idiomas y se apoya en generadores de juegos y solucionadores exactos publicados bajo Apache-2.0. No se dispone de información sobre el uso de RLHF o DPO.

## Capacidades

- Grounding de tableros de juego: apunta a celdas, palos, columnas y casillas en Fourfall, Stickrows, Threefold y Minefield.
- Grounding de pantallas de aplicación: click, box y drag sobre elementos de UI.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no está en la captura.
- Formato de respuesta JSON estandarizado en rejilla 0-1.000 para click, box y drag.
- Soporte multilingüe de instrucciones en inglés, turco, alemán, japonés, coreano y chino.
- Capacidad de ejecución en el borde y en el navegador por su tamaño reducido.
- No se menciona soporte explícito de tool calling, agentes multi-paso ni modos de razonamiento extendido.

## Casos de uso

- Automatización de pruebas de UI: el modelo puede localizar botones, campos y elementos de menú en capturas de pantalla para generar acciones de click o drag en pipelines de testing, gracias a su capacidad de devolver coordenadas precisas y rechazar elementos ausentes.
- Agentes de escritorio y RPA: integrado en flujos de automatización de tareas repetitivas, el modelo identifica controles en pantallas de aplicaciones y devuelve las coordenadas necesarias para interactuar con ellos, con la ventaja de ejecutarse en hardware modesto.
- Asistentes de accesibilidad: descripción y localización de elementos de interfaz para usuarios con discapacidad visual, usando las capacidades de grounding y el rechazo cuando el elemento no está visible.
- Automatización de navegador: un agente web puede usar el modelo para localizar enlaces, botones y campos de formulario en capturas de páginas, con soporte multilingüe para instrucciones en seis idiomas.
- Agentes de juego: el modelo puede jugar a Fourfall, Stickrows, Threefold y Minefield apuntando a las celdas correctas del tablero, como demuestra el ejemplo de cuatro turnos de Fourfall en la model card.
- Testing de localización: verificación de que los elementos de UI aparecen en las posiciones esperadas en distintas resoluciones e idiomas, aprovechando la rejilla normalizada 0-1.000.
- Despliegue en el borde: aplicaciones de escritorio o extensiones de navegador que necesitan grounding visual sin conexión a la nube, gracias a su tamaño de 0,85B parámetros y su disponibilidad en Ollama, LM Studio y Docker Hub.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 | Click accuracy (refusal prompt) | 36,6% |
| GUI grounding | DeixisBench test v2 | Box IoU50 | 31,8% |
| GUI grounding | DeixisBench test v2 | Drag accuracy | 31,7% |
| GUI grounding | DeixisBench test v2 | Absent targets refused | 83,9% |
| GUI grounding | DeixisBench test v2 | Present targets refused (menor es mejor) | 20,0% |
| Game board grounding | DeixisBench games track | Point accuracy | 83,0% |
| Game board grounding | DeixisBench games track | Box IoU50 | 41,3% |
| Game board grounding | DeixisBench games track | Absent targets refused | 91,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 0,85B parámetros, se estima que en fp16 requiere aproximadamente 1,7 GB y en cuantizaciones de 4 bits podría caber en menos de 1 GB, aunque no se confirman estos datos.
- GPU recomendadas: no disponible; por su tamaño, es probable que funcione en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no se especifica.
- Cabe en GPU de consumo: sí, por su tamaño reducido, aunque no se detallan modelos concretos.
- Opciones de despliegue: transformers, Ollama, LM Studio, Docker Hub, ModelScope; también está diseñado para ejecutarse en el navegador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Deixis-0.8B-Games | 0,85B | no disponible | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub | Especializado en grounding de juegos y GUI, con rechazo |
| Deixis-0.8B | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo padre, sin ajuste en juegos |
| Deixis-4B | 4B (aprox.) | no disponible | Apache-2.0 | Hugging Face | Mayor precisión en box y drag según el autor |
| Qwen3-VL-4B | 4B (aprox.) | no disponible | no disponible | Hugging Face | Comparado en la model card; mayor tasa de falsos rechazos |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada, salvo las menciones cualitativas de la model card.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La tasa de falsos rechazos en objetivos presentes es del 20,0% en GUI grounding, lo que puede afectar a la fiabilidad en producción.
- La precisión de click en GUI grounding es del 36,6%, relativamente baja para tareas críticas.
- No se especifica la longitud de contexto, lo que limita la evaluación para conversaciones multi-turno largas.
- El modelo está especializado en juegos de tablero y grounding de UI; su rendimiento en otras tareas de visión-lenguaje no está documentado.
- Aunque la licencia es Apache-2.0, se recomienda revisar los términos de los datasets y generadores de juegos para uso comercial.
- Riesgo de alucinación en la localización de elementos no presentes, mitigado parcialmente por la capacidad de rechazo.
- No se dispone de información sobre sesgos conocidos.

## Enlaces

- [Hugging Face - Deixis-0.8B-Games](https://huggingface.co/eschatialabs/Deixis-0.8B-Games)
- [Sitio web](https://deixisai.com)
- [Demo](https://demo.deixisai.com)
- [Paper (ICAIIC 2027 submission)](https://deixisai.com/research)
- [GitHub - EschatiaLabs/Deixis](https://github.com/EschatiaLabs/Deixis)
- [Benchmark DeixisBench](https://huggingface.co/datasets/eschatialabs/DeixisBench)
- [Ollama](https://ollama.com/mertkayacs/deixis-0.8b-games)
- [LM Studio](https://lmstudio.ai/mertkayaai/deixis-0.8b-games)
- [Docker Hub](https://hub.docker.com/r/mertkayacs/deixis-0.8b-games)
- [ModelScope](https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-Games)
