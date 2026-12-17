# allenai/molmoweb2_9B_stage2

## Resumen

MolmoWeb2-9B (Stage 2 SFT) es un checkpoint intermedio de la familia MolmoWeb2 de Ai2 (Allen Institute for AI), un conjunto de agentes web multimodales completamente abiertos en tamanos de 2B, 4B, 9B y 27B. El modelo parte de Qwen3.5-9B y se especializa en automatizacion de navegador: recibe una instruccion en lenguaje natural, una captura de pantalla de la pagina actual y las 30 acciones mas recientes, y emite como tool call la siguiente accion de navegador (click, escribir, scroll, visitar URL, etc.), repitiendo el bucle hasta completar la tarea.

Este repositorio concreto contiene el checkpoint de la etapa 2 de supervised fine-tuning (una epoca, 3.521 pasos, sobre un conjunto de trayectorias de mayor calidad con datos de grounding y de rechazo por seguridad). No se le ha aplicado reinforcement learning: es el punto de partida para la fase de RL (GRPO sobre sitios web en vivo) que da lugar al modelo final `allenai/molmoweb2_9B`. Se publica para investigacion y reproducibilidad.

Su relevancia radica en que Ai2 libera de forma abierta modelos, datos de entrenamiento, pipeline de generacion de datos, codigo de entrenamiento e informe tecnico. Segun la model card, los modelos finales de la familia superan a todos los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y quedan a la par de GLM 5.3 Flash (aproximadamente 12 veces mas grande) y de GPT-5.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen3.5-9B |
| Parametros totales | 9.409.813.744 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con sujecion a las Responsible Use Guidelines de Ai2) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MolmoWeb2 se construye mediante fine-tuning supervisado de Qwen3.5-9B sobre trayectorias de navegacion web destiladas, seguido de reinforcement learning online con GRPO sobre sitios web reales. Las entradas del modelo son una instruccion de tarea en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones pasadas mas recientes; la salida es la traza de razonamiento del modelo (etiquetas think) junto con la siguiente accion de navegador expresada como tool call.

Este checkpoint corresponde a la etapa 2 de SFT: una epoca y 3.521 pasos sobre un conjunto de trayectorias de mayor calidad que incorpora datos de grounding y de rechazo por seguridad. Los datasets asociados en el Hub son `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`. No se han aplicado tecnicas de RL a este checkpoint; la model card lo describe explicitamente como el punto de partida para la fase de RL. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset mas alla de los nombres de los conjuntos publicados.

## Capacidades

- Generacion de acciones de navegador como tool calls: click, escribir, scroll, visitar URL, entre otras.
- Razonamiento visual sobre capturas de pantalla de paginas web (pipeline image-text-to-text).
- Razonamiento multi-paso con memoria de las 30 acciones previas mas recientes.
- Traza de razonamiento explicita (etiquetas think) antes de emitir la accion.
- Capacidades de grounding sobre elementos de la interfaz, reforzadas con datos especificos de grounding en la etapa 2.
- Comportamiento de rechazo por seguridad entrenado con datos de safety refusal.
- Uso como agente conversacional en bucle: la accion emitida se ejecuta en el navegador y la nueva captura se realimenta al modelo.
- Soporte multilingue: solo ingles.

## Casos de uso

- Automatizacion de tareas repetitivas en portales web: rellenar formularios, consultar estados de pedidos o descargar facturas. El modelo recibe la captura de cada paso y emite la siguiente accion, por lo que no requiere selectores CSS ni scripts especificos por sitio.
- Testing end-to-end de aplicaciones web: el agente puede recorrer flujos de usuario descritos en lenguaje natural (registro, login, compra) y detectar donde se rompe el flujo, integrandose en pipelines de CI/CD como comprobacion funcional.
- Extraccion de informacion de sitios sin API: el agente navega, aplica filtros y extrae datos visibles, util para investigacion de mercados o monitorizacion de precios.
- Asistentes de accesibilidad: un usuario describe en lenguaje natural la tarea que quiere realizar y el agente ejecuta la secuencia de acciones en el navegador.
- Investigacion academica en agentes web: al liberarse datos, pipeline y codigo, este checkpoint permite reproducir la etapa SFT y estudiar el efecto del RL posterior comparando stage2 frente al modelo final.
- Evaluacion de seguridad de agentes: su entrenamiento con datos de rechazo permite estudiar comportamientos de refusal en tareas web potencialmente danosas antes de aplicar RL.
- Prototipado de agentes computer-use: como checkpoint intermedio, sirve para desarrollar y depurar el entorno de ejecucion (bucle captura-accion) antes de pasar al modelo final con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para este checkpoint intermedio en la informacion disponible. La model card indica que los modelos finales (con RL) de la familia superan a los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que estan a la par de GLM 5.3 Flash y GPT-5.4, pero no se proporcionan cifras numericas para este stage2.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9,41B parametros), mas overhead de activaciones y de imagenes; en la practica, alrededor de 20-24 GB.
- En cuantizacion de 8 bits: aproximadamente 10-12 GB; en 4 bits: aproximadamente 6-8 GB (estimaciones a partir del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 12-16 GB con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 (ajustado) y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub; vLLM, TGI o llama.cpp no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B (Stage 2 SFT, este) | 9B | 16.384 tokens | Checkpoint intermedio sin RL; sin cifras publicadas | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-9B (final, RL) | 9B | 16.384 tokens | Supera a agentes web open-weight similares segun la model card | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-2B / 4B / 27B | 2B / 4B / 27B | 16.384 tokens | Misma familia, distintos compromisos de tamano | Apache 2.0 | Hugging Face (allenai) |
| GLM 5.3 Flash | aproximadamente 12x el tamano del 9B | no disponible | A la par con el MolmoWeb2 final segun la model card | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | A la par con el MolmoWeb2 final segun la model card | propietaria | API |

## Limitaciones y advertencias

- Es un checkpoint intermedio: la model card advierte explicitamente que para usar MolmoWeb2 como agente debe emplearse el modelo final con RL (`allenai/molmoweb2_9B`).
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo esta pensado para investigacion y uso educativo conforme a las Responsible Use Guidelines de Ai2, aunque la licencia sea Apache 2.0.
- Riesgo de alucinacion y de acciones erroneas en la interfaz: el modelo decide acciones a partir de una unica captura de pantalla, sin acceso al DOM, lo que puede provocar clics en elementos incorrectos.
- La memoria de acciones previas se limita a las 30 mas recientes, lo que puede afectar a tareas muy largas.
- La evaluacion publicada corresponde a los modelos finales con RL, no a este checkpoint; no hay cifras de rendimiento propias.
- No se dispone de informacion sobre sesgos conocidos ni sobre cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/molmoweb2_9B_stage2
- Modelo final con RL: https://huggingface.co/allenai/molmoweb2_9B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
