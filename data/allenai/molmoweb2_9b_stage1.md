# allenai/molmoweb2_9B_stage1

## Resumen

MolmoWeb2-9B (Stage 1 SFT) es un checkpoint intermedio de la familia MolmoWeb2, un conjunto de agentes web multimodales completamente abiertos desarrollados por el Allen Institute for AI (Ai2) en colaboracion con la Universidad de Washington y la Universidad Carnegie Mellon. El modelo parte de Qwen3.5-9B y se especializa en automatizacion de navegador: recibe una instruccion en lenguaje natural, una captura de pantalla de la pagina actual y las 30 acciones previas, y emite como llamada a herramienta la siguiente accion del navegador (clic, escritura, desplazamiento, visita de URL, etc.).

Este repositorio concreto contiene unicamente la etapa 1 de ajuste supervisado (26.000 pasos sobre trayectorias destiladas de navegacion web mezcladas con datos de grounding y respuesta a preguntas sobre capturas). No incluye la etapa 2 de SFT ni el aprendizaje por refuerzo (GRPO) sobre sitios web en vivo, por lo que se publica para investigacion y reproducibilidad, no como agente listo para produccion. La familia completa cubre 2B, 4B, 9B y 27B parametros, y Ai2 libera modelos, datos, pipeline de generacion de datos, codigo de entrenamiento e informe tecnico.

Su relevancia actual radica en que los modelos finales de la familia, segun la model card, superan a todos los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se situan a la par de GLM 5.3 Flash (aproximadamente 12 veces mas grande) y de GPT-5.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B (fine-tuning de vision-lenguaje) |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-9B es un fine-tuning multimodal de Qwen3.5-9B con entrada de imagen y texto (pipeline `image-text-to-text`). La entrada del agente combina una instruccion en lenguaje natural, una unica captura de pantalla del estado actual de la pagina y las 30 acciones mas recientes; la salida es la traza de razonamiento del modelo seguido de la siguiente accion del navegador expresada como llamada a herramienta. El entrenamiento usa secuencias de hasta 16.384 tokens.

Este checkpoint corresponde a la etapa 1 de SFT, entrenada durante 26.000 pasos sobre trayectorias destiladas de navegacion web mezcladas con datos de grounding y VQA sobre capturas de pantalla, procedentes de los datasets `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`. En la familia completa, la etapa 2 de SFT y el aprendizaje por refuerzo online con GRPO sobre sitios web en vivo se aplican despues; este repositorio es el punto de partida de esa etapa 2 y no incorpora ninguno de esos pasos.

## Capacidades

- Generacion de acciones de navegador como llamadas a herramienta: clic, escritura, desplazamiento, visita de URL y otras acciones sobre la pagina.
- Comprension de capturas de pantalla (entrada image-text-to-text) para localizar elementos de la interfaz.
- Razonamiento multi-paso: el modelo mantiene un historial de las 30 acciones previas para decidir la siguiente.
- Traza de razonamiento explicita antes de emitir la accion (etiquetas think en el formato de salida).
- Capacidades de grounding visual y respuesta a preguntas sobre capturas, heredadas de los datos de entrenamiento.
- Soporte de tool calling / function calling para integrarse en bucles de agente.
- Capacidad conversacional segun los tags del repositorio.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Automatizacion de tareas de navegador en investigacion: el modelo puede ejecutarse en un bucle de agente que captura la pantalla, invoca al modelo y ejecuta la accion devuelta, util para reproducir experimentos de WebVoyager u Online-Mind2Web.
- Extraccion de datos de paginas web: dado un objetivo en lenguaje natural, el agente navega, hace clic y desplaza hasta localizar la informacion, usando el historial de 30 acciones para no perder el hilo.
- Rellenado de formularios web: el modelo identifica campos en la captura y emite acciones de escritura y clic secuenciales, adecuado para tareas repetitivas de introduccion de datos en entornos controlados.
- Base para investigacion en agentes web: al ser el checkpoint de partida de la etapa 2 de SFT, sirve para estudiar el efecto del RL online (GRPO) sobre el rendimiento en sitios en vivo.
- Evaluacion de grounding visual: los datos de grounding y VQA incluidos en el entrenamiento permiten usarlo para tareas de localizacion de elementos en capturas.
- Prototipado de asistentes de navegacion: integrado via tool calling en un orquestador, puede sugerir la siguiente accion al usuario en flujos de compra, busqueda o gestion de cuentas.
- Generacion de datos sinteticos de navegacion: sus trazas de razonamiento y acciones pueden servir como punto de partida para destilar trayectorias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint intermedio. La model card solo reporta resultados agregados de la familia final (tras RL): supera a los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se situa a la par de GLM 5.3 Flash y GPT-5.4, sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa para un modelo de 9B en bf16, el peso ocupa aproximadamente 18,8 GB (tamano del repo), por lo que se necesita una GPU con al menos 24 GB para bf16 sin cuantizar.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajan A100 40/80 GB, H100 y RTX 4090 (24 GB) en bf16 ajustado.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantizacion, aunque no hay datos oficiales de cuantizacion publicados.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B Stage 1 (este) | 9B | 16.384 tokens | Checkpoint intermedio, sin benchmarks publicados | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-9B final (RL) | 9B | 16.384 tokens | Supera a agentes web abiertos similares en WebVoyager, Online-Mind2Web, DeepShop y Odysseys; a la par de GLM 5.3 Flash y GPT-5.4 (segun model card) | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-2B / 4B / 27B | 2B, 4B, 27B | 16.384 tokens | Misma familia, mismo pipeline de entrenamiento | Apache 2.0 | Hugging Face (allenai) |
| GLM 5.3 Flash | Aproximadamente 12x el tamano del 9B | no disponible | Referencia de comparacion en la model card | no disponible | no disponible |
| GPT-5.4 | no disponible | no disponible | Referencia de comparacion en la model card | Propietaria | API |

## Limitaciones y advertencias

- Es un checkpoint intermedio (etapa 1 de SFT): no ha recibido la etapa 2 de SFT ni el RL con GRPO, por lo que su rendimiento como agente es inferior al del modelo final `allenai/molmoweb2_9B`. Para uso como agente debe emplearse el modelo final.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Entrada limitada a una unica captura de pantalla del estado actual y a las 30 acciones previas; no procesa video ni historial visual completo.
- Riesgo de alucinacion en la localizacion de elementos y en la generacion de acciones sobre interfaces no vistas durante el entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, pero el uso previsto es investigacion y educacion conforme a las Responsible Use Guidelines de Ai2; revisar esas directrices antes de un despliegue comercial.
- No se han publicado datos de cuantizacion ni de despliegue optimizado (vLLM, llama.cpp, etc.), lo que limita las estimaciones de latencia y throughput en produccion.
- El modelo esta disenado para emitir acciones de navegador; ejecutarlas sin supervisacion en sitios reales conlleva riesgos de acciones no deseadas (compras, envios de formularios), por lo que se recomienda sandbox.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_9B_stage1
- Modelo final RL: https://huggingface.co/allenai/molmoweb2_9B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
