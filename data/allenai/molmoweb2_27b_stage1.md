# allenai/molmoweb2_27B_stage1

## Resumen

MolmoWeb2-27B (Stage 1 SFT) es un checkpoint intermedio de un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) junto con la Universidad de Washington y la Universidad Carnegie Mellon. Se obtiene por fine-tuning supervisado de Qwen3.5-27B sobre trayectorias destiladas de navegacion web, mezcladas con datos de grounding visual y respuesta a preguntas sobre capturas de pantalla. El modelo recibe una instruccion en lenguaje natural, una captura de la pagina actual y las 30 acciones previas, y emite su traza de razonamiento junto con la siguiente accion de navegador (click, scroll, escritura, visita a URL) como llamada a herramienta.

Con 27.356.728.560 parametros y secuencias de entrenamiento de hasta 16.384 tokens, este checkpoint corresponde a las 26.000 iteraciones de la fase Stage 1 SFT; no incluye el Stage 2 SFT ni el RL posterior con GRPO sobre sitios en vivo. Ai2 lo publica explicitamente como punto de partida para reproducibilidad e investigacion, y recomienda usar el modelo final entrenado con RL (`allenai/molmoweb2_27B`) para desplegarlo como agente. La familia MolmoWeb2 se publica en cuatro tamanos (2B, 4B, 9B y 27B) bajo licencia Apache 2.0, junto con datos, codigo de entrenamiento y el articulo tecnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-27B (fine-tuning de imagen-texto a texto) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-27B, un transformer multimodal de 27B parametros, y se especializa como agente visual de navegacion. La entrada combina instruccion en lenguaje natural, una unica captura de pantalla del estado actual y el historial de las 30 acciones mas recientes; la salida incluye la traza de razonamiento (etiquetas think) y la siguiente accion de navegador expresada como llamada a herramienta.

El entrenamiento de esta etapa consiste en 26.000 pasos de fine-tuning supervisado sobre trayectorias de navegacion destiladas, mezcladas con datos de grounding y VQA sobre capturas. Los datasets asociados son `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`. En la version final de la familia, tras este Stage 1 se aplican un Stage 2 SFT y aprendizaje por refuerzo online con GRPO sobre sitios web en vivo; ninguno de esos pasos esta incluido en este checkpoint.

## Capacidades

- Generacion de acciones de navegador como llamadas a herramienta: click, escritura, scroll, visita a URL, entre otras.
- Razonamiento visual sobre capturas de pantalla (comprension de la interfaz y localizacion de elementos).
- Grounding visual y respuesta a preguntas sobre imagenes de paginas web.
- Razonamiento multi-paso: mantiene el historial de las 30 acciones previas para decidir la siguiente.
- Modo de razonamiento explicito mediante etiquetas think en la salida.
- Soporte de tool calling / function calling para emitir acciones estructuradas.
- Capacidad conversacional y de seguimiento de instrucciones en ingles.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de tareas de navegador en investigacion: el modelo puede ejecutar tareas como rellenar formularios o consultar informacion en sitios web emitiendo acciones sucesivas a partir de capturas, gracias a su contexto de 16.384 tokens y al historial de 30 acciones.
- Base para fine-tuning propio: al ser un checkpoint Stage 1 SFT, sirve como punto de partida para quien quiera aplicar su propio Stage 2 SFT o RL sobre dominios web especificos.
- Evaluacion reproducible de agentes web: permite reproducir los resultados intermedios de la familia MolmoWeb2 en benchmarks como WebVoyager u Online-Mind2Web.
- Extraccion de datos de interfaces web: combinando grounding visual y VQA sobre capturas, puede localizar y describir elementos de una pagina para pipelines de scraping asistido.
- Agentes de computer-use en entornos controlados: integrado en un bucle de control que captura pantalla y ejecuta la accion devuelta, es adecuado para prototipos de automatizacion de escritorio o navegador.
- Investigacion en RL para agentes: el checkpoint es el estado inicial documentado para experimentos de GRPO sobre sitios en vivo, con datos y codigo de entrenamiento publicados.
- Asistencia a la navegacion accesible: puede interpretar capturas y proponer la siguiente accion para usuarios que necesitan asistencia en tareas web, siempre en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. La model card indica que los modelos finales (tras RL) de la familia superan a los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que estan a la par de GLM 5.3 Flash y GPT-5.4, pero no incluye cifras concretas para el Stage 1 SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 27,36B parametros en safetensors, en FP16 rondaria los 55 GB de pesos (el repo ocupa 54,7 GB), por lo que se necesita al menos una GPU de 80 GB o sharding en varias GPU.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para FP16/BF16; en cuantizacion de 8 bits o 4 bits (no documentada por el autor) podria reducirse a ~27 GB o ~14 GB respectivamente.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP16; solo seria viable con cuantizacion agresiva no oficial.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| MolmoWeb2-27B Stage 1 (este) | 27,36B | 16.384 tokens | Agente web multimodal (SFT intermedio) | Apache 2.0 | Publicado |
| MolmoWeb2-27B final (RL) | 27B | 16.384 tokens | Agente web multimodal (final) | Apache 2.0 | Publicado, recomendado para uso como agente |
| MolmoWeb2-9B / 4B / 2B | 9B / 4B / 2B | 16.384 tokens | Agente web multimodal | Apache 2.0 | Publicados en tres etapas |
| GLM 5.3 Flash | ~12x el tamano de MolmoWeb2 segun la model card | no disponible | Modelo generalista | no disponible | Referencia citada por Ai2 |
| GPT-5.4 | no disponible | no disponible | Modelo propietario generalista | Propietaria | Referencia citada por Ai2 |

## Limitaciones y advertencias

- Es un checkpoint intermedio: no incluye Stage 2 SFT ni RL, por lo que su rendimiento como agente es inferior al modelo final `allenai/molmoweb2_27B`; Ai2 desaconseja usarlo como agente en produccion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion en la interpretacion de capturas y en la seleccion de elementos de la interfaz, especialmente en paginas no vistas durante el entrenamiento.
- Entrada limitada a una unica captura por paso y a las 30 acciones previas; tareas que requieran contexto visual mas amplio pueden degradarse.
- Uso previsto para investigacion y educacion segun las Responsible Use Guidelines de Ai2, aunque la licencia es Apache 2.0.
- No hay datos publicados de cuantizacion, latencia ni benchmarks especificos de este checkpoint.
- El despliegue en GPU de consumo no es viable en precision completa por el tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/molmoweb2_27B_stage1
- Modelo final recomendado: https://huggingface.co/allenai/molmoweb2_27B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Articulo tecnico: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
