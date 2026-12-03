# allenai/molmoweb2_27B

## Resumen

MolmoWeb2-27B es un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon, publicado en diciembre de 2026. Se trata del modelo final de la familia MolmoWeb2 (que también incluye variantes de 4B y 9B), obtenido mediante ajuste fino supervisado y aprendizaje por refuerzo online sobre Qwen3.5-27B. Su función es actuar como agente de navegación visual: recibe una instrucción en lenguaje natural, observa una captura de pantalla de la página actual y emite la siguiente acción del navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea.

El modelo emplea una arquitectura multimodal derivada de un transformer de 27 000 millones de parámetros con capacidad de procesamiento imagen-texto, entrenado con secuencias de hasta 16 384 tokens. Según la model card, supera a todos los agentes web de pesos abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se sitúa a la altura de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4.

Su relevancia radica en que Ai2 libera de forma completa el modelo, los datos de entrenamiento, el pipeline de generación de datos, el código de entrenamiento y el informe técnico, bajo licencia Apache 2.0. Esto lo convierte en una referencia para investigación en agentes web y automatización de navegador con pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-27B |
| Parametros totales | 27B (el repositorio declara 3.054.832 en safetensors, dato inconsistente con la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens de entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-27B parte de Qwen3.5-27B, un transformer multimodal de 27 000 millones de parámetros. El modelo recibe como entrada una instrucción en lenguaje natural, una única captura de pantalla de la página actual y las 30 acciones pasadas más recientes, y produce como salida la traza de razonamiento del modelo junto con la siguiente acción del navegador. Las acciones se emiten en el formato estándar de llamada a herramienta de Qwen, lo que permite servirlo con motores de inferencia como vLLM y SGLang a través de un endpoint compatible con OpenAI usando el parser de tool-calling de Qwen.

El entrenamiento se desarrolla en tres etapas: un primer ajuste fino supervisado (Stage 1 SFT) sobre trayectorias de navegación web destiladas, un segundo ajuste fino supervisado (Stage 2 SFT) que sirve como punto de partida para el refuerzo, y finalmente aprendizaje por refuerzo online (GRPO) sobre sitios web en vivo, que produce el modelo final. Los conjuntos de datos empleados son MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. Ai2 publica además el pipeline de generación de datos y el código de entrenamiento para reproducibilidad.

## Capacidades

- Generación de acciones de navegador a partir de capturas de pantalla: clic, escritura, desplazamiento y visita de URL.
- Razonamiento multi-paso: emite una traza de pensamiento antes de cada acción y mantiene el contexto de las 30 acciones previas.
- Soporte de tool calling / function calling en el formato estándar de Qwen, compatible con endpoints OpenAI.
- Actuación como agente visual autónomo: repite el ciclo observar-actuar hasta completar la tarea.
- Comprensión de imágenes de interfaz de usuario (pipeline image-text-to-text).
- Capacidades de VQA (visual question answering) y grounding derivadas de los datasets de entrenamiento.
- Capacidad de servir como componente de navegación dentro de sistemas mayores.
- Idioma: únicamente inglés.

## Casos de uso

- Búsqueda de información en la web: el agente recibe una instrucción como "encuentra el precio de X en esta tienda" y navega por las páginas emitiendo clics y desplazamientos hasta localizar el dato, aprovechando su ventana de 16 384 tokens para mantener el historial de acciones.
- Compra automatizada: dado un objetivo de compra, el modelo interactúa con catálogos, selecciona productos y rellena formularios de pedido paso a paso sobre la captura de pantalla actual.
- Rellenado de formularios: el agente interpreta los campos visibles en la captura y emite las acciones de escritura y clic necesarias para completar formularios web de varios pasos.
- Automatización de tareas repetitivas de navegador: integrado en un harness de navegador, ejecuta flujos como consultas periódicas o extracción de datos de paneles web.
- Componente de navegación en sistemas mayores: se puede incorporar como módulo de browsing dentro de un pipeline multiagente, emitiendo acciones en formato tool-call que el orquestador interpreta.
- Evaluación e investigación en agentes web: al liberarse datos, pipeline y código, sirve como base reproducible para estudiar agentes visuales y para ajuste fino posterior en dominios web específicos.
- Atención al cliente con navegación: el agente puede consultar el estado de un pedido o una cuenta navegando por el portal del cliente a partir de una instrucción en lenguaje natural.

## Benchmarks y rendimiento

La model card indica que MolmoWeb2-27B supera a todos los agentes web de pesos abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que está a la altura de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4. Sin embargo, no se proporcionan en la información disponible las cifras concretas de estos benchmarks.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 54,7 GB en safetensors, lo que orienta sobre el orden de magnitud en precisión completa.
- GPU recomendadas: no disponible de forma explícita; por tamaño (27B), cabe esperar necesidad de GPU de centro de datos como A100 o H100 para inferencia en precisión completa.
- Viabilidad en GPU de consumo: no disponible; con cuantización podría ser posible en GPUs de consumo de gama alta, pero no se confirma en la información.
- Opciones de despliegue: vLLM y SGLang mediante endpoint compatible con OpenAI y el parser de tool-calling de Qwen; también transformers (librería declarada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-27B | 27B | 16 384 tokens | Supera a agentes web abiertos de tamaño similar; a la par de GLM 5.3 Flash y GPT-5.4 (sin cifras) | Apache 2.0 | Pesos abiertos en Hugging Face |
| MolmoWeb2-9B | 9B | No disponible | Variante menor de la misma familia | Apache 2.0 | Pesos abiertos |
| MolmoWeb2-4B | 4B | No disponible | Variante menor de la misma familia | Apache 2.0 | Pesos abiertos |
| GLM 5.3 Flash | Aproximadamente 12 veces el tamaño de 27B | No disponible | Comparable según la model card | No disponible | No disponible |
| GPT-5.4 | No disponible | No disponible | Comparable según la model card | Propietaria | API |

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés, lo que limita su uso en entornos en castellano sin adaptación.
- Contexto limitado a 16 384 tokens y a una única captura de pantalla por paso, con solo las 30 acciones previas como historial.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la selección de acciones, especialmente en interfaces complejas o cambiantes.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre sitios web en vivo, puede heredar sesgos de los datos de navegación.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 lo destina a investigación y uso educativo conforme a sus Responsible Use Guidelines.
- El dato de parámetros en safetensors (3.054.832) es inconsistente con los 27B declarados en la model card; conviene verificar antes de planificar el despliegue.
- No se documentan requisitos de hardware ni latencias, lo que dificulta la planificación de producción.
- El modelo está diseñado como agente de navegación; su uso fuera de ese dominio (generación de texto general, código) no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_27B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Checkpoint Stage 1: https://huggingface.co/allenai/molmoweb2_27B_stage1
- Checkpoint Stage 2: https://huggingface.co/allenai/molmoweb2_27B_stage2
- Variante 9B: https://huggingface.co/allenai/molmoweb2_9B
- Variante 4B: https://huggingface.co/allenai/molmoweb2_4B
