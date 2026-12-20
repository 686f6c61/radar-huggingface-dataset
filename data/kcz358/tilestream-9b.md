# kcz358/TileStream-9B

## Resumen

TileStream-9B es un modelo multimodal ómnium desarrollado por Kaichen Zhang, Wei Liu, Wei Huang, Peixian Chen, Weibo Gu, Xing Sun y Xiaojuan Qi (repositorio de GitHub bajo la cuenta kcz358), presentado en el artículo "TileStream: A Codec-Guided Omni Model for Offline and Streaming Video Understanding". El modelo aborda dos problemas de la comprensión de vídeo con modelos de lenguaje: el coste computacional de procesar muchos fotogramas en contextos largos y la falta de arquitecturas unificadas para responder a vídeo offline y a interacción audiovisual en tiempo real.

Su innovación principal es la fusión de teselas RGB guiada por códec: utiliza el coste de bits de x265 para asignar teselas finas de 32×32 a las regiones activas y teselas fusionadas de hasta 256×256 a las regiones de fondo predecibles, manteniendo cobertura espacial del 100 % y reutilizando directamente el codificador visual de Qwen3.5 sin añadir un codificador de códec adicional. Sobre una única línea temporal causal intercala teselas RGB fusionadas, 25 tokens de audio por segundo (Qwen2-Audio), texto del usuario y salidas del modelo con tasa controlada (silencio o 13, 25 y 50 tokens/s), con reutilización de la caché KV.

El modelo tiene 9B parámetros nominales (10.052.029.680 parámetros según los metadatos del Hub), un tamaño de repositorio de 20,1 GB, está etiquetado para la tarea video-text-to-text y solo declara soporte de inglés. Su relevancia actual reside en la eficiencia: según la model card, reduce los tokens visuales entre 2,5 y 3,5 veces, baja el TTFT a 3,0 veces menos en secuencias de 256 fotogramas (de 10,50 s a 3,51 s) y permite entre 3,1 y 4,6 veces más fotogramas en un contexto de streaming de 262K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal ómnium con fusión de teselas RGB guiada por códec (x265), codificador visual Qwen3.5, audio Qwen2-Audio y línea temporal causal unificada |
| Parametros totales | 9B nominales (10.052.029.680 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens en streaming (según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

TileStream-9B es un modelo ómnium que procesa vídeo, audio y texto en una arquitectura causal unificada. El componente visual se basa en la fusión de teselas guiada por códec: se calcula el coste de bits de x265 sobre el vídeo para identificar regiones activas, que reciben teselas de 32×32 píxeles, y regiones de fondo predecibles, que se fusionan en teselas de hasta 256×256. De este modo se conserva el 100 % de la cobertura espacial y se reutiliza el codificador visual preentrenado de Qwen3.5 sin entrenar un codificador de códec específico. La entrada intercala estas teselas con 25 tokens de audio por segundo mediante Qwen2-Audio, el texto del usuario y las salidas del modelo, todo sobre un reloj causal común con reutilización de la caché KV.

El modelo unifica la respuesta offline a preguntas sobre vídeo y la interacción en streaming en tiempo real. En modo streaming, la salida del modelo tiene tasa controlada: puede permanecer en silencio o generar a 13, 25 o 50 tokens por segundo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el conjunto de datos asociado se publica como TileStream-Data en Hugging Face. Tampoco se especifica el mecanismo exacto de decodificación especulativa ni otras optimizaciones de inferencia más allá de la reutilización de caché KV.

## Capacidades

- Comprensión de vídeo offline mediante respuesta a preguntas (video question answering).
- Interacción audiovisual en streaming en tiempo real con tasa de salida controlada (silencio, 13, 25 o 50 tokens/s).
- Procesamiento conjunto de vídeo, audio (25 tokens/s con Qwen2-Audio) y texto.
- Fusión adaptativa de teselas RGB guiada por códec con cobertura espacial completa.
- Razonamiento multi-turno sobre contenido audiovisual con contexto largo (hasta 262K tokens en streaming).
- Generación de texto en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Análisis de vídeo offline en producción: el modelo responde preguntas sobre vídeos largos reduciendo entre 2,5 y 3,5 veces los tokens visuales, lo que permite procesar más fotogramas dentro de la ventana de contexto y abaratar el coste por consulta en pipelines de moderación de contenido o indexación de archivo audiovisual.
- Asistente de videoconferencia en tiempo real: la arquitectura de streaming con reloj causal y reutilización de caché KV permite generar respuestas a 13, 25 o 50 tokens/s mientras se recibe audio y vídeo, adecuado para resúmenes en directo o transcripción asistida de reuniones.
- Accesibilidad audiovisual: la combinación de audio (25 tokens/s) y vídeo fusionado permite generar descripciones o subtítulos contextuales en inglés para personas con discapacidad auditiva o visual, con latencia reducida gracias al TTFT 3,0 veces menor en secuencias de 256 fotogramas.
- Vigilancia y análisis de escenas en directo: la asignación de teselas finas a regiones activas y gruesas al fondo permite detectar eventos en cámaras de seguridad o tráfico con menor coste de tokens que un modelo de visión estándar, manteniendo cobertura espacial completa.
- Agente de soporte sobre grabaciones de producto: el modelo puede responder preguntas multi-turno sobre demostraciones grabadas o tutoriales en vídeo, reutilizando la caché KV para mantener el contexto entre turnos.
- Investigación en comprensión de vídeo: el repositorio incluye scripts de evaluación e inferencia offline, lo que facilita reproducir los experimentos del artículo y comparar la fusión de teselas guiada por códec con codificadores visuales convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia: reducción de tokens visuales de 2,5 a 3,5 veces, TTFT 3,0 veces menor en secuencias de 256 fotogramas (de 10,50 s a 3,51 s) y entre 3,1 y 4,6 veces más fotogramas en un contexto de streaming de 262K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 10.052 millones de parámetros en safetensors ocupa unos 20,1 GB en precisión de 16 bits, por lo que la inferencia en fp16 requeriría del orden de 20 GB de VRAM más la caché KV, que con contextos de hasta 262K tokens puede ser muy elevada.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, encajaría en GPU de centro de datos como A100 40/80 GB o H100, y en consumer GPU de gama alta (RTX 4090 de 24 GB) solo con cuantización.
- Cabe en consumer GPU: no confirmado; probablemente solo con cuantización en GPUs de 24 GB o superiores.
- Opciones de despliegue: el repositorio de GitHub incluye el submódulo third_party/vllm y el submódulo third_party/codec-video-prep, lo que indica soporte mediante vLLM. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput estimados: TTFT de 3,51 s en secuencias de 256 fotogramas según la model card; tasas de salida controladas de 13, 25 o 50 tokens/s en modo streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TileStream-9B | 9B nominales (10,05B en metadatos) | 262K tokens en streaming | Ómnium vídeo+audio+texto con fusión de teselas guiada por códec | no disponible | Hugging Face (kcz358/TileStream-9B) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la model card no incluye tablas comparativas frente a otros modelos ómnium o de comprensión de vídeo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo multimodal, existe riesgo de respuestas incorrectas sobre contenido audiovisual no visto o ambiguo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; no se especifica comportamiento en otros idiomas. El contexto de 262K tokens se menciona para streaming, pero no se detalla el límite en modo offline.
- Restricciones de licencia: la licencia no está disponible en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el despliegue depende de submódulos externos (third_party/vllm y third_party/codec-video-prep) y de un proceso de preparación de vídeo con x265; la madurez y el mantenimiento de esas dependencias no están documentados. El modelo tiene 79 descargas y 1 like en el Hub, lo que indica una adopción muy limitada y poca validación comunitaria. La fecha de creación (diciembre de 2026) y el identificador arXiv 2612.24502 corresponden a un trabajo muy reciente, sin evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kcz358/TileStream-9B
- Artículo (arXiv): https://arxiv.org/abs/2612.24502
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.24502
- Código en GitHub: https://github.com/kcz358/TileStream
- Sitio del proyecto: https://kcz358.github.io/TileStream/
- Dataset: https://huggingface.co/datasets/kcz358/TileStream-Data
