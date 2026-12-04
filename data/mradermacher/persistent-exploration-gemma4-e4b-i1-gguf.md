# mradermacher/Persistent-Exploration-Gemma4-E4B-i1-GGUF

## Resumen

Persistent-Exploration-Gemma4-E4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Persistent-Exploration-Gemma4-E4B, desarrollado por el usuario gsarch y empaquetado por mradermacher. Se trata de un modelo multimodal orientado a la busqueda visual y el razonamiento visual, entrenado mediante aprendizaje por refuerzo (reinforcement learning) sobre una base Gemma 4 E4B. Su proposito principal es la exploracion persistente en tareas de busqueda visual, donde el modelo debe razonar de forma iterativa sobre imagenes y emplear herramientas (tool use) para localizar objetivos.

El modelo combina capacidades de vision con razonamiento multi-paso y uso de herramientas, lo que lo situa en la categoria de modelos visuales agenticos. Con aproximadamente 8.190 millones de parametros en el modelo base, esta pensado para escenarios donde se requiere inspeccionar imagenes de forma sistematica y razonada, mas alla de una simple clasificacion o descripcion.

Esta version concreta es una cuantizacion imatrix (i1) que ofrece un abanico de niveles de compresion desde Q2_K (3,3 GB) hasta Q6_K (6,9 GB), lo que permite desplegar el modelo en hardware de consumo. Es relevante para desarrolladores que necesitan ejecutar localmente un modelo visual de razonamiento sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B, con capacidades de vision) |
| Parametros totales | 8.189.157.930 (~8,19 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); estaticas en repositorio aparte |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Persistent-Exploration-Gemma4-E4B se construye sobre Gemma 4 E4B, un transformer multimodal con capacidad de procesamiento de imagenes. El entrenamiento se realizo mediante aprendizaje por refuerzo (reinforcement learning) utilizando el dataset gsarch/Persistent-Exploration-RL-Data, orientado especificamente a tareas de exploracion persistente y busqueda visual. La model card del cuantizador no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion principal reside en el enfoque de "exploracion persistente": el modelo aprende a razonar de forma iterativa sobre una imagen, empleando herramientas (tool use) para inspeccionar regiones, hacer zoom o buscar elementos concretos antes de emitir una respuesta. Esta version i1 aplica cuantizacion imatrix (importance matrix), que preserva mejor la calidad que la cuantizacion estatica en niveles de compresion bajos. Los archivos mmproj (necesarios para el procesamiento de vision) se distribuyen en el repositorio estatico separado.

## Capacidades

- Razonamiento visual multi-paso: inspeccion iterativa de imagenes para localizar objetivos o responder preguntas complejas sobre el contenido visual.
- Busqueda visual persistente: capacidad de explorar una imagen de forma sistematica en lugar de una unica pasada.
- Uso de herramientas (tool use / function calling): el modelo puede invocar herramientas durante el razonamiento, segun los tags de la model card.
- Generacion de texto conversacional (tag "conversational").
- Capacidades multimodales: procesamiento de imagenes y texto combinados.
- Razonamiento reforzado mediante RL, orientado a tareas de exploracion.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Idioma: principalmente ingles.

## Casos de uso

- Inspeccion de imagenes medicas o tecnicas: el modelo puede explorar sistematicamente una radiografia o fotografia de componentes para localizar anomalias, razonando por regiones en lugar de dar una respuesta global inmediata.
- Automatizacion de control de calidad visual: en lineas de produccion, analizar imagenes de productos y localizar defectos mediante exploracion iterativa, integrable en pipelines con llama.cpp.
- Asistentes de busqueda visual para comercio electronico: localizar un producto concreto dentro de una imagen de catalogo o escena, usando tool calling para refinar la busqueda.
- Analisis de documentos escaneados: explorar documentos con diagramas o figuras para extraer informacion localizada, aprovechando el razonamiento multi-paso.
- Agentes de navegacion visual en entornos simulados: el modelo puede servir como componente de percepcion y razonamiento en agentes que necesitan inspeccionar escenas de forma persistente.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones de 3,3 a 6,9 GB, puede ejecutarse en GPU de consumo para prototipado de aplicaciones de vision sin conexion.
- Investigacion en RL para vision: util como modelo de referencia para experimentar con tecnicas de exploracion persistente y razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB (i1-Q2_K) hasta 6,9 GB (i1-Q6_K) solo para los pesos de texto; hay que sumar el archivo mmproj para vision, disponible en el repositorio estatico.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas con contexto largo; A100/H100 para despliegue en servidor.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs con 8 GB o mas de VRAM (Q4_K_M ~5,1 GB).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Persistent-Exploration-Gemma4-E4B (este) | ~8,19 B | no disponible | Vision + RL + busqueda visual | no disponible | GGUF (mradermacher) |
| Gemma 4 E4B (base) | ~8 B | no disponible | Multimodal generalista | Gemma terms (segun modelo base) | safetensors/GGUF |
| Otros modelos visuales de ~8B | no disponible | no disponible | Vision generalista | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; verificar la licencia del modelo base gsarch/Persistent-Exploration-Gemma4-E4B antes de usarlo en produccion.
- Idioma: entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede describir elementos inexistentes en la imagen o razonar de forma incorrecta durante la exploracion.
- Las cuantizaciones bajas (Q2_K, IQ2, Q3) degradan la calidad; para tareas de razonamiento visual se recomienda Q4_K_M o superior.
- Requiere el archivo mmproj del repositorio estatico para el procesamiento de vision; el repositorio i1 no incluye los proyectores multimodales.
- Sin datos publicados de benchmarks, contexto ni composicion del dataset; dificil evaluar su calidad frente a alternativas.
- Modelo de nicho (1953 descargas, 0 likes): menor validacion por parte de la comunidad.
- El entrenamiento con RL sobre un dataset especifico puede sobreajustar al tipo de tareas de exploracion para el que fue disenado.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/mradermacher/Persistent-Exploration-Gemma4-E4B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Persistent-Exploration-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/gsarch/Persistent-Exploration-Gemma4-E4B
- Dataset de entrenamiento: https://huggingface.co/datasets/gsarch/Persistent-Exploration-RL-Data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Persistent-Exploration-Gemma4-E4B-i1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
