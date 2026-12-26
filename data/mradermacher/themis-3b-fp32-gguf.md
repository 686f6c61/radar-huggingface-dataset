# mradermacher/Themis-3B-FP32-GGUF

## Resumen

Themis-3B-FP32-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base TitleOS/Themis-3B-FP32, publicada por mradermacher. El modelo original es un transformer de 3.402.836.480 parametros etiquetado por su autor con los roles de "hermes-agent", "auxiliary", "title-summarization" y "command-approval", lo que apunta a un uso como modelo auxiliar dentro de un agente basado en Hermes, encargado de tareas ligeras como resumir titulos o aprobar comandos.

La relevancia de esta publicacion es practica: ofrece 12 variantes GGUF desde Q2_K (1,5 GB) hasta f16 (6,9 GB), lo que permite ejecutar un modelo de 3B parametros en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. La model card del cuantizador no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks del modelo base, por lo que esta ficha se limita a los datos verificables del repositorio.

Toda la informacion disponible proviene de los metadatos del Hub y de la model card de mradermacher; los apartados tecnicos no cubiertos se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 3.402.836.480 (aproximadamente 3,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base TitleOS/Themis-3B-FP32 en la documentacion disponible: no consta si es un transformer denso estandar, la atencion que utiliza, ni el numero de capas o dimensiones ocultas. Los metadatos del Hub confirman un total de 3.402.836.480 parametros y el uso de la libreria transformers para el modelo base.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La unica informacion de proposito son las etiquetas del autor ("hermes-agent", "hermes", "auxiliary", "title-summarization", "command-approval"), que sugieren un ajuste orientado a tareas auxiliares de un agente Hermes. La publicacion de mradermacher es una cuantizacion estatica del modelo base, sin modificaciones de arquitectura ni reentrenamiento.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el Hub).
- Tareas auxiliares de agente segun las etiquetas del autor: resumen de titulos ("title-summarization") y aprobacion de comandos ("command-approval").
- Integracion en flujos de un agente Hermes como modelo auxiliar.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Razonamiento multi-paso y uso como agente autonomo: no disponible.
- Capacidades multilingues: solo ingles declarado ("en").
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Resumen de titulos en pipelines de agentes: el modelo esta etiquetado especificamente para "title-summarization", por lo que encaja como paso intermedio que condensa titulos o encabezados antes de pasarlos al modelo principal del agente.
- Aprobacion de comandos en agentes Hermes: la etiqueta "command-approval" indica que puede usarse como filtro ligero que valida o rechaza comandos generados por otro modelo antes de ejecutarlos, con un coste de inferencia minimo al ser 3B.
- Clasificacion y enrutado auxiliar: al ser un modelo pequeno, puede actuar como clasificador que decide que herramienta o rama de un agente debe activarse, reduciendo llamadas al modelo grande.
- Ejecucion local en estaciones de trabajo sin GPU: las variantes Q4_K_S (2,1 GB) y Q4_K_M (2,2 GB) caben en CPU con llama.cpp u Ollama, utiles para prototipos y pruebas de agentes en local.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q8_0 (3,7 GB) o Q6_K (2,9 GB) permite servir el modelo en GPUs de gama media para tareas auxiliares de baja latencia.
- Evaluacion y sustitucion rapida de modelos en cadenas de agentes: el conjunto de 12 cuantizaciones facilita comparar calidad frente a tamano en un mismo modelo antes de fijar la variante en produccion.
- Generacion conversacional en ingles de proposito general: la etiqueta "conversational" lo habilita para dialogos simples, aunque sin datos de calidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion (solo pesos, sin overhead de contexto): Q2_K 1,5 GB; Q3_K_S 1,7 GB; Q3_K_M 1,8 GB; Q3_K_L 2,0 GB; IQ4_XS 2,0 GB; Q4_K_S 2,1 GB; Q4_K_M 2,2 GB; Q5_K_S 2,5 GB; Q5_K_M 2,5 GB; Q6_K 2,9 GB; Q8_0 3,7 GB; f16 6,9 GB.
- Cabe en GPU de consumo: si. Con Q4_K_M (2,2 GB) encaja holgadamente en GPUs de 4-6 GB como RTX 3050, RTX 4060 o GTX 1660; con Q8_0 (3,7 GB) en GPUs de 6-8 GB (RTX 3060, RTX 4060 Ti); la variante f16 (6,9 GB) requiere 8-10 GB (RTX 3070, RTX 4070).
- GPUs de datacenter (A100, H100): sobredimensionadas para un modelo de 3,4B; solo tendrian sentido en despliegues masivos con batching.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base admite transformers. TGI y vLLM no consumen GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles (no se publican mediciones).
- Nota: el repositorio pesa 30,6 GB porque incluye todas las variantes; para descargar una sola cuantizacion hay que solicitar el archivo concreto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto del modelo base que permitan una comparativa rigurosa con alternativas de 3B en la informacion proporcionada. A continuacion se compara solo lo verificable en el repositorio.

| Modelo | Parametros | Contexto | Licencia | Formatos | Datos de benchmarks |
|---|---|---|---|---|---|
| Themis-3B-FP32-GGUF (este) | 3,4B | no disponible | other | GGUF (12 cuantizaciones) | no disponible |
| Themis-3B-FP32 (base) | 3,4B | no disponible | other | transformers/safetensors | no disponible |
| Alternativas 3B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion tecnica incompleta: no se documentan contexto, arquitectura interna, datos de entrenamiento ni benchmarks, lo que impide estimar su calidad frente a otros modelos.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Licencia "other": no se especifican los terminos concretos; es necesario revisar la licencia del modelo base TitleOS/Themis-3B-FP32 antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Sesgos: desconocidos, al no haber informacion sobre el dataset de entrenamiento.
- Uso previsto limitado: las etiquetas indican tareas auxiliares ("title-summarization", "command-approval"); no hay evidencia de que sea adecuado como modelo generalista o para razonamiento complejo.
- Variantes de baja precision: Q2_K y Q3_K_M estan marcadas por el cuantizador con advertencias de calidad inferior (Q3_K_M como "lower quality"); para produccion se recomiendan Q4_K_S, Q4_K_M, Q6_K u Q8_0.
- Sin datos de latencia ni throughput, la planificacion de capacidad en produccion requerira mediciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Themis-3B-FP32-GGUF
- Modelo base: https://huggingface.co/TitleOS/Themis-3B-FP32
- Variantes con imatrix (weighted quants): https://huggingface.co/mradermacher/Themis-3B-FP32-i1-GGUF
- Pagina de descarga y vision general del autor: https://hf.tst.eu/model#Themis-3B-FP32-GGUF
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
