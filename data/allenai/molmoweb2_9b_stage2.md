# allenai/molmoweb2_9B_stage2

## Resumen

MolmoWeb2-9B (Stage 2 SFT) es un checkpoint intermedio de la familia MolmoWeb2, un conjunto de agentes web multimodales completamente abiertos desarrollados por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon. El modelo parte de Qwen3.5-9B y se especializa en automatización de navegador: recibe una instrucción en lenguaje natural, una captura de pantalla de la página actual y las 30 acciones previas más recientes, y emite como salida un razonamiento (thinking trace) junto con la siguiente acción de navegador (clic, escritura, scroll, visita de URL, etc.) en formato de tool call.

Este repositorio concreto contiene el checkpoint de la etapa 2 de supervisión fina (SFT), entrenado durante una época y 3.521 pasos sobre un conjunto de trayectorias de mayor calidad que incluye datos de grounding y de rechazo por seguridad. No se le ha aplicado todavía refuerzo por aprendizaje (RL); es el punto de partida para esa fase. El modelo final con RL es `allenai/molmoweb2_9B`, que según el autor supera a agentes web abiertos de tamaño similar en WebVoyager, Online-Mind2Web, DeepShop y Odysseys.

La relevancia de este checkpoint es de reproducibilidad e investigación: permite estudiar el efecto del RL sobre el SFT y reutilizar la etapa supervisada. El modelo tiene 9.409.813.744 parámetros, se entrenó con secuencias de hasta 16.384 tokens y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-9B (image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-9B se construye mediante fine-tuning supervisado sobre Qwen3.5-9B, un transformer multimodal que procesa simultáneamente imagen (captura de pantalla) y texto. La entrada del agente combina la instrucción de la tarea, la captura de pantalla actual y el historial de las 30 acciones más recientes; la salida es una traza de pensamiento seguida de la siguiente acción de navegador expresada como tool call. Las secuencias de entrenamiento alcanzan los 16.384 tokens.

Este checkpoint corresponde a la etapa 2 del SFT: una época y 3.521 pasos sobre un conjunto de trayectorias de mayor calidad que el de la etapa 1, con datos adicionales de grounding y de rechazo por seguridad. Los datos provienen de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, generados mediante un pipeline de destilación de trayectorias de navegación. Sobre esta base, la familia completa aplica después aprendizaje por refuerzo online (GRPO) sobre sitios web en vivo, fase que este checkpoint todavía no incorpora. Ai2 publica junto con los modelos los datos de entrenamiento, el pipeline de generación de datos y el código de entrenamiento.

## Capacidades

- Automatización de navegador: emite acciones concretas (clic, escritura, scroll, visita de URL) como tool calls a partir de una captura de pantalla.
- Comprensión multimodal de interfaces: interpreta el estado visual de la página para decidir la siguiente acción.
- Razonamiento multi-paso: mantiene el contexto de las 30 acciones previas para tareas de varios pasos.
- Tool calling / function calling: la salida del agente se estructura como llamada a herramienta de navegador.
- Grounding visual: localización de elementos en la pantalla, apoyada en el conjunto MolmoWebMix2-Grounding.
- Traza de pensamiento (thinking trace) explícita antes de cada acción.
- Rechazo por seguridad: entrenado con datos de refusal para evitar acciones no deseadas.
- Idiomas: únicamente inglés.

## Casos de uso

- Automatización de tareas web repetitivas: rellenar formularios, consultar estados o descargar informes navegando de forma autónoma, usando la captura de pantalla como única fuente de estado visual.
- Testing de extremo a extremo de aplicaciones web: el agente ejecuta flujos de usuario reales en un navegador y valida que la interfaz responde, integrándose en pipelines de CI/CD.
- Extracción de datos de sitios sin API: navegar, hacer clic y leer contenido visible para recopilar información estructurada.
- Asistencia a personas con dificultades de accesibilidad: traducir instrucciones en lenguaje natural en acciones de navegador concretas.
- Investigación en agentes web: servir como punto de partida reproducible para estudiar la fase de RL (GRPO) sobre el SFT.
- Evaluación comparativa de agentes: usar el checkpoint como baseline SFT frente al modelo final con RL en WebVoyager, Online-Mind2Web, DeepShop y Odysseys.
- Automatización de compras o reservas en entornos controlados: el agente encadena búsqueda, selección y confirmación con historial de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint concreto. La model card indica que los modelos finales con RL de la familia superan a los agentes web abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que están a la par de GLM 5.3 Flash y GPT-5.4, pero no se aportan cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros, en precisión completa (bf16) se requieren aproximadamente 18,8 GB de pesos, más memoria para el procesamiento de imágenes y el contexto de 16.384 tokens; en cuantización de 8 bits rondaría los 9-10 GB y en 4 bits unos 5-6 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en bf16 con contexto completo y concurrencia; L40S o RTX 6000 Ada como alternativas.
- GPU de consumo: cabe en tarjetas con 24 GB (RTX 3090, RTX 4090) en bf16 ajustado o cuantizado; en 4 bits podría ejecutarse en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B Stage 2 SFT (este) | 9,4 B | 16.384 | Agente web multimodal (SFT) | Apache 2.0 | Hugging Face |
| MolmoWeb2-9B (final RL) | 9,4 B | 16.384 | Agente web multimodal (RL) | Apache 2.0 | Hugging Face |
| MolmoWeb2-4B (final RL) | ~4 B | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face |
| MolmoWeb2-27B (final RL) | ~27 B | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face |

La model card menciona como referencia externa GLM 5.3 Flash y GPT-5.4, pero no se dispone de sus especificaciones ni de resultados numéricos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: no es el modelo recomendado para uso como agente; para producción debe usarse el modelo final con RL `allenai/molmoweb2_9B`.
- Solo inglés: no soporta instrucciones ni contenido en otros idiomas.
- Riesgo de alucinación: al razonar sobre capturas de pantalla puede interpretar mal elementos de la interfaz o inventar acciones sobre elementos inexistentes.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivarse de Qwen3.5-9B puede heredar los de su modelo base.
- Dependencia de la captura de pantalla: el rendimiento depende de la calidad y el formato del screenshot y del historial de 30 acciones.
- Sin RL: no ha pasado por la fase de refuerzo, por lo que su robustez en sitios web reales es inferior a la del modelo final.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 recomienda su uso conforme a sus Responsible Use Guidelines y lo orienta a investigación y educación.
- Automatización de navegador: implica riesgos de acciones no deseadas en sitios reales; requiere un harness de control y supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_9B_stage2
- Modelo final con RL: https://huggingface.co/allenai/molmoweb2_9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
