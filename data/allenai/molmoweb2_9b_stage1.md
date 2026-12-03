# allenai/molmoweb2_9B_stage1

## Resumen

MolmoWeb2-9B (Stage 1 SFT) es un punto de control intermedio del agente web multimodal MolmoWeb2-9B desarrollado por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon. Se trata de un modelo especializado en automatización de navegador: dada una instrucción en lenguaje natural, observa una captura de pantalla de la página actual y emite la siguiente acción de navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea.

El modelo se construye por ajuste fino supervisado (SFT) sobre Qwen3.5-9B, con 9.409.813.744 parámetros reales según los pesos en safetensors, y se entrena con secuencias de hasta 16.384 tokens. Este repositorio concreto corresponde a la etapa 1 de SFT (26.000 pasos sobre trayectorias de navegación web destiladas, mezcladas con datos de grounding y de pregunta-respuesta sobre capturas). No incluye la etapa 2 de SFT ni el aprendizaje por refuerzo (GRPO), por lo que no está pensado para uso como agente final, sino como base de investigación y reproducibilidad.

La relevancia del lanzamiento radica en su carácter completamente abierto: Ai2 publica los modelos, los datos de entrenamiento, el pipeline de generación de datos, el código de entrenamiento y un informe técnico. La familia MolmoWeb2 (4B, 9B y 27B) declara superar a agentes web abiertos de tamaño similar en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y situarse a la par de modelos aproximadamente 12 veces mayores como GLM 5.3 Flash y GPT-5.4 (afirmación del autor referida a los modelos finales con RL, no a este punto de control).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-9B) para image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 16.384 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (Qwen Team, 2026) y se especializa mediante ajuste fino para la tarea de agente web visual. La entrada en cada paso es una instrucción de tarea en lenguaje natural, una única captura de pantalla del estado actual y las 30 acciones pasadas más recientes; la salida es la traza de razonamiento del modelo seguida de la siguiente acción de navegador expresada como llamada a herramienta. Las secuencias de entrenamiento alcanzan los 16.384 tokens.

Este punto de control corresponde a la etapa 1 de SFT, con 26.000 pasos sobre trayectorias de navegación web destiladas, combinadas con datos de grounding (localización de elementos en pantalla) y de pregunta-respuesta sobre capturas. Los conjuntos de datos asociados son MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. El pipeline completo de la familia incluye una etapa 2 de SFT y una fase final de aprendizaje por refuerzo online (GRPO) sobre sitios web en vivo; ninguna de las dos está aplicada en este repositorio.

## Capacidades

- Automatización de navegador: emite acciones como clic, escritura, desplazamiento o visita de URL a partir de una captura de pantalla y una instrucción.
- Razonamiento multi-paso: genera una traza de pensamiento antes de cada acción y mantiene el estado mediante las 30 acciones previas.
- Uso de herramientas (tool calling / function calling): las acciones de navegador se expresan como llamadas a herramienta.
- Comprensión de imágenes: interpretación de capturas de pantalla de páginas web.
- Grounding visual: localización de elementos de interfaz sobre la captura.
- Pregunta-respuesta sobre capturas (VQA): incluido en la mezcla de entrenamiento.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de razonamiento (thinking trace) integrado en la salida.

## Casos de uso

- Investigación en agentes web: servir como punto de partida reproducible para estudiar la etapa 2 de SFT y el RL, ya que es exactamente el checkpoint desde el que arranca la siguiente fase del pipeline de Ai2.
- Reproducción de experimentos: replicar el entrenamiento y evaluar el efecto de cada etapa (SFT 1, SFT 2, GRPO) sobre el rendimiento en tareas de navegación, usando los datos MolmoWebMix2 publicados.
- Evaluación de grounding visual: medir la capacidad de localizar elementos de interfaz en capturas de pantalla, aprovechando los datos de grounding incluidos en el entrenamiento.
- Extracción de información web: dado que el modelo interpreta capturas y produce acciones, puede emplearse en prototipos de recolección de datos de páginas que requieren interacción (formularios, paginación, filtros).
- Pruebas automatizadas de interfaz: generar trayectorias de acciones sobre una web de prueba para validar flujos de usuario en entornos controlados de investigación.
- Estudio de VQA sobre capturas: analizar cómo responde el modelo a preguntas sobre el contenido visual de una página, como base para comparar con la versión final con RL.
- Fine-tuning posterior: usar el checkpoint como inicialización para dominios web específicos (por ejemplo, portales internos) antes de aplicar la etapa 2 y el RL del pipeline original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este punto de control concreto en la información disponible. La model card indica que los modelos finales con RL de la familia superan a agentes web abiertos de tamaño similar en WebVoyager, Online-Mind2Web, DeepShop y Odysseys y se sitúan a la par de GLM 5.3 Flash y GPT-5.4, pero no proporciona cifras numéricas ni resultados para la etapa 1 de SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 9.400 millones de parámetros en safetensors ocupa aproximadamente 18,8 GB en precisión de 16 bits.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría esperar funcionamiento en GPUs de 24 GB o más en 16 bits y en GPUs de 16 GB con cuantización, aunque el autor no publica requisitos oficiales.
- Cabe en GPU de consumo: no confirmado por el autor; el repositorio solo distribuye pesos safetensors, sin versiones GGUF publicadas.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B Stage 1 (este) | 9,4B | 16.384 tokens de entrenamiento | Agente web multimodal (SFT etapa 1) | Apache 2.0 | Hugging Face |
| MolmoWeb2-9B (final, RL) | 9B | no disponible | Agente web multimodal (SFT + GRPO) | Apache 2.0 | Hugging Face |
| MolmoWeb2-27B (final, RL) | 27B | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face |
| GLM 5.3 Flash | aprox. 12× el tamaño del 9B (según el autor) | no disponible | Modelo generalista | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | Modelo propietario generalista | propietaria | API |

La comparación con GLM 5.3 Flash y GPT-5.4 procede de la afirmación del autor sobre los modelos finales con RL, no de este checkpoint. No se dispone de datos de rendimiento comparativo para la etapa 1 de SFT.

## Limitaciones y advertencias

- Es un checkpoint intermedio: no incluye la etapa 2 de SFT ni el RL; el propio autor recomienda usar el modelo final allenai/molmoweb2_9B como agente.
- Solo inglés: la model card declara únicamente el idioma inglés, lo que limita su uso en entornos en castellano.
- Entrada de una sola captura: el estado se reconstruye con la captura actual y las 30 acciones previas, no con un historial visual completo.
- Riesgo de alucinación de acciones: al predecir la siguiente acción a partir de una imagen, puede seleccionar elementos incorrectos o inventar URLs y selectores.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse con trayectorias web destiladas, puede heredar sesgos de los sitios y datos de origen.
- Licencia: Apache 2.0 permite uso comercial, pero el autor la destina a investigación y educación conforme a las Responsible Use Guidelines de Ai2.
- Uso en producción: no recomendado para este checkpoint; requiere un arnés (harness) de navegador adecuado y no se documentan garantías de robustez.
- Sin cuantizaciones publicadas: la ausencia de pesos GGUF limita el despliegue en entornos de bajos recursos sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_9B_stage1
- Modelo final con RL: https://huggingface.co/allenai/molmoweb2_9B
- Colección de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
