# Miserlou2/stem-fission-v1-small-mlx

## Resumen

Stem Fission v1-Small para MLX es una conversión de pesos del modelo Stem Fission `v1-Small` de Meta (originalmente `facebook/stem-fission`), empaquetada como un único fichero safetensors en float16 para su uso con el framework MLX. El modelo realiza separación de fuentes en audio musical (source separation): dada una canción, devuelve cuatro pistas separadas correspondientes a batería, bajo, otros instrumentos y voz.

La conversión está a cargo del usuario Miserlou2 y está pensada para integrarse en BedroomStems, una aplicación que descarga los pesos automáticamente la primera vez que se abre. El pipeline declarado es `audio-to-audio` y el repositorio ocupa aproximadamente 0,9 GB.

Su relevancia radica en que permite ejecutar localmente, sobre hardware Apple Silicon mediante MLX, un modelo de separación de fuentes derivado de la investigacion de Meta. El encoder de audio del modelo original está basado en PupuM2D, una arquitectura de código abierto. Tanto Stem Fission como PupuM2D se distribuyen bajo licencia MIT. No se dispone de información sobre el número de parámetros, el contexto ni los idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (encoder de audio derivado de PupuM2D, tarea audio-to-audio de separación de fuentes) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Pesos en float16 (conversión MLX); no se indican otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de separación de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Un único fichero safetensors en float16 para MLX |

Otros datos del repositorio: tamaño aproximado de 0,9 GB, librería `mlx`, pipeline `audio-to-audio`, 0 descargas y 1 like en el momento de la consulta. El modelo base es `facebook/stem-fission`.

## Arquitectura y entrenamiento

La información disponible es escasa. Se trata de una conversión de los pesos `v1-Small` del modelo Stem Fission de Meta a un único fichero safetensors en float16 compatible con MLX. El modelo original está asociado a una tarea de separación de fuentes musicales que produce cuatro stems: batería, bajo, otros y voz. El encoder de audio del modelo base está derivado del proyecto PupuM2D.

No se dispone de datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o horas de audio empleadas, ni sobre el uso de técnicas de refinamiento como RLHF o DPO, que no son habituales en modelos de audio de esta naturaleza. Tampoco se documenta en la información proporcionada ninguna innovación técnica más allá de la propia conversión a MLX.

## Capacidades

- Separación de fuentes musicales en cuatro stems: drums (batería), bass (bajo), other (otros instrumentos) y vocals (voz).
- Procesamiento de audio de entrada y salida de audio (pipeline `audio-to-audio`).
- Ejecución local en Apple Silicon mediante MLX, aprovechando el ecosistema de aceleración de Apple.
- Integración con la aplicación BedroomStems, que descarga los pesos automáticamente la primera vez que se abre.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Kits de batería y remezclas: separar la pista de batería de una canción para samplearla o remezclarla en un entorno de producción musical, usando los cuatro stems como pistas individuales.
- Extracción de voces para karaoke o a cappella: aislar el stem de voz con el modelo para generar versiones sin voz o para practicar canto.
- Transcripción y análisis musical: obtener el stem de bajo o de otros instrumentos para alimentar herramientas de transcripción de partituras o de detección de acordes.
- Limpieza de grabaciones: eliminar voces o ruido instrumental de una mezcla antes de reutilizar la base instrumental en un anuncio o vídeo.
- Aplicaciones de escritorio para músicos: integrar el modelo en una app local para Apple Silicon (como BedroomStems), evitando enviar audio a servicios en la nube y manteniendo la privacidad de las grabaciones.
- Educación musical: separar los stems de una pieza para que estudiantes analicen cada instrumento por separado.
- Procesamiento por lotes en un Mac: usar MLX para procesar una biblioteca de canciones localmente en lugar de depender de API externas, aprovechando el formato float16 y el tamaño reducido del repositorio (0,9 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,9 GB en disco con pesos en float16, por lo que la memoria necesaria estará en ese orden de magnitud, aunque no se confirma.
- GPU: diseñado para MLX, lo que implica hardware Apple Silicon (chips M1, M2, M3, M4 y posteriores). No se indica soporte para CUDA ni para GPUs NVIDIA.
- Cabe en equipos consumer basados en Apple Silicon; no hay datos sobre GPUs de consumo en otras plataformas.
- Opciones de despliegue: librería MLX (Python) y la aplicación BedroomStems. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican modelos comparables de separación de fuentes con la misma licencia y formato MLX. Se puede mencionar el modelo base original `facebook/stem-fission`, del que esta conversión deriva, pero no se aportan datos cuantitativos para una comparativa.

| Modelo | Relación con este modelo | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|
| facebook/stem-fission | Modelo base original | MIT | No disponible | No disponible |
| Miserlou2/stem-fission-v1-small-mlx | Este modelo | MIT | safetensors float16 (MLX) | Tamaño de repo: 0,9 GB |

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado desde cero por el autor del repositorio; su comportamiento depende del modelo base `facebook/stem-fission`.
- No hay información sobre benchmarks, número de parámetros ni rendimiento medido, por lo que no se puede evaluar objetivamente la calidad de la separación.
- El modelo está orientado a MLX; no hay indicaciones de que funcione fuera de Apple Silicon.
- La ejecución requiere las librerías MLX y conocimientos de Python para integrarlo en un pipeline propio.
- Licencia MIT: permite uso comercial y modificación, pero debe conservarse el aviso de copyright y la licencia; conviene revisar también las licencias de PupuM2D y del modelo base, ambas MIT.
- Al ser un modelo de audio, es independiente del idioma, pero la información proporcionada no detalla su soporte multilingüe.
- No se documentan sesgos específicos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es la calidad de la separación en mezclas complejas, dato no disponible.
- El repositorio tiene 0 descargas, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Miserlou2/stem-fission-v1-small-mlx
- Modelo base: https://huggingface.co/facebook/stem-fission
- Proyecto PupuM2D: https://github.com/sizigi/PupuM2D
- Ficheros de licencia incluidos en el repo: `LICENSE_StemFission` y `LICENSE_PupuM2D` (referenciados en la model card, sin URL directa en la información proporcionada)
