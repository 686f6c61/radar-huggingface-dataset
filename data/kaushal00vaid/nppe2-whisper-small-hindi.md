# Kaushal00Vaid/nppe2-whisper-small-hindi

## Resumen

nppe2-whisper-small-hindi es un ajuste fino del modelo de reconocimiento automatico del habla Whisper Small, especializado en transcripcion de hindi con restauracion de disfluencias. Lo desarrolla el usuario de Hugging Face Kaushal00Vaid y parte del checkpoint zindagi-technologies/whisper-small-hindi, que a su vez deriva del Whisper Small original de OpenAI. El modelo resuelve un problema concreto: transcribir audio en hindi donde aparecen pausas, repeticiones, falsos arranques y otros fenomenos de habla espontanea, devolviendo una transcripcion limpia en lugar de reproducir literalmente esas disfluencias.

Se trata de un modelo de 241,7 millones de parametros, con arquitectura transformer encoder-decoder propia de la familia Whisper, publicado en formato safetensors y con licencia Apache 2.0. Su relevancia es practica y acotada: parece haber sido entrenado para una competicion concreta (se menciona un cuaderno de inferencia en Kaggle y un fichero model_meta.json con la estrategia elegida), y su volumen de descargas es bajo (35 descargas y 0 likes en el momento de la consulta).

No hay informacion publica sobre el dataset de entrenamiento, el numero de horas de audio utilizadas, la composicion exacta de los datos ni los resultados de evaluacion. La model card es muy breve y remite a artefactos externos (model_meta.json y el cuaderno de Kaggle) que no forman parte de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,9 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | zindagi-technologies/whisper-small-hindi |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper Small: un transformer encoder-decoder con mecanismo de atencion estandar, disenado para recibir espectrogramas Mel de audio y generar tokens de texto. El modelo original de OpenAI tiene 244 millones de parametros; el recuento exacto de este checkpoint es de 241.734.912 parametros segun los safetensors publicados. Whisper opera sobre ventanas de audio de 30 segundos y utiliza tokens especiales de idioma y de tarea para condicionar la transcripcion.

El ajuste fino se realizo sobre el checkpoint zindagi-technologies/whisper-small-hindi usando, segun la model card, el audio etiquetado de entrenamiento de una competicion. El autor indica que la seleccion del modelo se hizo con una particion de validacion reservada (held-out split) y que la estrategia de inferencia y los ajustes elegidos se documentan en el fichero model_meta.json del repositorio. No se especifica el numero de horas de audio, la procedencia de las etiquetas, si hubo aumentacion de datos, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). Tampoco se detalla el procedimiento de restauracion de disfluencias mas alla del objetivo declarado.

## Capacidades

- Reconocimiento automatico del habla en hindi a partir de audio.
- Restauracion de disfluencias: el modelo esta entrenado para producir transcripciones limpias, eliminando o normalizando pausas, repeticiones y falsos arranques propios del habla espontanea.
- Transcripcion de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audios mas largos mediante el pipeline estandar de Whisper.
- Salida de texto plano con puntuacion basica, segun el comportamiento heredado de Whisper.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta capacidad multilingue: la model card declara unicamente hindi.
- No se documenta vision ni audio mas alla de la propia entrada de voz.

## Casos de uso

- Transcripcion de entrevistas y encuestas en hindi: el modelo resulta adecuado porque su entrenamiento especifico en restauracion de disfluencias evita que las transcripciones reproduzcan titubeos y repeticiones, lo que reduce el trabajo de post-edicion en estudios cualitativos.
- Subtitulado de contenido audiovisual en hindi: se puede integrar en un pipeline que segmenta el audio en ventanas de 30 segundos, transcribe cada una y concatena los resultados con marcas de tiempo.
- Generacion de actas y notas de reuniones: para reuniones en hindi, el modelo produce texto mas legible que un Whisper generico al eliminar muletillas y arranques fallidos, siempre que el audio sea claro y el dominio no sea excesivamente tecnico.
- Preprocesado para sistemas de analisis de sentimiento o mineria de opiniones en hindi: la transcripcion limpia mejora la calidad de las etapas posteriores de NLP al reducir ruido textual.
- Accesibilidad y documentacion clinica: transcripcion de consultas o sesiones grabadas en hindi donde la naturalidad del habla introduce disfluencias frecuentes; requiere revision humana por las implicaciones del dominio.
- Creacion de corpus textual en hindi a partir de archivos de audio: el modelo puede usarse para generar datos de entrenamiento de otros sistemas de NLP, con la advertencia de que la licencia Apache 2.0 permite el uso comercial pero la calidad debe validarse por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), CER ni comparaciones cuantitativas con otros modelos, y remite a un fichero model_meta.json y a un cuaderno de Kaggle que no forman parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp32: aproximadamente 1 GB para los pesos (241,7 millones de parametros), mas el overhead de activaciones y del procesador de audio, que en la practica situa el consumo en torno a 1,5-2,5 GB.
- En fp16 o bf16, los pesos ocupan unos 480 MB; el consumo total estimado se reduce a aproximadamente 1-1,5 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en GPUs de datacenter (A100, H100) donde el modelo quedara infrautilizado.
- Tambien puede ejecutarse en CPU con latencias mayores; para lotes pequenos y audio corto es viable en portatiles modernos.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, vLLM no aplica de forma directa (es un modelo de audio), llama.cpp no soporta Whisper de forma nativa, faster-whisper y whisper.cpp requieren conversion a sus formatos propios, y TGI no esta orientado a ASR.
- Latencia y throughput: no disponibles. Como referencia cualitativa, Whisper Small es un modelo ligero que en GPU moderna transcribe ventanas de 30 segundos en fracciones de segundo, pero no se aportan mediciones para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nppe2-whisper-small-hindi | 241,7 M | ventanas de 30 s | hindi | apache-2.0 | Hugging Face, 35 descargas |
| zindagi-technologies/whisper-small-hindi | no disponible | ventanas de 30 s | hindi | no disponible en la informacion | Hugging Face (modelo base) |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue (99 idiomas) | apache-2.0 | Hugging Face, ampliamente utilizado |
| openai/whisper-large-v3 | 1.550 M | ventanas de 30 s | multilingue (99 idiomas) | apache-2.0 | Hugging Face |

La comparacion con whisper-small y whisper-large-v3 es estructural: este checkpoint es un ajuste fino de la variante small, por lo que hereda sus limitaciones de tamano y su ventana de 30 segundos. Frente al Whisper Small original, la diferencia principal es la especializacion en hindi y en restauracion de disfluencias, aunque no hay metricas publicadas que cuantifiquen la mejora. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce el WER real en hindi y en dominios distintos del conjunto de entrenamiento.
- El modelo esta entrenado para una competicion concreta; su generalizacion a otros corpus, acentos o registros no esta documentada.
- Solo declara soporte de hindi; no debe usarse para otros idiomas.
- La ventana de procesamiento es de 30 segundos por segmento, lo que exige segmentacion y concatenacion para audios largos y puede introducir errores en las fronteras.
- Riesgo de alucinacion inherente a los modelos Whisper: en segmentos con silencio, ruido o habla solapada puede generar texto no presente en el audio.
- La restauracion de disfluencias implica una transformacion del habla original; para usos forenses o de transcripcion literal no es adecuado.
- No se documentan sesgos especificos, pero al derivar de Whisper y entrenarse en un corpus de competicion no descrito, pueden persistir sesgos de acento, genero y registro.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de desplegarlo.
- El fichero model_meta.json, necesario segun la model card para replicar la estrategia de inferencia, no forma parte de la informacion disponible; su contenido debe revisarse en el repositorio.
- El numero de descargas (35) y la ausencia de likes sugieren poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaushal00Vaid/nppe2-whisper-small-hindi
- Modelo base: https://huggingface.co/zindagi-technologies/whisper-small-hindi
- Whisper Small original de OpenAI: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
