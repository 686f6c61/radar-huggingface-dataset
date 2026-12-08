# mradermacher/Deixis-0.8B-GGUF

## Resumen

Deixis-0.8B es un modelo vision-language de pequeno tamano (752 millones de parametros) especializado en GUI grounding y screen grounding: dada una captura de pantalla y una instruccion en lenguaje natural, localiza el elemento de interfaz relevante devolviendo una caja delimitadora (bounding box). Esta disenado para alimentar agentes de computer use, automatizacion de navegador, RPA y pruebas de interfaz. Lo desarrolla eschatia labs y esta publicado bajo licencia Apache 2.0.

La version aqui descrita es la cuantizacion GGUF realizada por mradermacher a partir del modelo original eschatialabs/Deixis-0.8B. Se ofrece en un abanico de cuantizaciones estaticas (Q2_K a f16, mas IQ4_XS) junto con dos ficheros mmproj (Q8_0 y f16) necesarios para el componente multimodal. El modelo base se apoya en la arquitectura qwen3_5 segun las etiquetas de la model card.

Su relevancia actual radica en la combinacion de tres factores: un tamano muy reducido que permite ejecucion en dispositivo (on-device, edge), soporte multilingue en seis idiomas (ingles, turco, aleman, japones, coreano y chino) y una tarea muy concreta y medible como es el pointing sobre pantalla, con capacidad de rechazo (refusal) cuando el elemento solicitado no existe. Todo ello con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language basada en qwen3_5 (segun etiquetas de la model card); detalles exactos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3_5, que sugiere una base derivada de la familia Qwen 3.5 adaptada a tareas de vision-lenguaje. El modelo es multimodal (requiere ficheros mmproj para el codificador visual) y esta orientado a una unica tarea: dado un par (captura de pantalla, instruccion textual), producir las coordenadas de la caja delimitadora del elemento objetivo o bien rechazar la peticion cuando el elemento no esta presente.

El dataset de referencia es eschatialabs/DeixisBench, citado en la model card como conjunto de evaluacion/entrenamiento del autor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La presencia de la etiqueta "refusal" indica que el modelo fue entrenado explicitamente para abstenerse ante objetivos inexistentes, una capacidad critica en agentes autonomos para evitar clics erroneos.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz mediante bounding boxes a partir de capturas de pantalla.
- Screen grounding multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Capacidad de rechazo (refusal): identifica cuando el elemento solicitado no existe en la pantalla.
- Soporte para agentes de computer use y automatizacion de navegador.
- Aplicable a RPA (automatizacion robotica de procesos) y pruebas de interfaz.
- Orientado a ejecucion on-device y en entornos edge por su tamano reducido.
- Capacidad conversacional (etiqueta conversational en Hugging Face).
- No se documentan en la informacion disponible capacidades de generacion de codigo, matematicas avanzadas, tool calling explicito ni modo thinking.

## Casos de uso

- Agentes de computer use: el modelo recibe la captura de pantalla y la instruccion del usuario ("pulsa el boton de enviar") y devuelve la caja delimitadora del elemento, permitiendo a un orquestador ejecutar el clic. Su tamano reducido permite integrarlo en bucles de decision de baja latencia.
- Automatizacion de navegador: localizar enlaces, campos de formulario y botones en paginas web renderizadas para pipelines de scraping interactivo o tareas de web agent.
- RPA empresarial: sustituir selectores CSS/XPath fragiles por grounding visual, lo que aporta robustez frente a cambios de maquetacion en aplicaciones internas.
- Pruebas de interfaz (UI testing): generar acciones sobre elementos a partir de descripciones en lenguaje natural, integrable en suites de test end-to-end.
- Accesibilidad: asistir a usuarios con discapacidad visual traduciendo instrucciones verbales en coordenadas de pantalla para lectores de pantalla aumentados o sistemas de control por voz.
- Automatizacion en dispositivo (edge): ejecucion en portatiles o equipos sin GPU dedicada gracias a las cuantizaciones Q4_K_M y Q4_K_S (0,6 GB), util para asistentes de escritorio locales.
- Despliegue multilingue en mercados no anglosajones: al soportar turco, aleman, japones, coreano y chino, permite agentes de automatizacion para equipos internacionales con una sola instancia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,5 GB (Q2_K) y 1,6 GB (f16) para los pesos, mas 0,2-0,3 GB del fichero mmproj multimodal.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU.
- Ejecucion en CPU viable con llama.cpp u Ollama; para produccion con vision conviene al menos una GPU modesta para reducir latencia.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (LM Studio, entre otros). vLLM y TGI requeririan el formato safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, los modelos de grounding visual de proposito general suelen ser de mayor tamano (varios miles de millones de parametros), mientras que Deixis-0.8B apuesta por un tamano muy reducido y especializacion en una tarea concreta con soporte de seis idiomas y licencia Apache 2.0.

## Limitaciones y advertencias

- Modelo especializado: no es un LLM de proposito general; su uso esperado es el grounding sobre pantalla, no la generacion libre de texto.
- Riesgo de alucinacion de coordenadas: aunque incorpora capacidad de rechazo, puede devolver cajas erroneas ante interfaces no vistas o muy densas.
- No se documentan sesgos especificos, pero al entrenarse sobre capturas de pantalla puede heredar sesgos de las interfaces y del dataset DeixisBench.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el soporte multilingue se limita a los seis idiomas listados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base eschatialabs/Deixis-0.8B y de los datos de entrenamiento.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar la precision del grounding; se recomienda Q4_K_M o superior para produccion.
- Requiere gestionar por separado el fichero mmproj para el componente visual; sin el, el modelo no procesa imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Deixis-0.8B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Dataset de referencia: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Deixis-0.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
