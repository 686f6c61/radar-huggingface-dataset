# InternRobotics/RoboAtom

## Resumen

RoboAtom es una familia de modelos de vision-lenguaje orientados a la anotacion automatica de acciones atomicas en videos de robots. Desarrollado por InternRobotics, el modelo recibe un video de manipulacion robotica junto con una instruccion de tarea y predice segmentos temporales de acciones atomicas: cada segmento incluye una etiqueta de skill, una descripcion textual de la accion y los limites de fotogramas correspondientes.

La release publica dos variantes: RoboAtom-Anno-9B, afinada sobre Qwen3.5-9B, y RoboAtom-Anno-27B, afinada sobre Qwen3.8-27B. Ambos modelos se distribuyen en precision BF16 con el tokenizador, el procesador de video y los ajustes de generacion necesarios. El modelo resuelve el cuello de botella de la supervision para aprendizaje robotico: en lugar de anotar manualmente cientos de horas de video, RoboAtom genera etiquetas fragmentadas a nivel de accion que pueden alimentar politicas de manipulacion.

Es relevante ahora porque la escasez de datos etiquetados es uno de los principales limites del aprendizaje por imitacion en robotica, y un anotador multimodal capaz de segmentar acciones con precision temporal reduce drasticamente el coste de construir esos datasets. La arquitectura base es un transformer multimodal con capacidad de procesar video (pipeline video-text-to-text), con una ventana de hasta 448 fotogramas muestreados a 2 FPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) afinado sobre Qwen3.5-9B y Qwen3.8-27B |
| Parametros totales | 9B (variante Anno-9B) y 27B (variante Anno-27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la generacion esta limitada a 4096 tokens nuevos) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan cuantizaciones GGUF/INT |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

RoboAtom-Anno es un modelo vision-lenguaje multimodal construido mediante fine-tuning de los modelos Qwen3.5-9B y Qwen3.8-27B. El pipeline de inferencia sincroniza camaras, muestrea fotogramas a 2 FPS (hasta 448 fotogramas, incluyendo ambos extremos del video) y construye prompts con indices de fotograma. La salida son segmentos ordenados con `start_frame` y `end_frame` en indices de fotograma del video original (base cero, ambos extremos incluidos).

La release incluye un servicio de inferencia (`roboatom serve`) y un cliente (`roboatom infer`) que atienden peticiones en `http://127.0.0.1:3000`. La generacion es determinista y esta acotada a 4096 tokens nuevos. No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales mas alla del enfoque de segmentacion temporal de acciones atomicas con supervision a nivel de fotograma.

## Capacidades

- Segmentacion temporal de acciones atomicas en videos de robots, con limites de fotograma precisos.
- Generacion de etiquetas de skill y descripciones textuales de la accion para cada segmento.
- Comprension de instrucciones de tarea junto con video como entrada (video-text-to-text).
- Procesamiento sincronizado de multiples camaras.
- Modelado de salida estructurada con segmentos ordenados y convencion temporal explicita.
- Razonamiento multimodal sobre secuencias de video de robotica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Thinking mode, vision y audio: vision si; thinking mode y audio no disponibles.

## Casos de uso

- Anotacion automatica de datasets de robotica: procesar horas de video de manipulacion con grabaciones multi-camara y generar etiquetas de acciones atomicas con limites de fotograma, eliminando la anotacion manual. Adecuado porque el modelo esta disenado especificamente para predecir segmentos con skill y descripcion, y maneja hasta 448 fotogramas por clip.
- Construccion de datasets para aprendizaje por imitacion: a partir de videos de demostracion sin etiquetar, generar supervision fragmentada a nivel de accion que alimente politicas de manipulacion. Adecuado por su precision en los limites temporales, necesaria para alinear acciones con estados del robot.
- Control de calidad de bancos de video: usar RoboAtom-Anno como referencia frente a anotaciones humanas en RoboAtom-Bench u otros corpus para detectar segmentos mal etiquetados o desalineados temporalmente, gracias a la salida determinista y estructurada.
- Evaluacion de modelos de segmentacion temporal: ejecutar el modelo sobre un benchmark (`roboatom evaluate`) y comparar frente a anotaciones ground truth para validar pipelines propios de video-texto.
- Investigacion en vision-lenguaje aplicada a robotica: utilizar las variantes 9B y 27B como punto de partida (base model es Qwen3.5-9B y Qwen3.8-27B) para tareas de descripcion de acciones atomicas y analisis de video industrial.
- Preprocesado de video en pipelines industriales de automatizacion: procesar videos de manipulacion de brazos roboticos para documentar pasos de proceso, detectar la descomposicion de tareas y generar informes textuales con marcas temporales.
- Generacion de subtitulos tecnicos para videos de entrenamiento robotico: convertir cada clip en un guion de acciones describibles y trazables a fotogramas, util para auditoria y documentacion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark propio (RoboAtom-Bench) y un script de evaluacion (`roboatom evaluate`), pero no se aportan cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita en la informacion proporcionada. Indicativamente, los modelos se publican en BF16 (9B y 27B), por lo que el 27B requiere hardware de gama alta con VRAM suficiente para pesos en BF16 mas el overhead de video y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card indica que los requisitos dependen del modelo y del video de entrada.
- Cabe en consumer GPU: no confirmado en la informacion disponible; la variante 9B en BF16 es la mas planteable para GPU de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: servicio propio `roboatom serve` (FastAPI local en `http://127.0.0.1:3000`) y cliente `roboatom infer`; requiere Python 3.11+, `transformers==5.8.0` y PyTorch con CUDA. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card fija muestreo a 2 FPS, maximo 448 fotogramas y generacion determinista con hasta 4096 tokens nuevos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con modelos de segmentacion temporal de acciones u otros anotadores de video especificos.

| Modelo | Base | Tamano | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RoboAtom-Anno-9B | Qwen3.5-9B | 9B | no disponible | Apache 2.0 | safetensors (BF16) |
| RoboAtom-Anno-27B | Qwen3.8-27B | 27B | no disponible | Apache 2.0 | safetensors (BF16) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni analisis de sesgo del modelo; un anotador automatico hereda los sesgos del modelo base y de los datos de entrenamiento, ambos no detallados.
- Riesgo de alucinacion: como modelo de lenguaje multimodal, puede generar etiquetas o descripciones no sustentadas por el video, especialmente en videos largos o con contenido fuera de distribucion. No hay tasas de error publicadas.
- Limitaciones de contexto: la entrada de video se muestrea a 2 FPS con un maximo de 448 fotogramas; clips mas largos quedan submuestreados y los limites de accion finos pueden degradarse. La generacion esta acotada a 4096 tokens nuevos.
- Idiomas: no se especifican los idiomas soportados; no debe asumirse cobertura multilingue.
- Licencia: Apache 2.0, permisiva para uso comercial; los modelos base Qwen3.5-9B y Qwen3.8-27B tienen sus propias condiciones que conviene verificar por separado.
- Convencion temporal critica: los indices de fotograma son base cero y ambos extremos incluidos (0–74 son 75 fotogramas). Un manejo incorrecto desplaza los limites en un fotograma.
- Advertencia operativa: el cliente de inferencia se niega a sobrescribir archivos de prediccion existentes; hay que usar un nombre nuevo en cada ejecucion.
- Repositorio grande (73,6 GB) por incluir pesos de ambas variantes en BF16; conviene descargar solo la variante necesaria con `hf download --include`.
- Requiere Python 3.11+ y una version concreta de transformers (5.8.0), lo que limita la integracion en entornos con versiones fijadas anteriores.
- No se documentan mecanismos de cuantizacion oficiales, lo que dificulta el despliegue en GPU de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/InternRobotics/RoboAtom
- Pagina del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio en GitHub: https://github.com/InternRobotics/RoboAtom
- Articulo (arXiv): https://arxiv.org/abs/2610.40207
- Dataset RoboAtom y RoboAtom-Bench: https://huggingface.co/datasets/InternRobotics/RoboAtom
