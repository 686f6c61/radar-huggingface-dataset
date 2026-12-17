# allenai/molmoweb2_27B

## Resumen

MolmoWeb2-27B es un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) en colaboracion con la Universidad de Washington y la Universidad Carnegie Mellon. Se trata de un modelo de 27.000 millones de parametros afinado a partir de Qwen3.5-27B, disenado especificamente para automatizar la navegacion web: recibe una instruccion en lenguaje natural, observa una captura de pantalla de la pagina actual y emite la siguiente accion del navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea.

Forma parte de la familia MolmoWeb2, publicada en cuatro tamanos (2B, 4B, 9B y 27B). Esta version de 27B corresponde al checkpoint final tras entrenamiento con refuerzo (RL). La relevancia actual reside en que Ai2 libera de forma completamente abierta no solo los pesos (licencia Apache 2.0), sino tambien los datos de entrenamiento, el pipeline de generacion de datos, el codigo de entrenamiento y un informe tecnico, lo que la convierte en una alternativa reproducible a agentes web propietarios.

El modelo se entrena con secuencias de hasta 16.384 tokens, procesa entradas de tipo imagen-texto y emite sus acciones en el formato estandar de tool calling de Qwen, lo que permite servirlo con motores de inferencia como vLLM o SGLang a traves de endpoints compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), afinado desde Qwen3.5-27B; no se detalla si el backbone es denso o MoE |
| Parametros totales | 27B (recuento sin verificar segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado con secuencias de hasta 16.384 tokens; longitud maxima de contexto en inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-27B es un modelo multimodal de tipo imagen-texto que parte de Qwen3.5-27B y se especializa en control de navegador. La entrada en cada paso es una instruccion en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones anteriores mas recientes. La salida es la traza de razonamiento del modelo (etiquetas think) seguida de la siguiente accion del navegador, expresada como llamada a herramienta (clic, escritura, desplazamiento, visita de URL, etc.).

El entrenamiento se desarrolla en dos fases supervisadas (Stage 1 SFT y Stage 2 SFT) sobre trayectorias de navegacion destiladas, seguidas de una fase final de aprendizaje por refuerzo en linea (GRPO) sobre sitios web reales. Los checkpoints intermedios de cada etapa se publican para investigacion y reproducibilidad, siendo Stage 2 el punto de partida del RL. Los conjuntos de datos asociados son MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de acciones de navegador a partir de capturas de pantalla: clic, escritura, desplazamiento, visita de URL y otras acciones, emitidas como llamadas a herramienta en el formato estandar de Qwen.
- Razonamiento visual y traza de pensamiento (etiquetas think) antes de emitir cada accion.
- Soporte de tool calling / function calling compatible con endpoints OpenAI a traves de vLLM y SGLang.
- Ejecucion multi-paso: el agente repite el ciclo observacion-accion hasta completar la tarea, manteniendo las 30 acciones previas mas recientes en el contexto.
- Comprension de instrucciones en lenguaje natural de una sola instruccion por tarea.
- Capacidades de grounding visual (conjunto MolmoWebMix2-Grounding) y respuesta visual a preguntas (MolmoWebMix2-VQA).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Automatizacion de tareas repetitivas en portales web: el agente recibe una instruccion como "rellena el formulario de solicitud con estos datos" y ejecuta clics y escritura sobre la pagina, manteniendo el estado mediante las 30 acciones previas en contexto.
- Testing end-to-end de aplicaciones web: integrado en un harness de navegador, el modelo puede recorrer flujos de usuario (registro, compra, busqueda) y detectar pasos fallidos, sirviendo como generador de trazas de prueba.
- Extraccion de informacion de sitios sin API: el agente navega, desplaza y localiza datos concretos en paginas renderizadas visualmente, util cuando el contenido no es accesible por scraping estatico.
- Asistentes de compra y comparacion de productos: con instrucciones como "encuentra el portatil mas barato con 32 GB de RAM", el modelo visita URLs, compara fichas y emite acciones de navegacion hasta localizar la oferta.
- Rellenado de formularios administrativos y de onboarding: el agente interpreta la captura de pantalla, identifica campos y escribe valores proporcionados en la instruccion, reduciendo la intervencion manual en procesos internos.
- Investigacion sobre agentes web reproducibles: al liberarse datos, pipeline y codigo de entrenamiento, el modelo sirve como base para estudios de RL en entornos reales y para comparativas abiertas frente a agentes propietarios.
- Automatizacion de tareas de atencion al cliente en back-office: consulta de pedidos, modificacion de direcciones o cancelaciones sobre paneles web internos, siempre que el entorno permita acceso controlado.

## Benchmarks y rendimiento

La model card indica que, en todos los tamanos, MolmoWeb2 supera a todos los agentes web de pesos abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que esta a la par de GLM 5.3 Flash (aproximadamente 12 veces su tamano) y de GPT-5.4. Sin embargo, no se han publicado en la informacion disponible las cifras numericas concretas de esos benchmarks para el modelo de 27B.

| Benchmark | MolmoWeb2-27B | Comparativa |
|---|---|---|
| WebVoyager | no disponible | supera a agentes abiertos similares segun la model card |
| Online-Mind2Web | no disponible | supera a agentes abiertos similares segun la model card |
| DeepShop | no disponible | supera a agentes abiertos similares segun la model card |
| Odysseys | no disponible | supera a agentes abiertos similares segun la model card |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 27B en safetensors, la inferencia en precision completa requiere del orden de 54 GB o mas, y en cuantizacion de 8 bits alrededor de 27-30 GB; estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo encaja en A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU solo cabria mediante cuantizacion agresiva (por ejemplo, RTX 4090 de 24 GB con cuantizacion de 4 bits), sin datos oficiales que lo confirmen.
- Opciones de despliegue: vLLM y SGLang con endpoint compatible con OpenAI y el parser de tool calling de Qwen, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-27B | 27B | 16.384 tokens de entrenamiento | Supera a agentes abiertos similares; a la par de GLM 5.3 Flash y GPT-5.4 segun la model card | Apache 2.0 | Pesos, datos, codigo e informe abiertos |
| MolmoWeb2-9B | 9B | 16.384 tokens de entrenamiento | Supera a agentes abiertos similares de su tamano segun la model card | Apache 2.0 | Pesos abiertos |
| GLM 5.3 Flash | aproximadamente 12 veces el tamano de 27B | no disponible | A la par con MolmoWeb2-27B segun la model card | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | A la par con MolmoWeb2-27B segun la model card | Propietaria | API |

## Limitaciones y advertencias

- El modelo solo soporta ingles; las instrucciones o paginas en otros idiomas no estan cubiertas oficialmente.
- Esta disenado para una unica instruccion por tarea y recibe una sola captura de pantalla por paso, con las 30 acciones previas como unico historial; tareas muy largas pueden degradarse.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la seleccion de elementos de la pagina, lo que puede provocar acciones erroneas en sitios reales.
- Es un agente que actua sobre sitios en vivo; en produccion requiere sandboxing, limites de permisos y supervision para evitar acciones no deseadas (compras, envios de formularios, cambios de datos).
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a las Responsible Use Guidelines de Ai2 y declara el modelo destinado a investigacion y educacion.
- No se documentan sesgos conocidos ni cuantizaciones oficiales; la longitud maxima de contexto en inferencia no esta especificada.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face, por lo que el tamano efectivo de los pesos no debe inferirse de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_27B
- Informe tecnico: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Checkpoint Stage 1 (27B): https://huggingface.co/allenai/molmoweb2_27B_stage1
- Checkpoint Stage 2 (27B): https://huggingface.co/allenai/molmoweb2_27B_stage2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
