# GenuX-Tech/object-anchor

## Resumen

Object Anchor es un conjunto de adaptadores de control para generación de vídeo con anclaje de instancias, desarrollado por GenuX-Tech. No se trata de un modelo base autónomo, sino de tres checkpoints de adaptadores (surface normals, cajas 3D y mapas semánticos) que se aplican sobre el modelo de vídeo MiniMax H3 para dotarlo de control 3D a nivel de objeto durante la renderización de vídeo a partir de una imagen.

El problema que aborda es el control fino de la geometría y la identidad de instancias concretas en la generación de vídeo: en lugar de depender únicamente de la imagen de entrada y del prompt textual, los adaptadores permiten condicionar la generación con señales geométricas explícitas (normales de superficie, bounding boxes 3D y mapas semánticos), lo que facilita mantener la coherencia de objetos a lo largo de los fotogramas.

El repositorio ocupa 27,5 GB y contiene los pesos en formato safetensors junto con ficheros de configuración de ejecución. La información pública es escasa: no se detallan parámetros, contexto, licencia ni resultados de benchmarks, y el modelo está etiquetado únicamente para inglés. Es relevante ahora por su enfoque *instance-centric* en generación de vídeo, un área donde el control geométrico explícito sigue siendo un reto abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de control sobre el modelo de vídeo MiniMax H3 (arquitectura del modelo base: no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (ema.safetensors) + run_config.json |

## Arquitectura y entrenamiento

Object Anchor se distribuye como tres adaptadores independientes que se acoplan al modelo de vídeo MiniMax H3: uno para normales de superficie, otro para cajas 3D (bounding boxes) y otro para mapas semánticos. Cada adaptador vive en su propio subdirectorio (normal/, bbox/, semantic/) y contiene un checkpoint EMA en safetensors junto con su configuración de ejecución y su model card específica. La arquitectura interna de los adaptadores, el número de parámetros y el mecanismo exacto de inyección de la señal de control no se detallan en la información disponible.

Respecto al entrenamiento, la model card menciona el dataset HyperScene como recurso asociado, pero no se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del propio enfoque de control por instancia. Según la model card, los adaptadores Normal y Semantic superaron las comprobaciones visuales registradas, mientras que BBox se proporciona para evaluación y no está habilitado en la configuración de generación en vivo actual.

## Capacidades

- Generación de vídeo condicionada por imagen (image-to-video) con control geométrico adicional.
- Control mediante normales de superficie para guiar la orientación y el relieve de las superficies.
- Control mediante cajas 3D para delimitar la posición y extensión de instancias (disponible para evaluación, no habilitado en la configuración en vivo).
- Control mediante mapas semánticos para dirigir la composición y la asignación de regiones.
- Anclaje de instancias (*instance-centric*) para mantener la coherencia de objetos concretos a lo largo del vídeo.
- Soporte de idioma limitado al inglés según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Previsualización de animaciones 3D: usar los adaptadores de normales y semánticos para convertir una imagen de referencia en un clip de vídeo con control de la geometría de superficie, útil en estudios que necesitan bocetos animados antes del renderizado final.
- Composición de escenas con objetos múltiples: emplear el adaptador semántico para asignar regiones a cada instancia y mantener su identidad a lo largo de los fotogramas en secuencias publicitarias o de producto.
- Evaluación de control geométrico en investigación: utilizar el adaptador BBox (proporcionado para evaluación) para medir hasta qué punto las cajas 3D condicionan la posición de objetos, comparándolo con los controles de normales y semánticos.
- Prototipado de vídeo para videojuegos: generar clips de referencia a partir de una imagen y una señal de control para validar la dirección de arte antes de la producción.
- Docencia y divulgación: demostrar en un espacio de Hugging Face cómo distintas señales de control (normales, semántica, cajas) afectan a la generación de vídeo, usando el demo público.
- Investigación en coherencia temporal: estudiar la estabilidad de instancias a lo largo de fotogramas bajo distintos tipos de control, aprovechando que los tres adaptadores comparten base (MiniMax H3) y permiten comparaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 27,5 GB, pero al descargar solo un tipo de control el peso es menor; aun así, la inferencia requiere cargar además el modelo base MiniMax H3, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible. Por el tamaño del modelo base de vídeo, es previsible que requiera GPU de centro de datos (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y de la cuantización, que no se documenta.
- Opciones de despliegue: el demo público está alojado en Hugging Face Spaces; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM y no necesariamente aplicables a vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Control | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Object Anchor (GenuX-Tech) | Adaptadores sobre MiniMax H3 | Normales, cajas 3D, semántica | no disponible | no disponible | Hugging Face (repo público) |
| Alternativas de control para vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (adaptadores de control para generación de vídeo). Los datos de parámetros, contexto y rendimiento del modelo base y de los adaptadores no están publicados.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base MiniMax H3, cuyos requisitos y licencia deben verificarse por separado.
- El adaptador BBox no está habilitado en la configuración de generación en vivo; se ofrece solo para evaluación.
- Idiomas: únicamente inglés según las etiquetas del repositorio.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Sesgos conocidos: no documentados; al ser un modelo generativo de vídeo, es previsible que herede sesgos del dataset HyperScene y del modelo base, pero no hay evidencia publicada.
- Riesgo de alucinación visual: no cuantificado; la coherencia de instancias depende de la calidad de las señales de control y del modelo base.
- Documentación muy limitada: sin parámetros, contexto, benchmarks ni detalles de entrenamiento, lo que dificulta la evaluación en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/GenuX-Tech/object-anchor
- Página del proyecto: https://genuxtech.com/research/object-anchor/
- Demo (Space): https://huggingface.co/spaces/GenuX-Tech/object-anchor
- Dataset HyperScene: https://huggingface.co/datasets/GenuX-Tech/hyperscene
- Checkpoint Normal: https://huggingface.co/GenuX-Tech/object-anchor/tree/main/normal
- Checkpoint BBox: https://huggingface.co/GenuX-Tech/object-anchor/tree/main/bbox
- Checkpoint Semantic: https://huggingface.co/GenuX-Tech/object-anchor/tree/main/semantic
