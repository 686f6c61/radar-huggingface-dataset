# allenai/molmoweb2_9B

## Resumen

MolmoWeb2-9B es un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon. Se trata de un modelo especializado que, dada una instrucción en lenguaje natural y una captura de pantalla de la página actual, emite la siguiente acción de navegador (clic, escritura, desplazamiento, visita de URL, etc.) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea. Forma parte de la familia MolmoWeb2, publicada en tamaños de 4B, 9B y 27B, y esta ficha cubre la variante final de 9B entrenada con refuerzo.

El modelo se construye mediante ajuste fino supervisado sobre Qwen3.5-9B, seguido de aprendizaje por refuerzo en línea (GRPO) sobre sitios web reales. Con 9.409.813.744 parámetros y secuencias de hasta 16.384 tokens, está diseñado específicamente para automatización de navegador y uso de computadora. Ai2 publica junto al modelo los datos de entrenamiento, el pipeline de generación de datos, el código de entrenamiento y un informe técnico, lo que lo convierte en una referencia completamente abierta para investigación en agentes visuales.

Su relevancia actual radica en que, según la model card, supera a todos los agentes web open-weight de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se sitúa a la par de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4. Todo ello bajo licencia Apache 2.0, lo que facilita su uso tanto en investigación como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B (image-text-to-text), con salida de acciones en formato de tool call |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-9B es un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5-9B. Su entrada combina una instrucción de tarea en lenguaje natural, una única captura de pantalla del estado actual de la página y las 30 acciones pasadas más recientes. La salida es la traza de razonamiento del modelo (thinking trace) seguida de la siguiente acción de navegador, expresada en el formato estándar de tool call de Qwen. El entrenamiento utiliza secuencias de hasta 16.384 tokens.

El proceso de entrenamiento consta de dos fases: primero un ajuste fino supervisado (SFT) sobre trayectorias de navegación web destiladas, dividido en dos etapas (stage 1 y stage 2), y después aprendizaje por refuerzo en línea mediante GRPO sobre sitios web en vivo. La familia completa se libera con checkpoints intermedios de cada etapa para reproducibilidad, siendo el modelo final (RL) el recomendado para uso como agente. Los datos de entrenamiento provienen de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, todos publicados por Ai2.

## Capacidades

- Percepción visual de capturas de pantalla de páginas web para interpretar el estado de la interfaz.
- Generación de acciones de navegador como llamadas a herramienta: clic, escritura, desplazamiento, visita de URL y otras acciones del navegador.
- Razonamiento multi-paso: mantiene el contexto de las 30 acciones previas para decidir la siguiente acción de forma coherente.
- Modo de razonamiento explícito (thinking trace) antes de emitir cada acción.
- Soporte de tool calling / function calling en el formato estándar de Qwen, compatible con endpoints OpenAI-compatible en vLLM y SGLang.
- Ejecución de tareas web de instrucción única: búsqueda de información, compras, rellenado de formularios.
- Capacidad de actuar como componente de navegación dentro de sistemas mayores.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Automatización de búsqueda de información: el agente recibe una instrucción como "encuentra el precio del vuelo X" y navega por la web emitiendo clics y desplazamientos hasta extraer el dato, aprovechando su percepción visual de la página y su memoria de las 30 acciones previas.
- Rellenado de formularios web: dado un formulario y los datos del usuario, el modelo identifica los campos visualmente y emite las acciones de escritura y clic necesarias, adecuado por su entrenamiento específico en tareas de formularios.
- Asistencia en compras en línea: el agente puede navegar catálogos, comparar productos y completar un proceso de compra paso a paso, usando el razonamiento multi-paso para no perder el hilo de la tarea.
- Automatización de pruebas de interfaz de usuario: integrado en un harness de navegador, el modelo puede ejecutar guiones de prueba end-to-end sobre aplicaciones web reales validando visualmente cada estado.
- Componente de navegación en sistemas multiagente: se puede integrar como el módulo encargado de interactuar con el navegador dentro de un pipeline mayor, gracias a que emite acciones en formato de tool call compatible con endpoints OpenAI.
- Extracción de datos de sitios web dinámicos: para sitios que renderizan contenido con JavaScript y no exponen APIs, el agente puede navegar visualmente y recopilar la información requerida.
- Investigación en agentes visuales: al liberarse datos, pipeline y código, sirve como base reproducible para estudiar entrenamiento con RL en entornos web reales.

## Benchmarks y rendimiento

La model card indica que MolmoWeb2-9B supera a todos los agentes web open-weight de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que está a la par de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4. Sin embargo, no se proporcionan los valores numéricos concretos de estos benchmarks en la información disponible.

| Benchmark | Resultado |
|---|---|
| WebVoyager | no disponible (supera a agentes open-weight similares según la model card) |
| Online-Mind2Web | no disponible (supera a agentes open-weight similares según la model card) |
| DeepShop | no disponible (supera a agentes open-weight similares según la model card) |
| Odysseys | no disponible (supera a agentes open-weight similares según la model card) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros en safetensors, en precisión completa (fp16/bf16) se requieren aproximadamente 18,8 GB solo para los pesos, más memoria para el contexto visual y las secuencias de hasta 16.384 tokens.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de datacenter como A100 o H100 para servicio en producción, aunque no se confirma en la model card.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por el tamaño de los pesos en bf16, sería ajustado en GPUs de 24 GB como la RTX 4090, y no se documentan cuantizaciones.
- Opciones de despliegue: vLLM y SGLang mediante endpoint OpenAI-compatible con el parser de tool calls de Qwen; también es compatible con transformers y con los endpoints de Hugging Face (etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B | 9,4B | 16.384 tokens | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-4B | 4B (aproximado) | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-27B | 27B (aproximado) | no disponible | Agente web multimodal | Apache 2.0 | Hugging Face (allenai) |
| GLM 5.3 Flash | aproximadamente 12 veces el tamaño de 9B (según la model card) | no disponible | Modelo general | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | Modelo propietario | Propietaria | API de OpenAI |

La model card sitúa a MolmoWeb2-9B a la par de GLM 5.3 Flash y GPT-5.4 en los benchmarks de agentes web evaluados, aunque no se aportan cifras numéricas para verificar la comparación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre sitios web reales, puede heredar sesgos presentes en los datos de navegación.
- Riesgo de alucinación: al ser un modelo generativo que interpreta capturas de pantalla, puede emitir acciones incorrectas o malinterpretar el estado de la página; se recomienda validación en el harness de navegación.
- Limitaciones de idioma: solo se declara soporte de inglés, lo que limita su uso en entornos en castellano sin adaptación adicional.
- Limitación de contexto: el modelo procesa una única captura de pantalla del estado actual junto con las 30 acciones pasadas, no un historial visual completo de toda la sesión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Ai2 indica que el modelo está destinado a investigación y uso educativo conforme a sus Responsible Use Guidelines.
- Caveats para producción: requiere un harness de navegador externo para ejecutar las acciones; los checkpoints de etapa (stage1/stage2) no deben usarse como agentes, solo el modelo final (RL).
- El modelo está especializado en navegación web; su rendimiento en tareas generales de texto o razonamiento fuera de ese dominio no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_9B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
