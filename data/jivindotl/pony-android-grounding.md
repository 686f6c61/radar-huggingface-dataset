# JivinDotL/pony-android-grounding

## Resumen

Pony-AndroidGrounding es un adaptador PEFT (LoRA) publicado por el usuario JivinDotL sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, orientado a la localización visual (visual grounding) de elementos en capturas de pantalla de Android. El modelo recibe una instrucción en lenguaje natural junto con una captura de pantalla en formato vertical de móvil y devuelve las coordenadas del elemento objetivo en forma de bounding box normalizado (0-1000) o la cadena "未找到" (no encontrado) cuando el objetivo no está presente en la imagen.

Se distribuye exclusivamente como adaptador, no como pesos fusionados: el autor indica explícitamente que fusionar el adaptador con el modelo base destruye el eje de personalidad entrenado, por lo que el despliegue requiere cargar primero Qwen3-VL-2B-Instruct y después inyectar el adaptador mediante PEFT. El modelo incorpora además corpus propios de identidad y comportamiento (SFT más DPO) que le confieren una persona ficticia autodeclarada.

Con 2.127.532.032 parámetros totales heredados del modelo base y un repositorio de 8,5 GB, el modelo es relevante para flujos de automatización de interfaz de usuario en Android, agentes de control de dispositivos y pipelines de test automatizado, donde la localización precisa de elementos a partir de una captura es el paso previo a cualquier acción. Su licencia Apache-2.0 y su tamaño contenido lo hacen desplegable en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (modelo base Qwen3-VL-2B-Instruct) con adaptador PEFT LoRA |
| Parámetros totales | 2.127.532.032 (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el autor menciona "depende de la configuración de cuantización" sin detallar opciones) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base por separado) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-VL-2B-Instruct, un transformer multimodal de visión y lenguaje de 2.127 millones de parámetros. Sobre esta base se entrena un adaptador LoRA que especializa al modelo en la tarea de grounding de interfaz de usuario: dada una instrucción de búsqueda y una captura de pantalla de Android, el modelo genera un bounding box único con coordenadas normalizadas en el rango 0-1000, o bien la respuesta de rechazo "未找到" cuando el objetivo no aparece en la imagen.

El entrenamiento se realizó en dos fases: SFT con LoRA seguido de DPO, completado en una sola GPU según la model card. Las capturas de entrenamiento fueron recolectadas en dispositivos reales y no se distribuyen con el modelo por derechos de autor de las interfaces de terceros; el repositorio contiene únicamente pesos y configuración del procesador. El autor menciona además el uso de corpus propios de identidad y comportamiento, y advierte que el modelo declara un nombre y laboratorio ficticios sin relación con personas u organizaciones reales. La fecha de publicación indicada en la model card (2027-01-01) es igualmente ficticia según el propio autor.

## Capacidades

- Localización visual de elementos en capturas de pantalla de Android mediante bounding boxes normalizadas (0-1000).
- Protocolo de rechazo: devuelve "未找到" cuando el objetivo solicitado no está presente en la imagen.
- Enumeración densa de múltiples objetivos en una misma página (capacidad reforzada en la versión v10.10b).
- Llamada a herramientas (tool calling) con salida JSON válida y parámetros completos, según el protocolo evaluado por el autor.
- Comprensión de instrucciones en chino e inglés.
- Identidad conversacional entrenada (persona ficticia autodeclarada).
- El modelo solo emite coordenadas sugeridas; no ejecuta ninguna acción sobre el dispositivo.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo localiza botones, campos de texto y elementos de menú en capturas de pantalla para que un framework de test (Appium, Espresso o similar) ejecute la interacción sobre las coordenadas devueltas.
- Agentes de control de dispositivos: un agente que recibe el estado visual de la pantalla puede usar el modelo como módulo de percepción para decidir dónde pulsar en cada paso de una tarea multi-paso.
- Asistentes de accesibilidad: localización de elementos de la interfaz a partir de descripciones en lenguaje natural para guiar a usuarios con dificultades visuales sobre dónde está cada control.
- Rellenado automatizado de formularios: identificación de campos de entrada por su etiqueta o contexto visual y devolución de la coordenada para la inserción de texto.
- Extracción de elementos en pipelines de scraping móvil: localización de componentes concretos en capturas para su recorte y posterior procesamiento OCR o de clasificación.
- Verificación visual de despliegues: comprobación automatizada de que un elemento esperado aparece en pantalla tras una actualización de la aplicación, usando la respuesta de rechazo para detectar ausencias.
- Enrutado de acciones en asistentes conversacionales móviles: dado un comando del usuario, el modelo devuelve el elemento objetivo para que el orquestador decida la acción siguiente.

## Benchmarks y rendimiento

| Evaluación | Resultado | Métrica |
|---|---|---|
| test (115 casos) | 86,5 | Tasa de acierto de localización IoU@0.5 (media de varias repeticiones; ruido aproximado de ±1,0 pp) |
| Enumeración densa (150 páginas multiobjetivo) | F1 0,63 | F1 de cajas enumeradas (presupuesto de generación ≥1280 y deduplicación de salida) |
| exam_r3 (250 casos, familia cruzada retenida) | 97,6 | Monitorización de olvido catastrófico |
| Sonda de persona | 6/6 | Preguntas literales de identidad y atribución |
| Protocolo de herramientas | 6/6 | Validez del JSON de llamada y completitud de parámetros |

Respecto a la versión anterior (v10.8), el autor reporta una mejora del eje de enumeración (F1 +0,19) y del protocolo de herramientas (de 5/6 a 6/6), mientras que el resultado de test baja de 88,2 a 86,5, variación que el autor sitúa dentro de la banda de ruido de la métrica. La latencia media por petición en una sola GPU con bf16 es de aproximadamente 0,7 s según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.127 millones de parámetros, en bf16 los pesos ocupan aproximadamente 4,3 GB, a los que se suman los del adaptador y las activaciones del procesador visual.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se completó en una sola GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, el modelo base en bf16 queda al límite de GPUs de consumo con 8 GB y holgado en tarjetas de 16 GB o más, aunque esta estimación no está validada en la model card.
- Opciones de despliegue: transformers con PEFT (el método documentado por el autor); el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado y requeriría verificación por parte del usuario.
- Latencia: aproximadamente 0,7 s por petición en una sola GPU con bf16, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony-AndroidGrounding | 2.127 M (base) + adaptador | no disponible | Grounding de UI Android sobre Qwen3-VL-2B | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL-2B-Instruct | 2.127 M | no disponible en la información proporcionada | Modelo vision-language generalista | Apache-2.0 | Hugging Face |
| Otros modelos de grounding de UI | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite establecer una comparativa cuantitativa con alternativas especializadas en grounding de interfaz de usuario; los datos de benchmark del autor corresponden únicamente a sus propias pruebas internas.

## Limitaciones y advertencias

- El modelo solo devuelve coordenadas sugeridas; no ejecuta ninguna acción sobre el dispositivo ni interactúa con la interfaz.
- Dominio de entrenamiento limitado a capturas verticales de móvil de 720×1600; las pantallas horizontales y las interfaces web quedan fuera de distribución.
- La enumeración es conservadora (tiende a omitir cajas), con omisiones frecuentes en elementos pequeños de menos de 40 píxeles.
- Las relaciones de inclusión y jerarquía padre-hijo entre regiones son un punto débil: la verificación visual de relaciones de contención en el árbol de UI se sitúa en torno a 0,57 y hay casos de contenedores profundos sin caja.
- La sonda de persona supera las seis preguntas literales, pero no se han probado variantes de pregunta con reformulación amplia.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar cajas plausibles para objetivos inexistentes, aunque el protocolo de rechazo mitiga parcialmente este riesgo.
- El modelo declara un nombre y laboratorio ficticios sin relación con personas u organizaciones reales; la fecha de publicación indicada es igualmente ficticia.
- Los datos de entrenamiento (capturas reales) no se distribuyen por derechos de autor de las interfaces de terceros, lo que limita la reproducibilidad del entrenamiento.
- El adaptador no debe fusionarse con el modelo base según el autor, ya que la fusión destruye el eje de personalidad entrenado; el despliegue debe realizarse cargando base y adaptador por separado.
- Licencia Apache-2.0, compatible con uso comercial, en línea con la del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JivinDotL/pony-android-grounding
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
