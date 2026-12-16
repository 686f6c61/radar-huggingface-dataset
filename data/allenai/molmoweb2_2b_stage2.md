# allenai/molmoweb2_2B_stage2

## Resumen

MolmoWeb2-2B (Stage 2 SFT) es un checkpoint intermedio de la familia MolmoWeb2 de Ai2 (Allen Institute for AI), un conjunto de agentes web multimodales completamente abiertos en tamanos de 2B, 4B, 9B y 27B. El modelo recibe una instruccion en lenguaje natural, una captura de pantalla de la pagina actual y las 30 acciones previas, y emite como salida una traza de razonamiento junto con la siguiente accion de navegador (click, scroll, type, visitar URL...) en forma de tool call, repitiendo el ciclo hasta completar la tarea.

Este repositorio concreto contiene el checkpoint de Stage 2 SFT del modelo de 2B: un ajuste supervisado de una epoca y 3.521 pasos sobre un conjunto de trayectorias de mayor calidad con datos de grounding y de rechazo por seguridad. No se le ha aplicado RL; es el punto de partida para la fase de RL y se publica por motivos de investigacion y reproducibilidad. Para uso como agente, la model card remite al modelo final tras RL (`allenai/molmoweb2_2B`).

El modelo parte de Qwen3.5-2B (2.721.801.024 parametros segun los metadatos del Hub) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y soporte nativo en transformers. Su relevancia radica en que Ai2 libera de forma abierta no solo los pesos, sino tambien los datos de entrenamiento, el pipeline de generacion de datos, el codigo de entrenamiento y un informe tecnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-2B (image-text-to-text) |
| Parametros totales | 2.721.801.024 (2B) |
| Parametros activos | no disponible |
| Longitud de contexto | Secuencias de entrenamiento de hasta 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 5,5 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (uso de investigacion y educativo segun las Responsible Use Guidelines de Ai2) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-2B |
| Fecha del modelo | Diciembre de 2026 |

## Arquitectura y entrenamiento

MolmoWeb2 se construye mediante fine-tuning de Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text. La entrada del agente combina una instruccion en lenguaje natural, una unica captura de pantalla del estado actual de la pagina y las 30 acciones mas recientes como historial; la salida es la traza de pensamiento del modelo y la siguiente accion de navegador expresada como tool call. El entrenamiento se realiza en dos fases de SFT sobre trayectorias destiladas de navegacion web, seguidas de RL online con GRPO sobre sitios web en vivo en el modelo final.

Este checkpoint corresponde a Stage 2 SFT: una epoca, 3.521 pasos, sobre un conjunto de trayectorias de mayor calidad que incluye datos de grounding y de rechazo por seguridad. Los datasets asociados son `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`. No se ha aplicado RL a este checkpoint; la model card lo describe explicitamente como punto de partida para la fase de RL y lo libera para investigacion y reproducibilidad. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal: interpreta capturas de pantalla de paginas web junto con instrucciones en lenguaje natural.
- Emision de acciones de navegador como tool calls: click, type, scroll, visitar URL y otras acciones equivalentes.
- Razonamiento multi-paso y uso como agente: mantiene un historial de las 30 acciones previas para decidir la siguiente accion hasta completar la tarea.
- Grounding visual: el Stage 2 SFT incorpora datos de grounding para localizar elementos en la pantalla.
- Traza de razonamiento (etiquetas think) antes de emitir cada accion.
- Rechazo por seguridad: el conjunto de Stage 2 incluye datos de safety refusal.
- Soporte multilingue: solo ingles.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Automatizacion de tareas repetitivas en portales web: el agente recibe una instruccion como "descarga la factura de marzo" y ejecuta la secuencia de clicks y scrolls sobre la interfaz, usando el historial de 30 acciones para no perder el hilo.
- Rellenado de formularios y compras guiadas: el modelo emite acciones `type` y `click` sobre los campos visibles en la captura, lo que permite automatizar procesos de onboarding o solicitudes en back-office.
- Investigacion academica en agentes web: al ser un checkpoint intermedio con datos, pipeline y codigo publicados, sirve como linea base reproducible para estudiar el efecto del SFT frente al RL en tareas de navegacion (WebVoyager, Online-Mind2Web, DeepShop, Odysseys).
- Evaluacion de grounding visual en interfaces: los datos de grounding del Stage 2 permiten analizar la precision del modelo al localizar botones, enlaces y campos en capturas reales.
- Prototipado de asistentes de navegacion en escritorio: el modelo puede integrarse en un bucle de control que captura la pantalla, consulta al modelo y ejecuta la accion devuelta mediante Playwright o Selenium.
- Filtrado y rechazo de acciones no seguras: los datos de safety refusal permiten probar comportamientos de negativa ante tareas potencialmente daninas antes de pasar al modelo final con RL.
- Generacion de trazas sinteticas de navegacion: las salidas de razonamiento y accion pueden usarse para construir o ampliar datasets de trayectorias para otros agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint intermedio en la informacion disponible. La model card indica que los modelos finales tras RL de la familia MolmoWeb2 superan a todos los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que estan a la par de GLM 5.3 Flash (aproximadamente 12 veces mas grande) y de GPT-5.4, pero no se proporcionan cifras concretas para el checkpoint Stage 2 SFT de 2B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamano, 2,72B parametros en bf16 requieren aproximadamente 5,5 GB solo de pesos, mas memoria para el procesamiento de imagenes y la cache KV; en cuantizacion de 8 bits rondaria los 3 GB y en 4 bits alrededor de 1,5-2 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPU de consumo como RTX 4090 (24 GB) en bf16 con margen amplio, y en GPUs de datacenter como A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion, aunque no hay cifras oficiales.
- Opciones de despliegue: transformers (libreria indicada en el Hub); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| MolmoWeb2-2B Stage 2 SFT (este) | 2,72B | 16.384 tokens de entrenamiento | Apache 2.0 | Checkpoint intermedio, sin RL |
| MolmoWeb2-2B final (RL) | 2B | no disponible | Apache 2.0 | Modelo final recomendado para uso como agente |
| MolmoWeb2-4B / 9B / 27B | 4B / 9B / 27B | no disponible | Apache 2.0 | Misma familia, mismos datos y pipeline |
| GLM 5.3 Flash | Aproximadamente 12 veces el tamano del 2B | no disponible | no disponible | Referencia citada en la model card |
| GPT-5.4 | no disponible | no disponible | Propietaria | Referencia citada en la model card |

La comparativa con GLM 5.3 Flash y GPT-5.4 se refiere a los modelos finales tras RL, no a este checkpoint intermedio.

## Limitaciones y advertencias

- Checkpoint intermedio: no tiene RL aplicado; la propia model card recomienda usar `allenai/molmoweb2_2B` (final tras RL) para uso como agente. Este repositorio esta pensado para investigacion y reproducibilidad.
- Solo ingles: el modelo no esta entrenado ni evaluado para instrucciones en castellano u otros idiomas.
- Ambito restringido: esta especializado en navegacion web con una unica captura de pantalla y las 30 acciones previas; no es un modelo generalista de texto ni de vision.
- Riesgo de alucinacion y de acciones erroneas: como agente que actua sobre interfaces reales, puede emitir clicks o entradas incorrectas; se recomienda supervision y limites de seguridad en produccion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite a las Responsible Use Guidelines de Ai2 para uso responsable e investigacion.
- Contexto: la ventana de entrenamiento es de hasta 16.384 tokens; no se documenta comportamiento mas alla de esa longitud.
- Datos no disponibles: no hay cifras de benchmarks para este checkpoint, ni requisitos de hardware oficiales, ni recetas de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_2B_stage2
- Modelo final tras RL: https://huggingface.co/allenai/molmoweb2_2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
