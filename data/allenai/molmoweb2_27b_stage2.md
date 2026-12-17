# allenai/molmoweb2_27B_stage2

## Resumen

MolmoWeb2-27B (Stage 2 SFT) es un agente web multimodal especializado desarrollado por el Allen Institute for AI (Ai2) en colaboracion con la Universidad de Washington y la Universidad Carnegie Mellon. El modelo parte de Qwen3.5-27B y se ha afinado mediante supervisión sobre trayectorias de navegacion web destiladas, con el objetivo de que, dada una instruccion en lenguaje natural y una captura de pantalla de la pagina actual, emita la siguiente accion de navegador (clic, escritura, desplazamiento, visita de URL, etc.) como una llamada a herramienta, repitiendo el proceso hasta completar la tarea.

Este repositorio contiene el checkpoint intermedio de la fase 2 de SFT (una epoca, 3.521 pasos, sobre un conjunto de trayectorias de mayor calidad con datos de grounding y rechazo por seguridad). No se le ha aplicado aprendizaje por refuerzo; es el punto de partida para la fase de RL. Se publica para investigacion y reproducibilidad, y forma parte de la familia MolmoWeb2, disponible en tamanos de 2B, 4B, 9B y 27B, con modelos, datos, pipeline de generacion, codigo e informe tecnico liberados abiertamente.

El modelo es relevante porque los agentes web de pesos abiertos de este tamano son escasos y Ai2 libera todo el stack de entrenamiento bajo licencia Apache 2.0. El modelo final tras RL, segun la model card, supera a agentes web abiertos similares en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se situa a la altura de GLM 5.3 Flash (aproximadamente 12 veces mas grande) y de GPT-5.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-27B); entrada de texto e imagen, salida de texto y llamadas a herramienta |
| Parametros totales | 27B (segun model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta a las Responsible Use Guidelines de Ai2) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-27B se construye sobre Qwen3.5-27B, un modelo multimodal de tipo transformer que acepta texto e imagen como entrada. El agente recibe tres elementos: una instruccion de tarea en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones pasadas mas recientes. Produce como salida su traza de razonamiento (etiquetas think) y la siguiente accion de navegador, emitida como llamada a herramienta (click, scroll, type, visit URL, entre otras). El entrenamiento utiliza secuencias de hasta 16.384 tokens.

El proceso de entrenamiento consta de dos fases de SFT seguidas de RL. Este checkpoint corresponde a la fase 2 de SFT: una epoca, 3.521 pasos, sobre un conjunto de trayectorias de mayor calidad que incluye datos de grounding y de rechazo por seguridad. Los datos provienen de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. La fase posterior de RL se realiza con GRPO sobre sitios web en vivo. No se han aplicado tecnicas de RLHF ni DPO a este checkpoint.

## Capacidades

- Generacion de acciones de navegador como llamadas a herramienta (click, type, scroll, visit URL, etc.) a partir de instrucciones en lenguaje natural.
- Comprension visual de capturas de pantalla de paginas web para identificar elementos interactivos y el estado de la pagina.
- Razonamiento multi-paso: mantiene el historial de las 30 acciones mas recientes para planificar la siguiente accion.
- Traza de razonamiento explicita (etiquetas think) antes de emitir cada accion.
- Soporte de tool calling / function calling para la ejecucion de acciones en el navegador.
- Capacidad de grounding sobre elementos de la interfaz (entrenado con datos de grounding).
- Comportamiento de rechazo por seguridad (entrenado con datos de rechazo).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Automatizacion de tareas de navegador en produccion: el modelo recibe una instruccion en lenguaje natural y una captura de pantalla, y emite la siguiente accion como llamada a herramienta; puede integrarse en un bucle de agente que ejecute las acciones en un navegador headless y reinyecte la nueva captura hasta completar la tarea.
- Extraccion de datos de sitios web: para tareas de scraping asistido donde la estructura de la pagina cambia, el agente puede navegar, localizar elementos mediante grounding visual y recopilar informacion sin selectores fragiles.
- Pruebas de regresion de flujos web (QA end-to-end): el agente puede ejecutar flujos de usuario definidos en lenguaje natural (por ejemplo, "inicia sesion y compra el articulo X") y detectar roturas en la interfaz a partir de la captura de pantalla.
- Asistencia a usuarios en tareas web repetitivas: rellenado de formularios, busqueda y filtrado en portales, o navegacion por menus complejos, con el historial de 30 acciones para mantener el contexto de la tarea.
- Investigacion en agentes web: al ser un checkpoint intermedio de SFT con datos, pipeline y codigo liberados, sirve como punto de partida reproducible para experimentar con RL (GRPO) sobre sitios en vivo.
- Evaluacion comparativa de agentes: el modelo puede usarse como referencia en benchmarks como WebVoyager, Online-Mind2Web, DeepShop y Odysseys para comparar estrategias de prompting, ventanas de historial o tecnicas de grounding.
- Generacion de trayectorias sinteticas: el modelo puede generar acciones candidatas sobre capturas de pantalla para construir o ampliar conjuntos de datos de entrenamiento de agentes web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint intermedio en la informacion disponible. La model card indica que los modelos finales tras RL de la familia MolmoWeb2 superan a los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se situan a la altura de GLM 5.3 Flash y GPT-5.4, pero no proporciona cifras concretas para el checkpoint Stage 2 SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 54,7 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos en precision de entrenamiento; el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo usa la libreria transformers y la pipeline image-text-to-text; la model card no detalla otros motores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-27B (Stage 2 SFT) | 27B | 16.384 tokens | Agente web multimodal (checkpoint intermedio) | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-27B (final, RL) | 27B | 16.384 tokens | Agente web multimodal (modelo final) | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-9B / 4B / 2B (final, RL) | 9B / 4B / 2B | 16.384 tokens | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| GLM 5.3 Flash | no disponible | no disponible | Agente web (referencia citada en la model card) | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | Agente web (referencia citada en la model card) | propietaria | API |

La model card afirma que los modelos finales de MolmoWeb2 se situan a la altura de GLM 5.3 Flash (aproximadamente 12 veces su tamano) y de GPT-5.4 en los benchmarks evaluados, pero no se aportan cifras concretas en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de SFT sin RL aplicado; la model card recomienda usar el modelo final allenai/molmoweb2_27B como agente.
- Solo soporta ingles; las instrucciones en otros idiomas no estan cubiertas.
- La ventana de contexto de 16.384 tokens limita la longitud de las trayectorias y del historial de acciones (30 acciones recientes).
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la planificacion de acciones, especialmente en paginas no vistas durante el entrenamiento.
- Sesgos conocidos: no se detallan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta sujeto a las Responsible Use Guidelines de Ai2 y se declara destinado a investigacion y educacion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- No se han publicado resultados de benchmarks para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_27B_stage2
- Modelo final (RL): https://huggingface.co/allenai/molmoweb2_27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
