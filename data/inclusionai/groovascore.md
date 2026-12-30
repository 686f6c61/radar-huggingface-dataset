# inclusionAI/GroovaScore

## Resumen

GroovaScore es un sistema de evaluación estética de música desarrollado por inclusionAI (Ant Group) que predice cómo valorarían los oyentes la calidad estética de una grabación musical. Se publica como cuatro checkpoints de PyTorch en formato safetensors, diferenciados por el origen de la música (creada por humanos o generada por IA) y por la forma de la pieza (con voz o instrumental). Cada modelo devuelve puntuaciones continuas de 1 a 5 por dimensión: melodía, arreglo, mezcla y valoración global, añadiendo la dimensión de canto en las pistas vocales.

El paquete se acompaña de un benchmark de seis dimensiones (el componente de letra se evalúa por separado, con un prompt de texto; los checkpoints de audio no puntúan la letra) y de un toolkit de evaluación en Python. La extracción de características de audio delega en el modelo externo OpenMuQ/MuQ-large-msd-iter. El repositorio ocupa aproximadamente 0,4 GB y se distribuye bajo una licencia académica que prohíbe el uso comercial.

Es relevante ahora porque cubre de forma explícita tanto música humana como música generada por IA, algo poco común en modelos de regresión estética de audio, y porque proporciona una referencia pública con paper, código y pesos para evaluar sistemas de generación musical en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de regresión sobre características de audio extraídas con MuQ-large-msd-iter; arquitectura definida en `configs/model.yaml` del repositorio GitHub (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no es MoE |
| Longitud de contexto | no aplica (entrada de audio; duración máxima por pista no disponible) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos originales en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponibles (modelo de audio; no se especifican idiomas de letra) |
| Licencia | GroovaScore Academic Research License (uso no comercial, solo investigación académica) |
| Formato de pesos | safetensors (cuatro checkpoints: `human_vocal.safetensors`, `human_instrument.safetensors`, `ai_vocal.safetensors`, `ai_instrument.safetensors`) |

## Arquitectura y entrenamiento

GroovaScore no es un modelo generativo: es un evaluador basado en regresión sobre representaciones de audio. El pipeline toma un fichero `.wav`, `.mp3` o `.flac`, extrae características con OpenMuQ/MuQ-large-msd-iter y las pasa por un cabezal de regresión que emite una puntuación continua entre 1 y 5 por cada dimensión estética. La selección del checkpoint es manual y depende de dos parámetros: origen (`human` o `ai`) y forma (`vocal` o `instrument`). El evaluador no detecta automáticamente si una pista es generada por IA.

El repositorio incluye cuatro modelos separados: vocal humana (dimensiones melodía, arreglo, canto, mezcla y global) e instrumental humana (melodía, arreglo, mezcla y global), y sus equivalentes para música generada por IA. No se detallan en la información disponible el número de tokens ni la composición del conjunto de entrenamiento, ni si hubo fases de ajuste fino con datos de preferencia humana. La dimensión de letra se evalúa fuera de los checkpoints de audio, mediante un prompt de texto descrito en el apéndice C del paper.

## Capacidades

- Regresión de calidad estética de audio musical en escala continua de 1 a 5.
- Puntuación multidimensional: melodía, arreglo, mezcla y valoración global en música instrumental; melodía, arreglo, canto, mezcla y global en música vocal.
- Cuatro cabezales especializados que cubren música creada por humanos y música generada por IA, en versión vocal e instrumental.
- Procesamiento por lotes: acepta un archivo individual, un directorio o una lista de rutas en fichero de texto.
- Generación de resúmenes agregados: `result_vocal_average.json` y `result_ins_average.json` con medias por dimensión.
- Soporte de formatos `.wav`, `.mp3` y `.flac`.
- Evaluación de letras fuera del checkpoint de audio, mediante prompt de texto del apéndice C del paper.
- No soporta tool calling, ni agentes, ni generación de texto, ni visión, ni audio generativo.

## Casos de uso

- Evaluación comparativa de sistemas de generación musical en investigación académica: dado un conjunto de pistas generadas por distintos modelos, se pasan por el checkpoint `ai_vocal` o `ai_instrument` con el parámetro `-s ai` para obtener puntuaciones por dimensión y comparar sistemas con una métrica objetiva y reproducible.
- Estudio de la brecha humano-IA en calidad percibida: usando en paralelo los checkpoints `human_*` y `ai_*` sobre el mismo corpus se pueden medir diferencias sistemáticas en melodía, arreglo o mezcla, que es precisamente lo que impulsa el benchmark GroovaScore.
- Selección de candidatos en pipelines de producción musical experimental (ámbito no comercial): filtrado rápido de decenas de tomas vocales o instrumentales con `-f vocal` o `-f instrument`, priorizando las mejor puntuadas en mezcla y global para revisión humana posterior.
- Análisis de componentes de una mezcla: la separación entre melodía, arreglo y mezcla permite identificar qué dimensión concreta penaliza una pista, útil para diagnóstico en investigación de ingeniería de mezcla o de modelos de generación.
- Auditoría de datos de entrenamiento: puntuar un corpus de canciones humanas con el checkpoint `-s human` para caracterizar la distribución de calidad del dataset y filtrar subconjuntos de baja puntuación antes de usarlo en otros entrenamientos.
- Reproducción de resultados del benchmark: el repositorio GitHub incluye prompts de test y el paper describe seis dimensiones, lo que permite reproducir la evaluación descrita en el artículo sobre los mismos conjuntos.
- Estudios de percepción musical en ciencias cognitivas o musicología computacional: obtener regresiones continuas por dimensión para correlacionarlas con juicios de oyentes humanos en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado (arXiv:2612.11348) describe el benchmark GroovaScore de seis dimensiones, pero la model card no incluye cifras de rendimiento ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repositorio completo ocupa 0,4 GB, por lo que los pesos de los cuatro checkpoints caben holgadamente en GPU de consumo una vez cargado también el extractor de características MuQ-large-msd-iter, cuyo tamaño completo no se detalla.
- GPU recomendadas: cualquiera con soporte PyTorch; no se publican recomendaciones específicas (A100, H100, RTX 4090 u otras).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo con varios GB de VRAM, dado el tamaño del repo, aunque no se documenta el requisito exacto.
- Opciones de despliegue: el toolkit oficial Python (`eval.py`) con PyTorch y `safetensors`, instalando dependencias vía `requirements.txt` (incluye `huggingface_hub`, `safetensors`, `einops`, `tqdm`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de regresión de audio.
- Latencia y throughput estimados: no disponibles.
- Nota operativa: la primera ejecución descarga MuQ-large-msd-iter, lo que requiere acceso a internet o caché local previa.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de evaluación estética de música con esta misma estructura de checkpoints por origen y forma; no disponible.

## Limitaciones y advertencias

- Licencia restringida: la GroovaScore Academic Research License solo permite investigación académica no comercial; el uso comercial y el despliegue en producción están prohibidos expresamente.
- Riesgo de alucinación: al ser un modelo de regresión, no genera texto, pero sus puntuaciones son predicciones aproximadas sin calibración documentada en la información disponible.
- El evaluador no detecta automáticamente si una pista es humana o generada por IA: el usuario debe seleccionar el checkpoint correcto con `-s human` o `-s ai`; una elección errónea sesga el resultado.
- Los checkpoints de audio no puntúan la letra; la evaluación lírica requiere el prompt de texto separado del apéndice C del paper.
- La redistribución exige conservar el aviso de copyright y una copia completa de la licencia; los componentes de terceros, incluido MuQ, mantienen sus propias licencias.
- Para evaluación por lotes, los nombres de archivo deben ser únicos incluso sin extensión, porque los resultados se indexan por nombre sin extensión.
- Cada ejecución sobrescribe `result_groovascore.json` y añade una entrada nueva a los ficheros de medias, lo que puede acumular registros si no se gestiona el directorio de salida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma o de duración de audio: no documentadas en la información disponible.

## Enlaces

- [`inclusionAI/GroovaScore` en Hugging Face](https://huggingface.co/inclusionAI/GroovaScore)
- [Ficheros del modelo](https://huggingface.co/inclusionAI/GroovaScore/tree/main)
- [Licencia](https://huggingface.co/inclusionAI/GroovaScore/blob/main/LICENSE.txt)
- [Paper en arXiv (2612.11348)](https://arxiv.org/abs/2612.11348)
- [Código y prompts de test en GitHub](https://github.com/inclusionAI/GroovaScore)
- [Apéndice C del paper (evaluación de letras)](https://arxiv.org/pdf/2612.11348v2#page=19)
- [Extractor de características MuQ-large-msd-iter](https://huggingface.co/OpenMuQ/MuQ-large-msd-iter)
