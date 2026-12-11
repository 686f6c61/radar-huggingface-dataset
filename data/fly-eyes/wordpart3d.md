# Fly-Eyes/WordPart3D

## Resumen

WordPart3D es un checkpoint de investigacion para segmentacion de partes en nubes de puntos 3D guiada por lenguaje abierto (open-ended language guidance). Lo desarrolla el autor Fly-Eyes y se presenta como el checkpoint congelado asociado al articulo *WordPart3D: Open-Ended Language Guidance for 3D Part Segmentation*, aceptado en AAAI-27. El modelo resuelve el problema de dividir un objeto 3D (representado como nube de puntos) en sus partes semanticas a partir de descripciones en lenguaje natural, sin depender de un vocabulario cerrado de categorias de partes.

El repositorio contiene un unico fichero de pesos, `epoch_3.pth`, correspondiente a la version v6.49 del articulo y a la epoca 3 de refinamiento. La configuracion de fusion activa es `residual_color_desc_spatial_notype`, lo que sugiere una arquitectura que combina senales de color, descripcion textual y contexto espacial. El checkpoint esta pensado para usarse con el codigo del modelo WordPart3D y con la pila de dependencias de nubes de puntos que emplea el articulo original.

La relevancia del modelo es fundamentalmente academica: proporciona un punto de referencia reproducible (con SHA-256 publicado) para investigacion en segmentacion 3D guiada por lenguaje. No obstante, el repositorio no incluye model card detallada, licencia, idiomas ni codigo de inferencia, y el tamano del repo (0,8 GB) corresponde solo a los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de partes 3D con fusion multimodal color/descripcion/espacial; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch, `epoch_3.pth`) |
| Version | v6.49, epoca de refinamiento 3 |
| Fusion activa | `residual_color_desc_spatial_notype` |
| SHA-256 | `45767ac9fcec834ed9c5f004aa2cb8e6f0c46bff6a5d4e01a6482410b45e1f8e` |
| Tamano del repo | 0,8 GB |
| Tarea | Segmentacion de partes 3D (part-segmentation) guiada por lenguaje |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna en la informacion proporcionada. La unica pista tecnica es el identificador de la fusion activa, `residual_color_desc_spatial_notype`, que indica que el modelo integra de forma residual tres fuentes de senal: informacion de color de la nube de puntos, la descripcion textual (lenguaje abierto) y contexto espacial, sin emplear un tipo de parte predefinido (de ahi `notype`). Esto es coherente con un paradigma de segmentacion open-vocabulary donde las partes no se limitan a un conjunto fijo de clases.

Tampoco se especifican el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco probables en una tarea de segmentacion 3D). El checkpoint corresponde a la epoca 3 de refinamiento de la version v6.49 del articulo, lo que sugiere un proceso de entrenamiento por etapas con una fase final de refinamiento. Cualquier innovacion adicional (por ejemplo, mecanismos de atencion cruzada entre texto y puntos) no esta documentada en la informacion disponible.

## Capacidades

- Segmentacion de partes en nubes de puntos 3D guiada por descripciones en lenguaje natural (open-ended).
- Fusion multimodal de color, descripcion textual y contexto espacial.
- Asignacion de partes sin depender de un vocabulario cerrado de tipos de parte (`notype`).
- Procesamiento de nubes de puntos como entrada principal (dependencia de la pila de point-cloud del articulo).
- Capacidad multilingue: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible (no es una capacidad propia de este tipo de modelo).
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision 2D, audio: no disponible.

## Casos de uso

- Investigacion en segmentacion 3D open-vocabulary: usar el checkpoint como referencia reproducible (SHA-256 publicado) para comparar metodos de segmentacion de partes guiada por lenguaje en benchmarks academicos.
- Reproduccion de resultados del articulo AAAI-27: cargar `epoch_3.pth` con el codigo de WordPart3D y la pila de dependencias de nubes de puntos para replicar las cifras del paper.
- Anotacion asistida de activos 3D: dada una descripcion textual de las partes de un objeto (por ejemplo, "asiento", "respaldo", "patas"), generar una segmentacion inicial que acelere el etiquetado manual en pipelines de datos 3D.
- Prototipado en robotica de manipulacion: segmentar partes de objetos escaneados para identificar regiones de agarre descritas en lenguaje natural, integrandolo en un modulo de percepcion 3D.
- Analisis de escaneos de patrimonio o ingenieria: dividir mallas o nubes de puntos en partes semanticas descritas por el usuario para catalogacion o inspeccion.
- Educacion y demostraciones: ilustrar tecnicas de fusion texto-punto en cursos de vision 3D y aprendizaje multimodal, usando el checkpoint como ejemplo funcional.
- Base para fine-tuning: partir de este checkpoint congelado para adaptar la segmentacion guiada por lenguaje a dominios especificos (por ejemplo, componentes mecanicos) cuando se disponga del codigo del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo de pesos ocupa 0,8 GB, por lo que la inferencia en precision completa podria caber en GPUs consumer, pero depende de la arquitectura y del tamano de las nubes de puntos de entrada.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, es plausible su ejecucion en GPUs consumer (por ejemplo, RTX 3060/4090), aunque no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, segun el tamano de pesos, pero no confirmado.
- Opciones de despliegue: requiere el codigo del modelo WordPart3D y la pila de dependencias de point-cloud del articulo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de segmentacion 3D guiada por lenguaje.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se indica licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier uso en produccion.
- Modelo de investigacion congelado: es un checkpoint de paper (epoca 3 de refinamiento), no un modelo mantenido ni optimizado para produccion.
- Dependencia del codigo y la pila de point-cloud del articulo: sin ese codigo, los pesos `.pth` no son directamente utilizables.
- Precaucion del propio autor: la precision depende de las senales semanticas disponibles y de la calidad del parser para descripciones en bruto, por lo que descripciones ambiguas o pobres degradaran la segmentacion.
- Sin documentacion de sesgos, idiomas ni robustez: no se puede evaluar el comportamiento multilingue ni la equidad del modelo.
- Riesgo de error en objetos fuera de distribucion: al ser un modelo open-ended, puede producir segmentaciones incorrectas o inconsistentes en geometrias o categorias no vistas durante el entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- No apto para tareas de generacion de texto, codigo o agentes: es un modelo de segmentacion 3D, no un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Fly-Eyes/WordPart3D
- Articulo de referencia: *WordPart3D: Open-Ended Language Guidance for 3D Part Segmentation* (AAAI-27); no se proporciona URL en la informacion disponible.
- Codigo del modelo y pila de dependencias de point-cloud: no disponible en la informacion proporcionada.
