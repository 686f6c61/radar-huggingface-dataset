# MrvBse/EVIDENT-8B

## Resumen

EVIDENT-8B es un modelo multimodal de tipo image-text-to-text especializado en teledeteccion y observacion de la Tierra, desarrollado por Marvin Beese (usuario MrvBse del Hub) en el marco del proyecto EVIDENT. Resuelve un problema concreto: responder preguntas sobre los cambios ocurridos entre dos imagenes de satelite de la misma zona tomadas en momentos distintos, y generar una descripcion textual de esos cambios (change captioning). Acepta imagenes RGB y escenas multiespectrales de seis bandas de Landsat-7 ETM+ (bandas 1 a 5 y 7).

Tecnicamente, el modelo acopla un codificador de imagen congelado (Panopticon, de lewaldm) a un modelo de lenguaje congelado (Qwen3-8B) mediante proyectores y una cabeza de cambios entrenados especificamente. El total de parametros del checkpoint es de aproximadamente 8.353 millones, con una ventana de contexto heredada de Qwen3-8B. Su innovacion principal es el razonamiento con evidencia independiente de la pregunta: primero extrae evidencia sobre los cambios de un par de imagenes y luego responde a cualquier pregunta reutilizando esa evidencia, lo que reduce el coste computacional en escenarios con multiples consultas sobre el mismo par de imagenes.

Su relevancia actual radica en que propone una alternativa a los pipelines de deteccion de cambios clasicos y a los modelos de vision-lenguaje genericos, que rinden mal en dominios de teledeteccion con imagenes multiespectrales. El modelo se publica con pesos abiertos bajo una licencia mixta y viene acompanado de un benchmark propio, VeriCQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language: codificador de imagen Panopticon congelado + proyectores + cabeza de cambios + LLM Qwen3-8B congelado |
| Parametros totales | 8.353.651.203 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | 4-bit NF4 con bitsandbytes (doble cuantizacion); bfloat16 en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | evident-mixed-terms (licencia mixta: Apache-2.0 para proyectores, cabeza de cambios y codigo; Apache-2.0 para Qwen3-8B; MIT/CC BY 4.0 para Panopticon; Apache-2.0 para all-MiniLM-L6-v2) |
| Formato de pesos | safetensors (libreria transformers, con custom_code y trust_remote_code) |

## Arquitectura y entrenamiento

EVIDENT-8B sigue un patron de conector multimodal clasico pero con dos decisiones de diseno relevantes. Por un lado, tanto el codificador visual Panopticon como el LLM Qwen3-8B permanecen congelados durante el entrenamiento; solo se entrenan los proyectores que alinean los embeddings visuales con el espacio del LLM y una cabeza de cambios. Por otro, el entrenamiento se realizo exclusivamente con pares de caption de cambios (change captions), sin pares pregunta-respuesta, lo que obliga al modelo a aprender a razonar sobre la evidencia visual y no a memorizar plantillas de QA.

El flujo de inferencia con razonamiento activado es en dos fases: primero se recopila evidencia sobre los cambios del par de imagenes (metodo `reason`), y despues se responde a la pregunta a partir de esa evidencia (metodos `answer` y `choose`). Como la evidencia no depende de la pregunta, puede reutilizarse para todas las consultas sobre el mismo par de imagenes, lo que supone un ahorro significativo cuando se hacen varias preguntas sobre una misma escena. El modelo se entreno con los splits de entrenamiento de SECOND-CC, LEVIR-CC, WHU-CDC y Dubai-CC, cuatro datasets de change captioning en teledeteccion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre pares de imagenes de satelite.
- Deteccion de cambios entre dos imagenes de la misma zona tomadas en momentos distintos.
- Change captioning: descripcion textual de los cambios observados.
- Visual question answering (VQA) sobre cambios: preguntas de si/no, preguntas abiertas y preguntas con opciones multiples (`answer` y `choose`).
- Razonamiento con evidencia independiente de la pregunta: modo `reasoning="region"` que extrae evidencia reutilizable entre consultas.
- Soporte de imagenes RGB y multiespectrales de seis bandas Landsat-7 ETM+ (bandas 1 a 5 y 7, en ese orden).
- Entrada de imagenes como rutas de fichero, objetos PIL o arrays con forma (bandas, alto, ancho).
- Capacidad conversacional y de instrucciones heredada del LLM base Qwen3-8B.
- No se documenta soporte especifico de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Monitorizacion de cambios urbanos: el modelo puede comparar imagenes de satelite de una misma zona antes y despues de un periodo para responder si aparecieron edificios, si se talaron arboles o si cambio el uso del suelo. La evidencia reutilizable permite lanzar decenas de preguntas sobre el mismo par de imagenes sin recalcular la fase de razonamiento.
- Generacion automatica de informes de cambio: mediante `caption`, el modelo produce descripciones textuales de los cambios que pueden alimentar boletines de observacion de la Tierra o alertas para gestores territoriales.
- Evaluacion de danos tras desastres naturales: comparando imagenes pre y post evento, el modelo responde preguntas sobre infraestructura destruida o zonas inundadas, usando las seis bandas de Landsat-7 para mejorar la discriminacion de agua y vegetacion.
- Control de deforestacion y cambios de cobertura vegetal: las bandas multiespectrales permiten distinguir perdida de masa forestal de otros cambios, y el modelo puede responder preguntas especificas sobre si desaparecio vegetacion y que la sustituyo.
- Analisis de expansion agricola: preguntas con opciones multiples (`choose`) permiten clasificar cambios de uso del suelo (por ejemplo, de arbolado a suelo desnudo o a cultivo) con un formato de salida controlado.
- Integracion en pipelines de teledeteccion: el modelo se puede cargar en transformers con `trust_remote_code=True` y cuantizar a 4-bit con bitsandbytes, lo que permite desplegarlo en GPUs de 7-8 GB para procesar lotes de pares de imagenes en un servidor de analisis.
- Asistencia a analistas de imagen por satelite: un analista puede formular preguntas en lenguaje natural sobre un par de imagenes y obtener respuestas justificadas con evidencia, reduciendo el tiempo de inspeccion manual.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona el benchmark VeriCQA como benchmark asociado al modelo, pero no incluye tablas de resultados ni comparativas cuantitativas con otros modelos. Tampoco se han encontrado cifras de MMLU, HumanEval, GSM8K ni de metricas especificas de change detection o change captioning en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 17 GB, segun la propia model card.
- VRAM estimada en 4-bit NF4 con doble cuantizacion (bitsandbytes): aproximadamente 7 GB, configuracion usada en el paper.
- GPU recomendadas: cualquier GPU con 17 GB o mas para precision completa (A100 40/80 GB, H100, RTX 4090 24 GB, L40S). Para la version 4-bit, GPUs de 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080).
- Cabe en GPU de consumo: si, tanto en precision completa en una RTX 4090 (24 GB) como en 4-bit en GPUs de gama media con 8 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; cuantizacion con bitsandbytes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias de software: transformers >= 5.14, torch, accelerate, scipy, pillow, rasterio y bitsandbytes (para 4-bit).
- Tamano del repositorio en el Hub: 17,0 GB.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de EVIDENT-8B ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, se pueden senalar tres alternativas de la misma categoria (modelos de vision-lenguaje aplicados a teledeteccion):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EVIDENT-8B | 8.353 M | No disponible (heredado de Qwen3-8B) | Mixta (Apache-2.0 / MIT / CC BY 4.0) | Hugging Face Hub |
| Qwen3-8B | 8.000 M aprox. | No disponible en la informacion | Apache-2.0 | Hugging Face Hub |
| Panopticon | No disponible en la informacion | No disponible | MIT en Hub / CC BY 4.0 en GitHub | Hugging Face Hub |
| Modelos VLM genericos (sin especializacion en teledeteccion) | Variable | Variable | Variable | Hugging Face Hub |

La comparativa con alternativas especificas de change captioning o change VQA en teledeteccion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con change captions, sin pares pregunta-respuesta: el comportamiento en dominios de preguntas muy alejados de los datasets de entrenamiento puede degradarse.
- Idiomas soportados: solo ingles. No hay soporte documentado de castellano ni de otros idiomas.
- Restriccion de entrada multiespectral: las imagenes de seis bandas deben contener las bandas 1 a 5 y 7 de Landsat-7 ETM+ en ese orden exacto; no se documenta soporte para otras misiones (Sentinel-2, Landsat-8/9, etc.).
- Licencia mixta (evident-mixed-terms): el uso comercial esta condicionado por los terminos de cada componente (Apache-2.0 para Qwen3-8B y el codigo EVIDENT, MIT/CC BY 4.0 para Panopticon). Es necesario revisar el fichero LICENSE antes de un uso comercial.
- Requiere `trust_remote_code=True` y `custom_code`, lo que implica ejecutar codigo del autor del modelo; conviene auditar el codigo antes de desplegarlo en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar descripciones de cambios inexistentes o responder de forma incorrecta a preguntas sobre imagenes ambiguas. No se documentan mecanismos de calibracion de confianza.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el entrenamiento con datasets de change captioning (SECOND-CC, LEVIR-CC, WHU-CDC, Dubai-CC) puede introducir sesgos geograficos y de tipo de escena.
- Contexto y latencia: no se dispone de datos publicados sobre longitud efectiva de contexto en la practica ni sobre latencia y throughput.
- Modelo con muy pocas descargas (52) y cero likes en el Hub en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrvBse/EVIDENT-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Codificador Panopticon (Hub): https://huggingface.co/lewaldm/panopticon
- Codigo Panopticon (GitHub): https://github.com/Panopticon-FM/panopticon
- Dataset VeriCQA: https://huggingface.co/datasets/YOUR_ORG/vericqa-bundled
- Dataset SECOND-CC: https://doi.org/10.5281/zenodo.16937571
- Dataset LEVIR-CC: https://huggingface.co/datasets/lcybuaa/LEVIR-CC
- Dataset WHU-CDC: https://huggingface.co/datasets/hygge10111/RS-CDC
- Dataset Dubai-CC: https://disi.unitn.it/~melgani/datasets.html
- all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Paper (enlace marcado como PROJECT_PAGE_URL en la model card, sin URL resuelta): no disponible
