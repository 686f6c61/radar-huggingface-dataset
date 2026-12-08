# illbeyyofficial/KIMIXIKP

## Resumen

KİMİXİKP es un proyecto de adaptación de dominio sobre el modelo abierto Kimi K3.1-Pro de Moonshot AI, desarrollado por İlbey Kutluhan Papatya en el marco de İKP Akademi y su Empirical Research Laboratory. Su objetivo es especializar un modelo de escala frontera en tareas académicas de economía política, marketing, gestión e investigación institucional, en inglés y turco. El repositorio se presenta como el punto de partida del proyecto: los pesos publicados son los del modelo base sin modificar, y los checkpoints adaptados se publicarán como revisiones versionadas.

El modelo hereda la arquitectura del base: un transformer de tipo Mixture-of-Experts con 2,8 billones de parámetros totales, 104 000 millones activados por token y 93 capas, lo que lo sitúa en la categoría de modelos de escala frontera con activación dispersa. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidades multimodales de entrada.

La relevancia actual del proyecto es doble: por un lado, documenta un caso de adaptación de dominio sobre un modelo abierto de gran escala con un corpus académico íntegramente de licencia abierta o dominio público; por otro, expone las dificultades prácticas de especializar modelos de este tamaño, incluyendo el uso de cuantización de 8 bits y técnicas de ajuste eficiente de parámetros para arquitecturas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 93 capas |
| Parametros totales | 2.780.110.363.392 (2,8 billones) |
| Parametros activos | 104 000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (compressed-tensors); otras no disponibles |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | kimi-k3.1-pro (other, con LICENSE propio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Kimi K3.1-Pro emplea una arquitectura Mixture-of-Experts con 93 capas, 2,8 billones de parámetros totales y 104 000 millones activados por token. El repositorio declara el tag `custom_code`, lo que indica que la implementación requiere código propio más allá de los módulos estándar de transformers, y el pipeline `image-text-to-text` confirma entrada multimodal de imagen y texto. No se dispone de información sobre el número de tokens de entrenamiento del base, la composición del dataset original ni si se aplicaron RLHF o DPO.

El entrenamiento de adaptación de KİMİXİKP está en curso y planificado en tres fases: entrenamiento continuado de adaptación de dominio con métodos eficientes de parámetros adecuados a la arquitectura MoE, ajuste supervisado sobre datos de instrucción académica (resumen con citas, operacionalización de constructos, crítica de métodos y respuestas a revisores) y evaluación sobre tareas académicas reservadas. El corpus previsto incluye peS2o (607 839 artículos), libros de acceso abierto del Directory of Open Access Books (474 445 secciones), libros digitalizados de la Library of Congress (135 500), Project Gutenberg (71 810), publicaciones del US Government Publishing Office (178 896), informes 10-K de SEC EDGAR (241 002), Federal Register (808 000 documentos) y preprints de arXiv en economía e IA (304 000). Se excluyen bases de datos comerciales con licencia. Los pesos actualmente publicados no incorporan ninguno de estos ajustes.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredados del modelo base.
- Procesamiento de entrada multimodal imagen-texto según el pipeline declarado.
- Capacidades multilingües en inglés y turco, con el objetivo declarado de alineación terminológica entre ambas literaturas académicas.
- Lectura y síntesis de textos académicos completos con citación explícita de pasajes, como objetivo del proyecto (pendiente de los checkpoints adaptados).
- Redacción académica con trazabilidad de afirmaciones a fuentes, también como objetivo pendiente.
- Asistencia a investigación empírica: vinculación de constructos teóricos a variables medibles en datos administrativos y corporativos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Revisión de literatura asistida: el modelo puede procesar artículos completos de economía y gestión y generar síntesis comparativas con citas a los pasajes empleados, aprovechando el corpus de entrenamiento previsto (peS2o, DOAB) y su registro académico bilingüe.
- Redacción de secciones teóricas: borradores de marcos teóricos y respuestas a revisores en los que cada afirmación sustantiva queda vinculada a una fuente, adecuado para flujos de trabajo académicos con revisión humana posterior.
- Operacionalización de constructos: traducción de conceptos teóricos a variables medibles en informes 10-K, registros regulatorios y patentes, un caso alineado con los corpus de SEC EDGAR y Federal Register incluidos en el plan de entrenamiento.
- Análisis de documentos regulatorios: lectura y comparación de reglas y avisos del Federal Register, con resumen de cambios normativos y su evolución temporal.
- Terminología académica bilingüe inglés-turco: alineación de términos entre literaturas, útil para investigadores turcos que publican en inglés o para traducción de material docente especializado.
- Investigación de marketing e institucional: análisis de informes anuales de empresas cotizadas para extraer señales sobre estrategia, gobierno corporativo o comunicación institucional.
- Docencia universitaria: generación de material de estudio y preguntas de evaluación a partir de textos de dominio público del corpus (Gutenberg, Library of Congress).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que, mientras no se publiquen checkpoints adaptados, todas las capacidades y resultados de referencia corresponden al modelo base Kimi K3.1-Pro, para el que este repositorio no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,8 billones de parámetros totales, incluso en 8 bits el peso completo supera los 2,7 TB, por lo que la inferencia requiere despliegue multi-nodo con paralelismo de tensor y de expertos. El tamaño del repositorio (1561,4 GB) confirma esta escala.
- GPU recomendadas: clústeres de GPUs de centro de datos (H100, H200, A100 de 80 GB) en configuraciones de decenas a cientos de unidades; no es viable en una sola GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo, ni siquiera con cuantización agresiva del conjunto completo; solo sería posible con esquemas de offloading extremo a RAM y almacenamiento, con latencia inaceptable para producción.
- Opciones de despliegue: transformers con el código personalizado del repositorio; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KİMİXİKP (este repo) | 2,8 B | 104 000 M | no disponible | kimi-k3.1-pro (other) | Hugging Face, pesos base sin adaptar |
| Kimi K3.1-Pro (Moonshot AI) | 2,8 B | 104 000 M | no disponible | kimi-k3.1-pro (other) | Hugging Face, modelo base |
| Alternativas de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Los pesos publicados son los del modelo base Kimi K3.1-Pro sin modificar: no incorporan ninguna adaptación de dominio, por lo que no ofrecen las capacidades académicas descritas como objetivos del proyecto.
- El estado del proyecto es de entrenamiento en curso; los resultados de evaluación prometidos aún no existen y no deben asumirse.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala, especialmente crítico en tareas de citación y síntesis académica, donde una cita inventada invalida el resultado.
- Idiomas declarados limitados a inglés y turco; el rendimiento en otros idiomas no está garantizado.
- La licencia `kimi-k3.1-pro` es de tipo "other" con un LICENSE propio: es imprescindible revisar sus términos antes de cualquier uso comercial, ya que las restricciones concretas no se detallan en la información disponible.
- El tamaño del modelo (2,8 billones de parámetros, repositorio de 1561,4 GB) hace inviable el despliegue en hardware de consumo y exige infraestructura de centro de datos.
- El uso de `custom_code` implica dependencia de código no estándar, con riesgo de incompatibilidad con versiones futuras de transformers y con herramientas de serving.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar tareas de lectura de textos completos sin verificación previa.
- El modelo está pensado como instrumento de investigación académica, no como chatbot de propósito general; su uso en producción requiere validación específica del dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/illbeyyofficial/KIMIXIKP
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Página del autor: https://www.ilbeykutluhanpapatya.com
- Laboratorio de investigación: https://www.ilbeykutluhanpapatya.com/en/lab
