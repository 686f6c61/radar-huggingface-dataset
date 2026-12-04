# lhpku20010120/Omni-Edu-Pro-9B-GGUF

## Resumen

Omni-Edu-Pro-9B es un modelo multimodal de tipo image-text-to-text orientado al ambito educativo, desarrollado por el usuario lhpku20010120. El repositorio que nos ocupa, Omni-Edu-Pro-9B-GGUF, contiene la version cuantizada del modelo base Omni-Edu-Pro-9B para su ejecucion con llama.cpp, lo que permite desplegarlo en hardware de consumo sin necesidad de GPUs de datacenter. El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y procesa tanto texto como imagenes, lo que lo hace adecuado para tareas como resolucion de problemas con capturas de pantalla, analisis de diagramas o material educativo visual.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones GGUF (BF16, Q8_0, Q6_K y Q4_K_M) junto con un proyector multimodal separado (mmproj), lo que simplifica el despliegue local mediante llama-server y clientes compatibles con la API de OpenAI. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos educativos. No obstante, la informacion publicada por el autor es muy limitada: no se detallan la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni resultados de benchmarks, por lo que la evaluacion tecnica debe basarse en las especificaciones deducibles del repositorio.

La ventana de contexto configurada en el ejemplo de ejecucion es de 8192 tokens, y el modelo admite modo de razonamiento (desactivable con `--reasoning off`). El tamano total del repositorio es de 41,4 GB, coherente con la suma de las cuatro cuantizaciones principales mas el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; transformer presumiblemente, sin confirmar) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de ejecucion de la model card) |
| Tipos de cuantizacion | BF16 (16,69 GiB), Q8_0 (8,87 GiB), Q6_K (6,85 GiB), Q4_K_M (5,24 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF F16 (mmproj) |
| Proyector multimodal | mmproj-OmniEdu-Pro-9B-F16.gguf (compartido por las cuatro cuantizaciones) |
| Tamano del repositorio | 41,4 GB |
| Libreria | llama.cpp |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo base Omni-Edu-Pro-9B. Por el pipeline declarado (image-text-to-text) y la presencia de un proyector multimodal independiente en formato mmproj, se trata de un modelo de lenguaje con capacidad de procesamiento de imagenes que combina un codificador visual con el modelo de texto mediante un adaptador, siguiendo el esquema habitual de llama.cpp para modelos multimodales (similar a LLaVA). El numero de parametros (8,95B) corresponde al modelo de lenguaje; el codificador visual y el proyector se distribuyen aparte en el archivo mmproj.

Tampoco se han publicado detalles sobre el corpus de entrenamiento (numero de tokens, composicion, proporcion de datos multimodales o educativos), ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. La model card unicamente documenta el proceso de conversion y cuantizacion con llama.cpp, no el entrenamiento del modelo base. La referencia a un "modo de razonamiento" (flag `--reasoning`) sugiere que el modelo fue entrenado o ajustado para generar cadenas de razonamiento, pero no se especifica la metodologia.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational` en los tags).
- Procesamiento de imagenes y texto conjuntamente (image-text-to-text): analisis de capturas, diagramas, figuras y material visual.
- Modo de razonamiento activable o desactivable mediante el flag `--reasoning` de llama-server, orientado a tareas que requieren pasos intermedios de razonamiento.
- Enfoque declarado en el dominio educativo (tag `education`), aunque no se detallan capacidades concretas adicionales.
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`), lo que permite integrarlo con clientes como Cherry Studio.
- Soporte multilingue: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).

## Casos de uso

- Tutoria educativa multimodal: el modelo puede recibir la foto de un ejercicio o de un diagrama y generar una explicacion paso a paso, aprovechando su pipeline image-text-to-text y el modo de razonamiento para desglosar el problema.
- Correccion de tareas con imagenes: un estudiante envia una captura de su solucion manuscrita o de un grafico y el modelo identifica errores y propone correcciones, con un contexto de 8192 tokens suficiente para ejercicios y enunciados extensos.
- Asistente de estudio local y privado: al ejecutarse con llama.cpp en hardware de consumo (Q4_K_M ocupa 5,24 GiB), permite desplegar un tutor que no envia datos de menores a servicios en la nube, relevante para centros educativos con requisitos de privacidad.
- Generacion de material didactico: a partir de una imagen de referencia (por ejemplo, un esquema o una tabla), el modelo puede redactar descripciones, preguntas de comprension o resumenes para apuntes y guias.
- Analisis de documentos escaneados en flujos de digitalizacion: integrado en un pipeline llama.cpp con la API compatible de OpenAI, puede procesar imagenes de paginas y extraer explicaciones o resumenes de su contenido.
- Prototipado rapido de aplicaciones educativas: gracias a la licencia Apache 2.0 y a las cuantizaciones GGUF, un equipo puede validar una idea de producto (chatbot de refuerzo, corrector de ejercicios) en local antes de invertir en infraestructura, usando llama-server y cualquier cliente compatible con la API de OpenAI.
- Despliegue en entornos sin GPU dedicada: la cuantizacion Q4_K_M (5,24 GiB) permite ejecucion en CPU con llama.cpp, adecuada para aulas con equipos modestos o para demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (solo pesos del modelo de lenguaje; hay que sumar el proyector mmproj F16):
  - BF16: ~16,7 GiB.
  - Q8_0: ~8,9 GiB.
  - Q6_K: ~6,9 GiB.
  - Q4_K_M: ~5,2 GiB.
- El proyector multimodal mmproj-OmniEdu-Pro-9B-F16.gguf anade un consumo adicional no cuantificado en la model card; debe reservarse memoria extra para el.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) permite BF16 completo; una RTX 3090/4080 (16-24 GB) permite Q8_0 con holgura; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) pueden ejecutar Q4_K_M o Q6_K.
- Cabe en GPU de consumo: si, al menos en cuantizaciones Q4_K_M y Q6_K; Q8_0 en GPUs de 12 GB o mas con margen ajustado.
- Opciones de despliegue: llama.cpp (llama-server, tal como documenta el autor), clientes compatibles con la API de OpenAI (Cherry Studio citado en la model card). No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion rigurosa. A continuacion se comparan unicamente caracteristicas objetivas con alternativas multimodales de tamano similar ampliamente conocidas; los datos de los competidores son de conocimiento general y no provienen de la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Omni-Edu-Pro-9B | ~9B | 8192 (segun ejemplo) | Apache 2.0 | Si (BF16, Q8_0, Q6_K, Q4_K_M) | Enfoque educativo; sin benchmarks publicados |
| Qwen2.5-VL-7B | 7B | 32k+ | Apache 2.0 | Si (comunidad) | Multimodal con benchmarks publicados |
| Llama 3.2 11B Vision | 11B | 128k | Llama 3.2 Community License | Si (comunidad) | Multimodal; licencia con restricciones |
| Gemma 3 12B | 12B | 128k | Gemma Terms | Si (comunidad) | Multimodal; licencia con restricciones de uso |

La comparacion de rendimiento con estos modelos no es posible con la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tareas de texto, codigo, matematicas o vision; la evaluacion previa a produccion es imprescindible.
- Documentacion muy escasa: se desconocen arquitectura exacta, datos de entrenamiento, idiomas soportados y proceso de alineacion, lo que dificulta estimar sesgos y comportamiento fuera de dominio.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado para este modelo; en contexto educativo, una explicacion incorrecta puede tener impacto directo en el aprendizaje.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano; conviene validarlo empiricamente antes de usarlo en entornos hispanohablantes.
- Contexto limitado a 8192 tokens en el ejemplo documentado: insuficiente para documentos muy largos o conversaciones extensas; no se confirma si el modelo soporta ventanas mayores.
- Modelo de autor individual con muy baja traccion (1 like, ~1475 descargas en el momento de la consulta): sin garantias de mantenimiento, soporte ni actualizaciones.
- El proyector multimodal no esta cuantizado (F16), lo que incrementa el consumo de memoria respecto a lo que sugiere el tamano del archivo principal.
- Aunque la licencia Apache 2.0 permite uso comercial, el origen y la procedencia de los datos de entrenamiento del modelo base no estan documentados, lo que traslada al usuario parte del riesgo legal y de cumplimiento.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-9B-GGUF
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-9B
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/lhpku20010120
