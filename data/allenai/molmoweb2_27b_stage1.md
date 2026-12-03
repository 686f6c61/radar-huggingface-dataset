# allenai/molmoweb2_27B_stage1

## Resumen

MolmoWeb2-27B (Stage 1 SFT) es un checkpoint intermedio de la familia MolmoWeb2, un conjunto de agentes web multimodales completamente abiertos desarrollados por el Allen Institute for AI (Ai2) en colaboracion con la Universidad de Washington y la Universidad Carnegie Mellon. El modelo parte de Qwen3.5-27B y se especializa en automatizacion de navegador: recibe una instruccion en lenguaje natural, una captura de pantalla de la pagina actual y las 30 acciones previas, y emite como tool call la siguiente accion del navegador (clic, escritura, scroll, visita de URL, etc.), repitiendo el bucle hasta completar la tarea.

Este repositorio concreto contiene unicamente el checkpoint de la etapa 1 de supervised fine-tuning (26.000 pasos sobre trayectorias de navegacion web destiladas, mezcladas con datos de grounding y de pregunta-respuesta sobre capturas). No incluye la etapa 2 de SFT ni el reinforcement learning final; se publica para investigacion y reproducibilidad, y el modelo recomendado para uso como agente es `allenai/molmoweb2_27B`.

La relevancia del lanzamiento radica en su caracter completamente abierto: Ai2 libera pesos, datos de entrenamiento, pipeline de generacion de datos, codigo de entrenamiento e informe tecnico bajo licencia Apache 2.0. La familia se ofrece en 4B, 9B y 27B parametros, lo que permite elegir el tamano segun el presupuesto de computo del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen3.5-27B |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.5-27B. La entrada combina una instruccion de tarea en lenguaje natural, una unica captura de pantalla del estado actual de la pagina y las 30 acciones mas recientes del historial; la salida es la traza de razonamiento del modelo seguida de la siguiente accion del navegador expresada como tool call. El entrenamiento se realizo con secuencias de hasta 16.384 tokens.

Este checkpoint corresponde a la etapa 1 de SFT: 26.000 pasos sobre trayectorias de navegacion web destiladas, mezcladas con datos de grounding y de pregunta-respuesta sobre capturas de pantalla, empleando los datasets MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. La etapa 2 de SFT y el reinforcement learning online (GRPO) sobre sitios web en vivo se aplican en checkpoints posteriores de la familia; no estan incluidos en este repositorio. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Automatizacion de navegador: genera la siguiente accion web (clic, escritura, scroll, visita de URL) a partir de una captura de pantalla y la instruccion de la tarea.
- Tool calling / function calling: las acciones del navegador se emiten como llamadas a herramientas.
- Razonamiento multi-paso: mantiene un historial de las 30 acciones previas para decidir el siguiente paso.
- Comprension de capturas de pantalla: interpretacion visual del estado de la pagina.
- Grounding visual: localizacion de elementos en la interfaz, entrenado con datos especificos de grounding.
- Pregunta-respuesta sobre capturas: capacidad entrenada explicitamente con MolmoWebMix2-VQA.
- Traza de razonamiento (thinking trace) antes de emitir la accion.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Automatizacion de pruebas end-to-end de aplicaciones web: el agente puede recorrer flujos de usuario reales sobre capturas de pantalla y emitir acciones, util para validar regresiones en interfaces sin selectores fragiles.
- Extraccion de datos de portales web: navegar formularios y paginas con estructura variable usando la comprension visual de la captura en lugar de scraping basado en DOM.
- Asistentes de compra o comparacion de precios: el agente puede visitar tiendas, leer la pagina renderizada y completar pasos de busqueda y filtrado mediante tool calls.
- Investigacion sobre agentes web: al ser un checkpoint intermedio con datos, pipeline y codigo publicados, sirve como punto de partida reproducible para estudiar SFT y RL en navegacion.
- Rellenado automatizado de formularios internos: interpretar la captura del formulario y emitir acciones de escritura y clic secuenciales.
- Monitorizacion de portales y tareas de back-office: ejecutar rutinas repetitivas de navegacion (consultas, descargas, verificaciones) sobre interfaces web.
- Generacion de datos de entrenamiento para agentes: usar las trayectorias producidas por el modelo como fuente para destilar otros agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint intermedio en la informacion disponible. La model card indica que los modelos finales (RL) de la familia superan a agentes web open-weight de tamano similar en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, pero no se proporcionan cifras numericas para este Stage 1 SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 B parametros en safetensors, los pesos en precision de 16 bits ocupan aproximadamente 54,7 GB; en cuantizacion de 8 bits rondarian 27 GB y en 4 bits unos 14 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para precision completa en 16 bits se requiere al menos una GPU de 80 GB (A100, H100) o varias GPUs con paralelismo de tensor.
- GPU de consumo: no cabe en GPU de consumo en 16 bits; con cuantizacion agresiva podria intentarse en tarjetas de 24 GB (RTX 4090), aunque no hay datos publicados de soporte ni rendimiento.
- Opciones de despliegue: transformers (libreria oficial indicada); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MolmoWeb2-27B Stage 1 (este) | 27,36 B | 16.384 tokens de entrenamiento | Apache 2.0 | Hugging Face | Checkpoint intermedio SFT |
| MolmoWeb2-27B (final RL) | 27 B | no disponible | Apache 2.0 | Hugging Face | Version recomendada como agente |
| MolmoWeb2-9B (final RL) | 9 B | no disponible | Apache 2.0 | Hugging Face | Menor coste de computo |
| MolmoWeb2-4B (final RL) | 4 B | no disponible | Apache 2.0 | Hugging Face | Opcion mas ligera de la familia |

La model card menciona comparaciones con GLM 5.3 Flash (aproximadamente 12 veces mayor) y GPT-5.4, pero sin cifras detalladas en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: no incluye Stage 2 SFT ni RL; no debe usarse como agente en produccion, sino el modelo final `allenai/molmoweb2_27B`.
- Solo ingles: no se declara soporte de otros idiomas.
- Una unica captura de pantalla por paso: no procesa video ni secuencias visuales continuas.
- Ventana de historial limitada a las 30 acciones previas.
- Riesgo de alucinacion en la interpretacion de la interfaz y en la eleccion de acciones, especialmente en paginas no vistas durante el entrenamiento.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 recomienda el uso para investigacion y educacion conforme a sus Responsible Use Guidelines.
- No se publican datos de cuantizacion ni de rendimiento en hardware de consumo, por lo que el despliegue eficiente requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_27B_stage1
- Modelo final recomendado: https://huggingface.co/allenai/molmoweb2_27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Coleccion de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Guias de uso responsable de Ai2: https://allenai.org/responsible-use
