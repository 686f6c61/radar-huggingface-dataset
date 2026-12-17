# allenai/molmoweb2_4B_stage1

## Resumen

MolmoWeb2-4B (Stage 1 SFT) es un checkpoint intermedio de la familia MolmoWeb2, un conjunto de agentes web multimodales completamente abiertos desarrollados por el Allen Institute for AI (Ai2) junto con la Universidad de Washington y la Universidad Carnegie Mellon. El modelo parte de Qwen3.5-4B y se especializa en automatización de navegadores: recibe una instrucción en lenguaje natural, una captura de pantalla de la página actual y las 30 acciones previas, y emite como tool call la siguiente acción del navegador (clic, escritura, scroll, visita de URL, etc.).

Este repositorio concreto contiene únicamente el checkpoint de la etapa 1 de SFT (26.000 pasos sobre trayectorias de navegación destiladas, mezcladas con datos de grounding y VQA sobre capturas). No incluye la etapa 2 de SFT ni el entrenamiento por refuerzo (GRPO) sobre sitios web en vivo, por lo que se publica como punto de partida reproducible para investigación y para la etapa 2, no como agente final. Para uso como agente, la model card remite al modelo final `allenai/molmoweb2_4B`.

La relevancia actual reside en que Ai2 libera de forma abierta modelos, datos de entrenamiento, pipeline de generación de datos, código e informe técnico, con licencia Apache 2.0, en un momento en que los agentes de computer-use suelen ser propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) fine-tuned desde Qwen3.5-4B; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 5.174.964.736 (metadatos del Hub); la model card indica 4B |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (uso de investigacion y educativo segun las Responsible Use Guidelines de Ai2) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune multimodal de Qwen3.5-4B. La tarea se formula como un bucle de agente: entrada compuesta por la instruccion en lenguaje natural, una unica captura de pantalla del estado actual y las 30 acciones mas recientes; salida compuesta por la traza de razonamiento (etiquetas think) y la siguiente accion del navegador emitida como tool call. El entrenamiento de esta etapa 1 consiste en SFT supervisado durante 26.000 pasos sobre trayectorias de navegacion destiladas, mezcladas con datos de grounding y de respuesta a preguntas sobre capturas, procedentes de los datasets `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`.

La familia completa anade despues una etapa 2 de SFT y un entrenamiento de refuerzo online con GRPO sobre sitios web en vivo, que no estan aplicados a este checkpoint. La model card no detalla la composicion exacta del dataset, el numero total de tokens de entrenamiento ni innovaciones tecnicas adicionales de la arquitectura base.

## Capacidades

- Generacion de acciones de navegador como tool calls: click, escritura, scroll, visita de URL y otras acciones del navegador.
- Razonamiento visual sobre capturas de pantalla (comprension de la pagina actual).
- Grounding visual: localizacion de elementos de la interfaz sobre la imagen.
- Respuesta a preguntas visuales (VQA) sobre capturas de pantalla.
- Razonamiento multi-paso con memoria de las 30 acciones previas.
- Traza de razonamiento explicita mediante etiquetas think antes de cada accion.
- Soporte de tool calling / function calling para emitir acciones estructuradas.
- Capacidad multilingue: solo ingles.
- No se documentan capacidades de audio ni de vision sobre video.

## Casos de uso

- Investigacion en agentes web: usar el checkpoint como punto de partida reproducible para reproducir la etapa 1 de SFT y continuar con la etapa 2 y el RL, gracias a que Ai2 publica datos, pipeline y codigo.
- Automatizacion de tareas repetitivas en portales internos: el modelo observa la captura de la pagina y emite la siguiente accion (rellenar formularios, navegar menus) en un bucle controlado por un orquestador externo.
- Extraccion de informacion de paginas dinamicas: combinando las capacidades de VQA y grounding, el agente puede localizar y leer datos que no estan en el HTML estatico sino renderizados en pantalla.
- Pruebas de regresion de interfaz (UI QA): el agente ejecuta flujos definidos en lenguaje natural sobre una aplicacion web y registra las acciones emitidas para detectar roturas de flujo.
- Generacion de datos sinteticos de navegacion: al ser un checkpoint intermedio, puede emplearse para explorar trayectorias y ampliar datasets de entrenamiento de agentes.
- Asistencia a usuarios en tareas de compra o reserva (DeepShop y Odysseys son dominios evaluados por la familia): el modelo propone la siguiente accion en un sitio de comercio o viajes, siempre con supervision humana dado que es un checkpoint intermedio.
- Base para fine-tuning especifico de dominio: al estar bajo Apache 2.0 y en formato transformers, se puede adaptar a flujos web propietarios de una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint intermedio. La model card solo reporta que los modelos finales (tras RL) de la familia MolmoWeb2 superan a los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que estan a la par de GLM 5.3 Flash (aproximadamente 12 veces mas grande) y de GPT-5.4, sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.174.964.736 parametros en safetensors, en bf16 se situaria en torno a 10-11 GB de pesos mas la cache KV para contexto de hasta 16.384 tokens y las imagenes de entrada, por lo que conviene reservar al menos 16-24 GB en funcion de la longitud de contexto.
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en A100 40/80 GB, H100 y L40S para servido, y en RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y RTX 3090 con bf16 y contexto controlado; en GPUs de 12-16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| allenai/molmoweb2_4B_stage1 (este) | 5,17B (metadatos) / 4B (card) | 16.384 | Agente web multimodal, checkpoint SFT etapa 1 | Apache 2.0 | Publicado |
| allenai/molmoweb2_4B | 4B | 16.384 | Agente web multimodal final (SFT + RL) | Apache 2.0 | Publicado |
| allenai/molmoweb2_2B | 2B | 16.384 | Agente web multimodal final | Apache 2.0 | Publicado |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base multimodal | no disponible en la informacion | Publicado |

La comparativa de rendimiento frente a GLM 5.3 Flash y GPT-5.4 solo se reporta cualitativamente para el modelo final, no para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio: no ha recibido la etapa 2 de SFT ni el RL, por lo que su rendimiento como agente sera inferior al del modelo final `allenai/molmoweb2_4B`; la model card recomienda usar el final para tareas de agente.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en la interpretacion de capturas y en la eleccion de elementos de la interfaz, especialmente en paginas visualmente complejas o con estados dinamicos.
- La ventana de contexto de 16.384 tokens limita la longitud de las trayectorias y el numero de acciones recordadas (30 acciones previas).
- Licencia Apache 2.0, pero con la expectativa de uso de investigacion y educativo segun las Responsible Use Guidelines de Ai2; revisar antes de un despliegue comercial.
- Un agente de navegador puede ejecutar acciones con efectos reales (compras, envios de formularios); se recomienda supervision humana y sandboxing en produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- No hay datos publicados de cuantizacion, latencia ni throughput para planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_4B_stage1
- Modelo final: https://huggingface.co/allenai/molmoweb2_4B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
