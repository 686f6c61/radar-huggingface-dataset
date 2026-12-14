# cagataydev/qwen3-asr-0.6b-mlx-8bit

## Resumen

Qwen3-ASR-0.6B en formato MLX con cuantización de 8 bits es una conversión del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B desarrollado por Qwen (Alibaba). Esta versión, publicada por el usuario cagataydev, adapta los pesos originales al framework MLX de Apple para permitir la inferencia en hardware de la compañía, incluyendo dispositivos iOS. El modelo resuelve la transcripción de audio a texto y está pensado para ejecutarse en entornos con recursos limitados gracias a su reducido tamaño de 0,6 mil millones de parámetros.

La relevancia de esta ficha radica en que combina un modelo ASR compacto con una cuantización de 8 bits que apenas degrada la precisión respecto al original: la tasa de error de palabras (WER) pasa de 13,5% a 13,7% en turco y de 4,0% a 4,2% en inglés. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en aplicaciones comerciales y prototipos sobre macOS e iOS.

No se dispone de información sobre la arquitectura interna, el contexto de audio máximo ni los idiomas soportados más allá de los datos de evaluación en turco e inglés que proporciona la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-0.6B) |
| Parametros totales | 0,6 mil millones (según nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta versión); existe variante de 4 bits publicada por el mismo autor |
| Idiomas soportados | no disponible (evaluado en turco e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3-ASR-0.6B en la documentación proporcionada. Se trata de un modelo de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) con 0,6 mil millones de parámetros, según el nombre del modelo base. Esta versión concreta es una conversión a MLX y una cuantización a 8 bits de los pesos originales; la model card no detalla el proceso de entrenamiento, el volumen de datos de audio utilizado ni si hubo etapas de ajuste fino supervisado o preferencias.

La innovación técnica destacable de esta publicación es la propia conversión a MLX con cuantización de 8 bits, que reduce el peso del repositorio a 1,0 GB y mantiene una degradación mínima de precisión respecto al modelo sin cuantizar. La model card indica que las mediciones se realizaron con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS, con detección automática de idioma y normalización de mayúsculas, puntuación y números.

## Capacidades

- Transcripción de voz a texto (speech-to-text) sobre audio en formato WAV, según el ejemplo de uso de la model card.
- Detección automática de idioma: la evaluación se realizó con el idioma detectado por el propio modelo.
- Ejecución en Apple MLX, orientada a macOS e iOS según las etiquetas del repositorio.
- Integración con la librería mlx-audio mediante la función `load` y el método `generate`.
- Soporte de cuantización de 8 bits para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de notas de voz en aplicaciones iOS: el modelo puede cargarse con mlx-audio en un dispositivo Apple y convertir grabaciones de audio a texto sin depender de la nube, gracias a su tamaño de 0,6B parámetros y su cuantización de 8 bits.
- Subtitulado local de reuniones y entrevistas: permite generar transcripciones en equipos macOS con recursos moderados, usando la detección automática de idioma para contenido en turco o inglés.
- Prototipado rápido de pipelines ASR: la API de mlx-audio (`load` + `generate`) simplifica la integración en scripts de Python para validar ideas antes de escalar a modelos mayores.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo Apple Silicon: el formato MLX aprovecha la GPU unificada del chip para transcribir colecciones de clips sin GPU dedicada.
- Aplicaciones de accesibilidad: dictado y conversión de voz a texto en herramientas de escritorio para macOS, con licencia Apache 2.0 que permite su redistribución.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de 8 bits frente a 4 bits y al modelo original en tareas de ASR, con datos de WER ya publicados en la model card.

## Benchmarks y rendimiento

La model card proporciona la tasa de error de palabras (WER, menor es mejor) medida con mlx-audio 0.6.10 sobre los primeros 100 clips de FLEURS, con idioma detectado por el modelo y normalización de mayúsculas, puntuación y números.

| Version | Turco (WER) | Ingles (WER) |
|---|---|---|
| Original sin cuantizar | 13,5% | 4,0% |
| 8 bits (esta version) | 13,7% | 4,2% |
| 4 bits | 19,8% | 4,9% |

La model card advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,0 GB, lo que da una referencia del espacio en disco necesario para los pesos cuantizados a 8 bits; la VRAM o memoria unificada requerida para inferencia no está documentada.
- Requiere hardware compatible con Apple MLX: chips de la serie M de Apple (M1, M2, M3, M4 y posteriores) en macOS, o dispositivos iOS según las etiquetas del repositorio.
- No está pensado para GPUs NVIDIA (A100, H100, RTX 4090) en su formato actual, ya que los pesos están convertidos a MLX.
- Despliegue mediante la librería mlx-audio (versión 0.6.10 usada en las evaluaciones); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | WER turco | WER ingles | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (original) | 0,6B | no disponible | sin cuantizar | 13,5% | 4,0% | Apache 2.0 |
| qwen3-asr-0.6b-mlx-8bit (este) | 0,6B | MLX safetensors | 8 bits | 13,7% | 4,2% | Apache 2.0 |
| qwen3-asr-0.6b-mlx-4bit | 0,6B | MLX safetensors | 4 bits | 19,8% | 4,9% | Apache 2.0 |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se han publicado métricas de WER para turco e inglés; el resto de idiomas soportados por el modelo base no está documentado.
- La evaluación se realizó sobre audio limpio de lectura (FLEURS), por lo que el rendimiento en audio con ruido, acentos o habla espontánea puede ser inferior.
- Con 100 clips por idioma, las diferencias de un punto porcentual pueden no ser estadísticamente significativas, según advierte la propia model card.
- La cuantización de 8 bits introduce una degradación pequeña pero medible frente al modelo original.
- El formato MLX limita el despliegue a hardware Apple; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales.
- No se documentan sesgos, riesgos de alucinación específicos ni limitaciones de contexto de audio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen3-ASR-0.6B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cagataydev/qwen3-asr-0.6b-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/qwen3-asr-0.6b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
