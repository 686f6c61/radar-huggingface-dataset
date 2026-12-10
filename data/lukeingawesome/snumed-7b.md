# lukeingawesome/SNUMED-7B

## Resumen

SNUMED-7B es un modelo de lenguaje y visión de 7 mil millones de parámetros desarrollado por el equipo SNUMED (Hanbin Ko, YeongJin Kim, Kyungmin Jeon y Jihun Kim) como participación en la competición MMBU Challenge, pista 2. Se trata de un ajuste fino supervisado del modelo Lingshu-7B, que a su vez se construye sobre la arquitectura Qwen2.5-VL, orientado a tareas médicas que combinan imagen y texto. El modelo se distribuye a través de Hugging Face con la etiqueta de pipeline `image-text-to-text` y licencia MIT.

El modelo resuelve el problema de interpretar y razonar sobre contenido médico multimodal: informes, radiografías, gráficos clínicos o preguntas de examen médico con soporte visual. Su relevancia actual reside en que forma parte del ecosistema de modelos médicos abiertos que buscan reproducir capacidades de visión-lenguaje en dominios especializados sin depender de APIs propietarias.

La información pública disponible es muy limitada: la model card indica explícitamente que los pesos se están subiendo y que la ficha se completará con detalles de entrenamiento, evaluación y divulgación de datos. No se han publicado especificaciones de contexto, idiomas ni resultados de benchmarks. El autor advierte que es un modelo exclusivamente para investigación y no un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (modelo base Lingshu-7B) |
| Parámetros totales | 7B (según denominación del modelo) |
| Parámetros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (se indica que los pesos se están subiendo) |

## Arquitectura y entrenamiento

SNUMED-7B hereda la arquitectura de Lingshu-7B, un modelo médico multimodal construido sobre Qwen2.5-VL. Esta familia emplea un transformer con un codificador visual acoplado a un decodificador de lenguaje, diseñado para procesar entradas intercaladas de imagen y texto y generar respuestas textuales. El ajuste realizado por el equipo SNUMED es un fine-tuning sobre el checkpoint base, orientado específicamente a las tareas de la pista 2 del MMBU Challenge.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales. La model card indica que estos detalles se publicarán en futuras actualizaciones junto con la divulgación de los datos de entrenamiento y la evaluación.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes junto con texto para responder preguntas.
- Comprensión de imágenes médicas: orientado a tareas de visión-lenguaje en el dominio sanitario (radiología, informes, gráficos clínicos).
- Respuesta a preguntas de opción múltiple con soporte visual, según la orientación al benchmark MMBU.
- Procesamiento de entradas image-text-to-text mediante la librería transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Investigación en modelos médicos multimodales: servir como checkpoint de referencia para estudiar el efecto del fine-tuning sobre Lingshu-7B en tareas de la competición MMBU, comparando el rendimiento antes y después del ajuste.
- Evaluación de benchmarks médicos visuales: utilizar el modelo para responder preguntas de opción múltiple con imágenes asociadas, reproduciendo el formato de la pista 2 del MMBU Challenge y midiendo precisión por categoría.
- Análisis exploratorio de informes con imágenes: procesar pares imagen-texto de informes clínicos para extraer descripciones o responder preguntas sobre el contenido, siempre en entorno de investigación y sin uso clínico.
- Prototipado de asistentes de documentación médica: construir demos que combinen una imagen (por ejemplo, una gráfica de constantes vitales) con una pregunta en lenguaje natural para generar una explicación textual.
- Estudio de sesgos en modelos médicos abiertos: analizar cómo un fine-tuning específico de competición altera las respuestas del modelo base en subgrupos demográficos o tipos de imagen.
- Docencia y formación en IA médica: emplear el modelo como ejemplo práctico de ajuste fino multimodal en asignaturas de aprendizaje automático aplicado a salud, con la advertencia de que no es un dispositivo médico.
- Integración en pipelines de investigación con transformers: cargar el modelo mediante la API de transformers para experimentos reproducibles de visión-lenguaje en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `mmbu` y la participación en el MMBU Challenge Track 2, pero no incluye puntuaciones ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 7B en precisión completa (fp16) se requieren aproximadamente 14-16 GB solo para los pesos, más memoria para el codificador visual y el KV cache; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones generales para la familia Qwen2.5-VL de 7B y no han sido verificadas para este checkpoint concreto.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU con 16-24 GB (RTX 4090, A10G, L4) sería suficiente para fp16; A100 o H100 para mayor throughput o lotes grandes.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantización de 4-8 bits en GPUs con 8-12 GB de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. Al usar transformers, es compatible en principio con vLLM, TGI y llama.cpp si se generan los formatos correspondientes, pero no hay documentación que lo confirme.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SNUMED-7B | 7B | no disponible | MIT | Pesos en proceso de subida | Fine-tuning de Lingshu-7B para MMBU Track 2 |
| Lingshu-7B | 7B | no disponible en esta ficha | no disponible | Hugging Face | Modelo base médico multimodal sobre Qwen2.5-VL |
| Qwen2.5-VL-7B | 7B | 128K (según documentación pública de Qwen) | Apache 2.0 (según documentación pública) | Hugging Face | Modelo generalista multimodal, no específico de medicina |

La comparación cuantitativa de rendimiento no está disponible porque SNUMED-7B no publica métricas. La principal diferencia frente a Lingshu-7B es el ajuste fino específico para la competición; frente a Qwen2.5-VL-7B, la especialización médica y la licencia MIT.

## Limitaciones y advertencias

- Modelo exclusivamente para investigación: la model card indica "research use only" y advierte que no es un dispositivo médico ni debe usarse para decisiones clínicas.
- Pesos no disponibles todavía: la tarjeta indica que se están subiendo, por lo que el checkpoint puede no ser descargable o estar incompleto.
- Documentación mínima: no hay información sobre datos de entrenamiento, evaluación, sesgos ni composición del dataset, lo que impide auditar el modelo.
- Riesgo de alucinación: al ser un modelo generativo de 7B en dominio médico, puede producir afirmaciones plausibles pero incorrectas, especialmente en interpretación de imágenes.
- Sesgos desconocidos: al no divulgarse la composición de los datos, no se pueden evaluar sesgos demográficos, de género o étnicos.
- Idiomas no declarados: se desconoce si el modelo mantiene el multilingüismo del base o si el fine-tuning lo ha reducido a inglés u otro idioma.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero la advertencia de "research use only" de la model card entra en tensión con ello; conviene consultar al autor antes de cualquier uso productivo.
- Sin garantías de rendimiento: al no publicarse benchmarks, no hay evidencia cuantitativa de que supere al modelo base en tareas médicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeingawesome/SNUMED-7B
- Modelo base Lingshu-7B: https://huggingface.co/lingshu-medical-mllm/Lingshu-7B
- Repositorio de Qwen2.5-VL (referencia arquitectónica): https://github.com/QwenLM/Qwen2.5-VL
- No se han encontrado en la búsqueda web enlaces adicionales a papers, blogs, repositorios o demos específicos de SNUMED-7B.
