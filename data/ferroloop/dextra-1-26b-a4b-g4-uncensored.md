# FerroLoop/Dextra-1-26B-A4B-G4-Uncensored

## Resumen

Dextra-1-26B-A4B-G4-Uncensored es un modelo de lenguaje y visión (image-text-to-text) publicado por FerroLoop, un autor independiente, sobre la base de google/gemma-4-26B-A4B-it y del fine-tune intermedio trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2. La nomenclatura "26B-A4B" indica una arquitectura de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, aunque el recuento de parámetros de la model card está marcado como no verificado. El modelo está especializado en "GUI-grounding" y "computer use": interpretar capturas de pantalla y trayectorias de cursor para operar interfaces gráficas.

La propuesta diferencial es doble. Por un lado, es un modelo "uncensored/abliterated", es decir, con el comportamiento de rechazo atenuado mediante técnicas de abliteración, orientado a usos donde los filtros por defecto resultan limitadores. Por otro, incorpora un entrenamiento específico sobre trayectorias de cursor ("cursor-trajectory") y "pure-vision", lo que lo posiciona para tareas de automatización de escritorio y agentes que actúan sobre GUIs en lugar de sobre APIs.

Es relevante ahora porque la automatización de interfaces gráficas mediante modelos visión-lenguaje es una línea activa de investigación aplicada, y las opciones abiertas con contexto multimodal y licencia Apache 2.0 son escasas. No obstante, el modelo es muy reciente (creado en diciembre de 2026), no tiene descargas ni likes registrados y el acceso está restringido mediante gated access, por lo que cualquier evaluación debe considerarse preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, familia Gemma 4 (según tags: moe, vision-language-model) |
| Parametros totales | 26B (según nomenclatura; recuento no verificado en la model card) |
| Parametros activos | ~4B (según nomenclatura "A4B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (tag: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-26B-A4B-it, un transformer multimodal de tipo MoE con 26B parámetros totales y unos 4B activos por token, lo que reduce el coste de inferencia respecto a un denso del mismo tamaño. La rama de visión permite entrada image-text-to-text, requisito imprescindible para el GUI-grounding. El fine-tune parte de trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2, un derivado "heretic" que ya incorpora abliteración, y FerroLoop añade entrenamiento específico en trayectorias de cursor y visión pura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación posteriores al fine-tune. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal, etc.). La model card únicamente declara las etiquetas de especialización (dextra, ferroloop, gui-grounding, computer-use, pure-vision, cursor-trajectory, uncensored, abliterated), sin detallar hiperparámetros ni recetas. Cualquier afirmación sobre el proceso de entrenamiento más allá de esto sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imágenes y capturas de pantalla (image-text-to-text).
- GUI-grounding: localización de elementos de interfaz y razonamiento sobre su disposición.
- Computer use: interpretación y generación de trayectorias de cursor para operar aplicaciones de escritorio.
- Modo "pure-vision": procesamiento centrado en la imagen como fuente principal de información.
- Comportamiento "uncensored/abliterated": menor tasa de rechazos ante peticiones que los filtros estándar bloquearían.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: implícito en el caso de uso de computer use, pero no documentado explícitamente.
- Capacidades multilingües: limitadas al inglés según el tag de idioma.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Automatización de escritorio (RPA con visión): el modelo puede analizar una captura de pantalla y predecir la siguiente acción del cursor sobre botones, menús o campos, sustituyendo scripts frágiles basados en coordenadas fijas por un agente que interpreta la interfaz en cada paso.
- Testing de interfaces gráficas: generar trayectorias de interacción para pruebas end-to-end de aplicaciones de escritorio, verificando que los flujos de usuario son alcanzables visualmente.
- Asistente de accesibilidad: describir la disposición de una aplicación y guiar a un usuario mediante instrucciones paso a paso sobre dónde pulsar, aprovechando la comprensión de capturas.
- Agentes de soporte que operan software heredado: en entornos sin API, el modelo puede actuar como capa de control sobre aplicaciones de escritorio, leyendo la pantalla y emitiendo acciones.
- Extracción de información de capturas: convertir pantallas de aplicaciones (paneles, formularios, tablas) en datos estructurados para pipelines de procesamiento.
- Investigación sobre alineación y abliteración: al ser un modelo uncensored con licencia Apache 2.0, sirve como base para estudiar el efecto de la atenuación de rechazos en tareas multimodales y de agente.
- Prototipado de copilotos de escritorio: integrar el modelo en un bucle percepción-acción donde la captura de pantalla es la observación y la predicción de cursor la acción, con la ventaja de que el coste por token se mantiene bajo gracias a los ~4B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El tamaño del repo es de 52,7 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16); a partir de ahí, una estimación orientativa rondaría los 55-60 GB de VRAM para cargar los pesos completos, pero al ser MoE con ~4B activos el coste computacional por token es menor que el de un denso de 26B. Esta cifra es una inferencia a partir del tamaño del repo y no un dato verificado.
- GPU recomendadas: para pesos completos, A100 80 GB o H100; con cuantización (no documentada) podría reducirse a 2×24 GB o una sola GPU de 48 GB.
- ¿Cabe en GPU de consumo? No en configuración completa. Una RTX 4090 (24 GB) no albergaría los pesos sin cuantización, y el repo no publica versiones GGUF.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Dextra-1-26B-A4B-G4-Uncensored | 26B totales / ~4B activos (no verificado) | no disponible | Texto + imagen | Apache 2.0 | Gated en HF |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Texto + imagen | Términos Gemma (no Apache) | Público |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | 26B totales / ~4B activos | no disponible | Texto + imagen | no disponible | Público |

La comparación con otros modelos de computer use de la misma categoría no está disponible en la información proporcionada. Frente a su base directa, la diferencia principal es la abliteración y el entrenamiento en trayectorias de cursor, junto con el cambio a licencia Apache 2.0.

## Limitaciones y advertencias

- Modelo recién publicado (cero descargas y cero likes en el momento de la consulta): no hay evidencia de comunidad ni validación independiente.
- El recuento de parámetros está marcado como no verificado; no debe asumirse el tamaño exacto a partir del nombre.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La abliteración reduce los rechazos, lo que implica un mayor riesgo de generar contenido dañino, sesgado o inapropiado; requiere moderación externa en producción.
- Riesgo de alucinación estándar en modelos generativos, agravado en tareas de grounding visual donde una predicción errónea de coordenadas puede provocar acciones incorrectas sobre el sistema operativo.
- Solo inglés documentado; el rendimiento en castellano no está garantizado ni evaluado.
- No se documentan la longitud de contexto ni las cuantizaciones, lo que dificulta planificar el despliegue.
- Licencia Apache 2.0 declarada, pero al derivar de Gemma conviene revisar las condiciones de la licencia base de Google antes de un uso comercial.
- Sin benchmarks publicados: no hay base para comparar su calidad con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FerroLoop/Dextra-1-26B-A4B-G4-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fine-tune intermedio: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
