# mradermacher/SenseArabic-27B-Instruct-GGUF

## Resumen

SenseArabic-27B-Instruct es un modelo de lenguaje de 26.900 millones de parametros desarrollado por SenseTimeMEA (la division de Oriente Medio y Africa de SenseTime) y especializado en arabe e ingles. Se trata de un ajuste supervisado (SFT) y preentrenamiento continuado sobre una base Qwen 3.5, segun indican las etiquetas de la model card, lo que lo situa en la familia de modelos derivados del transformer denso de Qwen con capacidades conversacionales. La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve la necesidad de un asistente conversacional de calidad en arabe con contexto bilingue arabe-ingles, un nicho tradicionalmente desatendido por los grandes laboratorios occidentales. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales, lo que lo hace atractivo para despliegues en produccion en regiones arabohablantes.

La relevancia actual radica en la combinacion de un tamano manejable (27B) con cuantizaciones que van desde 11,2 GB (Q2_K) hasta 28,7 GB (Q8_0), lo que permite desplegarlo tanto en estaciones de trabajo con GPU unica como en servidores. El repositorio incluye ademas ficheros mmproj, lo que sugiere capacidades multimodales (vision) heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.5, segun etiquetas) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base SenseArabic-27B-Instruct emplea una arquitectura transformer densa derivada de Qwen 3.5, con 26,9 mil millones de parametros. El proceso de entrenamiento combino preentrenamiento continuado (continued-pretraining) sobre datos en arabe con un ajuste supervisado (supervised-fine-tuning) para alinearlo como asistente conversacional. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion de ficheros mmproj (multi-modal projection) en el repositorio GGUF sugiere que el modelo conserva o incorpora capacidades de vision, probablemente heredadas del modelo base Qwen 3.5. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto conversacional en arabe e ingles con calidad de asistente.
- Razonamiento y respuesta a instrucciones en contextos multi-turno.
- Capacidades multimodales (vision) inferidas de la presencia de ficheros mmproj en el repositorio.
- Soporte bilingue arabe-ingles, adecuado para entornos empresariales en la region MEA.
- No se dispone de informacion explicita sobre tool calling, function calling ni razonamiento agente multi-paso.
- No se dispone de informacion sobre modo thinking explicito ni etiquetas think.
- No se dispone de informacion sobre capacidades de audio.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe estandar y dialectal, adecuado para centros de contacto en la region del Golfo y Norte de Africa, con la ventaja de una licencia Apache 2.0 que permite despliegue comercial sin royalties.
- Traduccion y localizacion arabe-ingles: util para pipelines de traduccion de documentacion tecnica, contratos o contenido web, aprovechando el entrenamiento bilingue del modelo.
- Generacion de contenido editorial en arabe: redaccion de articulos, resumenes y comunicados corporativos con estilo controlado mediante prompting.
- Asistencia en back-office financiero: clasificacion y extraccion de informacion de documentos en arabe (facturas, formularios) en entornos donde la soberania del dato exige despliegue on-premise.
- Chatbot educativo en arabe: tutoria y respuesta a preguntas de estudiantes en asignaturas de ciencia y humanidades, desplegable en infraestructura local con cuantizacion Q4_K_M (16,9 GB).
- Procesamiento de documentacion multimodal: si se confirma la capacidad de vision via mmproj, el modelo podria extraer texto de imagenes de documentos escaneados en arabe, aunque esta capacidad no esta documentada explicitamente.
- Investigacion en NLP arabe: base para fine-tuning adicional en tareas especificas (analisis de sentimiento, NER) gracias a la licencia permisiva y al formato GGUF para experimentacion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~11,2 GB de pesos, requiere al menos 12-14 GB de VRAM con overhead de contexto.
  - Q4_K_M: ~16,9 GB de pesos, requiere 18-20 GB de VRAM.
  - Q8_0: ~28,7 GB de pesos, requiere 30-32 GB de VRAM.
- GPU recomendadas:
  - Q4_K_M: RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen ajustado; A6000 (48 GB) con holgura.
  - Q8_0: A100 40 GB, H100 80 GB o dos RTX 4090 en paralelo.
  - Q2_K: RTX 4080 (16 GB) o superior.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en RTX 4080/4070 Ti Super (16 GB) solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (endpoints_compatible segun etiquetas). Para el modelo base en safetensors: vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un modelo denso de 27B en Q4_K_M sobre RTX 4090, cabria esperar decenas de tokens por segundo, pero no se dispone de mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseArabic-27B-Instruct | 26,9B | no disponible | ar, en | Apache 2.0 | GGUF, safetensors |
| Qwen 2.5 32B Instruct | 32,5B | 128K (segun documentacion publica de Qwen) | multilingue (incluye arabe) | Apache 2.0 | GGUF, safetensors |
| Jais 30B (Inception/Core42) | 30B | 2K-4K segun variante | ar, en | Apache 2.0 | safetensors |
| Fanar (QCRI) | variable | no disponible | ar, en | variable | variable |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo directo para SenseArabic-27B-Instruct. Jais es el referente especifico en arabe, mientras que Qwen 2.5 32B ofrece un contexto mayor documentado y un ecosistema mas amplio de herramientas.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos especificos del modelo; como modelo entrenado con datos web, es probable que herede sesgos culturales y de genero, pero no hay documentacion al respecto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para este modelo.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas sin verificacion empirica.
- El soporte linguistico se limita a arabe e ingles; no se garantiza calidad en otros idiomas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen 3.5 podria tener terminos propios que conviene verificar en el repositorio original de SenseTimeMEA.
- La model card del repositorio GGUF es generica (plantilla de mradermacher) y no incluye informacion sobre el entrenamiento, los datos o las evaluaciones del modelo original.
- No se han publicado cuantizaciones con imatrix (weighted) para este modelo, lo que podria reducir la calidad de las cuantizaciones de baja precision (Q2_K, Q3_K) en comparacion con versiones imatrix.
- El modelo base esta fechado en diciembre de 2026 segun los metadatos, lo que sugiere una publicacion reciente con escasa validacion comunitaria (0 likes, 884 descargas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SenseArabic-27B-Instruct-GGUF
- Modelo base: https://huggingface.co/SenseTimeMEA/SenseArabic-27B-Instruct
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SenseArabic-27B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
