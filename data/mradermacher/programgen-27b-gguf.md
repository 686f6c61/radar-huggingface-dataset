# mradermacher/ProgramGen-27B-GGUF

## Resumen

ProgramGen-27B es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por Lego-X y orientado a tareas de generación de código, agentes y ingeniería de software. El repositorio analizado, `mradermacher/ProgramGen-27B-GGUF`, es una cuantización estática en formato GGUF del modelo base `Lego-X/ProgramGen-27B`, publicada por mradermacher, un conocido cuantizador de la comunidad open source. El modelo se distribuye bajo licencia Apache 2.0 y se entrenó con el dataset propio `Lego-X/ProgramGen`.

La relevancia de esta publicación radica en que pone a disposición del ecosistema local (llama.cpp, Ollama, LM Studio y similares) un modelo de casi 27B parámetros especializado en código y flujos agénticos, con un abanico amplio de cuantizaciones que van desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB). Esto permite desplegar el modelo en hardware de consumo con pérdida controlada de calidad, algo crítico para equipos que no pueden asumir los costes de inferencia en la nube.

La información disponible sobre arquitectura interna, longitud de contexto, composición del dataset de entrenamiento y resultados de benchmarks es muy limitada: la model card del repositorio GGUF es una plantilla estándar de mradermacher que no incluye detalles técnicos del modelo base. Los datos que se ofrecen a continuación se limitan a lo verificado en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido por el pipeline `transformers`; detalles no confirmados) |
| Parámetros totales | 27.320.697.856 (≈27,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye presumiblemente en safetensors, no confirmado en la información disponible |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `Lego-X/ProgramGen-27B`. El pipeline declarado es `transformers`, lo que sugiere una arquitectura transformer decoder-only estándar, pero no se confirma en la documentación proporcionada. Tampoco se especifican el número de capas, la dimensión oculta, el mecanismo de atención (completa, lineal o híbrida) ni si emplea Mixture of Experts; el recuento de parámetros totales no indica parámetros activos distintos, por lo que no hay evidencia de que sea un modelo MoE.

En cuanto al entrenamiento, la única información disponible es que se utilizó el dataset `Lego-X/ProgramGen`, propiedad del mismo autor, y que el modelo está etiquetado para código, agentes e ingeniería de software. No se documentan el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La cuantización de mradermacher es estática (quantize_version 2, output_tensor_quantised 1), generada a partir de los pesos en formato Hugging Face, e incluye un suplemento multimodal (mmproj) que sugiere que el modelo base podría aceptar entradas de imagen, aunque esta capacidad no se detalla en la model card.

## Capacidades

- Generación de código y asistencia en ingeniería de software, según las etiquetas del modelo (`code`, `software-engineering`).
- Soporte para flujos agénticos y razonamiento multi-paso, indicado por la etiqueta `agent`.
- Conversación multi-turno: el repositorio está marcado como `conversational`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- Posible soporte multimodal: la presencia de archivos `mmproj` (Q8_0 y f16) indica que el modelo base podría procesar imágenes, aunque no se confirma el alcance.
- Idiomas: únicamente inglés declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar tests unitarios, aprovechando su especialización en código y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.
- Asistentes de programación en local: al disponer de cuantizaciones desde 11,3 GB (Q2_K) hasta 29,1 GB (Q8_0), un equipo puede desplegar el modelo en estaciones de trabajo con GPU de consumo y mantener el código fuente dentro de la organización, sin enviar datos a servicios externos.
- Agentes autónomos de resolución de incidencias: la etiqueta `agent` sugiere capacidad para razonamiento multi-paso; se podría usar en la triaje y corrección automática de bugs en repositorios, con el modelo decidiendo qué ficheros inspeccionar y qué parches proponer.
- Documentación técnica automatizada: generación de docstrings, comentarios y documentación de API a partir del código fuente, tarea para la que un modelo especializado en software-engineering reduce la necesidad de prompts elaborados.
- Revisión de código asistida: integrado en herramientas de revisión de pull requests, el modelo puede señalar patrones problemáticos, sugerir mejoras y explicar cambios en lenguaje natural en inglés.
- Enseñanza de programación: despliegue en entornos educativos con Ollama o llama.cpp para ofrecer un tutor de código local, sin coste por token y con control total sobre los datos de los estudiantes.
- Prototipado de agentes con entrada visual: si se confirma la capacidad multimodal del suplemento `mmproj`, podría emplearse para interpretar capturas de pantalla de interfaces y generar código de UI correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ≈11,3 GB; Q3_K_S ≈12,4 GB; Q3_K_M ≈13,8 GB; Q3_K_L ≈15,0 GB; IQ4_XS ≈15,8 GB; Q4_K_S ≈15,9 GB; Q4_K_M ≈17,1 GB; Q5_K_S ≈19,1 GB; Q5_K_M ≈19,7 GB; Q6_K ≈22,5 GB; Q8_0 ≈29,1 GB. A estas cifras hay que sumar el espacio para el contexto KV, que puede ser significativo en ventanas largas.
- GPU recomendadas: para Q8_0 o Q6_K, una GPU de 32 GB o más (A100 40 GB, H100, RTX A6000, o dos RTX 4090 en paralelo). Para Q4_K_M, una RTX 4090 (24 GB) es suficiente. Para Q2_K o Q3_K_S, una RTX 3090/4090 o incluso una GPU de 16 GB con offloading parcial.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_M; en RTX 4080/4070 Ti (16 GB) con Q3_K_M o inferiores; en GPUs de 12 GB solo con Q2_K y offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. Para el modelo base en safetensors, vLLM o TGI si se confirma compatibilidad.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. Se indica "no disponible" para evitar inferencias sin fundamento. Como referencia cualitativa, modelos de código de tamaño similar en el ecosistema open source incluyen Qwen2.5-Coder-32B, DeepSeek-Coder-V2-Lite y CodeLlama-34B, pero no se han publicado comparaciones directas con ProgramGen-27B en la información disponible.

## Limitaciones y advertencias

- La model card del repositorio GGUF es una plantilla genérica de mradermacher y no documenta el comportamiento real del modelo; se desconoce su calidad en tareas específicas.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- No se han publicado benchmarks, por lo que no hay evidencia verificable de su rendimiento en HumanEval, MBPP, GSM8K u otras pruebas estándar.
- Riesgo de alucinación inherente a los modelos de lenguaje; en generación de código puede producir APIs inexistentes o fragmentos que compilan pero son incorrectos semánticamente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría incorporar datos de entrenamiento con licencias heterogéneas; no se documenta la procedencia del dataset `Lego-X/ProgramGen`.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El suplemento multimodal `mmproj` sugiere capacidades de visión no documentadas; su funcionamiento y calidad no están verificados.
- No se especifica la longitud de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas (análisis de repositorios completos, por ejemplo).
- El modelo fue creado en diciembre de 2026 según los metadatos, fecha que conviene verificar dado que puede tratarse de un error de marcado temporal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProgramGen-27B-GGUF
- Modelo base: https://huggingface.co/Lego-X/ProgramGen-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Lego-X/ProgramGen
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ProgramGen-27B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ProgramGen-27B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
