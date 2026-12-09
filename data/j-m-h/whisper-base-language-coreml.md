# j-m-h/whisper-base-language-coreml

## Resumen

Whisper base language coreml es una conversion a Core ML del modelo Whisper base de OpenAI, recortado especificamente para la deteccion de idioma hablado. En lugar de transcribir audio, el modelo recibe el log-mel spectrogram de una ventana de audio y devuelve las log-probabilidades de los 99 tokens de idioma que Whisper soporta. Lo desarrolla el usuario j-m-h como componente del proyecto Rigo, una aplicacion de macOS para transcribir entrevistas que necesita decidir que modelo de reconocimiento de voz usar antes de transcribir.

Tecnicamente, el repositorio contiene dos artefactos: un modelo de extraccion de caracteristicas (whisper-base-features) que convierte 30 segundos de audio a 16 kHz mono en el espectrograma log-mel de 80x3000 canales, y un modelo de clasificacion de idioma (whisper-base-language) que toma ese espectrograma y emite 99 log-probabilidades. El segundo se ejecuta en el Neural Engine de Apple en fp16 con pesos cuantizados a 8 bits mediante paletas k-means, reduciendo el tamano de 80 MB a 42 MB.

Su relevancia es practica: demuestra que es posible extraer una tarea concreta de un modelo grande y desplegarla de forma eficiente en hardware de Apple, con una latencia de 33 ms por ventana en un M3 frente a 185 ms en CPU con PyTorch fp32, manteniendo la misma precision (99,3 % en FLEURS). Es un ejemplo de destilacion funcional orientada a producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), recortado a un paso de decoder tras el token de inicio de transcripcion |
| Parametros totales | no disponible (derivado de Whisper base; el repo solo publica tamanos de pesos: 0,7 MB features + 42 MB language) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (480.000 muestras a 16 kHz), espectrograma de 80x3000 |
| Tipos de cuantizacion | fp32 para el extractor de caracteristicas; fp16 con pesos en paletas de 8 bits (k-means, 256 valores fp16 por tensor) para el clasificador |
| Idiomas soportados | 99 idiomas de Whisper (codigos en los metadatos del modelo) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlmodelc compilado; weights/weight.bin, model.mil) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base` (commit e37978b90ca9030d5170a5c07aadb050351a65bb) y no se reentrena: se recorta la funcionalidad. Se conserva el encoder de Whisper y un unico paso de decoder despues del token de inicio de transcripcion, restringido a los 99 tokens de idioma. La salida son las log-probabilidades de esos 99 tokens, lo que equivale a la distribucion de idioma que Whisper calcula internamente al inicio de una transcripcion.

La innovacion tecnica esta en la separacion en dos modelos. El extractor de caracteristicas se mantiene en fp32 porque en fp16 sobre el Neural Engine el espectrograma derivaba (error medio 0,06, maximo 0,84), suficiente para degradar una ventana en aleman de 0,89 a 0,39 de confianza. En fp32 coincide con el extractor de referencia hasta 2e-5. El clasificador usa pesos en paletas de 8 bits (k-means, una tabla de 256 valores fp16 por tensor), lo que reduce el modelo de 80 MB a 42 MB. Los programas ML estan compilados para macOS 15 o posterior y la conversion usa torch 2.7.0 y coremltools 9.0.

## Capacidades

- Identificacion de idioma hablado entre 99 idiomas a partir de audio de hasta 30 segundos.
- Extraccion del espectrograma log-mel compatible con `WhisperFeatureExtractor` (80 canales, 3000 frames).
- Salida de log-probabilidades calibradas, utiles para promediar sobre multiples ventanas de una grabacion.
- Ejecucion en el Neural Engine de Apple con latencia reducida.
- No realiza transcripcion, traduccion ni ninguna otra tarea de Whisper.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No procesa texto ni vision; solo audio como entrada.

## Casos de uso

- Enrutamiento de modelos de reconocimiento de voz: antes de transcribir una grabacion, el modelo detecta el idioma y la aplicacion selecciona el modelo de ASR adecuado, como hace Rigo con entrevistas en aleman e ingles.
- Clasificacion de archivos de audio en pipelines de ingestion: etiquetar automaticamente un lote de grabaciones por idioma para organizar un corpus o dirigirlas a colas de procesamiento distintas.
- Aplicaciones de escritorio en macOS con requisitos de privacidad: al ejecutarse en el Neural Engine localmente, permite detectar el idioma sin enviar audio a la nube.
- Preprocesado en sistemas de subtitulado: determinar el idioma de cada segmento de una grabacion multicanal antes de invocar el transcriptor correspondiente.
- Filtrado de contenido en plataformas de audio: identificar el idioma de clips subidos por usuarios para aplicar politicas o moderacion por region linguistica.
- Investigacion en linguistica computacional: obtener la distribucion de probabilidad sobre 99 idiomas para estudiar confusiones entre lenguas cercanas (por ejemplo, eslovaco y checo) en condiciones controladas.
- Benchmarking de hardware: medir el rendimiento del Neural Engine en tareas de clasificacion de audio con un modelo de referencia compacto y reproducible.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre 2.422 ventanas de 10 s rellenadas a 30 s:

| Metrica | Whisper base PyTorch fp32 | Esta conversion |
|---|---|---|
| Precision FLEURS (14 idiomas de Cohere Transcribe 2) | 99,3 % | 99,3 % |
| FLEURS aleman (aciertos) | 200 / 200 | 200 / 200 |
| Grabaciones erroneas (79 grabaciones, 8 ventanas cada una) | 0 | 0 |
| Latencia por ventana (M3) | 185 ms (CPU) | 33 ms (Neural Engine) |

Frente a la referencia en fp32, sobre hasta ocho ventanas de grabaciones alemanas y 15 clips sintetizados en 15 idiomas, la probabilidad del idioma mas probable difiere como maximo en 0,029. Un clip en eslovaco que en la referencia estaba a 0,48 eslovaco y 0,48 checo pasa a checo en la conversion.

## Requisitos de hardware

- Ejecucion en Apple Silicon con Neural Engine (probado en M3); el clasificador esta pensado para el Neural Engine en fp16.
- El extractor de caracteristicas corre en CPU en fp32 y ocupa 0,7 MB.
- El clasificador ocupa 42 MB con pesos en paletas de 8 bits.
- Requiere macOS 15 o posterior para los programas ML compilados.
- No esta pensado para GPU NVIDIA ni para despliegue con vLLM, llama.cpp, Ollama o TGI; la unica via de ejecucion es Core ML.
- Latencia medida: 33 ms por ventana de 30 s en el Neural Engine de un M3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper base language coreml) | no disponible (42 MB en 8 bits) | 30 s de audio | Identificacion de idioma (99 idiomas) | MIT | Core ML, macOS 15+ |
| openai/whisper-base | 74 M | 30 s de audio | Transcripcion, traduccion e identificacion de idioma | MIT | PyTorch, transformers |
| Whisper large-v3 | 1.550 M | 30 s de audio | Transcripcion multilingue | MIT | PyTorch, multiples runtimes |

La comparativa con otros detectores de idioma especificos (por ejemplo, modelos de la familia VoxLingua107) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta idioma; no transcribe ni traduce. No debe usarse como sustituto de un modelo ASR.
- La ventana de entrada es fija de 30 s; audios mas largos requieren troceado y agregacion de probabilidades.
- Confusiones documentadas entre lenguas cercanas: un clip en eslovaco pasa de eslovaco a checo respecto a la referencia.
- La separacion en dos modelos es obligatoria: usar el extractor en fp16 sobre el Neural Engine degrada la deteccion de forma significativa.
- Dependencia de plataforma: requiere macOS 15 o posterior y hardware Apple con Neural Engine; no hay soporte para otras plataformas.
- El repositorio tiene 0 descargas y 0 likes, y no se han publicado evaluaciones independientes; la validacion procede unicamente del autor.
- La licencia MIT permite uso comercial, pero se hereda de OpenAI Whisper; conviene revisar las condiciones del modelo base.
- Riesgo de sesgo hacia los idiomas mejor representados en los datos de entrenamiento de Whisper; no se han publicado analisis de sesgo especificos para esta conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j-m-h/whisper-base-language-coreml
- Modelo base: https://huggingface.co/openai/whisper-base
- Proyecto Rigo: https://github.com/janishahn/rigo
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
