# mradermacher/Omni-Edu-Pro-27B-i1-GGUF

## Resumen

Omni-Edu-Pro-27B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Omni-Edu-Pro-27B, desarrollado originalmente por el usuario lhpku20010120 y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors del modelo base), orientado específicamente al ámbito educativo: tutoría K-12, fundamentación curricular y aprendizaje asistido. El modelo base está etiquetado como multimodal (visión) y su entrenamiento incorpora aprendizaje por refuerzo con PPO sobre el dataset Omni-Edu-Pro.

La relevancia de esta ficha reside en que el repositorio ofrece una batería completa de cuantizaciones GGUF (desde IQ1_S de 7,8 GB hasta Q6_K de 22,2 GB), lo que permite ejecutar un modelo de 27B en hardware de consumo con distintas relaciones calidad/tamaño. El autor mantiene tanto cuantizaciones estáticas (repositorio Omni-Edu-Pro-27B-GGUF) como cuantizaciones ponderadas con imatrix (i1), que suelen ofrecer mejor perplejidad por bit en rangos bajos.

La licencia es Apache 2.0, lo que facilita el uso comercial. El idioma declarado es únicamente inglés. No se dispone de información publicada sobre longitud de contexto, composición exacta del dataset ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de visión según la model card); detalles de arquitectura no disponibles |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K. Estáticas disponibles en repositorio aparte |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es un transformer multimodal (etiquetado como vision model en la model card del cuantizador), con aproximadamente 26,9 mil millones de parámetros. El pipeline declarado es reinforcement-learning y las etiquetas incluyen PPO, lo que sugiere que el ajuste final se realizó mediante aprendizaje por refuerzo con optimización de política proximal sobre el dataset Omni-Edu-Pro, orientado a tareas de tutoría y fundamentación curricular K-12.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la arquitectura exacta del codificador visual ni la longitud de contexto nativa. Las cuantizaciones i1 emplean un fichero imatrix (0,1 GB) generado para mejorar la calidad de las cuantizaciones de baja precisión, una técnica habitual de mradermacher. Los ficheros mmproj necesarios para la parte de visión se alojan en el repositorio estático Omni-Edu-Pro-27B-GGUF, no en este repositorio i1.

## Capacidades

- Generación de texto conversacional orientada a tutoría educativa y explicaciones curriculares.
- Procesamiento multimodal de imágenes (modelo de visión), con ficheros mmproj en el repositorio estático.
- Razonamiento multi-turno en contextos de enseñanza (el pipeline y las etiquetas apuntan a diálogo tutor-alumno).
- Fundamentación curricular (curriculum-grounding): alineación de respuestas con contenidos de K-12 según las etiquetas del autor.
- Ajuste mediante RL/PPO, presumiblemente para mejorar la calidad pedagógica de las respuestas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking explícito, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Tutoría de matemáticas de primaria y secundaria: el modelo puede resolver y explicar paso a paso ejercicios de aritmética, álgebra y geometría, aprovechando su ajuste con RL orientado a la enseñanza y su etiquetado K-12.
- Apoyo a la comprensión lectora: dado un texto y una imagen de un ejercicio, el modelo puede responder preguntas sobre el contenido si se despliega con el mmproj del repositorio estático, lo que lo hace útil en plataformas de aprendizaje con material escaneado.
- Generación de explicaciones curriculares: producción de resúmenes y explicaciones adaptadas a distintos niveles educativos, apoyándose en la etiqueta curriculum-grounding del autor.
- Asistente de estudio conversacional: integración en un chatbot de repaso multi-turno para alumnos, con cuantización Q4_K_M (16,8 GB) para servidores con una sola GPU de 24 GB.
- Despliegue en laboratorios educativos con hardware de consumo: la cuantización IQ3_M (12,9 GB) o Q4_K_S (15,7 GB) permite ejecutar el modelo en una RTX 4090 (24 GB) o incluso en configuraciones con 16 GB usando IQ3_XS (12,3 GB) con offload parcial.
- Prototipado de herramientas de evaluación automática: uso del modelo para generar rúbricas y feedback sobre respuestas de alumnos en inglés, con la salvedad de que no hay benchmarks publicados que validen su fiabilidad en producción.
- Investigación en RL aplicado a educación: el modelo base y su dataset permiten estudiar técnicas PPO aplicadas a dominios educativos, reutilizando las cuantizaciones para experimentación rápida en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos + overhead de contexto, aproximada):
  - IQ1_S (7,8 GB): ~9-10 GB.
  - IQ2_M (10,5 GB): ~12-13 GB.
  - IQ3_M (12,9 GB): ~15-16 GB.
  - Q4_K_M (16,8 GB): ~19-20 GB.
  - Q5_K_M (19,4 GB): ~22-23 GB.
  - Q6_K (22,2 GB): ~25-26 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q6_K y para el modelo sin cuantizar (pesos fp16 ~54 GB).
- Cabe en GPU de consumo: sí, desde IQ2_M en GPUs de 12 GB con offload parcial; IQ3_M y Q4_K_S en 16 GB; Q4_K_M y superiores en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para la parte de visión es necesario cargar el mmproj del repositorio estático. vLLM y TGI no soportan GGUF de forma nativa generalizada; para esos motores habría que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omni-Edu-Pro-27B-i1-GGUF | 26,9B | no disponible | Apache 2.0 | GGUF (i1) | Especializado en educación K-12, multimodal, RL/PPO |
| Omni-Edu-Pro-27B (base) | 26,9B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar, requiere ~54 GB en fp16 |
| Omni-Edu-Pro-27B-GGUF (estático) | 26,9B | no disponible | Apache 2.0 | GGUF estático | Misma familia, cuantizaciones sin imatrix, incluye mmproj |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- No hay benchmarks publicados: no es posible validar la calidad pedagógica, la precisión factual ni la robustez frente a alucinaciones.
- Riesgo de alucinación inherente a modelos de 27B sin datos de evaluación pública; en contextos educativos esto es crítico porque los errores pueden propagarse a los alumnos.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La parte de visión requiere descargar el mmproj desde el repositorio estático; este repositorio i1 no lo incluye.
- El repositorio ocupa 305,8 GB en total; conviene descargar solo la cuantización necesaria.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene revisar la model card del modelo base por si hubiera condiciones adicionales no reflejadas aquí.
- No hay información sobre sesgos, filtros de seguridad ni alineación; en producción educativa se recomienda añadir capas de moderación y verificación factual.
- El campo de idiomas del repositorio figura como "no disponibles" en los metadatos de Hugging Face, aunque la model card declara inglés.

## Enlaces

- Repositorio Hugging Face (i1 GGUF): https://huggingface.co/mradermacher/Omni-Edu-Pro-27B-i1-GGUF
- Repositorio estático GGUF (incluye mmproj): https://huggingface.co/mradermacher/Omni-Edu-Pro-27B-GGUF
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-27B
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Página de descargas del cuantizador: https://hf.tst.eu/model#Omni-Edu-Pro-27B-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
