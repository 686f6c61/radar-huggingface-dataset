# meetara-lab/meetara-gemma4-e4b-it-gguf

## Resumen

meeTARA Gemma 4 E4B IT (GGUF) es una distribución cuantizada en formato GGUF del modelo google/gemma-4-E4B-it, publicada por meetara-lab para inferencia local. Forma parte del proyecto meeTARA, un asistente offline orientado a privacidad, con enfoque en conversaciones de apoyo emocional no clínico, productividad y asistencia cotidiana. El repositorio incluye tanto el modelo de texto en cuantización Q4_K_M como un proyector visión-lenguaje (VL) que habilita flujos multimodales cuando se cargan ambos ficheros.

El modelo base tiene 7.518.069.290 parámetros según los metadatos del Hub y una licencia Apache 2.0 heredada del modelo original de Google. El repositorio ocupa 17,0 GB, lo que refleja la presencia de múltiples variantes y del proyector VL. La etiqueta de idioma declarada es únicamente inglés (`en`), lo que limita su uso en otros idiomas sin validación adicional.

Su relevancia radica en ofrecer una vía práctica para ejecutar un modelo instruccional multimodal de tamaño medio (E4B) en hardware local mediante GGUF, con el ecosistema de herramientas asociado (llama.cpp, Ollama, etc.) y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it; detalles específicos no disponibles) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante listada en el repositorio) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + proyector VL) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base google/gemma-4-E4B-it en la información proporcionada. Se trata de un modelo instruction-tuned de la familia Gemma 4, con variante E4B (tamaño efectivo de 4B según la nomenclatura de la familia). El repositorio de meetara-lab no documenta el proceso de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable de esta distribución es la inclusión de un proyector visión-lenguaje (`meetara-vl-gemma4-e4b-it.gguf`) que debe cargarse junto al modelo de texto para habilitar flujos multimodales. El autor indica que el par texto-proyector debe mantenerse emparejado por variante (E4B con E4B). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional con buen seguimiento de instrucciones y calidad de diálogo.
- Comprensión contextual en conversaciones multi-turno orientadas a soporte al usuario.
- Estilo de comunicación adaptativo: claro, conciso y práctico.
- Flujos multimodales opcionales (imagen + texto) al cargar el proyector VL junto al modelo de texto.
- Soporte de conversación con etiquetas think (según la naturaleza instruction-tuned del modelo base).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agente multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés declarado.

## Casos de uso

- Asistente personal local: ejecución en máquina del usuario mediante llama.cpp u Ollama con la cuantización Q4_K_M, aprovechando el enfoque offline-first y de privacidad del proyecto meeTARA para conversaciones cotidianas sin enviar datos a la nube.
- Apoyo emocional no clínico: conversaciones de acompañamiento y escucha activa en las que el modelo ofrece respuestas empáticas y orientadas a la acción, con la advertencia explícita de que no sustituye a profesionales sanitarios.
- Productividad y guía diaria: resolución de dudas, organización de tareas y recomendaciones prácticas en un asistente de escritorio o integrado en una aplicación local.
- Asistencia multimodal básica: descripción y análisis de imágenes combinadas con texto cuando se carga el proyector VL, útil para accesibilidad o interpretación de capturas y documentos escaneados.
- Prototipado de asistentes privados: base para desarrolladores que necesitan un modelo instruccional de ~7,5B parámetros ejecutable en local para validar flujos conversacionales antes de pasar a producción.
- Evaluación de cuantización GGUF: referencia práctica para medir el equilibrio calidad/velocidad de Q4_K_M en un modelo E4B multimodal en hardware de consumo.
- Integración en aplicaciones de escritorio o móvil: al estar en formato GGUF, puede embeberse en clientes que usen llama.cpp como backend de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M y ~7,5B parámetros, el peso del modelo ronda los 4-5 GB; sumando overhead de contexto y el proyector VL, se estima un rango de 6-8 GB de VRAM para uso cómodo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA RTX 3060/4060 (12 GB) o superiores para texto; RTX 4070/4080/4090 para mayor velocidad y contexto; A100/H100 solo si se requiere serving de alta concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más en cuantización Q4_K_M; con 6 GB puede requerir contexto reducido u offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el proyector VL requiere un runtime que soporte el par texto+proyector (por ejemplo, llama.cpp con soporte multimodal).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meeTARA Gemma 4 E4B IT GGUF | 7.518.069.290 | no disponible | Apache 2.0 | GGUF (Q4_K_M) + proyector VL | Distribución cuantizada de google/gemma-4-E4B-it, idioma inglés |
| google/gemma-4-E4B-it | no disponible en la información | no disponible | Apache 2.0 | safetensors (presumible, no confirmado) | Modelo base original de Google |
| meetara-medgemma-2-e4b-it-gguf | no disponible | no disponible | no disponible | GGUF | Variante del mismo autor orientada a medicina |
| meetara-embeddinggemma-2-gguf | no disponible | no disponible | no disponible | GGUF | Modelo de embeddings del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está validado.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que dificulta planificar casos de uso con ventanas largas.
- Riesgo de alucinación: inherente a los modelos generativos instruction-tuned; no hay evaluación publicada que lo cuantifique.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base de Google, hereda los sesgos del mismo.
- Uso sanitario: el propio autor advierte que el modelo no sustituye asesoramiento médico, legal, financiero ni de emergencia; en situaciones de alto riesgo debe escalarse a profesionales cualificados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it, ya que la model card afirma que la licencia es "la misma que la del upstream".
- Cuantización única: solo se ofrece Q4_K_M; no hay variantes Q5, Q6, Q8 ni FP16 en el repositorio, lo que limita el ajuste fino de calidad frente a velocidad.
- Emparejamiento VL: el proyector debe coincidir con la variante E4B del modelo de texto; una combinación incorrecta puede producir resultados erróneos.
- Repositorio de 17,0 GB: el tamaño incluye múltiples ficheros; conviene revisar el contenido antes de descargar para no consumir espacio innecesario.
- Soporte de tool calling y agentes: no documentado, por lo que no debe asumirse en pipelines de producción sin validación previa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- Modelo base Google: https://huggingface.co/google/gemma-4-E4B-it
- Buscador de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicación meeTARA (GitHub): https://github.com/rbasina/meetara
- Espacio meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
