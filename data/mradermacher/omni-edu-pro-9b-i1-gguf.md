# mradermacher/Omni-Edu-Pro-9B-i1-GGUF

## Resumen

Omni-Edu-Pro-9B-i1-GGUF es la versión cuantizada con imatrix del modelo Omni-Edu-Pro-9B, desarrollado originalmente por el usuario lhpku20010120. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parámetros, orientado específicamente al ámbito educativo (K-12, tutoría y fundamentación curricular) y etiquetado por su autor como multimodal. Las cuantizaciones han sido generadas por mradermacher, un prolífico publicador de versiones GGUF para inferencia local.

El modelo base ha sido entrenado mediante aprendizaje por refuerzo (PPO), según los metadatos de la model card, y está diseñado para tareas de tutoría y asistencia educativa. La versión que nos ocupa ofrece un abanico amplio de cuantizaciones (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo modestas hasta estaciones de trabajo.

Su relevancia radica en la combinación de tres factores: un tamaño de 9B manejable en hardware de consumo, una especialización declarada en el dominio educativo y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. No obstante, la información pública sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer, según el formato de pesos y la librería transformers) |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | Inglés (según el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, etc.). Los metadatos indican que se trata de un modelo compatible con la librería `transformers`, con pipeline declarado de `reinforcement-learning`, y la model card menciona explícitamente el uso de PPO (Proximal Policy Optimization) en el entrenamiento. El dataset asociado es `lhpku20010120/Omni-Edu-Pro`, aunque no se especifica su composición, número de tokens ni proceso de filtrado.

La model card del cuantizador indica que el modelo es multimodal (visión), y que los ficheros `mmproj` necesarios para el procesamiento de imágenes se encuentran en el repositorio de cuantizaciones estáticas (`mradermacher/Omni-Edu-Pro-9B-GGUF`), no en este repositorio i1. Las cuantizaciones i1 utilizan un fichero imatrix para mejorar la calidad de las cuantizaciones de baja precisión, una técnica habitual de mradermacher.

## Capacidades

- Generación de texto conversacional en inglés, orientada a tutoría y explicaciones educativas.
- Capacidad multimodal (visión) declarada en la model card; requiere los ficheros `mmproj` del repositorio estático para su uso con llama.cpp.
- Fundamentación curricular (*curriculum-grounding*), según las etiquetas del modelo, orientada a alinear respuestas con contenidos de K-12.
- Entrenamiento con refuerzo (PPO), lo que sugiere optimización para respuestas preferidas en tareas de tutoría.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Tutoría educativa en inglés para niveles K-12: el modelo puede mantener diálogos multi-turno explicando conceptos, resolviendo dudas y adaptando el nivel de dificultad, gracias a su especialización declarada en educación.
- Generación de material didáctico: creación de ejercicios, explicaciones y resúmenes alineados con currículos escolares, apoyándose en la etiqueta de *curriculum-grounding*.
- Asistente de estudio local en hardware de consumo: con cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,6 GB) puede ejecutarse en GPUs de gama media para uso personal o en aulas con recursos limitados.
- Análisis de imágenes educativas (diagramas, pizarras, ejercicios escaneados): usando los ficheros `mmproj` del repositorio estático, el modelo puede procesar entradas visuales para tareas de explicación o corrección.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo local con licencia Apache 2.0, puede integrarse en plataformas escolares que no permitan enviar datos de menores a servicios en la nube.
- Prototipado de chatbots educativos: la licencia permisiva y la disponibilidad de cuantizaciones ligeras (IQ3_M, 4,6 GB) facilitan experimentación rápida en pipelines de investigación.
- Evaluación comparativa de modelos especializados: útil como referencia en estudios sobre ajuste por refuerzo aplicado a dominios educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-IQ1_S: ~3,0 GB
  - i1-IQ2_M: ~3,8 GB
  - i1-IQ3_M: ~4,6 GB
  - i1-Q4_K_M: ~5,8 GB
  - i1-Q5_K_M: ~6,6 GB
  - i1-Q6_K: ~7,5 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 no son necesarias para este tamaño, pero permitirían mayor throughput.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB (con cuantizaciones IQ2/IQ3) hasta 12-16 GB (Q4_K_M/Q5_K_M con contexto amplio).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros `mmproj` del repositorio estático son necesarios para el modo visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Omni-Edu-Pro-9B (este) | ≈8,95B | No disponible | Apache 2.0 | GGUF (i1 y static) | Especializado en educación K-12, multimodal declarado |
| Modelos educativos tipo Llama-3-8B fine-tune | ≈8B | 8K típico | Depende del fine-tune (Llama 3) | GGUF, safetensors | Ecosistema amplio, benchmarks públicos habituales |
| Mistral-7B-Instruct | ≈7,2B | 32K | Apache 2.0 | GGUF, safetensors | Referencia generalista, no especializada en educación |
| Gemma-2-9B | ≈9B | 8K | Gemma license | GGUF, safetensors | Generalista, restricciones de licencia |

No se dispone de datos de rendimiento comparativo para Omni-Edu-Pro-9B, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura, contexto, composición del dataset ni proceso de evaluación, lo que dificulta validar su calidad real.
- Solo inglés declarado: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a modelos de 9B sin benchmarks publicados; en contextos educativos esto es especialmente crítico (contenidos factuales incorrectos para menores).
- El modo visión requiere descargar los ficheros `mmproj` del repositorio estático; este repositorio i1 no los incluye.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio cuantizador las etiqueta como "for the desperate" o "very low quality".
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia de los datos de entrenamiento del modelo base antes de un uso comercial en producción.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- El modelo tiene muy pocos likes (1) y una fecha de creación muy reciente; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Omni-Edu-Pro-9B-i1-GGUF
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-9B
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Cuantizaciones estáticas (incluye `mmproj`): https://huggingface.co/mradermacher/Omni-Edu-Pro-9B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Omni-Edu-Pro-9B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
