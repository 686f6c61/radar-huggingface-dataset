# allenai/molmoweb2_4B

## Resumen

MolmoWeb2-4B es un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon. Forma parte de la familia MolmoWeb2, que incluye variantes de 4B, 9B y 27B parámetros, todas liberadas con licencia Apache 2.0. El modelo está especializado en automatización de navegador: recibe una instrucción en lenguaje natural, observa una captura de pantalla de la página actual y emite la siguiente acción de navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea.

El modelo se construye mediante ajuste fino supervisado sobre Qwen3.5-4B, seguido de aprendizaje por refuerzo en línea (GRPO) sobre sitios web reales. Según la model card, en cada tamaño MolmoWeb2 supera a todos los agentes web de pesos abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se sitúa a la par de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4. Ai2 publica junto con los modelos los datos de entrenamiento, el pipeline de generación de datos, el código de entrenamiento y un informe técnico.

El modelo tiene 4.539.265.536 parámetros según los pesos en safetensors, trabaja con secuencias de hasta 16.384 tokens y solo soporta inglés. Su relevancia actual radica en que ofrece, con licencia permisiva y de forma totalmente abierta, un agente de uso de navegador que compite con modelos propietarios mucho mayores en tareas de automatización web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-4B); entrada imagen-texto, salida texto con trazas de razonamiento y llamadas a herramienta |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 9,1 GB |
| Fecha del modelo | diciembre de 2026 |
| Librería | transformers |

## Arquitectura y entrenamiento

MolmoWeb2-4B es un modelo multimodal construido sobre Qwen3.5-4B. La entrada al modelo consiste en una instrucción de tarea en lenguaje natural, una única captura de pantalla del estado actual de la página y las 30 acciones pasadas más recientes. La salida es la traza de razonamiento del modelo y la siguiente acción de navegador (clic, desplazamiento, escritura, visita de URL, etc.), expresada en el formato estándar de llamada a herramienta de Qwen. El entrenamiento utiliza secuencias de hasta 16.384 tokens.

El proceso de entrenamiento tiene dos fases: primero un ajuste fino supervisado (SFT) sobre trayectorias de navegación web destiladas, y después un aprendizaje por refuerzo en línea con GRPO sobre sitios web reales. Ai2 publica los checkpoints intermedios (stage1 y stage2) para reproducibilidad, siendo el checkpoint de stage2 el punto de partida del RL. Los conjuntos de datos asociados son MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Agente de navegador visual: interpreta capturas de pantalla de páginas web y emite la siguiente acción de navegador como llamada a herramienta.
- Acciones soportadas: clic, escritura, desplazamiento, visita de URL y otras acciones de navegador.
- Razonamiento multi-paso: mantiene un historial de las 30 acciones más recientes para decidir el siguiente paso.
- Traza de razonamiento (thinking trace) antes de cada acción.
- Soporte de tool calling / function calling en el formato estándar de Qwen, servible mediante endpoints compatibles con OpenAI.
- Capacidades de VQA (visual question answering) y grounding, según los datasets de entrenamiento publicados.
- Automatización de tareas web de instrucción única: búsqueda de información, compras y rellenado de formularios.
- Uso como componente de navegación dentro de sistemas mayores.
- Capacidad de ajuste fino adicional sobre tipos específicos de sitios web o flujos de navegación nuevos.
- Multilingüe: no, solo inglés.

## Casos de uso

- Automatización de tareas de búsqueda de información: el agente recibe una instrucción como "encuentra el precio de X en esta tienda" y ejecuta la secuencia de clics y desplazamientos necesaria sobre las capturas de pantalla, usando el historial de 30 acciones para no repetir pasos.
- Rellenado de formularios web: dado un formulario y los datos a introducir, el modelo emite las acciones de escritura y clic campo a campo, adecuado para procesos administrativos repetitivos.
- Compras automatizadas: el agente navega por catálogos, compara productos y completa el flujo de compra, apoyándose en su entrenamiento sobre tareas de shopping.
- Componente de navegación de un sistema mayor: se integra como módulo de browsing dentro de un pipeline multiagente, sirviendo mediante vLLM o SGLang con endpoint compatible con OpenAI y el parser de tool calls de Qwen.
- Pruebas de regresión de interfaces web: el agente puede ejecutar flujos de usuario definidos en lenguaje natural para verificar que una aplicación web sigue funcionando tras un despliegue.
- Investigación en agentes web: al liberarse datos, pipeline y código, sirve como base reproducible para estudiar SFT y RL (GRPO) en entornos web reales.
- Extracción de datos de páginas dinámicas: el agente puede navegar hasta el contenido objetivo y emitir acciones que permitan capturarlo, útil cuando el scraping estático falla por renderizado dinámico.
- Ajuste fino para dominios concretos: las organizaciones pueden especializar el modelo en tipos de sitios o flujos propios, ya que la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento

La model card indica que MolmoWeb2 supera a todos los agentes web de pesos abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que está a la par de GLM 5.3 Flash (unas 12 veces mayor) y de GPT-5.4. Sin embargo, no se proporcionan cifras numéricas de estos benchmarks en la información disponible.

| Benchmark | Resultado |
|---|---|
| WebVoyager | no disponible (solo se indica que supera a agentes abiertos de tamaño similar) |
| Online-Mind2Web | no disponible (solo se indica que supera a agentes abiertos de tamaño similar) |
| DeepShop | no disponible (solo se indica que supera a agentes abiertos de tamaño similar) |
| Odysseys | no disponible (solo se indica que supera a agentes abiertos de tamaño similar) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.539 millones de parámetros, en FP16 se requieren aproximadamente 9 GB solo para los pesos, más el coste de las activaciones y del codificador visual.
- El tamaño del repositorio es de 9,1 GB, coherente con pesos en FP16.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría esperar viabilidad en GPUs de 24 GB o más (por ejemplo RTX 4090, A100, H100), aunque no se confirma.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; con cuantización podría ser viable en GPUs de 16-24 GB, pero no se detallan tipos de cuantización.
- Opciones de despliegue: vLLM y SGLang, mediante endpoint compatible con OpenAI y el parser de tool calls de Qwen. También transformers como librería base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en benchmarks web | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-4B | 4.539 millones | 16.384 tokens | Apache 2.0 | Supera a agentes abiertos de tamaño similar según la model card; cifras no disponibles | Hugging Face (allenai) |
| MolmoWeb2-9B | no disponible | no disponible | Apache 2.0 | Misma familia; cifras no disponibles | Hugging Face (allenai) |
| MolmoWeb2-27B | no disponible | no disponible | Apache 2.0 | Misma familia; cifras no disponibles | Hugging Face (allenai) |
| GLM 5.3 Flash | aproximadamente 12 veces el tamaño del 4B (según la model card) | no disponible | no disponible | A la par del 4B según la model card; cifras no disponibles | no disponible |
| GPT-5.4 | no disponible | no disponible | propietaria | A la par del 4B según la model card; cifras no disponibles | API propietaria |

## Limitaciones y advertencias

- Solo soporta inglés; las instrucciones en otros idiomas no están cubiertas.
- Es un modelo especializado en navegación web: no está pensado como modelo generalista de texto, código o matemáticas.
- Entrada limitada a una única captura de pantalla del estado actual más las 30 acciones pasadas; no procesa múltiples capturas simultáneas.
- Ventana de contexto de 16.384 tokens, que limita la longitud de las trayectorias e instrucciones.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la selección de acciones; puede emitir clics o escrituras incorrectas sobre elementos mal identificados.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero Ai2 indica que el modelo está pensado para investigación y uso educativo conforme a sus Responsible Use Guidelines.
- Advertencia de producción: al operar sobre sitios web reales, las acciones del agente pueden tener efectos irreversibles (compras, envíos de formularios); se recomienda supervisión y entornos de prueba.
- No se detallan tipos de cuantización ni requisitos de hardware confirmados, lo que dificulta planificar el despliegue.
- Los checkpoints stage1 y stage2 están liberados para investigación y reproducibilidad; solo los modelos finales (RL) deben usarse como agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_4B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint stage1: https://huggingface.co/allenai/molmoweb2_4B_stage1
- Checkpoint stage2: https://huggingface.co/allenai/molmoweb2_4B_stage2
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
