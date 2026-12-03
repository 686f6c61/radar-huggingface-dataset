# allenai/molmoweb2_27B_stage2

## Resumen

MolmoWeb2-27B (Stage 2 SFT) es un checkpoint intermedio de la familia MolmoWeb2 de Ai2 (Allen Institute for AI), una serie de agentes web multimodales completamente abiertos disponibles en 4B, 9B y 27B. Este repositorio concreto contiene el modelo de 27B tras la segunda fase de ajuste supervisado (SFT), entrenado durante una epoca y 3.521 pasos sobre un conjunto de trayectorias de alta calidad que incluye datos de grounding y de rechazo por seguridad. No se le ha aplicado aprendizaje por refuerzo: es el punto de partida para la fase RL, y el modelo final recomendado para uso como agente es `allenai/molmoweb2_27B`.

El modelo parte de Qwen3.5-27B y se especializa en automatizacion de navegador. Dada una instruccion en lenguaje natural, observa una captura de pantalla de la pagina actual y emite la siguiente accion del navegador (clic, escritura, scroll, visita de URL, etc.) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea. La entrada combina la instruccion, la captura actual y las 30 acciones previas mas recientes; la salida incluye la traza de razonamiento y la siguiente accion.

Su relevancia radica en la apertura completa del stack: Ai2 publica modelos, datos de entrenamiento, pipeline de generacion de datos, codigo de entrenamiento e informe tecnico bajo licencia Apache 2.0. Segun la model card, los modelos finales de la familia superan a todos los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y quedan a la par de GLM 5.3 Flash (unas 12 veces mas grande) y de GPT-5.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-27B), entrada image-text-to-text |
| Parametros totales | 27B (segun model card); el campo de parametros de safetensors del repo indica 3.054.832, dato inconsistente con el tamano del repo (54,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | Secuencias de entrenamiento de hasta 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MolmoWeb2-27B se construye mediante fine-tuning del modelo Qwen3.5-27B (Qwen Team, 2026), adaptandolo a la tarea de agente web visual. La formulacion de la tarea es secuencial: el modelo recibe una instruccion en lenguaje natural, una unica captura de pantalla del estado actual de la pagina y las 30 acciones mas recientes, y produce una traza de pensamiento seguida de la siguiente accion del navegador expresada como tool call (clic, scroll, escritura, visita de URL, etc.). El entrenamiento usa secuencias de hasta 16.384 tokens.

Este checkpoint corresponde a la fase 2 de SFT: una epoca y 3.521 pasos sobre un conjunto de trayectorias de mayor calidad que la fase 1, con datos de grounding y de rechazo por seguridad. Los datos provienen de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, generados mediante un pipeline de destilacion de trayectorias de navegacion. Sobre este checkpoint se aplica posteriormente RL online (GRPO) sobre sitios web en vivo para obtener el modelo final; por tanto, este repositorio no incorpora la fase de refuerzo.

## Capacidades

- Automatizacion de navegador: interpreta capturas de pantalla y emite acciones concretas (clic, escritura, scroll, navegacion a URL) como llamadas a herramienta.
- Razonamiento multi-paso: mantiene el estado de la tarea a partir de las 30 acciones previas y la captura actual, iterando hasta completarla.
- Tool calling / function calling: la accion del navegador se formaliza como una llamada a herramienta.
- Comprension visual de interfaces: grounding sobre elementos de la pagina (botones, campos, enlaces) gracias a los datos MolmoWebMix2-Grounding.
- Traza de razonamiento: genera un "thinking trace" antes de cada accion.
- Respuestas de rechazo por seguridad: entrenado con datos especificos de refusal.
- Capacidades conversacionales heredadas del modelo base.
- Multilingue: limitado al ingles.

## Casos de uso

- Agentes de automatizacion de QA web: el modelo puede recorrer flujos de usuario en una aplicacion (registro, login, compra) emitiendo acciones sobre capturas reales, util para pruebas de regresion end-to-end sin selectores fragiles.
- Extraccion de datos de portales: dado un objetivo como "obten el precio del producto X", el agente navega, localiza el elemento mediante grounding visual y devuelve la informacion, sin necesidad de scrapers especificos por sitio.
- Asistentes de accesibilidad: un usuario describe una tarea en lenguaje natural y el agente ejecuta la navegacion en su nombre, aprovechando la comprension visual de la interfaz.
- Investigacion en agentes web: al ser un checkpoint intermedio liberado para reproducibilidad, sirve como base para estudiar el efecto de RL posterior y para experimentar con harnesses de navegador propios.
- Automatizacion de tareas administrativas recurrentes: rellenado de formularios, consulta de estados en portales publicos y descarga de documentos, con el modelo emitiendo la secuencia de acciones paso a paso.
- Generacion de trayectorias sinteticas: el modelo puede usarse para producir datos de navegacion etiquetados que alimenten el entrenamiento de agentes mas pequenos o de otros pipelines.
- Evaluacion comparativa de agentes: como referencia open-weight de 27B para medir frente a modelos propietarios en benchmarks de navegacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para este checkpoint intermedio en la informacion disponible. La model card indica que los modelos finales (tras RL) de la familia superan a los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y quedan a la par de GLM 5.3 Flash y GPT-5.4, pero no se aportan cifras numericas para este Stage 2 SFT.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 27B en precision completa (BF16) se requieren aproximadamente 54 GB de pesos, lo que exige GPUs de 80 GB (A100/H100) o reparto multi-GPU; en cuantizacion de 8 bits rondaria los 27-30 GB y en 4 bits unos 14-16 GB, aunque el autor no publica recetas de cuantizacion.
- GPU recomendadas: A100 80 GB o H100 para BF16; para cuantizaciones agresivas, RTX 4090 (24 GB) o A6000 (48 GB) podrian ser viables, sin datos oficiales de soporte.
- Cabe en GPU de consumo: previsiblemente solo con cuantizacion de 4 bits en GPUs de 24 GB, condicionado a la disponibilidad de pesos GGUF (no publicados en este repo).
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| MolmoWeb2-27B Stage 2 SFT (este) | 27B | 16.384 tokens de entrenamiento | Agente web multimodal | Apache 2.0 | Checkpoint intermedio |
| MolmoWeb2-27B (final RL) | 27B | 16.384 tokens de entrenamiento | Agente web multimodal | Apache 2.0 | Modelo final recomendado |
| MolmoWeb2-9B / 4B | 9B / 4B | no disponible | Agente web multimodal | Apache 2.0 | Familia completa |
| GLM 5.3 Flash | ~12x mayor (segun model card) | no disponible | Agente general | no disponible | Referencia propietaria |
| GPT-5.4 | no disponible | no disponible | Agente general | Propietaria | Referencia cerrada |

## Limitaciones y advertencias

- Checkpoint intermedio: no ha recibido RL; el autor recomienda usar `allenai/molmoweb2_27B` como agente en produccion y reservar este modelo para investigacion y reproducibilidad.
- Solo ingles: no se garantiza comportamiento en otros idiomas.
- Entrada de una unica captura de pantalla y 30 acciones previas: tareas que requieran memoria visual mas alla de ese historial pueden degradarse.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la planificacion de acciones; requiere un harness con validacion y limites.
- Dependencia de un harness de navegador externo para ejecutar acciones reales; el modelo no actua por si solo.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 remite a sus Responsible Use Guidelines y el modelo esta pensado para investigacion y educacion.
- Datos de parametros inconsistentes en el repo (campo safetensors de 3.054.832 frente a 27B declarados y 54,7 GB de repo); conviene verificar antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_27B_stage2
- Modelo final RL: https://huggingface.co/allenai/molmoweb2_27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Coleccion de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Responsible Use Guidelines: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
