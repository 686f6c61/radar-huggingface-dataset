# Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit

## Resumen

Protiddhoni Bangla Whisper medium MLX 8-bit es una version cuantizada y adaptada al formato MLX del modelo de reconocimiento automatico del habla bengali `bengaliAI/tugstugi_bengaliai-asr_whisper-medium`, un ajuste fino de OpenAI Whisper medium realizado por BengaliAI. El autor de esta conversion es Arefxp, y el modelo se publica como componente del motor del dictado offline bangla "প্রতিধ্বনি" (Protiddhoni) para Macs con Apple Silicon. No se ha reentrenado ni anadido datos nuevos: el trabajo consiste en convertir los pesos al formato `mlx_whisper` (nombres de capas y disposicion de convoluciones) y cuantizarlos a 8 bits con tamano de grupo 64.

El modelo resuelve el problema de ejecutar ASR de calidad para bengali en hardware de consumo Apple sin depender de la nube. La cuantizacion reduce el peso de 3,06 GB a 0,81 GB, lo que facilita su carga en memoria unificada de equipos con 8-16 GB de RAM. Segun la model card, la version 8-bit mantiene la precision del original, con una tasa de error de palabra (WER) del 3,0 % en el conjunto de prueba bangla del autor.

Es relevante para desarrolladores que necesiten transcripcion de voz bengali en local, con privacidad de datos y sin coste por inferencia, especialmente en el ecosistema MLX de Apple. Al derivar de Whisper medium, hereda la arquitectura encoder-decoder transformer de OpenAI y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), pesos en formato MLX |
| Parametros totales | no disponible (Whisper medium original: aproximadamente 769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium original: ventana de audio de 30 s) |
| Tipos de cuantizacion | 8 bits, group size 64 |
| Idiomas soportados | bengali (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (pesos cuantizados en 8 bits), tokenizer original del repositorio BengaliAI |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OpenAI Whisper medium: un transformer encoder-decoder con atencion estandar, disenado para transcripcion de audio en ventanas de 30 segundos. El modelo original de BengaliAI es un ajuste fino de Whisper medium sobre datos de habla bengali, orientado a la tarea de reconocimiento automatico del habla. Esta version concreta no introduce cambios arquitectonicos: solo se modifica el formato de serializacion (nombres de capas y layout de convoluciones adaptados a `mlx_whisper`) y se aplica cuantizacion de 8 bits con tamano de grupo 64.

No se ha realizado entrenamiento adicional ni se han incorporado datos nuevos durante la conversion, segun la model card. Tampoco se documentan en la informacion disponible detalles sobre el dataset de ajuste fino original (numero de horas, composicion, uso de RLHF/DPO), por lo que esos datos deben consultarse en el repositorio de BengaliAI. La innovacion tecnica principal es la reduccion de tamano (de 3,06 GB a 0,81 GB) manteniendo, segun el autor, la misma precision que el modelo original.

## Capacidades

- Reconocimiento automatico del habla (ASR) en bengali, con transcripcion de audio a texto.
- Ejecucion local y offline en Apple Silicon mediante la libreria MLX.
- Inferencia con pesos cuantizados a 8 bits, lo que reduce el uso de memoria.
- Compatibilidad con la API de `mlx_whisper.transcribe`, incluyendo el parametro de idioma (`language="bn"`).
- Uso del tokenizer original del repositorio BengaliAI, lo que preserva el vocabulario y la tokenizacion del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz offline en macOS: integrado en la aplicacion Protiddhoni, permite transcribir voz bengali en tiempo real o diferido sin enviar audio a servidores externos, gracias a la ejecucion local con MLX.
- Transcripcion de reuniones y entrevistas en bengali: el modelo convierte grabaciones de audio en texto para actas o busquedas posteriores, con la ventaja de que los datos permanecen en el dispositivo.
- Subtitulado de contenido audiovisual bengali: se puede usar para generar subtitulos automaticos de videos, podcasts o clases grabadas, con revision humana posterior dada la posible presencia de errores.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en directo de conversaciones o medios en bengali en equipos Apple, sin dependencia de servicios en la nube.
- Investigacion linguistica y creacion de corpus: permite transcribir grandes volumenes de audio bengali de forma local y a bajo coste, facilitando la anotacion y el analisis.
- Prototipado de asistentes de voz bengali: sirve como componente ASR en pipelines de voz a texto dentro de aplicaciones experimentales en Mac, combinado con otros modelos para respuestas.
- Uso educativo: transcripcion de clases o apuntes orales en bengali para estudiantes que necesiten texto buscable, con privacidad garantizada al no salir el audio del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es una tasa de error de palabra (WER) del 3,0 % en su propio conjunto de prueba bangla, sin detallar el tamano ni la composicion de dicho conjunto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al tratarse de un modelo de 0,81 GB en 8 bits, requiere aproximadamente 1-1,5 GB de memoria para la carga de pesos, mas overhead de inferencia.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPUs NVIDIA ni para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: libreria `mlx_whisper` sobre MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato especifico de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Protiddhoni Bangla Whisper medium MLX 8-bit | no disponible (base Whisper medium ~769 M) | ventana de 30 s (heredado) | bengali | Apache 2.0 | MLX 8-bit (0,81 GB) |
| bengaliAI/tugstugi_bengaliai-asr_whisper-medium | ~769 M | ventana de 30 s | bengali | Apache 2.0 | safetensors/PyTorch (3,06 GB) |
| OpenAI Whisper medium | ~769 M | ventana de 30 s | multilingue | MIT | PyTorch/safetensors |
| Whisper large-v3 | ~1,55 mil M | ventana de 30 s | multilingue | MIT | PyTorch/safetensors |

La principal diferencia frente al modelo base de BengaliAI es el formato y la cuantizacion: misma arquitectura y precision declarada, pero con un 73 % menos de tamano y optimizado para MLX. Frente a Whisper medium original, este modelo esta especializado en bengali, lo que previsiblemente mejora su rendimiento en ese idioma, aunque no se aportan cifras comparativas.

## Limitaciones y advertencias

- Solo soporta bengali; no es multilingue y no debe usarse para otros idiomas.
- La metrica de WER del 3,0 % procede de un conjunto de prueba propio del autor no documentado; no es una cifra verificable de forma independiente.
- Al ser una cuantizacion a 8 bits, puede existir una degradacion sutil en casos limite no reflejada en la prueba del autor.
- Riesgo de alucinacion y errores en audio con ruido, acentos no vistos o solapamiento de hablantes, comun en modelos Whisper.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es desplegable en CUDA ni en entornos sin MLX.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a BengaliAI y OpenAI segun los terminos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- No se documentan sesgos especificos, pero al derivar de Whisper medium puede heredar sesgos del dataset original de OpenAI y del ajuste fino bengali.

## Enlaces

- Hugging Face: https://huggingface.co/Arefxp/protiddhoni-bangla-whisper-medium-mlx-8bit
- Modelo base: https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- Repositorio MLX: https://github.com/ml-explore/mlx
- OpenAI Whisper (modelo original): no disponible en la informacion proporcionada
- Paper de Whisper: no disponible en la informacion proporcionada
