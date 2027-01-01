# johnlexter/Hindsight

## Resumen

Hindsight es una aplicación de escritorio para macOS (Apple Silicon) que permite interrogar en lenguaje natural a una biblioteca de fotos local, sin enviar imágenes a ningún servicio en la nube. El repositorio de Hugging Face `johnlexter/Hindsight` no contiene pesos de un modelo entrenado por el autor, sino el instalador `Hindsight.dmg` (4 GB) junto con los modelos preentrenados de terceros que la aplicación empaqueta y ejecuta en local. El problema que resuelve es la búsqueda semántica y la respuesta a preguntas sobre imágenes personales manteniendo la privacidad: todo el procesamiento ocurre en el Mac del usuario y, tras la instalación, la aplicación no necesita conexión a internet.

Técnicamente, la aplicación combina tres modelos de código abierto con licencias permisivas: SigLIP 2 (Google) como codificador visión-lenguaje para generar embeddings de las fotos, Qwen3.5-4B (Alibaba) como modelo de lenguaje para notas y respuestas, y SFace (OpenCV) para reconocimiento facial. Requiere macOS 14 o superior, un chip Apple Silicon y 12 GB de memoria unificada o más para las funciones de notas y respuestas. La aplicación se publica bajo licencia MIT, mientras que cada modelo interno conserva su licencia Apache 2.0.

Su relevancia radica en que demuestra un patrón de despliegue de IA generativa totalmente local en hardware de consumo: un codificador multimodal de tamaño base para indexación y un LLM de 4B parámetros para razonamiento sobre los resultados recuperados, sin depender de APIs externas ni de telemetría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de modelo propio (el repositorio contiene una aplicación). Componentes: SigLIP 2 (vision-lenguaje, ViT base, patch 16, 224 px), Qwen3.5-4B (transformer decoder-only), SFace (red de reconocimiento facial) |
| Parametros totales | No disponible como suma; componentes conocidos: Qwen3.5-4B con 4.000 millones de parametros, SigLIP 2 base y SFace |
| Parametros activos | No disponible (no se indica que ningun componente sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Aplicacion: MIT. Modelos internos: Apache 2.0 (SigLIP 2, Qwen3.5-4B, SFace) |
| Formato de pesos | No disponible (distribucion mediante instalador `.dmg` de 4 GB con modelos empaquetados en la aplicacion) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: no se han publicado datos de tokens, composicion del dataset, ni procesos de RLHF o DPO asociados a Hindsight. Lo que se distribuye es una aplicación macOS con modelos de terceros ya entrenados y empaquetados. Los componentes declarados son SigLIP 2 (`google/siglip2-base-patch16-224`) para representar imágenes y texto en un mismo espacio de embeddings, Qwen3.5-4B (`Qwen/Qwen3.5-4B`) para generar notas y respuestas en lenguaje natural, y SFace (`opencv/face_recognition_sface`) para reconocimiento facial. La arquitectura de inferencia concreta (por ejemplo, si el LLM se ejecuta cuantizado o mediante un runtime específico en Apple Silicon) no está detallada en la información disponible.

La innovación destacable es de ingeniería de producto más que de investigación: el empaquetado de un pipeline completo de recuperación semántica multimodal y generación aumentada por recuperación (RAG) sobre fotos, ejecutado íntegramente en el dispositivo y sin conexión tras la instalación inicial. La aplicación incluye un archivo `Contents/Resources/LICENSES.txt` con las licencias de todos los componentes.

## Capacidades

- Búsqueda semántica en lenguaje natural sobre una biblioteca de fotos local ("pregunta a tus fotos cualquier cosa", según la model card).
- Generación de notas y respuestas en lenguaje natural sobre el contenido de las imágenes, mediante el modelo Qwen3.5-4B.
- Reconocimiento facial mediante SFace para identificar personas en las fotos.
- Indexación multimodal de imágenes mediante SigLIP 2, que permite relacionar texto e imagen en un espacio común de embeddings.
- Ejecución completamente local: tras la instalación, la aplicación no requiere acceso a internet.
- Soporte de tool calling, agentes multi-paso, modo de razonamiento explícito, vision directa en chat o audio: no disponibles en la información proporcionada para la aplicación.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Busqueda de fotos personales por descripcion: el usuario escribe una consulta como "fotos de la playa del verano pasado" y SigLIP 2 recupera las imágenes cuyo embedding es más cercano al texto, sin subir nada a la red.
- Organizacion y agrupacion de bibliotecas grandes: el indexado con embeddings permite agrupar fotos por similitud visual y por temática, útil para usuarios con decenas de miles de imágenes en el Mac.
- Preguntas y respuestas sobre el contenido de las fotos: Qwen3.5-4B genera notas o respuestas a partir de los resultados recuperados, por ejemplo resúmenes de lo que aparece en un conjunto de imágenes seleccionado.
- Etiquetado de personas con reconocimiento facial: SFace permite asociar caras entre fotografías para agrupar álbumes por persona, siempre con procesamiento local.
- Flujos de trabajo sensibles a la privacidad: al no requerir conexión tras la instalación, encaja en entornos donde no se pueden enviar fotos a servicios externos (documentación personal, prensa, organismos con requisitos de confidencialidad).
- Prototipado de RAG multimodal en local: el repositorio sirve como referencia de cómo combinar un codificador vision-lenguaje con un LLM de 4B para construir un asistente sobre corpus de imágenes en hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requisitos oficiales de la aplicacion: Mac con Apple Silicon y macOS 14 o superior; las funciones de notas y respuestas requieren 12 GB de memoria unificada o mas.
- VRAM estimada por componente: no disponible en la informacion proporcionada.
- GPUs compatibles: solo se indica Apple Silicon (M-series); no se mencionan GPUs NVIDIA, AMD u otras.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 12 GB de memoria unificada, segun los requisitos declarados.
- Opciones de despliegue: la aplicacion se distribuye como `.dmg` para macOS; no se indican opciones alternativas como vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo con parametros y benchmarks propios comparables a otros LLM o modelos multimodales; es una aplicacion de escritorio que integra modelos existentes. Como referencia, los componentes internos son:

| Componente | Funcion | Licencia | Disponibilidad |
|---|---|---|---|
| SigLIP 2 base | Codificador vision-lenguaje | Apache 2.0 | `google/siglip2-base-patch16-224` en Hugging Face |
| Qwen3.5-4B | LLM para notas y respuestas | Apache 2.0 | `Qwen/Qwen3.5-4B` en Hugging Face |
| SFace | Reconocimiento facial | Apache 2.0 | `opencv/face_recognition_sface` en Hugging Face |

## Limitaciones y advertencias

- El repositorio aloja un instalador de aplicacion (`.dmg` de 4 GB), no pesos de un modelo entrenado por el autor; no debe evaluarse como un modelo de IA propio.
- Plataforma exclusiva: solo macOS 14 o superior en Apple Silicon; no hay versiones para Linux, Windows ni Macs con Intel.
- La primera ejecucion requiere intervencion manual del usuario (Ajustes del sistema, Privacidad y seguridad, "Abrir de todos modos") porque la aplicacion no esta firmada ni notarizada por Apple.
- Las funciones de notas y respuestas exigen al menos 12 GB de memoria unificada; en equipos con menos memoria no estan disponibles o pueden degradarse.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad de las respuestas en la documentacion disponible.
- Licencias: la aplicacion es MIT, pero los modelos internos son Apache 2.0; cualquier redistribucion o uso derivado debe respetar ambas condiciones.
- Descargas 0 y likes 0 en Hugging Face en el momento de la consulta: el artefacto no ha sido auditado por la comunidad.
- No se dispone de benchmarks ni de evaluaciones de rendimiento del pipeline conjunto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnlexter/Hindsight
- Descarga directa del instalador (4 GB): https://huggingface.co/johnlexter/Hindsight/resolve/main/Hindsight.dmg?download=true
- Repositorio en GitHub (codigo fuente y documentacion): https://github.com/Craftizz/Hindsight
- SigLIP 2 base: https://huggingface.co/google/siglip2-base-patch16-224
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- SFace (OpenCV): https://huggingface.co/opencv/face_recognition_sface
