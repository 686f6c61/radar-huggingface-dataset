# mradermacher/Open-Skydive-Reflex-4B-v3-GGUF

## Resumen

Open-Skydive-Reflex-4B-v3 es un modelo de vision-lenguaje (VLM) de 4.022 millones de parametros orientado a computer use y agentes de interfaz grafica (GUI agents). Lo desarrolla zachreichert2000 y esta construido sobre la familia Qwen3-VL, segun las etiquetas del repositorio. El modelo esta disenado para convertir video en acciones (video-to-action) y para operar en modo streaming, con una tecnica de cache de atencion denominada rolling-kv que permite procesar flujos continuos de fotogramas sin recalcular todo el contexto visual.

La ficha que nos ocupa es la cuantizacion GGUF realizada por mradermacher, que publica versiones estaticas desde Q2_K hasta f16, ademas de los ficheros mmproj necesarios para el proyector multimodal. El modelo base se entreno con datasets especificos de agentes GUI: ServiceNow/VideoCUA, vyokky/GUI-360, Fhrozen/GroundCUA y xlangai/Jedi. Su relevancia actual radica en que ofrece un VLM de 4B parametros ejecutable en hardware de consumo para tareas de automatizacion de escritorio y navegacion de interfaces.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el unico idioma declarado es el ingles. El repositorio GGUF ocupa 37,7 GB en total, aunque cada cuantizacion individual es mucho mas pequena (entre 1,8 GB y 8,2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (transformer multimodal con proyector mmproj) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision-lenguaje construida sobre Qwen3-VL, con un proyector multimodal separado (ficheros mmproj en formato GGUF) que traduce las representaciones visuales al espacio de tokens del modelo de lenguaje. Las etiquetas del repositorio indican capacidades de streaming-vlm, video-to-action, rolling-kv, computer-use y gui-agent, lo que sugiere un diseno orientado a procesar secuencias de video o capturas de pantalla de forma incremental mediante una cache de atencion deslizante (rolling-kv) que evita reprocesar fotogramas anteriores.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO. Los datasets declarados son ServiceNow/VideoCUA, vyokky/GUI-360, Fhrozen/GroundCUA y xlangai/Jedi, todos ellos orientados a interaccion con interfaces graficas y datos de video-accion. La cuantizacion la realiza mradermacher con cuantizaciones estaticas; no habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y video.
- Comprension de interfaces graficas: localizacion de elementos, interpretacion de pantallas y generacion de acciones (grounding GUI).
- Conversion de video en acciones (video-to-action) para agentes que operan sobre escritorio.
- Modo streaming con cache rolling-kv para procesar flujos continuos de fotogramas.
- Soporte de conversation multi-turno en formato transformers.
- Capacidad de agente GUI y computer use: planificacion de pasos sobre interfaces.
- Compatible con endpoints (tag endpoints_compatible).
- Idioma: unicamente ingles declarado.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio (RPA con IA): el modelo puede observar capturas o video de una pantalla y emitir acciones de raton y teclado para completar tareas repetitivas, aprovechando su entrenamiento en datasets GUI como GUI-360 y GroundCUA.
- Agentes de navegacion web: integrado en un bucle de agente que recibe capturas del navegador y decide clics o entradas de texto; el modo streaming con rolling-kv reduce el coste de procesar secuencias largas de pantallas.
- Asistencia a usuarios en aplicaciones de escritorio: un asistente que observa la pantalla del usuario y guia paso a paso, con capacidad de grounding para senalar el elemento correcto.
- Analisis de video de sesiones de usuario: extraer acciones y eventos a partir de grabaciones de video para analitica de usabilidad o generacion de tutoriales.
- Automatizacion de pruebas de interfaz (QA visual): el modelo puede verificar el estado de una UI tras una accion y detectar regresiones visuales en pipelines de CI.
- Entrenamiento y evaluacion de politicas de agentes: servir como modelo base o de referencia para investigacion en agentes GUI, dado su licencia Apache 2.0 y su tamano de 4B ejecutable en GPU de consumo.
- Ejecucion local en portatiles o estaciones sin GPU dedicada de gama alta, gracias a las cuantizaciones Q4_K_M (2,6 GB) y Q5_K_M (3,0 GB) con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo): Q2_K aproximadamente 1,8 GB; Q4_K_M aproximadamente 2,6 GB; Q8_0 aproximadamente 4,4 GB; f16 aproximadamente 8,2 GB. A esto hay que sumar el proyector multimodal mmproj (0,6 GB en Q8_0 o 0,9 GB en f16) y la memoria de la cache KV.
- GPU recomendadas: por tamano, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o incluso GPUs de 8 GB con cuantizaciones Q4 o Q5. Para mayor throughput, A100 o H100 son opciones, aunque el modelo es pequeno y no las aprovecha plenamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M; en CPU tambien es viable con llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Skydive-Reflex-4B-v3 | ~4B | no disponible | VLM para computer use / GUI agent | Apache 2.0 | GGUF en HF (mradermacher) y safetensors en el modelo base |
| Qwen3-VL (familia base) | variable | no disponible | VLM generalista | no disponible en esta ficha | HF |
| Otros VLM de 4B para GUI (p. ej. variantes de Qwen2.5-VL) | ~3-4B | no disponible | VLM generalista / GUI | variable | HF |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a categoria, tamano y licencia.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con datasets de interfaces y video, puede heredar sesgos de esos datos.
- Riesgo de alucinacion: como todo VLM, puede generar acciones o descripciones incorrectas sobre la interfaz; en entornos de produccion conviene validar las acciones antes de ejecutarlas.
- Contexto: la longitud de contexto no esta disponible, lo que dificulta planificar tareas de agente de larga duracion.
- Cuantizaciones: las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad; para tareas de grounding preciso se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (ServiceNow/VideoCUA, GUI-360, GroundCUA, Jedi) por si imponen restricciones adicionales.
- No se documenta soporte de tool calling ni function calling; si el pipeline de agente lo requiere, habra que implementarlo externamente.
- El modelo es una cuantizacion de terceros (mradermacher); la responsabilidad de la calidad final recae en el modelo base de zachreichert2000.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v3-GGUF
- Modelo base: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Open-Skydive-Reflex-4B-v3-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Datasets de entrenamiento: https://huggingface.co/datasets/ServiceNow/VideoCUA, https://huggingface.co/datasets/vyokky/GUI-360, https://huggingface.co/datasets/Fhrozen/GroundCUA, https://huggingface.co/datasets/xlangai/Jedi
