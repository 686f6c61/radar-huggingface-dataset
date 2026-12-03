# caveman-so/caveling-2-mini-MLX-NVFP4

## Resumen

Caveling 2 Mini MLX NVFP4 es una cuantización de 4 bits del modelo multimodal Caveling 2 Mini, publicada por el usuario caveman-so bajo licencia Apache 2.0. Se distribuye en formato MLX (safetensors) y está pensada específicamente para su ejecución en Apple Silicon mediante la librería mlx-vlm. El modelo base es de tipo mixto de expertos (MoE) según las etiquetas de la model card, con capacidades de razonamiento y eficiencia computacional como eje declarado ("reasoning-efficiency").

El artefacto contiene 26.388.641.280 parámetros en safetensors y ocupa 18,7 GB en el repositorio, lo que corresponde a una cuantización NVFP4 (4 bits por peso). La pipeline declarada es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto. El idioma declarado es únicamente inglés.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de un modelo multimodal MoE para el ecosistema Apple; por otro, la información pública es muy escasa (cero descargas, una sola interacción, model card sin datos técnicos verificables más allá de las etiquetas), por lo que muchos campos deben marcarse como no disponibles. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (según etiquetas de la model card); detalles no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx (mlx-vlm) |
| Tamano del repositorio | 18,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | caveman-so/caveling-2-mini |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE (mixture of experts) y multimodal, con soporte de image-text-to-text, pero no proporciona detalles sobre el número de expertos, la proporción de parámetros activos, la dimensionalidad de las capas ni el mecanismo de atención. Tampoco se documenta si emplea atención lineal, decodificación especulativa u otras innovaciones. La etiqueta "inkling2_loop" sugiere una variante de bucle o recurrencia en la arquitectura Inkling 2, pero no hay información que lo confirme.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El modelo base (caveling-so/caveling-2-mini) es la referencia para obtener esa información, que no está incluida en esta ficha. La cuantización NVFP4 es una innovación de formato (4 bits con escalado de precisión) orientada a reducir el uso de memoria en Apple Silicon, pero no se documentan las pérdidas de calidad asociadas.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta pares imagen-texto y produce respuestas textuales.
- Razonamiento multi-paso: la etiqueta "reasoning-efficiency" indica optimización para cadenas de razonamiento, aunque no se detalla el mecanismo.
- Procesamiento de imágenes: pipeline image-text-to-text confirmada.
- Conversación multi-turno: etiqueta "conversational".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible; la model card no menciona etiquetas think.
- Audio: no disponible.

## Casos de uso

- Análisis de documentos escaneados en inglés: el modelo puede recibir una imagen de un documento y extraer o resumir su contenido textual, aprovechando su naturaleza image-text-to-text y su ventana de contexto (no documentada).
- Asistencia visual en aplicaciones macOS: al ejecutarse sobre MLX en Apple Silicon, puede integrarse en apps nativas que requieran descripción de imágenes o respuesta a preguntas sobre capturas de pantalla.
- Prototipado de agentes visuales en local: desarrolladores que quieran experimentar con un MoE multimodal en un Mac Studio o MacBook Pro sin depender de la nube.
- Moderación de contenido visual: clasificación y descripción de imágenes en pipelines de revisión, con la ventaja de ejecución local y licencia Apache 2.0.
- Generación de descripciones para accesibilidad: conversión de imágenes a texto alternativo en inglés para sitios web o aplicaciones.
- Investigación en eficiencia de razonamiento: el modelo está etiquetado como "reasoning-efficiency", por lo que sirve como banco de pruebas para estudiar cómo se comporta un MoE multimodal cuantizado a 4 bits en tareas de razonamiento visual.
- Educación y demos interactivas: aplicaciones de preguntas y respuestas sobre imágenes en entornos con hardware Apple, sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 18,7 GB solo para los pesos en NVFP4; con overhead de ejecución (KV cache, activaciones) se recomienda un mínimo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No está pensado para GPUs NVIDIA/AMD convencionales, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con 24 GB o más de memoria unificada; en GPUs de consumo x86 no es directamente compatible sin conversión.
- Opciones de despliegue: mlx-vlm (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Caveling 2 Mini MLX NVFP4 | 26,4 B (MoE) | no disponible | Apache 2.0 | safetensors MLX | Hugging Face |
| Modelo base caveling-so/caveling-2-mini | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Alternativas multimodales MoE para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría; los datos de rendimiento y contexto del modelo base no están publicados en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Datos técnicos incompletos: no se documentan contexto, parámetros activos, composición del entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos ni medidas de mitigación.
- Cuantización NVFP4: la pérdida de precisión respecto al modelo base no está medida; puede afectar a tareas de razonamiento fino o matemáticas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las posibles restricciones del modelo base.
- Ecosistema limitado: dependencia de MLX y Apple Silicon; no hay soporte documentado para otros backends.
- Madurez: cero descargas y una sola interacción en el momento de la ficha; no hay evidencia de uso en producción.
- Etiquetas think: la model card no menciona etiquetas de razonamiento explícitas, por lo que no se debe asumir un modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini-MLX-NVFP4
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- Librería mlx-vlm: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
