# cagataydev/whisper-large-v3-turbo-turkish-mlx-8bit

## Resumen

Whisper large v3 turbo turco en 8 bits para MLX es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) `darkem0/whisper-large-v3-turbo-turkish`, publicada por el usuario cagataydev. Se trata de un ajuste fino sobre la arquitectura Whisper large v3 turbo de OpenAI, especializado exclusivamente en turco y convertido al formato MLX de Apple para su ejecucion eficiente en hardware de la compania (chips de la serie M y dispositivos iOS). El repositorio ocupa 864 MB, lo que refleja la reduccion de precision a 8 bits respecto al modelo original.

El modelo resuelve la transcripcion de voz a texto en turco en entornos locales y con recursos limitados, un escenario relevante para aplicaciones moviles, prototipado rapido en Mac y despliegues en el borde sin depender de servicios en la nube. Al estar cuantizado a 8 bits, mantiene una precision cercana a la del modelo sin cuantizar segun las mediciones del autor, con una tasa de error por palabra del 5,7 % en turco sobre FLEURS, mientras reduce el peso del modelo de forma notable.

La relevancia actual radica en la combinacion de tres factores: un modelo ASR de ultima generacion (Whisper large v3 turbo), un idioma con cobertura limitada en modelos generalistas (turco) y un ecosistema de inferencia local (MLX) que permite ejecutarlo en dispositivos Apple sin GPU dedicada. Es, por tanto, una pieza practica para desarrolladores que necesiten transcripcion turca de calidad en produccion local o en apps iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large v3 turbo (transformer encoder-decoder) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se infiere del tamano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se especifica en la informacion) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante de 4 bits del mismo autor |
| Idiomas soportados | turco (tr); el autor indica que el ingles se acerca al Whisper large v3 turbo original |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper large v3 turbo, un transformer encoder-decoder disenado para reconocimiento automatico del habla, que en su version turbo reduce el numero de capas del decoder frente a large v3 para acelerar la inferencia. Sobre esa base, el autor original (darkem0) realizo un ajuste fino especifico para turco, y cagataydev lo convirtio al formato MLX y lo cuantizo a 8 bits.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste supervisado mas alla del fine-tuning estandar. El autor advierte que la pagina original no especifica que grabaciones se usaron para el entrenamiento, por lo que parte de los clips de prueba en turco podrian haber estado en los datos de entrenamiento, lo que introduce un posible sesgo optimista en las metricas. La innovacion tecnica principal de esta version es la cuantizacion a 8 bits compatible con MLX, que permite ejecucion local en Apple Silicon con una perdida de precision minima segun las mediciones reportadas.

## Capacidades

- Transcripcion de voz a texto en turco con deteccion automatica del idioma.
- Reconocimiento de habla en ingles con calidad cercana al Whisper large v3 turbo original, segun el autor.
- Manejo de audio limpio y de grabaciones mas dificiles (habla espontanea, YouTube, reuniones, entornos con ruido), con degradacion medible en cada caso.
- Ejecucion local en dispositivos Apple mediante la libreria `mlx-audio`, incluido iOS.
- API sencilla de inferencia: carga del modelo y llamada a `generate` sobre un fichero de audio.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en turco: el modelo puede procesar audio de reuniones (con una tasa de error del 9,8 % en MediaSpeech y datos de AMI para ingles) y generar actas o resumenes posteriores mediante un pipeline ASR mas LLM.
- Subtitulado de videos de YouTube en turco: adecuado para contenido hablado de forma espontanea, con un 9,8 % de error por palabra en el conjunto MediaSpeech, suficiente para subtitulos revisables.
- Aplicaciones iOS de dictado: al estar en formato MLX y pesar 864 MB, puede integrarse en apps nativas de Apple para dictado offline sin enviar audio a la nube.
- Prototipado en Mac para investigacion en ASR turco: permite iterar rapidamente sobre un portatil con chip M sin GPU dedicada, gracias a la cuantizacion a 8 bits.
- Transcripcion de notas de voz y audios cortos: con un 7,6 % de error en Common Voice 17, es util para convertir mensajes de voz en texto en aplicaciones de mensajeria.
- Analisis de llamadas de atencion al cliente en turco: permite transcribir conversaciones para su posterior analisis de calidad o mineria de texto, siempre que el audio no sea excesivamente ruidoso.
- Generacion de corpus textual turco a partir de audio: util para crear datasets de entrenamiento o para accesibilidad (transcripcion de contenido audiovisual para personas con discapacidad auditiva).

## Benchmarks y rendimiento

El autor publica tasas de error por palabra (WER, menor es mejor) medidas con `mlx-audio` 0.6.10. Se ignoran mayusculas y puntuacion.

| Version | Turco | Ingles |
|---|---|---|
| 8 bits (este modelo) | 5,7 % | 4,3 % |
| 4 bits | 5,9 % | 4,4 % |

Rendimiento en grabaciones mas dificiles (version de 8 bits):

| Tipo de grabacion | Turco | Ingles |
|---|---|---|
| Lectura en voz alta (FLEURS, 100 clips) | 5,7 % | 4,3 % |
| Frases cortas (Common Voice 17, 200 turco y 150 ingles) | 7,6 % | 15,5 % |
| YouTube (MediaSpeech, 150) | 9,8 % | no disponible |
| Reuniones (AMI, 150) | no disponible | 17,4 % |
| Sala ruidosa (FLEURS con eco, ruido y voces simulados, 100) | 37,6 % | 21,8 % |

El autor advierte que, con 100 clips, las diferencias de alrededor de un punto pueden deberse al azar, por lo que la comparacion entre 8 y 4 bits debe tomarse con cautela.

## Requisitos de hardware

- VRAM estimada: al ser un modelo MLX para Apple Silicon, utiliza memoria unificada; el repositorio ocupa 864 MB, por lo que la huella en memoria es del orden de 1 GB durante la inferencia.
- GPU recomendadas: chips Apple M1, M2, M3 y superiores con memoria unificada suficiente; tambien dispositivos iOS compatibles con MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no esta pensado para GPUs NVIDIA (el formato es MLX, no CUDA).
- Opciones de despliegue: `mlx-audio` (libreria oficial de inferencia), integracion en apps iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato MLX es especifico de Apple.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Whisper large v3 turbo turco MLX 8 bits) | no disponible | no disponible | turco (e ingles cercano al original) | Apache 2.0 | MLX safetensors |
| `darkem0/whisper-large-v3-turbo-turkish` (modelo base) | no disponible | no disponible | turco | Apache 2.0 | safetensors |
| `cagataydev/whisper-large-v3-turbo-turkish-mlx-4bit` | no disponible | no disponible | turco | Apache 2.0 | MLX safetensors (4 bits, 463 MB) |
| Whisper large v3 turbo (OpenAI) | no disponible en la informacion | no disponible | multilingue | MIT (segun el proyecto original) | safetensors |

La comparacion cuantitativa entre estos modelos no esta disponible en la informacion proporcionada salvo la diferencia de WER entre las variantes de 8 y 4 bits del mismo autor.

## Limitaciones y advertencias

- Entrenado solo en turco: el rendimiento en otros idiomas no esta garantizado, aunque el autor indica que el ingles se acerca al Whisper large v3 turbo original.
- Riesgo de alucinacion: como todo modelo ASR generativo, puede producir texto que no corresponde al audio, especialmente en silencios o audio ruidoso.
- Degradacion notable en entornos ruidosos: el WER sube al 37,6 % en turco con eco, ruido y voces superpuestas.
- Posible contaminacion de datos: el autor advierte que la pagina original no especifica las grabaciones de entrenamiento, por lo que parte de los clips de prueba turcos podrian haber estado en el conjunto de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del proyecto Whisper original.
- Formato especifico de Apple: no es directamente utilizable en GPUs NVIDIA ni en la mayoria de servidores Linux sin conversion.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K): no aplican a un modelo ASR; las metricas relevantes son las de WER publicadas por el autor.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-turbo-turkish-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/whisper-large-v3-turbo-turkish-mlx-4bit
- Modelo base: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish
- Libreria mlx-audio: no disponible en la informacion proporcionada
- Paper de Whisper large v3 turbo: no disponible en la informacion proporcionada
