# bartowski/allenai_molmoweb2_27B-GGUF

## Resumen

MolmoWeb2 27B es un modelo de lenguaje y visión (image-text-to-text) desarrollado por el Allen Institute for AI (Ai2), especializado en la automatización de navegadores web y agentes de computer-use. Se trata de un fine-tuning de Qwen3.5-27B orientado a una tarea muy concreta: recibir una captura de pantalla de la página actual junto con un objetivo de tarea y responder con su razonamiento y la siguiente acción del navegador expresada como una llamada a herramienta. El modelo está pensado para pilotar un agente web paso a paso, no como un asistente conversacional general.

La ficha que nos ocupa no es el checkpoint original, sino la colección de cuantizaciones GGUF publicada por bartowski, generada con llama.cpp (release b12843) e imatrix. El checkpoint fuente tiene 27B de parámetros (26.895.998.464 en safetensors), licencia Apache 2.0 y soporte únicamente de inglés. La relevancia actual reside en que los agentes que operan interfaces gráficas (navegadores, escritorios) requieren modelos capaces de razonar sobre píxeles y emitir acciones estructuradas, y este modelo está entrenado específicamente para esa tarea.

El repositorio GGUF incluye un rango amplio de cuantizaciones, desde bf16 completo (53,81 GB) hasta formatos de 4 bits en torno a 16-18 GB, lo que permite ejecutarlo en GPUs de consumo. La disponibilidad de un archivo mmproj es imprescindible para el procesamiento de imágenes, por lo que el despliegue debe contemplar tanto el GGUF del modelo como el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), fine-tuning de Qwen3.5-27B |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para visión); safetensors en el checkpoint original |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.5-27B mediante fine-tuning supervisado por Ai2. La entrada combina texto e imagen: la captura de pantalla de la página se procesa a través de un proyector multimodal (mmproj en la versión GGUF) y se fusiona con el prompt textual que describe la tarea. La salida combina razonamiento en etiquetas think y una llamada a herramienta con la siguiente acción del navegador, siguiendo un formato XML específico con bloques tool_call y function.

El entrenamiento se apoya en tres datasets propios de Ai2: MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, orientados respectivamente a la interacción web, la respuesta visual a preguntas y el grounding de elementos de la interfaz. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. Las cuantizaciones de bartowski emplean imatrix (matriz de importancia) para preservar la calidad en bits bajos, y el modelo no soporta decodificación especulativa según la model card.

## Capacidades

- Comprensión de capturas de pantalla de páginas web y razonamiento sobre el estado visual de la interfaz.
- Emisión de acciones de navegador estructuradas como llamadas a herramienta (tool calling) en formato XML.
- Razonamiento multi-paso mediante etiquetas think antes de cada acción.
- Respuesta a preguntas visuales sobre contenido de la página (VQA).
- Grounding de elementos de la interfaz: localización de botones, campos y enlaces a partir de descripciones.
- Automatización de navegador paso a paso orientada a objetivos de tarea.
- Soporte de conversación multi-turno con historial de acciones y observaciones.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Agentes de automatización de navegador: el modelo recibe la captura de la página y el objetivo, y devuelve la siguiente acción (clic, escritura, scroll) como tool call, permitiendo construir bucles de agente que operan sitios web reales sin API.
- Testing end-to-end de interfaces web: integrado en pipelines de CI/CD, puede recorrer flujos de usuario (registro, compra, formularios) y verificar visualmente el estado de la página en cada paso.
- Extracción de datos de portales sin API: un agente pilotado por el modelo navega, localiza elementos mediante grounding y extrae información estructurada de páginas dinámicas.
- Asistentes de accesibilidad: interpretación de la pantalla y ejecución de acciones en nombre de usuarios con dificultades motoras o visuales.
- RPA (automatización robótica de procesos) sobre aplicaciones web legacy: sustituye selectores frágiles por razonamiento visual sobre la captura, adaptándose a cambios de maquetación.
- Monitorización y verificación de sitios: el modelo puede comprobar el estado visual de páginas críticas y reportar anomalías mediante VQA.
- Investigación en agentes computer-use: banco de pruebas para estudiar planificación, grounding y recuperación de errores en entornos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el proyector mmproj y el contexto. Q4_K_M ocupa 17,14 GB; Q5_K_M 20,61 GB; Q6_K 23,54 GB; Q8_0 28,60 GB; bf16 53,81 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; A100 40/80 GB o H100 para Q8_0 y bf16; GPUs de 16 GB solo con Q4_K_S (16,05 GB) y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantizaciones de 4 bits, en GPUs de 16 GB; en 12 GB no es viable con calidad aceptable.
- Opciones de despliegue: llama.cpp (versión b12843 o superior), Ollama, servidores compatibles con endpoints (según el tag endpoints_compatible), y cualquier runtime que soporte GGUF con mmproj para visión.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU, la cuantización y el tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| MolmoWeb2 27B (esta ficha) | 27B | no disponible | Agente web y computer-use | Apache 2.0 | GGUF, safetensors |
| Qwen3.5-27B (base) | 27B | no disponible | Lenguaje y visión general | no disponible | safetensors |
| Alternativas de agente web de otros proveedores | no disponible | no disponible | Computer-use | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- Es un fine-tuning especializado en agentes web: su uso como asistente conversacional general puede degradar la calidad frente al modelo base.
- Riesgo de alucinación en la interpretación de capturas ambiguas o páginas con elementos superpuestos, lo que puede derivar en acciones incorrectas.
- La ejecución de acciones reales en navegadores exige salvaguardas externas (confirmación humana, límites de pasos, sandbox) para evitar efectos no deseados.
- No soporta decodificación especulativa según la model card, lo que limita optimizaciones de latencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3.5-27B y de los datasets de entrenamiento.
- El despliegue multimodal requiere el archivo mmproj además del GGUF; sin él, el modelo no procesa imágenes.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar conversaciones largas o páginas con mucho historial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/allenai_molmoweb2_27B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12843: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
