# ExclusiveMoviesOfficial/mrex-sact-v3-edge-medium-dialect-weights

## Resumen

mrex-sact-v3-edge-medium-dialect-weights es un clasificador de texto en arabe desarrollado por Exclusive Movies Ltd dentro de la familia SACT v3.0 Edge (preset "medium"). No es un modelo generativo: recibe un unico texto y devuelve cinco logits correspondientes a cinco grupos dialectales del arabe (gulf, levantine, egyptian, maghrebi y msa). Su relevancia es acotada pero concreta: resuelve la tarea de identificacion de dialecto arabe en pipelines de procesamiento de lenguaje, un paso previo habitual para enrutar texto hacia modelos especializados o para analitica linguistica.

El repositorio pesa 0,2 GB y el checkpoint `model.pt` ocupa 222.618.151 bytes con 55.639.089 parametros. La model card reporta un pico de RSS medido de 903,7 MB en una carga real con un forward pass en CPython 3.11.18 y PyTorch 2.16.0+cpu sobre una maquina de 1.992 MB de RAM sin GPU. La licencia es propietaria (Proprietary, Exclusive Movies Ltd), lo que condiciona cualquier uso comercial.

El modelo se publica junto con el codigo de inferencia (modulo, loader, tokenizer y `metrics.json`), pero la model card advierte explicitamente de que no se incluye el stack de seguridad de la plataforma, el codigo de entrenamiento ni la ruta de verificacion post-cuantica; el loader informa de que no se realizo dicha verificacion en lugar de omitirla silenciosamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; no se especifica el backbone) |
| Parametros totales | 55.639.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (clasificacion de dialectos: gulf, levantine, egyptian, maghrebi, msa) |
| Licencia | propietaria (Proprietary, Exclusive Movies Ltd) |
| Formato de pesos | `model.pt` (checkpoint PyTorch, cargado con `torch.load`) |
| Tamano del checkpoint | 222.618.151 bytes |
| Tamano del repositorio | 0,2 GB |
| Libreria | pytorch |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: la model card solo indica que es un clasificador que produce cinco logits y que pertenece al preset "medium" de SACT v3.0 Edge. No se detalla si el backbone es un transformer, un modelo basado en embeddings o una combinacion, ni el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en clasificacion).

La unica informacion operativa relevante es que el modulo define el orden de salida mediante la constante `ARABIC_DIALECTS`: indice 0 gulf, 1 levantine, 2 egyptian, 3 maghrebi, 4 msa. La model card advierte de que interpretar un indice con otro orden devuelve un dialecto distinto sin lanzar error, lo que constituye un riesgo real de integracion. El codigo de inferencia se distribuye en la carpeta `code/` del repositorio, generada automaticamente desde el repositorio GitHub del proyecto, e incluye el modulo del modelo, el loader, el tokenizer y su loader, `model.pt`, `metrics.json` y `LICENSE`.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: gulf, levantine, egyptian, maghrebi y msa.
- Salida de cinco logits por entrada, apta para aplicar softmax y obtener probabilidades por dialecto.
- Procesamiento de una unica entrada de texto por inferencia (no es un modelo conversacional ni generativo).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues mas alla del arabe.
- No dispone de modo thinking, vision ni audio.
- Carga en CPU mediante `torch.load(..., map_location="cpu", weights_only=False, mmap=True)`; el uso de `mmap=True` evita mantener dos copias del checkpoint en RAM.

## Casos de uso

- Enrutamiento previo a modelos especializados: clasificar un texto arabe por dialecto antes de enviarlo a un modelo afinado para ese dialecto o a un modulo de traduccion especifico, evitando que un unico modelo generico procese variantes muy divergentes.
- Analitica de contenido en redes sociales: etiquetar automaticamente publicaciones en arabe por region dialectal para estudios de distribucion geografica o segmentacion de audiencia.
- Moderacion y filtrado por idioma: identificar el dialecto de comentarios o mensajes para aplicar politicas de moderacion diferenciadas por comunidad linguistica.
- Normalizacion de datasets: clasificar corpus arabes no etiquetados antes de entrenar modelos posteriores, generando metadatos de dialecto que permitan balancear el dataset.
- Sistemas de atencion al cliente: detectar el dialecto del usuario para seleccionar plantillas de respuesta o derivar a agentes humanos con competencia en esa variante.
- Investigacion linguistica: cuantificar la presencia relativa de cada dialecto en un corpus recolectado, con la salvedad de que no se publican metricas de rendimiento.
- Preprocesamiento en pipelines de ASR o TTS: asignar un dialecto a transcripciones antes de aplicar modelos acusticos o de sintesis especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `metrics.json` junto al checkpoint, pero su contenido no se ha detallado en la model card ni en los metadatos proporcionados, por lo que no es posible presentar cifras de precision, F1 u otras metricas.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ha medido en CPU. El pico de RSS reportado es de 903,7 MB en una carga real con un forward pass.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en CPU consumer: si, con al menos 1 GB de RAM libre; la medicion se realizo en una maquina de 1.992 MB de RAM sin GPU.
- Cabe en GPU consumer: previsiblemente si (checkpoint de 222 MB), aunque no se ha verificado ni documentado.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `mmap=True`) y el loader incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de dialectos arabes ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- Licencia propietaria (Proprietary, Exclusive Movies Ltd): el uso comercial esta sujeto a los terminos del archivo `LICENSE`, que no se detalla en la informacion disponible.
- El orden de salida de los logits es critico: interpretar un indice con un orden distinto al definido en `ARABIC_DIALECTS` devuelve un dialecto incorrecto sin lanzar error.
- No se publican metricas de evaluacion en la model card; el archivo `metrics.json` no se ha detallado, por lo que no hay evidencia verificable de precision.
- No se documenta la arquitectura ni el corpus de entrenamiento, lo que dificulta evaluar sesgos o generalizacion.
- El repositorio omite el stack de seguridad de la plataforma, el codigo de entrenamiento y la ruta de verificacion post-cuantica; el loader informa de que no se realizo dicha verificacion y rechaza artefactos que la requieran.
- La ausencia de `security/__init__.py` hace que el paquete resuelva como namespace package y que el endurecimiento de NLTK de la plataforma no este incluido.
- Solo cubre arabe; no debe usarse con otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de clasificacion erronea sin senal de confianza calibrada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin historial publico de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sact-v3-edge-medium-dialect-weights
- Repositorio de codigo: https://github.com/ExclusiveMoviesOfficial/mrex-sact-v3-edge
