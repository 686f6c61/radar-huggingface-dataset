# lukeingawesome/SNUMED-4B

## Resumen

SNUMED-4B es un modelo de visión-lenguaje de dominio médico presentado por el equipo SNUMED (iRAIL lab y colaboradores) para la competición MMBU Challenge, en la pista Track 3 (límite de 4,66 mil millones de parámetros). Se construye sobre el modelo de lenguaje MedGemma 1.5 4B de Google, que se afina completamente, y sustituye la torre de visión original por un encoder médico propio basado en MedSigLIP-448 (parche de 14 píxeles) más un conector MLP. El resultado es un modelo de 4.340.981.185 parámetros que procesa imagen y texto para responder preguntas clínicas en un único objeto JSON, incluyendo cajas de detección en píxeles de la imagen original.

El modelo resuelve tareas de pregunta-respuesta multimodal sobre imágenes médicas, con capacidad de localización (detección) y de razonamiento sobre metadatos de contexto. Su relevancia radica en que demuestra un pipeline completo de adaptación de un modelo fundacional médico abierto a un formato de evaluación específico, combinando ajuste fino supervisado con destilación de conocimiento desde un modelo mayor del mismo equipo (SNUMED-31B) y un promediado uniforme de pesos (model soup) de cuatro continuaciones de entrenamiento.

Los pesos publicados son un promedio uniforme de continuaciones afinadas de una ejecución base, con un 49,85 de puntuación B en el conjunto público de desarrollo de MMBU según la auditoría propia del equipo (no el juez oficial). La licencia es la de Google Health AI Developer Foundations, con restricciones adicionales derivadas de las licencias de los datos de entrenamiento, y el uso está declarado exclusivamente para investigación, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: MedGemma 1.5 4B (lenguaje) + encoder MedSigLIP-448 (parche 14, readout de 8 queries) + conector MLP con embeddings de tipo y MLP residual con compuerta x2 |
| Parametros totales | 4.340.981.185 (modelo de lenguaje: 3.880.263.168; torre de visión: 428.573.504; conector: 32.144.513) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (other), con restricciones adicionales por licencias de datos de entrenamiento (no comercial, share-alike o no derivados en varias fuentes) |
| Formato de pesos | safetensors (902 tensores, todos en bfloat16; 8,68 GB en disco) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje MedGemma 1.5 4B con una torre de visión propia. La torre original de MedGemma se elimina y se sustituye por un encoder MedSigLIP-448 (parche de 14 píxeles) con un readout de 8 queries, que produce 264 tokens por imagen. Un conector intermedio (normalización, dos proyecciones, embeddings de tipo y dos MLP residuales con compuerta) alinea la salida visual con el espacio del modelo de lenguaje. El procesador parchea la plantilla de chat de MedGemma para que los elementos de imagen se rendericen antes que los de texto, inserta una línea con el tamaño de la imagen en píxeles y genera los píxeles mediante un redimensionado bicúbico a 448x448 con escala a [-1, 1], sin usar el procesador de imagen estándar de Gemma 3.

El entrenamiento parte del modelo base google/medgemma-1.5-4b-it y realiza un ajuste fino completo. Los pesos liberados son un promedio uniforme de cuatro continuaciones de una misma ejecución base: continuaciones con respuestas gold y continuaciones con destilación de conocimiento desacoplada (DKD, Zhao et al. 2022) desde el modelo SNUMED-31B del propio equipo. La destilación usó probabilidades top-64 del profesor sobre 23.024 filas etiquetadas del pool de entrenamiento (aproximadamente la mitad son imágenes que ninguno de los dos modelos vio durante el entrenamiento), aplicadas solo donde la respuesta del profesor coincidía con la etiqueta gold y mezcladas con entrenamiento sobre respuestas gold. Los datos de entrenamiento son exclusivamente datasets públicos de imagen médica convertidos al formato de pregunta-respuesta de MMBU; el conjunto público de MMBU nunca se usó como entrenamiento, solo como conjunto de auditoría. El modelo carga con `trust_remote_code=True` y desactiva globalmente el kernel SDPA fusionado de cuDNN al inicializarse.

## Capacidades

- Generación de texto y razonamiento sobre contenido visual médico: responde preguntas clínicas a partir de imágenes.
- Detección y localización: devuelve cajas de detección `[x, y, w, h]` en píxeles de la imagen original dentro de un objeto JSON.
- Respuesta estructurada: la salida es un único objeto JSON, lo que facilita el parseo automático en pipelines.
- Razonamiento sobre metadatos de contexto: puntuación C de 86,04 en el conjunto público de desarrollo de MMBU, orientada a información contextual de la imagen.
- Procesamiento de imágenes a 448x448 con 264 tokens por imagen, con redimensionado adaptativo del lado largo a 512 píxeles antes del recorte.
- Soporte de plantilla de chat con system prompt opcional y turnos multimodales.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación en evaluación multimodal médica: el modelo está diseñado para el harness de MMBU y devuelve JSON con cajas de detección, por lo que sirve como línea base reproducible en experimentos de benchmarking con imágenes médicas públicas.
- Anotación asistida de imágenes médicas: la salida estructurada con cajas `[x, y, w, h]` permite generar propuestas de localización que un revisor humano valida después, útil en la construcción de datasets.
- Estudio de destilación de conocimiento: al estar documentado el pipeline DKD desde un modelo de 31B, sirve como caso de referencia para investigar cómo transferir capacidad de un profesor grande a un alumno de 4B en dominio médico.
- Análisis de metadatos de contexto en imágenes clínicas: la puntuación C de 86,04 indica que el modelo extrae y razona sobre información contextual de la imagen, aplicable a tareas de catalogación y control de calidad de datasets.
- Prototipado de asistentes de pregunta-respuesta sobre imágenes médicas en entornos de investigación: con 9,0 GB de memoria GPU en bf16, cabe en GPUs de gama alta de consumo y permite iterar rápidamente en laboratorio.
- Comparación de encoders visuales médicos: al sustituir la torre de MedGemma por MedSigLIP-448 con 264 tokens por imagen, el modelo permite estudiar el impacto del encoder visual en tareas de VQA médica.
- Educación y formación: generación de respuestas explicativas sobre hallazgos en imágenes de datasets públicos, siempre con supervisión y sin uso clínico.

## Benchmarks y rendimiento

Los datos proceden de la auditoría propia del equipo sobre el conjunto público de desarrollo de MMBU (3.103 ítems), evaluado con el juez gpt-6-luna y no con el juez oficial, por lo que los números no son comparables directamente con el leaderboard. La métrica B = 0,8·T + 0,2·C, donde T es la precisión de tarea (incluida IoU de detección) y C la puntuación de metadatos de contexto.

| Modelo | B | T | C | B (subconjunto sin solapamiento) |
|---|---:|---:|---:|---:|
| SNUMED-4B (soup uniforme de 4 continuaciones, pesos bf16) | 49,85 | 40,80 | 86,04 | 49,39 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,0 GB de memoria GPU en pico con pesos en bfloat16 (dato medido por el equipo en una B300).
- GPU recomendadas: el equipo probó con una B300; por el tamaño (4,34B parámetros en bf16, 8,68 GB en disco) debería caber en GPUs con al menos 10-12 GB de VRAM, como RTX 4080/4090 o A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM en bf16; no se documentan cuantizaciones que reduzcan aún más el requisito.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la dependencia de código remoto y de la desactivación de cuDNN SDPA complica el despliegue en servidores de inferencia estándar.
- Latencia y throughput estimados: aproximadamente 0,5 s por pregunta de tarea y 2,5 s por pregunta de contexto, con batch 1 y GPU compartida (medición del equipo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SNUMED-4B | 4,34B | No disponible | B=49,85 en dev público de MMBU (auditoría propia, juez no oficial) | health-ai-developer-foundations, con restricciones de datos | Hugging Face (lukeingawesome/SNUMED-4B) |
| google/medgemma-1.5-4b-it | No disponible en la información | No disponible | No disponible | Términos de Google Health AI | Hugging Face (modelo base) |
| SNUMED-31B | 31B (aproximado por el nombre) | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks comparables de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse más allá de la relación profesor-alumno documentada en la destilación.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el propio autor declara que no es un dispositivo médico y que no debe usarse para toma de decisiones clínicas.
- Licencia restrictiva: la licencia health-ai-developer-foundations se combina con licencias de datos de entrenamiento no comerciales, share-alike o de no derivados, lo que limita el uso comercial de los pesos.
- Riesgo de alucinación: como modelo generativo de dominio médico, puede producir respuestas plausibles pero incorrectas; no se documentan medidas específicas de mitigación.
- Sesgos: no se documentan análisis de sesgos demográficos, de adquisición de imagen ni de equipamiento.
- Idiomas: no se especifican los idiomas soportados; la plantilla de chat proviene de MedGemma y no hay evaluación multilingüe publicada.
- Longitud de contexto: no documentada, lo que impide planificar conversaciones o documentos largos.
- Dependencia de código remoto: requiere `trust_remote_code=True` y desactiva globalmente el kernel SDPA fusionado de cuDNN, lo que puede afectar al rendimiento de otros modelos en el mismo proceso.
- Formato de salida rígido: la respuesta es un único objeto JSON con cajas en píxeles de la imagen original; cualquier cambio en el pipeline de preprocesado puede invalidar las coordenadas.
- Evaluación no oficial: los números de MMBU provienen de una auditoría con juez distinto al oficial y no son directamente comparables con el leaderboard.
- Fecha de creación futura en el repositorio (2026-12-10) y cero descargas o likes, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeingawesome/SNUMED-4B
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Encoder base: https://huggingface.co/google/medsiglip-448
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Referencia de destilación DKD (Zhao et al. 2022): no disponible enlace directo en la información proporcionada
