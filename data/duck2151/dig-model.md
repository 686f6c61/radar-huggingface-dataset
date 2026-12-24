# Duck2151/DIG-Model

## Resumen

DIG (Dynamic In-Context Grounding) es un modelo de vision-language-action (VLA) para manipulacion robotica desarrollado por Duck2151 y publicado en Hugging Face bajo el identificador `Duck2151/DIG-Model`. Su proposito es guiar a un robot en una tarea de manipulacion a partir de una unica demostracion humana en video, alineando dinamicamente el ritmo de la persona con el del robot mediante la prediccion del instante de la demostracion que corresponde a cada observacion del robot.

El modelo se inicializa a partir de UniVLA (`Yuqi1997/UniVLA`), un backbone transformer Emu3 pre-entrenado, y anade un expert de acciones continuo que predice secuencias de acciones de 8 dimensiones (siete incrementos de posicion articular de un brazo Panda y un comando de pinza). El checkpoint publicado corresponde al paso 600.000 de entrenamiento sobre el dataset HIT-Data y se distribuye para evaluacion en el benchmark HIT-Bench (6 tareas vistas y 8 no vistas).

La relevancia del modelo reside en que combina imitation learning con in-context learning a partir de demostraciones humanas, un enfoque que reduce la dependencia de datos teleoperados por tarea y permite adaptarse a tareas no vistas proporcionando unicamente un video de referencia. El repositorio ocupa 34,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Emu3 (vision-language) con expert de acciones continuo; inicializado desde UniVLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | ingles (descripciones de tarea en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards; checkpoint `DIG/` de 17,68 GB y backbone UniVLA de 16,99 GB) |

## Arquitectura y entrenamiento

DIG emplea como backbone un transformer Emu3 inicializado desde el checkpoint `WORLD_MODEL_POSTTRAIN` de UniVLA. Las imagenes se codifican con el tokenizador de vision Emu3 congelado (`BAAI/Emu3-VisionTokenizer`). El backbone recibe como entrada un video de referencia humano, una descripcion de tarea en ingles, dos vistas RGB actuales de camara, siete posiciones articulares del brazo Panda y el estado de la pinza. A partir de estas entradas predice tokens de observacion futura y un indice local de fotograma de referencia, que se usa para actualizar una ventana de referencia de cuatro fotogramas durante la ejecucion de la tarea.

Las acciones se generan con un expert de acciones continuo que combina caracteristicas extraidas de tres capas del backbone y predice secuencias de acciones de 8 dimensiones: siete incrementos de posicion articular y un comando de pinza. El entrenamiento se realizo sobre el dataset HIT-Data (demonstraciones humanas) durante 600.000 pasos de un esquema de learning rate coseno configurado para 1.000.000 pasos. No se dispone de informacion publicada sobre el numero total de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones continuas para manipulacion robotica: secuencias de 8 dimensiones (7 incrementos articulares del brazo Panda y 1 comando de pinza).
- Grounding in-context de demostraciones humanas: prediccion del fotograma de la demostracion correspondiente a la observacion actual y actualizacion de una ventana de referencia de cuatro fotogramas.
- Comprension de lenguaje natural en ingles para tareas: acepta descripciones de tarea en ingles.
- Vision multi-camara: procesa dos vistas RGB actuales junto con el video de referencia humano.
- Prediccion de observaciones futuras: el backbone genera tokens de observacion futura ademas del indice de referencia.
- Aprendizaje por imitacion a partir de demostraciones humanas (imitation learning), no de teleoperacion exclusivamente.
- Evaluacion integrada en HIT-Bench con splt de tareas vistas y no vistas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de tareas de manipulacion con una sola demostracion: un operario graba la tarea una vez y el robot la replica; DIG alinea la velocidad humana y robotica prediciendo el fotograma de referencia adecuado en cada paso.
- Prototipado rapido de nuevas tareas sin teleoperacion: al soportar tareas no vistas dentro de HIT-Bench mediante un video de referencia, permite incorporar nuevas tareas sin recolectar decenas de episodios teleoperados.
- Evaluacion comparativa de politicas VLA: el checkpoint esta preparado para correr en el simulador de HIT-Bench con 6 tareas vistas (120 episodios) y 8 no vistas (160 episodios), lo que facilita benchmarks reproducibles con scripts de evaluacion.
- Ensamblaje y clasificacion en celdas robotizadas: la prediccion de acciones de 8 dimensiones con incrementos articulares y pinza encaja con tareas de pick-and-place y ensamblaje sobre un brazo Panda.
- Investigacion en imitation learning e in-context learning: el modelo sirve como base para estudiar el alineamiento temporal entre demostraciones humanas y trayectorias robot manteniendo el backbone Emu3/UniVLA congelado o ajustado.
- Reentrenamiento y ajuste desde la inicializacion oficial: los scripts de entrenamiento permiten partir de `WORLD_MODEL_POSTTRAIN` de UniVLA con HIT-Data para adaptar el modelo a otros dominios de manipulacion.
- Integracion en simulacion de robotica: el evaluador y el simulador se ejecutan en Linux con GPU NVIDIA y EGL, lo que permite integracion en pipelines de evaluacion CI para politicasVLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el procedimiento de evaluacion en HIT-Bench (20 episodios por tarea, 120 episodios en Seen y 160 en Unseen), pero no incluye tasas de exito ni metricas numericas.

## Requisitos de hardware

- Almacenamiento: 34,7 GB de repositorio completo; 17,68 GB para el checkpoint `DIG/` de evaluacion; 16,99 GB para el backbone UniVLA de inicializacion de entrenamiento; anadir el tokenizador de vision Emu3 y los archivos de Emu3-Stage1.
- VRAM estimada para inferencia: no disponible en la model card; con pesos safetensors de aproximadamente 17,68 GB solo para la politica, se requiere una GPU con capacidad de al menos esa cifra mas overhead de activaciones, lo que descarta GPUs de consumo de gama media.
- GPUs recomendadas: no especificadas; la documentacion exige GPU NVIDIA con Linux y EGL para evaluar en el simulador.
- Cabe en GPU de consumo: no consta; por el tamano del checkpoint (17,68 GB en safetensors) no es viable en GPUs con 8-16 GB sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: evaluador y simulador propios del repositorio DIG (scripts `eval_seen.sh` y `eval_unseen.sh`), entorno conda (`environment.yml`, `scripts/install_deps.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no usa GGUF.
- Latencia y throughput: no disponibles.
- Nota: los scripts de evaluacion pueden terminar con codigo 0 aunque se omita una tarea o se interrumpa un episodio; hay que comprobar `Status: COMPLETE` en `evaluation_report.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIG (`Duck2151/DIG-Model`) | no disponible | no disponible | Evaluado en HIT-Bench, sin numeros publicados | Apache 2.0 | Hugging Face (17,68 GB el checkpoint de politica) |
| UniVLA (`Yuqi1997/UniVLA`) | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint `WORLD_MODEL_POSTTRAIN` de 16,99 GB, usado como inicializacion) |
| Emu3 (`BAAI/Emu3-Stage1`, `BAAI/Emu3-VisionTokenizer`) | no disponible | no disponible | no disponible | no disponible | Hugging Face (tokenizador y archivos de vocabulario usados por DIG) |

Estos tres modelos no son alternativas equivalentes: UniVLA es la inicializacion de DIG y Emu3 es el componente de vision y lenguaje de ambos. No se han identificado en la informacion disponible otros modelos VLA comparables con datos publicados de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Alcance muy especifico: la politica esta entrenada para manipulacion con un brazo Panda (7 articulaciones) y una pinza, con entradas de dos vistas RGB; no es un modelo de lenguaje o vision de proposito general.
- Idioma: solo se documentan descripciones de tarea en ingles.
- Dependencias externas: el evaluador requiere el implementador propio de DIG (clases de modelo, normalizacion de acciones y logica de ventana de referencia), el tokenizador de vision Emu3 y cuatro archivos de vocabulario de Emu3-Stage1 en revisiones concretas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de control robotico el fallo se manifiesta como acciones incorrectas o inestables, no solo como texto erroneo.
- Entrenamiento parcial: el checkpoint publicado es el paso 600.000 de un schedule de 1.000.000, por lo que no corresponde al modelo totalmente convergido segun el plan de entrenamiento.
- Sesgos: no documentados; dependen del dataset HIT-Data, cuyo contenido y composicion no se detallan.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los componentes base (UniVLA, Emu3-VisionTokenizer y Emu3-Stage1), para los que no se indica licencia en la informacion proporcionada.
- Reproduccion de resultados: los lanzadores de evaluacion pueden salir con codigo 0 incluso si una tarea se omite o un episodio se interrumpe; es obligatorio revisar `Status: COMPLETE` en `evaluation_report.txt`.
- Populares: 0 descargas y 0 likes en el momento de la consulta; soporte de la comunidad limitado.
- Requisitos de entorno: evaluacion en Linux con GPU NVIDIA y EGL; no se documenta soporte para Windows, macOS ni aceleradores distintos de NVIDIA.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Duck2151/DIG-Model
- Checkpoint de politica `DIG/`: https://huggingface.co/Duck2151/DIG-Model/tree/main/DIG
- Dataset HIT-Data: https://huggingface.co/datasets/Duck2151/HIT-Data
- Repositorio del proyecto DIG: https://github.com/DuckSQ-BIT/DIG
- Inicializacion de entrenamiento UniVLA (`WORLD_MODEL_POSTTRAIN`): https://huggingface.co/Yuqi1997/UniVLA/tree/df6c94ff872f4fc056693e507c033ca390694118/WORLD_MODEL_POSTTRAIN
- Modelo base UniVLA: https://huggingface.co/Yuqi1997/UniVLA
- Tokenizador de vision Emu3: https://huggingface.co/BAAI/Emu3-VisionTokenizer
- Emu3-Stage1 (vocabulario y metadatos): https://huggingface.co/BAAI/Emu3-Stage1
