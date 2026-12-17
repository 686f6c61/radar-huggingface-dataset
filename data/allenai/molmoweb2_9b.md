# allenai/molmoweb2_9B

## Resumen

MolmoWeb2-9B es un agente web multimodal de código abierto desarrollado por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y Carnegie Mellon University. Se trata de un modelo de 9.409.813.744 parámetros, ajustado a partir de Qwen/Qwen3.5-9B, especializado en automatización de navegador: recibe una instrucción en lenguaje natural y una captura de pantalla de la página actual, y emite la siguiente acción del navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta, repitiendo el bucle hasta completar la tarea.

Forma parte de la familia MolmoWeb2, disponible en tamaños de 2B, 4B, 9B y 27B, con versiones intermedias de SFT (stage 1 y stage 2) y una versión final entrenada con refuerzo online. El modelo está entrenado con secuencias de hasta 16.384 tokens y se distribuye bajo licencia Apache 2.0, con datos de entrenamiento, pipeline de generación de datos, código y un informe técnico publicados por Ai2.

Su relevancia radica en que, según la model card, supera a todos los agentes web de pesos abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se sitúa a la par de GLM 5.3 Flash (aproximadamente 12 veces su tamaño) y de GPT-5.4. El modelo está pensado para investigación y uso educativo conforme a las guías de uso responsable de Ai2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen/Qwen3.5-9B), entrada image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MolmoWeb2-9B es un modelo multimodal construido mediante fine-tuning de Qwen/Qwen3.5-9B. La entrada del agente es una instrucción en lenguaje natural, una única captura de pantalla de la página actual y las 30 acciones pasadas más recientes; la salida es la traza de razonamiento del modelo junto con la siguiente acción de navegador (clic, scroll, escritura, etc.). El entrenamiento se realizó en dos fases: primero un ajuste supervisado (SFT) sobre trayectorias de navegación web destiladas, y después aprendizaje por refuerzo online con GRPO sobre sitios web en vivo. Las secuencias de entrenamiento alcanzan hasta 16.384 tokens.

Los datos provienen de tres conjuntos publicados por Ai2: allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding. El modelo emite las acciones en el formato estándar de llamada a herramienta de Qwen, lo que permite servirlo con motores de inferencia como vLLM y SGLang a través de un endpoint compatible con OpenAI usando el parser de tool-calling de Qwen. Ai2 publica además el pipeline de generación de datos, el código de entrenamiento y el informe técnico, lo que facilita la reproducibilidad.

## Capacidades

- Generación de acciones de navegador como llamadas a herramienta: clic, escritura, desplazamiento y visita de URL.
- Comprensión de capturas de pantalla de páginas web (entrada image-text-to-text).
- Razonamiento multi-paso: mantiene el contexto de las 30 acciones anteriores para planificar el siguiente paso.
- Modo de razonamiento: produce una traza de pensamiento antes de emitir la acción.
- Soporte de tool calling / function calling en el formato estándar de Qwen.
- Uso como agente autónomo en bucle hasta completar la tarea.
- Capacidad de grounding sobre elementos de la interfaz (conjunto de datos MolmoWebMix2-Grounding).
- Capacidades multilingües: solo inglés.

## Casos de uso

- Automatización de tareas de navegador de un solo paso instruccional: el modelo recibe la instrucción y la captura de la página, y emite la acción siguiente en bucle hasta completar la tarea, integrándose en un harness de navegador con acceso a la página.
- Agentes de compras online: puede recorrer catálogos, buscar productos y completar flujos de compra en sitios web, evaluado específicamente en el benchmark DeepShop.
- Extracción de información de sitios web: el agente navega hasta la página objetivo y recoge los datos solicitados mediante instrucciones en lenguaje natural.
- Testing y QA de aplicaciones web: usar el modelo para recorrer flujos de usuario de forma automatizada y detectar problemas de interacción.
- Investigación en agentes web: al publicarse datos, pipeline y código, sirve como base reproducible para experimentos de RL online con GRPO y de SFT sobre trayectorias destiladas.
- Evaluación comparativa de agentes: el modelo puede servir como referencia de pesos abiertos en WebVoyager, Online-Mind2Web, DeepShop y Odysseys.
- Asistentes de automatización de tareas repetitivas en intranet o portales internos, siempre que se proporcione el harness de navegador adecuado y se respeten las guías de uso responsable de Ai2.

## Benchmarks y rendimiento

La model card indica que MolmoWeb2-9B supera a todos los agentes web de pesos abiertos de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que está a la par de GLM 5.3 Flash (aproximadamente 12 veces su tamaño) y de GPT-5.4. No se han publicado en la información disponible las cifras numéricas concretas por benchmark.

| Benchmark | Resultado MolmoWeb2-9B | Comparativa indicada |
|---|---|---|
| WebVoyager | no disponible | supera a agentes abiertos de tamaño similar |
| Online-Mind2Web | no disponible | supera a agentes abiertos de tamaño similar |
| DeepShop | no disponible | supera a agentes abiertos de tamaño similar |
| Odysseys | no disponible | supera a agentes abiertos de tamaño similar |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 9.409.813.744 parámetros en safetensors, el tamaño del repositorio es de 18,8 GB, lo que da una referencia del peso en precisión completa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM y SGLang mediante endpoint compatible con OpenAI y el parser de tool-calling de Qwen; también es compatible con la librería transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B | 9,4B | 16.384 tokens | supera a agentes abiertos de tamaño similar en WebVoyager, Online-Mind2Web, DeepShop y Odysseys; a la par de GLM 5.3 Flash y GPT-5.4 según la model card | Apache 2.0 | Hugging Face (allenai/molmoweb2_9B) |
| MolmoWeb2-2B / 4B / 27B | 2B, 4B, 27B | 16.384 tokens (indicado para la familia) | misma familia, versiones stage 1, stage 2 y final RL | Apache 2.0 | Hugging Face (colección allenai/molmoweb2) |
| GLM 5.3 Flash | aproximadamente 12 veces el tamaño de MolmoWeb2-9B | no disponible | a la par de MolmoWeb2-9B según la model card | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | a la par de MolmoWeb2-9B según la model card | propietaria | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta de forma específica; al ser un agente que actúa sobre páginas reales, las acciones erróneas pueden tener efectos en el entorno.
- Limitaciones de contexto: secuencias de entrenamiento de hasta 16.384 tokens; la entrada incluye solo la captura actual y las 30 acciones más recientes.
- Limitaciones de idioma: el modelo solo soporta inglés.
- Restricciones de licencia: Apache 2.0, pero la model card indica que está destinado a investigación y uso educativo conforme a las guías de uso responsable de Ai2.
- Caveats para producción: requiere un harness de navegador externo; las acciones se emiten como llamadas a herramienta en formato Qwen, por lo que el motor de inferencia debe usar el parser de tool-calling de Qwen; el uso de los modelos finales (RL) está recomendado como agentes, mientras que los checkpoints stage 1 y stage 2 son para investigación y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/molmoweb2_9B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
