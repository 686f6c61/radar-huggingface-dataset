# KlingTeam/VidEmo-7B

## Resumen

VidEmo-7B es un modelo multimodal de tipo video-text-to-text desarrollado por KlingTeam (Kuaishou Technology) junto con la Universidad de Nankai, especializado en razonamiento afectivo sobre video. Parte del modelo base Qwen2.5-VL-7B-Instruct y se ajusta para tareas de comprensión emocional en video mediante una metodología propia denominada "Affective-Tree Reasoning", presentada en el paper arXiv:2511.02712 y aceptada en NeurIPS 2025.

El modelo cuenta con 8.292.166.656 parámetros (aproximadamente 8,3 mil millones), pesos en formato safetensors y un tamaño de repositorio de 16,6 GB. Se publica bajo licencia Apache 2.0 y está orientado a un caso de uso muy concreto: inferir y razonar sobre el estado emocional de los contenidos de video, una tarea con aplicaciones en análisis de contenido, moderación y estudios de audiencia.

Su relevancia actual radica en que propone una arquitectura de razonamiento en árbol aplicada a la emoción, algo poco común en modelos de video-LLM, y en la disponibilidad de un modelo de 7B ajustable y ejecutable en hardware de consumo razonable, con derivados como VidEmo-3B y un dataset asociado, Emo-CFG.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen2.5-VL-7B-Instruct, con ajuste fino y razonamiento afectivo en árbol) |
| Parámetros totales | 8.292.166.656 (~8,3B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones adicionales no indicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VidEmo-7B hereda la arquitectura multimodal de Qwen2.5-VL-7B-Instruct, un modelo de visión-lenguaje que procesa secuencias de video (múltiples frames) y texto para generar respuestas en lenguaje natural. Sobre ese base se aplica un proceso de ajuste fino orientado a razonamiento emocional, denominado "Affective-Tree Reasoning" según el título del paper, que estructura el razonamiento del modelo como un árbol de inferencias afectivas en lugar de una cadena lineal.

El entrenamiento combina el modelo base preentrenado de Qwen con el dataset Emo-CFG (KlingTeam/Emo-CFG), un conjunto orientado a emoción en video. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste, por lo que esos datos deben considerarse no disponibles. La innovación destacable es precisamente la estrategia de razonamiento en árbol aplicada a la dimensión afectiva, presentada como contribución principal en NeurIPS 2025.

## Capacidades

- Generación de texto a partir de video: describe e interpreta contenido audiovisual.
- Razonamiento afectivo: infiere emociones y estados de ánimo a partir de vídeo, con razonamiento estructurado en árbol.
- Comprensión multimodal video-texto: entrada de frames de video más instrucciones textuales.
- Preguntas y respuestas sobre contenido de video en inglés.
- Razonamiento multi-paso sobre la dimensión emocional del contenido.
- Capacidad de seguir instrucciones en lenguaje natural (heredada del base Qwen2.5-VL-7B-Instruct).
- No hay indicación de soporte específico de tool calling, function calling, modo thinking explícito, audio o agentes en la información proporcionada.

## Casos de uso

- Moderación de contenido sensible: analizar vídeos subidos por usuarios para detectar tono emocional hostil o angustioso y priorizar revisiones humanas. El modelo está ajustado específicamente para interpretar emoción en video, lo que reduce falsos positivos frente a clasificadores de texto plano.
- Análisis de audiencia y estudios de mercado: procesar vídeos de anuncios o piezas de marketing y estimar la carga emocional percibida, alimentando informes de eficacia creativa.
- Investigación en ciencias sociales: etiquetar corpus de vídeo con anotaciones emocionales para estudios de comunicación, psicología o análisis de discurso, aprovechando el razonamiento en árbol para justificar las etiquetas.
- Sistemas de recomendación con señal afectiva: generar embeddings o etiquetas emocionales por vídeo que se integren en un ranker de recomendación para ajustar el feed según el estado emocional del usuario.
- Accesibilidad y descripción de contenido: generar descripciones de vídeo que incluyan el tono emocional (útil para personas con discapacidad visual o para indexación semántica).
- Detección de contenido para plataformas UGC: combinado con reglas de negocio, marcar segmentos de vídeo con alta carga emocional negativa para revisión o limitación de distribución.
- Q&A sobre archivos audiovisuales: responder preguntas como qué emoción domina una escena o cómo evoluciona el tono a lo largo del clip, en aplicaciones de búsqueda y archivo de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica la aceptación en NeurIPS 2025 y remite al paper arXiv:2511.02712 y al póster asociado, sin tablas de métricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: alrededor de 16–17 GB solo para pesos, más memoria para activaciones y frames de video; en la práctica se recomienda GPU de 24 GB o superior para inferencia cómoda.
- En cuantización 8 bits: aproximadamente 8–9 GB de pesos; en 4 bits, aproximadamente 4–5 GB, aunque las cuantizaciones no están publicadas oficialmente en el repo.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090 (24 GB) y RTX A6000 (48 GB) para desarrollo y despliegue en un equipo.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB) en BF16 con margen ajustado; en GPUs de 12–16 GB requeriría cuantización.
- Opciones de despliegue: al ser un modelo Qwen2.5-VL con safetensors, es compatible con frameworks que soportan esa familia (por ejemplo, vLLM, Transformers, y herramientas de cuantización como llama.cpp/GGUF cuando existan conversiones). La model card no enumera opciones de despliegue específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VidEmo-7B | ~8,3B | No disponible | Video + emoción (razonamiento afectivo en árbol) | Apache 2.0 | Hugging Face |
| VidEmo-3B | ~3B (tamaño no detallado) | No disponible | Misma familia, versión reducida | Apache 2.0 (según disponibilidad en repo) | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | ~8B | No disponible en la info | Visión-lenguaje generalista | Apache 2.0 | Hugging Face |
| Modelos video-LLM generalistas (p. ej. familia Qwen2.5-VL) | Variable | Variable | Descripción de video y QA multimodal general | Según modelo | Hugging Face |

La comparativa con otros modelos específicos de emoción en video no está disponible en la información proporcionada. La diferencia principal de VidEmo-7B frente a su base es el ajuste específico en razonamiento emocional y el uso del dataset Emo-CFG.

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo generativo, puede inventar descripciones de escenas o emociones no presentes en el vídeo, especialmente con clips ambiguos o de baja calidad.
- Sesgos conocidos: no se documentan sesgos en la model card. Dado que se ajusta sobre Qwen2.5-VL y datos de emoción, pueden heredarse sesgos culturales y demográficos en la interpretación emocional, que varían entre culturas y contextos.
- Idioma: el modelo está declarado solo para inglés (en); el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto y longitud: la longitud de contexto y la cantidad máxima de frames de vídeo soportados no están documentadas en la información disponible, lo que dificulta planificar inferencias con vídeos largos.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, con obligaciones de atribución y aviso de licencia.
- Producción: al ser un modelo de 8,3B con foco específico en emoción, conviene validar el rendimiento en el dominio propio antes de desplegarlo; no hay benchmarks publicados en la información disponible para justificar decisiones de arquitectura.
- Restricciones éticas: el uso para clasificación emocional de personas tiene implicaciones de privacidad y sesgo; en aplicaciones de moderación o recomendación conviene incorporar revisión humana.

## Enlaces

- [Hugging Face: KlingTeam/VidEmo-7B](https://huggingface.co/KlingTeam/VidEmo-7B)
- [Paper arXiv:2511.02712](https://arxiv.org/abs/2511.02712)
- [Página del proyecto VidEmo](https://zzcheng.top/VidEmo)
- [Repositorio GitHub: KlingTeam/VidEmo](https://github.com/KlingTeam/VidEmo)
- [Lista Awesome de emoción en LLM y MLLM](https://github.com/nku-zhichengzhang/Awesome-emotion_llm_and_mllm)
- [Póster NeurIPS 2025](https://zzcheng.top/assets/pdf/2025_NeurIPS_VidEmo_poster.pdf)
- [Modelo hermano VidEmo-3B](https://huggingface.co/KlingTeam/VidEmo-3B)
- [Dataset Emo-CFG](https://huggingface.co/datasets/KlingTeam/Emo-CFG)
- [Modelo base Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct)
