# mradermacher/fara-9b-heretic-uncensored-GGUF

## Resumen

`mradermacher/fara-9b-heretic-uncensored-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `FerroLoop/Fara-1.5-9B-Heretic-Uncensored`, publicada por el usuario mradermacher. El modelo base es un transformer multimodal de aproximadamente 8.953.803.264 parámetros (unos 9B), orientado a tareas de computer-use (CUA), automatización de navegador y agentes web con capacidad de visión-lenguaje. La variante "Heretic Uncensored" es una versión abliterated/decensored, es decir, con los mecanismos de rechazo reducidos mediante técnicas de abliteración.

La relevancia de esta ficha radica en que el repositorio GGUF facilita el despliegue local del modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), ofreciendo 13 cuantizaciones distintas desde Q2_K (4,0 GB) hasta f16 (18,0 GB), más dos ficheros mmproj para el componente multimodal. El repo acumula 3336 descargas y 2 likes, con licencia MIT y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (más mmproj Q8_0 y f16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |
| Tamano del repo | 83,4 GB |
| Modelo base | FerroLoop/Fara-1.5-9B-Heretic-Uncensored |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal vision-language y su etiquetado como transformer. Los tags del repositorio indican que está diseñado específicamente para computer-use (CUA), web-agent, browser-automation y flujos de tipo magentic (agentes con orquestación multi-paso). El componente multimodal se distribuye en ficheros separados `mmproj` (proyección de visión), lo que confirma que el modelo acepta entradas de imagen además de texto.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La variante "Heretic Uncensored" implica un proceso de abliteración (eliminación o reducción de direcciones de rechazo en los pesos) aplicado sobre el modelo Fara-1.5-9B, pero no se especifica la metodología exacta ni el impacto medido en capacidades.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes (vision-language) mediante el módulo mmproj.
- Computer-use y control de interfaz: etiquetado explícito como CUA (computer-use agent).
- Automatización de navegador y agentes web (web-agent, browser-automation).
- Soporte de flujos agénticos multi-paso (tag magentic).
- Comportamiento "uncensored"/"decensored": reducción de rechazos en respuestas, útil para escenarios que requieren baja censura.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Automatización de navegador para tareas repetitivas: el modelo, al estar etiquetado como web-agent y browser-automation, puede integrarse en pipelines que interpretan capturas de pantalla y generan acciones sobre la UI. Su naturaleza multimodal permite procesar el estado visual de la página.
- Agentes de computer-use en escritorio: adecuado para asistentes que leen la pantalla y ejecutan clics/teclado en entornos controlados, gracias a su entrenamiento específico en CUA.
- RAG multimodal sobre documentación con capturas: al aceptar imágenes, puede responder preguntas sobre diagramas, interfaces o documentos escaneados en flujos de recuperación aumentada.
- Prototipado de agentes autónomos en local: las cuantizaciones Q4_K_M (5,8 GB) permiten ejecutar el modelo en una GPU de consumo para experimentar con bucles agénticos sin depender de API externas.
- Evaluación de seguridad y red-teaming: la variante abliterated es útil para estudiar comportamientos sin filtros de rechazo en investigación de alineamiento, siempre con las cautelas éticas correspondientes.
- Generación de código asistida por capturas de UI: en tareas de scraping o automatización, el modelo puede describir elementos visuales y sugerir selectores o scripts.
- Investigación en visión-lenguaje de bajo coste: como modelo de ~9B cuantizable a 4-6 GB, sirve como baseline accesible para experimentos académicos con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_M: ~5,8 GB (recomendado por el autor como "fast, recommended")
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
  - Añadir ~0,7-1,0 GB si se usa el módulo mmproj para visión.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca throughput alto o f16.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB con Q3/Q4; 12 GB con Q5/Q6; 16 GB con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el repo también indica `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar únicamente por tamaño y formato:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/fara-9b-heretic-uncensored-GGUF | ~9B | no disponible | MIT | GGUF | Multimodal CUA, abliterated, solo inglés |
| FerroLoop/Fara-1.5-9B-Heretic-Uncensored | ~9B | no disponible | MIT | transformers | Modelo base sin cuantizar |
| Alternativas de ~9B con visión | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparables |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo abliterated, es esperable una menor adherencia a políticas de seguridad estándar.
- Riesgo de alucinación: no cuantificado; como modelo de ~9B, el riesgo es relevante en tareas factuales y de razonamiento complejo.
- Limitaciones de contexto e idioma: solo inglés declarado; longitud de contexto no disponible, lo que impide planificar tareas de contexto largo con garantías.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base es una variante "uncensored" cuyos fines deben evaluarse según el caso de uso (posible uso dual).
- Caveats para producción: la naturaleza abliterated puede degradar la calidad en tareas que requieren seguir instrucciones de seguridad; no hay benchmarks publicados que validen el rendimiento tras la abliteración; el repo GGUF es una cuantización de terceros (mradermacher) y no del autor original, por lo que la trazabilidad del proceso de cuantización depende de ese publicador.
- El tamaño total del repo (83,4 GB) implica descargas pesadas si se quieren todas las cuantizaciones; conviene descargar solo el fichero deseado.
- El componente multimodal requiere cargar el fichero mmproj correspondiente; sin él, el modelo funciona solo como texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#fara-9b-heretic-uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
