# mradermacher/molmoweb2_9B-GGUF

## Resumen

MolmoWeb2 9B es un modelo multimodal de tipo web-agent desarrollado originalmente por Allen Institute for AI (allenai) y cuantizado a formato GGUF por mradermacher. Está diseñado para tareas de computer-use y automatización de navegador: interpreta capturas de pantalla y texto de interfaces web para decidir acciones sobre la página, lo que lo sitúa en la categoría de modelos de agente visual para control de navegador. La versión aquí descrita es una redistribución cuantizada del modelo base allenai/molmoweb2_9B.

El modelo cuenta con 8.953.803.264 parámetros totales (aproximadamente 9B), licencia Apache 2.0 y está orientado exclusivamente al idioma inglés. Su relevancia actual radica en la creciente demanda de agentes capaces de operar interfaces web reales (RPA moderno, testing automatizado de UI, asistentes de navegación), una tarea donde los modelos multimodales especializados superan a los LLM de texto puro.

Esta ficha cubre la versión GGUF producida por mradermacher, que incluye cuantizaciones estáticas desde Q2_K hasta f16, además de los ficheros mmproj necesarios para el procesamiento multimodal en llama.cpp. El repositorio ocupa 83,4 GB en total e incluye todos los niveles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base allenai/molmoweb2_9B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 83,4 GB |
| Libreria | transformers (etiquetado), uso real via llama.cpp para GGUF |
| Modelo base | allenai/molmoweb2_9B |
| Datasets de entrenamiento | allenai/MolmoWebMix2, MolmoWebMix2-VQA, MolmoWebMix2-Grounding |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base allenai/molmoweb2_9B mas alla de su naturaleza multimodal y su orientacion a web-agent. Por las etiquetas (multimodal, computer-use, browser-automation) y los datasets declarados (MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding), se trata de un modelo que combina un codificador visual con un LLM de aproximadamente 9B, entrenado sobre mezclas de datos especificas para interaccion web: preguntas y respuestas visuales (VQA) y tareas de grounding (localizacion de elementos en pantalla).

Los datasets MolmoWebMix2-VQA y MolmoWebMix2-Grounding sugieren un entrenamiento supervisado orientado a dos habilidades concretas: responder preguntas sobre el estado de una pagina web y localizar coordenadas o elementos de la interfaz para ejecutar acciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

La version descrita es una cuantizacion estatica realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, generada a partir del modelo base en formato Hugging Face y convertida a GGUF. Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio molmoweb2_9B-i1-GGUF del mismo autor.

## Capacidades

- Procesamiento multimodal: acepta imagenes (capturas de pantalla) junto con texto, gracias a los ficheros mmproj incluidos.
- Computer-use y control de navegador: disenado para interpretar interfaces web y decidir acciones sobre ellas.
- Browser automation: orientado a tareas de automatizacion de navegacion (clic, rellenado de formularios, navegacion entre paginas).
- Grounding visual: capacidad de localizar elementos en pantalla, segun el dataset MolmoWebMix2-Grounding.
- VQA sobre interfaces: respuesta a preguntas sobre el contenido visual de paginas web.
- Conversacional: etiquetado como conversational, admite interaccion multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: implicitamente si, por su orientacion a web-agent, aunque no se detalla el mecanismo.
- Capacidades multilingues: limitadas al ingles (language: en).
- Modo thinking, vision, audio: vision si; thinking y audio no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz web: el modelo puede interpretar capturas de pantalla de una aplicacion y generar acciones (clic, escritura) para recorrer flujos de usuario, sustituyendo scripts fragiles de Selenium por un agente visual que se adapta a cambios de layout.
- RPA moderno sobre portales corporativos: extraccion y cumplimentacion de datos en aplicaciones web legacy sin API, donde el agente identifica campos y botones a partir de la imagen renderizada.
- Asistente de navegacion para usuarios: un agente que observa la pantalla y sugiere o ejecuta el siguiente paso en tareas como reservas, compras o tramites, aprovechando su capacidad de grounding visual.
- Testing de accesibilidad y QA visual: el modelo puede describir el estado de una pagina (VQA) y detectar elementos mal etiquetados o flujos rotos comparando capturas.
- Extraccion de informacion de paneles y dashboards: dado que interpreta imagenes, puede leer graficos y tablas renderizadas en interfaces web y responder preguntas sobre su contenido.
- Agentes de scraping visual: para sitios con contenido dinamico o protegido contra scraping textual, el modelo opera sobre la representacion visual de la pagina en lugar del HTML.
- Monitorizacion de interfaces en produccion: comparacion periodica de capturas para detectar regresiones visuales o estados de error en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM, sin mmproj): Q2_K aproximadamente 4,0 GB; Q4_K_M aproximadamente 5,8 GB; Q6_K aproximadamente 7,5 GB; Q8_0 aproximadamente 9,6 GB; f16 aproximadamente 18,0 GB.
- Sumar el fichero mmproj para vision: aproximadamente 0,7 GB (Q8_0) o 1,0 GB (f16), mas el coste de procesar imagenes en el contexto.
- GPU consumer: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) con mmproj Q8_0; Q6_K y Q8_0 requieren 10-12 GB (RTX 3080, RTX 4070 Ti, RTX 4080).
- GPU profesional: A100, H100 o RTX 4090 permiten ejecutar f16 o Q8_0 con contexto amplio y mayor throughput.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, llama-server) para GGUF; vLLM y TGI no soportan directamente este formato, requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. La carga de imagenes anade coste de preprocesado visual no cuantificado aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| molmoweb2_9B (este, GGUF) | ~9B | no disponible | Web-agent multimodal | Apache 2.0 | GGUF |
| allenai/molmoweb2_9B (base) | ~9B | no disponible | Web-agent multimodal | Apache 2.0 | safetensors |
| Molmo (familia base de allenai) | variable | no disponible | Multimodal general | no disponible en esta ficha | safetensors |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos competidores en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa rigurosa con alternativas como modelos de computer-use de otros laboratorios.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo LLM, puede generar acciones o descripciones incorrectas sobre el estado de la interfaz, especialmente con capturas de baja calidad o layouts poco comunes.
- Ambito restringido: esta especializado en tareas web; su rendimiento en tareas generales de texto o codigo puede ser inferior al de modelos de proposito general del mismo tamano.
- Sesgos: no se documentan en la informacion disponible; cabe esperar sesgos derivados de los datos de entrenamiento (MolmoWebMix2), no auditados aqui.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base allenai/molmoweb2_9B y de los datasets utilizados.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la precision en tareas de grounding visual, donde los detalles de la imagen importan; se recomienda Q4_K_M o superior para produccion.
- Fecha de creacion futura (2026-12-03) en los metadatos: dato anomalo que conviene contrastar antes de basar decisiones en la ficha.
- Sin datos de benchmarks ni de contexto maximo: dificil estimar limites reales en produccion sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/molmoweb2_9B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/molmoweb2_9B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#molmoweb2_9B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
