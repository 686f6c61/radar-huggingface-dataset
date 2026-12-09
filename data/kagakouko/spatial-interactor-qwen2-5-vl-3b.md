# kagakouko/Spatial-Interactor-Qwen2.5-VL-3B

## Resumen

Spatial-Interactor Qwen2.5-VL-3B es un ajuste fino de parametros completos (full-parameter) del modelo vision-lenguaje Qwen2.5-VL-3B-Instruct, desarrollado por el grupo ZJU-OmniAI de la Universidad de Zhejiang y publicado en Hugging Face bajo el identificador kagakouko. Su objetivo es el razonamiento espacial en entornos fisicos observables: el modelo aprende transiciones de estado del mundo local y de ego-movimiento (movimiento del propio agente) a partir de trayectorias de interaccion, y las integra a lo largo de secuencias largas para responder preguntas sobre la evolucion del entorno.

El modelo resuelve un problema concreto en IA encarnada (embodied AI) y robotica: los VLM genericos reconocen objetos en una imagen, pero no razonan sobre como cambia la escena cuando el observador se desplaza o actua. Spatial-Interactor se entrena en dos fases: un ajuste supervisado (SFT) sobre el dataset LSI-108K y una destilacion on-policy (OPD) que integra transiciones sucesivas en trayectorias largas. La traza privilegiada de transiciones solo se usa durante el entrenamiento; en inferencia basta con imagen o video y pregunta, igual que el modelo base.

Tecnicamente es un transformer vision-lenguaje de 4.065.787.904 parametros totales (segun los safetensors), con pesos en BF16 y un repositorio de 8,2 GB. Hereda la ventana de contexto y el procesador de Qwen2.5-VL-3B-Instruct. Es relevante para quien necesite razonamiento espacial y temporal sobre video en un tamano que cabe en GPU de consumo, aunque su licencia de investigacion limita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (VLM) basada en Qwen2.5-VL-3B-Instruct; vision encoder mas LLM decoder |
| Parametros totales | 4.065.787.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones en la model card |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-VL-3B-Instruct: un transformer multimodal con codificador visual y decodificador de lenguaje, capaz de procesar imagenes y video junto con texto. El ajuste es de parametros completos en BF16, no un adaptador, por lo que se modifican todos los pesos del modelo base. El entrenamiento se estructura en un curriculum de tres niveles (segun la figura de vision general de la model card) y dos etapas: primero SFT sobre el dataset LSI-108K, que ensena transiciones locales de estado del mundo y ego-movimiento; despues, destilacion on-policy (OPD) para integrar transiciones sucesivas en trayectorias largas.

La innovacion principal es el uso de una traza privilegiada de transiciones durante el entrenamiento: el modelo aprende a predecir como evoluciona la escena a partir de informacion supervisada que en inferencia no esta disponible. En produccion, el checkpoint recibe exactamente las mismas entradas que el modelo base (imagen o video y pregunta), sin traza adicional, modelo de recompensa ni rama de profesor. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, salvo su nombre y enlace (LSI-108K).

## Capacidades

- Razonamiento espacial sobre imagenes y video: estado del mundo local y transiciones entre fotogramas.
- Razonamiento de ego-movimiento: inferir como se desplaza el observador a partir de la secuencia visual.
- Integracion de trayectorias largas: encadenar transiciones sucesivas para responder preguntas sobre la evolucion de la escena.
- Entrada image-text-to-text y video-text-to-text, con el mismo formato de entrada que Qwen2.5-VL-3B-Instruct.
- Comprension visual general heredada del modelo base (descripcion de escenas, objetos y relaciones).
- Conversacion multi-turno segun la plantilla de chat incluida en el repositorio.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: orientado a IA encarnada, pero sin interfaz de agente documentada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, audio ni otras modalidades.

## Casos de uso

- Robotica movil con camara a bordo: dado un video de la camara del robot, el modelo responde preguntas sobre como cambia la posicion relativa de los objetos al desplazarse, util para planificacion de navegacion en interiores.
- Navegacion asistida y seguimiento de trayectorias: procesar secuencias de video para estimar el ego-movimiento y verificar si el agente mantiene la ruta prevista, aprovechando la integracion de transiciones de la etapa OPD.
- Evaluacion de politicas de manipulacion: analizar videos de episodios de agarre y colocacion para determinar si el estado del mundo evoluciono como se esperaba, como verificador automatico en bucles de entrenamiento por refuerzo.
- Anotacion y control de calidad de datasets de video: generar descripciones de transiciones espaciales entre fotogramas para etiquetar clips de robotica o conduccion, reduciendo el trabajo manual.
- Asistencia en realidad aumentada y vision por computador en el borde: al ser un modelo de 4.000 millones de parametros, puede desplegarse en estaciones con GPU de consumo para responder consultas espaciales en tiempo casi real.
- Investigacion en IA encarnada: servir de linea base reproducible (checkpoint completo en BF16 y guia de entrenamiento publicada) para comparar metodos de razonamiento espacial sobre Qwen2.5-VL-3B.
- Analisis de video de vigilancia o industrial: responder preguntas sobre la evolucion de una escena a lo largo de un clip, por ejemplo si un objeto se movio entre dos instantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para pesos (4.065 millones de parametros a 2 bytes), mas memoria para el codificador visual, el procesador y la cache KV; en la practica, 12-16 GB para imagenes y 16-24 GB para video con muchos fotogramas.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB de pesos, viable en GPUs de 8-12 GB.
- Cuantizacion a 4 bits: aproximadamente 2,5-3 GB de pesos, aunque no se documentan GGUF oficiales y habria que generarlos.
- GPUs recomendadas: A100 40/80 GB o H100 para lotes grandes y video de contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en BF16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion, en GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4060 Ti 16 GB.
- Despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (ruta documentada); text-generation-inference esta entre las etiquetas del repositorio; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spatial-Interactor Qwen2.5-VL-3B | 4.065.787.904 | no disponible | Razonamiento espacial y ego-movimiento sobre video | qwen-research | Hugging Face, pesos safetensors BF16 |
| Qwen2.5-VL-3B-Instruct (modelo base) | ~3.750 millones (3B) | no disponible en esta ficha | VLM generalista imagen/video | qwen-research | Hugging Face, ampliamente desplegado |
| Qwen2.5-VL-7B-Instruct | ~8.300 millones (7B) | no disponible en esta ficha | VLM generalista de mayor capacidad | qwen-research | Hugging Face |
| Modelos VLM de 3B de otros laboratorios (por ejemplo, familia Llama o Gemma vision) | 3-4 mil millones | variable | VLM generalista | licencias propias | Hugging Face |

La comparacion de rendimiento con alternativas no puede establecerse porque no se han publicado benchmarks en la informacion disponible. La ventaja diferencial de Spatial-Interactor frente al base es el entrenamiento especifico en transiciones espaciales; su desventaja es la menor difusion, el menor numero de descargas (19) y la ausencia de resultados publicados.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; hay que revisar los terminos de la Qwen Research License antes de cualquier despliegue en produccion.
- El checkpoint esta especializado en razonamiento espacial y ego-movimiento; puede degradarse en tareas generales de VLM respecto al modelo base si el ajuste provoco olvido catastrofico, algo no evaluado en la informacion disponible.
- Riesgo de alucinacion en la descripcion de transiciones espaciales, especialmente con video de baja calidad, oclusiones o movimientos rapidos de camara.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue uniforme.
- Longitud de contexto no documentada en esta ficha; para trayectorias largas conviene verificar los limites reales del modelo base.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que complica el despliegue en hardware limitado sin conversion manual.
- Requiere cumplir tambien las licencias de los datasets y medios de entrada utilizados.
- Comunidad muy pequena (19 descargas, 2 likes): menor soporte, menos reportes de errores y menor validacion independiente.
- No hay benchmarks publicados que respalden las afirmaciones de mejora en razonamiento espacial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kagakouko/Spatial-Interactor-Qwen2.5-VL-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Pagina del proyecto: https://zju-omniai.github.io/Spatial-Interactor/
- Paper (PDF): https://zju-omniai.github.io/Spatial-Interactor/assets/paper.pdf
- Repositorio de codigo: https://github.com/ZJU-OmniAI/Spatial-Interactor
- Guia de entrenamiento (SFT y OPD): https://github.com/ZJU-OmniAI/Spatial-Interactor/blob/main/docs/TRAINING.md
- Dataset LSI-108K: https://huggingface.co/datasets/kagakouko/LSI-108K
