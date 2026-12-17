# iLearn-Lab/EpiSelect

## Resumen

EpiSelect es un modelo de vision-lenguaje especializado en localizacion de momentos temporales en video (video moment localization) y temporal grounding, desarrollado por iLearn-Lab. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3-VL-8B-Instruct, por lo que hereda una arquitectura transformer multimodal de aproximadamente 8.000 millones de parametros con capacidad de procesar video y texto.

El modelo aborda el problema de localizar el instante o intervalo temporal concreto dentro de un video largo que responde a una consulta en lenguaje natural, una tarea relevante para sistemas de recuperacion de video, edicion automatica y analisis de contenido audiovisual. Su propuesta tecnica se basa en seleccion episodica mediante memoria (episodic memory-based selection), segun indica el titulo del articulo asociado.

La relevancia actual del modelo radica en que aplica tecnicas de memoria episodica sobre un VLM moderno de 8B para manejar videos largos, un escenario donde los modelos multimodales genericos suelen degradarse por limitaciones de contexto temporal. El repositorio incluye checkpoints y predicciones de los experimentos principales sobre los conjuntos TACoS, Ego4D-NLQ v1 y Ego4D-NLQ v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basada en Qwen/Qwen3-VL-8B-Instruct |
| Parametros totales | ~8.000 millones (heredados del modelo base Qwen3-VL-8B-Instruct; cifra no desglosada en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EpiSelect parte de Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje de la familia Qwen3-VL con aproximadamente 8.000 millones de parametros, y lo ajusta para la tarea de localizacion de momentos en video. La innovacion principal declarada es la seleccion basada en memoria episodica (episodic memory-based selection), orientada a manejar videos largos donde la localizacion temporal precisa requiere razonar sobre segmentos distribuidos a lo largo de la secuencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. Los experimentos principales reportados se evaluan sobre TACoS, Ego4D-NLQ v1 y Ego4D-NLQ v2, tres benchmarks estandar de localizacion de momentos en video y grounding temporal en lenguaje natural.

## Capacidades

- Localizacion de momentos temporales en video (video moment localization): identifica el intervalo temporal que responde a una consulta textual.
- Temporal grounding en lenguaje natural: alinea descripciones textuales con segmentos concretos de video.
- Procesamiento de video largo mediante seleccion basada en memoria episodica.
- Comprension video-texto a texto (pipeline video-text-to-text).
- Razonamiento multimodal sobre contenido audiovisual en ingles.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (vision-lenguaje general), aunque la model card no las detalla especificamente para este finetune.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Recuperacion de video bajo demanda: dado un video largo y una consulta como "el momento en que el presentador muestra el grafico de ventas", el modelo localiza el intervalo temporal exacto, lo que permite construir indices de busqueda temporal sobre archivos audiovisuales.
- Edicion automatica de video: en pipelines de postproduccion, el modelo puede identificar los segmentos relevantes para recortar o montar clips a partir de instrucciones en lenguaje natural, reduciendo el tiempo de revision manual.
- Analisis de videos de ego-vision (Ego4D): aplicable a grabaciones en primera persona para localizar acciones concretas, util en investigacion de comportamiento, asistencia a personas mayores o analisis de tareas laborales.
- Moderacion y compliance audiovisual: localizar en un video el instante en que aparece un contenido o evento especifico para revision humana o marcado automatico.
- Anotacion asistida de datasets: generar propuestas de intervalos temporales para acelerar el etiquetado de corpus de video, aprovechando los checkpoints y predicciones publicados sobre TACoS y Ego4D-NLQ.
- Sistemas de asistencia en videollamadas o clases grabadas: localizar el momento en que se trata un tema concreto dentro de una grabacion extensa para generar capitulos o enlaces directos.
- Investigacion en grounding temporal: servir como linea base reproducible para comparar nuevas tecnicas de seleccion episodica o memoria en videos largos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona experimentos principales sobre TACoS, Ego4D-NLQ v1 y Ego4D-NLQ v2, y enlaza al repositorio de codigo para evaluacion, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 8.000 millones de parametros en precision FP16 requiere del orden de 16 GB solo para pesos, mas memoria para el procesamiento de video y el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, cabria esperar GPUs de gama alta (A100, H100, L40S) o consumer de gama alta con cuantizacion.
- Compatibilidad con consumer GPU: no confirmada en la model card; el tamano del repositorio (52,6 GB) sugiere que contiene multiples checkpoints y predicciones, no un unico peso.
- Opciones de despliegue: libreria transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EpiSelect | ~8B (base Qwen3-VL-8B-Instruct) | no disponible | Video moment localization / temporal grounding | Apache 2.0 | Hugging Face (iLearn-Lab/EpiSelect) |
| Qwen3-VL-8B-Instruct (modelo base) | ~8B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas especificas de video moment localization | no disponible | no disponible | Video moment localization | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables de la misma categoria; la comparativa se limita al modelo base del que deriva EpiSelect.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles (en); el rendimiento en castellano no esta documentado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al heredar de Qwen3-VL-8B-Instruct, puede arrastrar los sesgos del modelo base y de los datos de ajuste.
- Alucinacion: como todo VLM, puede generar intervalos temporales plausibles pero incorrectos; no se reportan tasas de error en la model card.
- Contexto: la longitud de contexto no esta especificada, lo que dificulta estimar el limite practico de duracion de video procesable.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y de los datasets empleados (TACoS, Ego4D) cuyas licencias pueden restringir el uso de los pesos o predicciones derivados.
- Repositorio de 52,6 GB: incluye checkpoints y predicciones de multiples experimentos, no un unico artefacto de inferencia; hay que seleccionar el checkpoint adecuado.
- Madurez: el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un lanzamiento muy reciente y poca validacion externa.
- Uso en produccion: al ser un finetune de investigacion con documentacion minima, se recomienda validar su comportamiento en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/iLearn-Lab/EpiSelect
- Paper (arXiv): https://huggingface.co/papers/2612.07317
- Repositorio de codigo: https://github.com/Yisen-Feng/EpiSelect
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
