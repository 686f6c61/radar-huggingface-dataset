# inclusionAI/GroovaScore

## Resumen

GroovaScore es un sistema de evaluacion estetica de musica desarrollado por inclusionAI (Ant Group) que predice como valorarian los oyentes la calidad de una grabacion musical. Se distribuye como cuatro checkpoints de PyTorch (`.safetensors`) que cubren musica creada por humanos y musica generada por IA, con modelos separados para pistas vocales e instrumentales. Cada checkpoint devuelve puntuaciones continuas de 1 a 5 en dimensiones como melodia, arreglo, mezcla, canto y valoracion global.

El modelo resuelve un problema concreto de music information retrieval: disponer de una metrica automatica y reproducible de calidad estetica que permita comparar y filtrar pistas a escala, tanto en catalogos humanos como en pipelines de generacion musical con IA. Es relevante ahora por el auge de los sistemas generativos de audio, que necesitan evaluadores automatizados alineados con la percepcion humana para hacer control de calidad y ranking.

Tecnicamente, el repositorio pesa 0,4 GB en total y el evaluador carga por separado el extractor de caracteristicas de audio `OpenMuQ/MuQ-large-msd-iter` para alimentar los checkpoints de regresion. La informacion disponible no detalla el numero de parametros ni la arquitectura interna de los cabezales de regresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints de PyTorch para regresion de audio; el evaluador usa `OpenMuQ/MuQ-large-msd-iter` como extractor de caracteristicas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos `.safetensors` sin cuantizacion indicada) |
| Idiomas soportados | No disponible (modelo de audio; no se indica soporte de texto) |
| Licencia | GroovaScore Academic Research License (solo investigacion academica no comercial) |
| Formato de pesos | `safetensors` (PyTorch) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna de los cuatro checkpoints (`human_vocal.safetensors`, `human_instrument.safetensors`, `ai_vocal.safetensors`, `ai_instrument.safetensors`). El flujo de inferencia descrito en la model card indica que el evaluador carga primero `OpenMuQ/MuQ-large-msd-iter` para extraer caracteristicas de audio y despues aplica el checkpoint correspondiente, que produce puntuaciones continuas de 1 a 5 por dimension. Se trata, por tanto, de un pipeline de dos etapas: extractor de representaciones musicales mas cabezal de regresion.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. La model card si indica que los checkpoints se entrenaron por separado segun el origen (humano o IA) y la forma musical (vocal o instrumental), y que el evaluador no detecta automaticamente si una pista es generada por IA: el usuario debe seleccionar el checkpoint mediante los argumentos `-s` y `-f`.

## Capacidades

- Prediccion de puntuaciones esteticas continuas de 1 a 5 para musica vocal en cinco dimensiones: Melody, Arrangement, Singing, Mixing y Overall.
- Prediccion de puntuaciones para musica instrumental en cuatro dimensiones: Melody, Arrangement, Mixing y Overall.
- Evaluacion diferenciada de musica creada por humanos y musica generada por IA mediante checkpoints especificos.
- Procesamiento por lotes de archivos de audio en formatos `.wav`, `.mp3` y `.flac`, tanto de pistas individuales como de directorios o listas de rutas.
- Generacion de ficheros de salida JSON con puntuaciones por pista y medias agregadas para vocales e instrumentales.
- No puntua letras: la model card indica que las letras se evaluan por separado en el benchmark GroovaScore de seis dimensiones mediante un prompt textual (Apéndice C del paper).
- No dispone de deteccion automatica del origen (humano o IA) de la pista.
- No se indican capacidades de generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Control de calidad en pipelines de generacion musical con IA: ejecutar el checkpoint `ai_vocal` o `ai_instrument` sobre los candidatos generados y filtrar por puntuacion minima de Overall o Mixing antes de publicar o entregar al usuario.
- Ranking y curación de catalogos musicales: procesar lotes de pistas humanas con `human_vocal` y `human_instrument` para obtener una puntuacion estetica comparable que ayude a ordenar listas de reproduccion o priorizar revisiones editoriales.
- Evaluacion comparativa de sistemas generativos: usar las medias agregadas (`result_vocal_average.json`, `result_ins_average.json`) como metrica objetiva para comparar versiones de un modelo de generacion musical entre si.
- Investigacion en music information retrieval: disponer de un evaluador reproducible y alineado con la percepcion humana para estudios sobre calidad estetica, ablaciones de modelos o analisis de sesgos en la valoracion musical.
- Filtrado previo en plataformas de contenido generado por usuarios: descartar automaticamente pistas con puntuaciones muy bajas en melodia o mezcla antes de la moderacion humana.
- Monitorizacion de regresiones en produccion de audio: integrar el evaluador en un pipeline de CI para detectar caidas de calidad estetica tras cambios en el modelo de generacion o en la cadena de mezcla.
- Analisis de dimensiones concretas: usar las puntuaciones desglosadas (Singing, Mixing, Arrangement) para diagnosticar que aspecto de una pista necesita mejora, por ejemplo en herramientas de asistencia a la produccion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos no incluyen tablas comparativas ni metricas numericas de rendimiento de los checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 0,4 GB, por lo que los cuatro checkpoints en `safetensors` son ligeros; a ello hay que sumar la memoria del extractor `OpenMuQ/MuQ-large-msd-iter`, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles. Por el tamano del repositorio, es previsible que el pipeline quepa en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: el flujo documentado es el script `eval.py` del repositorio de GitHub con PyTorch, `huggingface_hub`, `safetensors`, `einops` y `tqdm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput estimados: no disponibles.
- Nota de red: la primera ejecucion descarga `OpenMuQ/MuQ-large-msd-iter`, por lo que se requiere acceso a internet salvo que ya este en cache.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de evaluacion estetica musical con los que establecer una comparativa cuantitativa. Los datos disponibles no incluyen parametros, contexto ni rendimiento de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroovaScore | No disponible | No disponible | No disponible | Solo investigacion academica no comercial | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la GroovaScore Academic Research License permite exclusivamente investigacion academica no comercial; el uso comercial y el despliegue en produccion estan prohibidos.
- Redistribucion: exige incluir el aviso de copyright y una copia completa de la licencia; los componentes de terceros, incluidos los pesos de MuQ descargados por separado, mantienen sus propias licencias.
- Seleccion manual del checkpoint: el evaluador no detecta si una pista es humana o generada por IA ni si es vocal o instrumental; un checkpoint incorrecto produce puntuaciones no validas.
- Las letras no se evaluan con los checkpoints de audio; requieren una evaluacion textual separada segun el Apéndice C del paper.
- Riesgo de sesgo: no se documentan en la informacion disponible los sesgos del modelo respecto a generos musicales, idiomas, culturas o estilos de produccion.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero las puntuaciones son predicciones regresivas y pueden no correlacionar con la percepcion de un oyente concreto.
- Nombres de archivo: en evaluacion por lotes los nombres deben ser unicos incluso tras eliminar la extension, ya que los resultados se indexan por nombre de archivo sin extension.
- Sobrescritura de resultados: cada ejecucion reemplaza el fichero de puntuaciones por pista y anade una entrada a los ficheros de medias, lo que puede acumular entradas si no se gestiona el directorio de salida.
- Idiomas soportados: no disponible, lo que impide confirmar el comportamiento del modelo con musica vocal en idiomas distintos de los del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/GroovaScore
- Ficheros del modelo: https://huggingface.co/inclusionAI/GroovaScore/tree/main
- Licencia: https://huggingface.co/inclusionAI/GroovaScore/blob/main/LICENSE.txt
- Paper (arXiv): https://arxiv.org/abs/2612.11348
- PDF del paper: https://arxiv.org/pdf/2612.11348v2
- Codigo y prompts de test: https://github.com/inclusionAI/GroovaScore
- Extractor de caracteristicas MuQ: https://huggingface.co/OpenMuQ/MuQ-large-msd-iter
- Checkpoint vocal humano: https://huggingface.co/inclusionAI/GroovaScore/blob/main/human_vocal.safetensors
- Checkpoint instrumental humano: https://huggingface.co/inclusionAI/GroovaScore/blob/main/human_instrument.safetensors
- Checkpoint vocal IA: https://huggingface.co/inclusionAI/GroovaScore/blob/main/ai_vocal.safetensors
- Checkpoint instrumental IA: https://huggingface.co/inclusionAI/GroovaScore/blob/main/ai_instrument.safetensors
