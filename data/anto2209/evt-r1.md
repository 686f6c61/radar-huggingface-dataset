# AnTo2209/EVT-R1

## Resumen

EVT-R1 es un modelo de visión-lenguaje (VLM) especializado en el análisis de vídeo marino y el razonamiento sobre eventos episódicos, desarrollado por el usuario AnTo2209 y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre la arquitectura Qwen3-VL (tag `qwen3_vl`) y está afinado mediante técnicas de aprendizaje por refuerzo (reinforcement learning) para tareas de video question answering (VideoQA) centradas en secuencias submarinas y eventos discretos en el tiempo.

El modelo resuelve el problema de interpretar y razonar sobre contenido audiovisual científico de carácter episódico: identificar eventos concretos en grabaciones marinas, responder preguntas sobre ellos y encadenar razonamiento multi-paso sobre la línea temporal del vídeo. Es relevante para investigadores en biología marina, oceanografía y análisis automatizado de vídeo científico, donde los modelos generalistas rinden peor por la especificidad del dominio y la necesidad de localización temporal precisa.

Con aproximadamente 8.770 millones de parámetros (pesos en safetensors, repo de 17,5 GB), pipeline `visual-question-answering` y compatibilidad con endpoints, EVT-R1 se posiciona como un modelo de tamaño medio-alto que requiere infraestructura GPU dedicada. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (vision-lenguaje) |
| Parametros totales | 8.767.123.696 (~8,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EVT-R1 parte de la familia Qwen3-VL, una arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. El tag `qwen3_vl` y el pipeline `visual-question-answering` confirman esta base. El modelo incorpora además un proceso de afinado mediante aprendizaje por refuerzo (tag `reinforcement-learning`), orientado a mejorar el razonamiento sobre eventos episódicos en vídeo marino (tags `marine-video`, `episodic-events`, `videoqa`).

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF, DPO u otras variantes de optimización por preferencias. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La información disponible se limita a los metadatos de la model card y a los tags del repositorio.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo (image-text-to-text).
- Respuesta a preguntas visuales (visual question answering) sobre contenido de vídeo.
- Razonamiento sobre eventos episódicos: localización e interpretación de eventos discretos en secuencias temporales.
- Análisis especializado de vídeo marino y submarino.
- Razonamiento multi-paso orientado por aprendizaje por refuerzo (tag `reinforcement-learning`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`en`).
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis automatizado de grabaciones submarinas: el modelo puede procesar vídeo marino y responder preguntas sobre especies, comportamientos o eventos observados, aprovechando su especialización en `marine-video` y `videoqa`.
- Etiquetado y anotación de eventos episódicos en vídeo científico: útil para investigadores que necesitan localizar y describir eventos discretos en secuencias largas de observación oceánica.
- Asistencia a investigadores en biología marina: consultas en lenguaje natural sobre segmentos de vídeo para acelerar la revisión manual de material grabado.
- Indexación semántica de archivos audiovisuales marinos: generación de descripciones y respuestas que permiten construir índices consultables sobre grandes volúmenes de vídeo.
- Docencia y divulgación científica: responder preguntas sobre clips de vídeo marino en entornos educativos, con razonamiento explicativo sobre lo observado.
- Control de calidad en pipelines de video analytics: verificación de detecciones y eventos en flujos de procesamiento de vídeo submarino mediante preguntas de validación.
- Investigación en razonamiento temporal multimodal: como modelo de referencia para experimentos sobre eventos episódicos y RL aplicado a VideoQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8,77 B de parámetros, en FP16/BF16 se requieren aproximadamente 17-18 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teóricas, no confirmadas para este modelo).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para inferencia en precisión completa; RTX 4090 (24 GB) viable en FP16 con margen ajustado.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 3090, RTX 4090) en FP16; en GPUs de 12-16 GB requeriría cuantización, no confirmada oficialmente.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVT-R1 | ~8,77 B | no disponible | VLM especializado en vídeo marino y VideoQA | Apache 2.0 | Gated en Hugging Face |
| Qwen3-VL (base) | no disponible | no disponible | VLM generalista image-text-to-text | según variante | Público en Hugging Face |
| Alternativas VideoQA generalistas | no disponible | no disponible | VLM para vídeo de propósito general | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoría no está disponible en la información proporcionada; únicamente se conoce su relación con la familia Qwen3-VL como modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-VL, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier VLM; el razonamiento sobre eventos episódicos en vídeo puede producir descripciones plausibles pero incorrectas, especialmente con material fuera de dominio.
- Limitaciones de idioma: soporte declarado únicamente en inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que dificulta planificar el procesamiento de vídeos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es gated y requiere aceptar las condiciones en Hugging Face; conviene revisar los términos adicionales del autor.
- Caveat para producción: con 0 descargas y 0 likes, el modelo carece de validación comunitaria; no hay benchmarks publicados, por lo que su rendimiento real es desconocido.
- Especialización estrecha: su afinado en vídeo marino puede degradar el rendimiento en dominios visuales generales.

## Enlaces

- Hugging Face: https://huggingface.co/AnTo2209/EVT-R1
- Paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
