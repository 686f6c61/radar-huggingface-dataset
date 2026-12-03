# allenai/molmoweb2_4B_stage1

## Resumen

MolmoWeb2-4B (Stage 1 SFT) es un checkpoint intermedio de entrenamiento del modelo MolmoWeb2-4B, un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon. El modelo parte de Qwen3.5-4B y se especializa en automatización de navegador: recibe una instrucción en lenguaje natural, una captura de pantalla de la página actual y las 30 acciones previas más recientes, y emite la siguiente acción del navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta.

Este repositorio contiene únicamente el checkpoint de la etapa 1 de ajuste supervisado (SFT), tras 26.000 pasos sobre trayectorias de navegación web destiladas, mezcladas con datos de grounding y de preguntas y respuestas sobre capturas de pantalla. No incluye la etapa 2 de SFT ni el aprendizaje por refuerzo (RL), por lo que no debe emplearse como agente final: para ello existe el modelo [allenai/molmoweb2_4B](https://huggingface.co/allenai/molmoweb2_4B). Se publica para investigación y reproducibilidad.

La familia MolmoWeb2 se ofrece en tamaños de 4B, 9B y 27B, con licencia Apache 2.0 y liberación completa de modelos, datos, pipeline de generación de datos, código de entrenamiento e informe técnico. El modelo tiene 5.174.964.736 parámetros reales (según safetensors) y se entrenó con secuencias de hasta 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-4B), entrada imagen-texto |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer multimodal Qwen3.5-4B (Qwen Team, 2026). La entrada combina una instrucción de tarea en lenguaje natural, una única captura de pantalla del estado actual de la página y las 30 acciones pasadas más recientes; la salida es la traza de razonamiento del modelo seguida de la siguiente acción del navegador expresada como llamada a herramienta. El entrenamiento se realizó en dos etapas (SFT y luego RL con GRPO sobre sitios web en vivo), de las cuales este checkpoint solo recoge la primera: 26.000 pasos de SFT sobre trayectorias de navegación web destiladas, mezcladas con datos de grounding y de VQA sobre capturas de pantalla, procedentes de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding.

La innovación principal del proyecto es el enfoque de agente visual de extremo a extremo: el modelo no depende de un árbol DOM parseado, sino que opera directamente sobre la representación visual de la página, emitiendo acciones como tool calls. La familia completa se entrena con SFT seguido de RL online (GRPO) sobre sitios reales, y Ai2 libera también el pipeline de generación de datos y el código de entrenamiento.

## Capacidades

- Generación de la siguiente acción de navegador (clic, escritura, desplazamiento, visita de URL) a partir de una captura de pantalla y una instrucción.
- Razonamiento multi-paso: emite una traza de pensamiento antes de cada acción y mantiene el contexto de las 30 acciones previas.
- Soporte de tool calling / function calling para las acciones del navegador.
- Comprensión de imágenes (image-text-to-text): interpretación de capturas de pantalla de páginas web.
- Grounding visual: localización de elementos en la pantalla (entrenado con MolmoWebMix2-Grounding).
- Preguntas y respuestas sobre capturas de pantalla (entrenado con MolmoWebMix2-VQA).
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento (thinking trace) integrado en la salida.

## Casos de uso

- Automatización de tareas de navegador en investigación: ejecutar flujos como rellenar formularios, navegar por menús o extraer información de páginas, usando el modelo como política de acción dentro de un harness de agente web.
- Evaluación y reproducibilidad de pipelines de SFT: al ser un checkpoint intermedio, sirve para reproducir los resultados del artículo y estudiar el efecto de la etapa 2 de SFT y del RL sobre el mismo punto de partida.
- Generación de datos de entrenamiento: usar el modelo para producir trayectorias de navegación que alimenten posteriores etapas de ajuste o destilación.
- Pruebas de regresión de agentes web: comparar el comportamiento del checkpoint Stage 1 frente a Stage 2 y al modelo final RL en entornos controlados.
- Investigación en grounding visual: aprovechar los datos de grounding con los que se entrenó para estudiar la localización de elementos de interfaz en capturas de pantalla.
- Base para fine-tuning específico de dominio: partir de este checkpoint para adaptar el agente a un conjunto cerrado de sitios web o flujos internos, dado que la licencia Apache 2.0 lo permite.
- Docencia y experimentación con agentes multimodales: desplegar el modelo en un entorno de laboratorio para analizar cómo un transformer de 4B planifica acciones visuales paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint intermedio en la información disponible. La model card indica que los modelos finales (RL) de la familia MolmoWeb2 superan a todos los agentes web open-weight de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que están a la par de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4, pero no se proporcionan cifras concretas ni resultados para el checkpoint Stage 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.174.964.736 parámetros, en precisión completa (BF16) requeriría del orden de 10-11 GB solo para los pesos, más el coste del codificador visual y de la caché de contexto de hasta 16.384 tokens.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU con 24 GB o más (RTX 4090, A100, H100) sería el punto de partida razonable en BF16.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información proporcionada; el tamaño del repositorio (10,4 GB) sugiere que en BF16 no cabría en GPUs de 8-12 GB sin cuantización.
- Opciones de despliegue: la librería indicada es transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| allenai/molmoweb2_4B_stage1 | 5.174.964.736 | 16.384 tokens | Agente web multimodal (SFT etapa 1) | Apache 2.0 | Checkpoint intermedio |
| allenai/molmoweb2_4B | 4B (familia) | 16.384 tokens | Agente web multimodal (RL final) | Apache 2.0 | Modelo final recomendado para uso como agente |
| allenai/molmoweb2_9B | 9B (familia) | 16.384 tokens | Agente web multimodal (RL final) | Apache 2.0 | Modelo final, mayor tamaño |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base multimodal | no disponible | Modelo base del que parte el fine-tune |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: no incluye la etapa 2 de SFT ni el RL, por lo que su rendimiento como agente es inferior al del modelo final molmoweb2_4B. La propia model card desaconseja usarlo como agente.
- Idioma: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: no evaluado en la información disponible; como agente que emite acciones sobre interfaces reales, los errores pueden tener consecuencias directas (clics erróneos, envío de formularios).
- Sesgos: no documentados en la información proporcionada.
- Contexto limitado a 16.384 tokens y a las 30 acciones previas; tareas muy largas pueden degradar el rendimiento.
- Dependencia de una única captura de pantalla por paso: no hay acceso explícito al DOM ni a metadatos de la página.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 remite a sus Responsible Use Guidelines y orienta el modelo a investigación y educación.
- No se especifican requisitos de hardware ni opciones de cuantización, lo que complica planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_4B_stage1
- Modelo final RL: https://huggingface.co/allenai/molmoweb2_4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo técnico: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
