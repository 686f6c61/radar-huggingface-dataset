# getwavery/silero-vad

## Resumen

Silero VAD en formato ggml para whisper.cpp es un conjunto de pesos del detector de actividad de voz (VAD) de Silero, convertidos al formato binario ggml que consume la implementacion de whisper.cpp. El repositorio lo publica el usuario getwavery (Wavery Studio) y contiene copias sin modificar de los ficheros de ggml-org/whisper-vad, a su vez derivados del proyecto original snakers4/silero-vad. No es un modelo de lenguaje generativo, sino un componente auxiliar de preprocesado de audio que segmenta senal de voz frente a silencio o ruido.

La version empaquetada es la 6.2.0, un unico fichero de 885.098 bytes (unos 0,88 MB) con hash sha256 publicado en la model card. El modelo es extremadamente ligero y esta pensado para ejecutarse en CPU en tiempo real, lo que lo hace adecuado para pipelines de transcripcion, diarizacion o grabacion activada por voz. Su relevancia practica radica en que permite a whisper.cpp y herramientas compatibles recortar silencios antes de invocar el modelo de reconocimiento de habla, reduciendo coste computacional y latencia.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB. La licencia es MIT, heredada del proyecto Silero. No se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de actividad de voz basado en red neuronal; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por tramas; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un unico binario ggml de 885.098 bytes) |
| Idiomas soportados | no disponible (la deteccion de voz es independiente del idioma, pero no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | ggml (fichero binario `.bin`, `ggml-silero-v6.2.0.bin`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del detector. Se sabe que es un modelo de deteccion de actividad de voz de Silero, convertido desde el repositorio original snakers4/silero-vad al formato ggml de whisper.cpp. Los ficheros son copias sin modificar de ggml-org/whisper-vad, por lo que el entrenamiento y la composicion del dataset corresponden al proyecto Silero original, no a este repositorio.

No se dispone de datos sobre numero de tokens, composicion del dataset, ni procesos de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas en la model card. El unico detalle operativo relevante es la politica de versionado: cada version es un fichero que nunca se sobrescribe y cada subida se marca con una etiqueta git, lo que facilita la reproducibilidad en produccion.

## Capacidades

- Deteccion de actividad de voz: clasifica tramas de audio como voz o no voz para segmentar senal hablada.
- Integracion con whisper.cpp: los pesos estan en el formato ggml que consume la implementacion de whisper.cpp para el preprocesado de audio.
- Ejecucion en CPU: el tamano de 0,88 MB permite inferencia en tiempo real sin GPU.
- Independencia del idioma: al detectar voz y no contenido linguistico, no depende de un idioma concreto (aunque no se declara lista de idiomas).
- Versionado reproducible: ficheros inmutables con hash sha256 publicado y etiquetas git por version.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Preprocesado de transcripcion con whisper.cpp: el detector recorta silencios y segmentos sin voz antes de pasar el audio al modelo de reconocimiento, reduciendo el coste y la latencia de la transcripcion.
- Grabacion activada por voz: en aplicaciones de captura de audio, el modelo decide cuando hay voz para iniciar o detener la grabacion, evitando ficheros llenos de silencio.
- Segmentacion para diarizacion: dividir una reunion o llamada en turnos de habla antes de aplicar un modelo de speaker diarization, mejorando la precision de los cortes.
- Filtrado de ruido en pipelines de ASR: descartar tramas no vocales reduce falsos positivos del reconocimiento de habla en entornos ruidosos.
- Asistentes de voz en dispositivos de bajos recursos: su tamano inferior a 1 MB permite desplegarlo en Raspberry Pi o moviles para detectar cuando el usuario habla.
- Subtitulado automatico por lotes: en un pipeline de generacion de subtitulos, el VAD acota los intervalos con voz para alinear marcas temporales y evitar subtitulos vacios.
- Telefonia y centros de contacto: detectar actividad de voz en grabaciones de llamadas para medir tiempos de habla y silencio por agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU y su fichero ocupa 885.098 bytes (unos 0,88 MB), por lo que la huella de memoria es minima.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se documentan GPU especificas.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario; tambien en CPU de bajo consumo.
- Opciones de despliegue: whisper.cpp (formato ggml nativo); herramientas compatibles con los ficheros de ggml-org/whisper-vad. No se documentan vLLM, llama.cpp, Ollama ni TGI para este componente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silero VAD (este repo, ggml 6.2.0) | no disponible | no aplica | ggml | MIT | Hugging Face (getwavery/silero-vad) |
| Silero VAD original (snakers4/silero-vad) | no disponible | no aplica | PyTorch (JIT/ONNX) | MIT | GitHub y Hugging Face |
| ggml-org/whisper-vad | no disponible | no aplica | ggml | MIT | Hugging Face |

La diferencia entre este repositorio y ggml-org/whisper-vad es minima: los ficheros son copias sin modificar. El valor anadido es el versionado con etiquetas git y el hash sha256 publicado por version. Frente al Silero VAD original, la ventaja es el formato ggml listo para whisper.cpp sin conversion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No se dispone de informacion sobre sesgos del detector; al operar sobre audio, puede verse afectado por acentos, ruido de fondo o calidad de microfono, pero no hay datos publicados.
- Riesgo de falsos positivos y falsos negativos en la deteccion de voz en entornos muy ruidosos; no se documentan tasas de error.
- No se declaran idiomas soportados en los metadatos, aunque la deteccion de voz es independiente del idioma por diseno.
- Licencia MIT: permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de copyright de Silero Team.
- Los pesos son copias de ggml-org/whisper-vad; la trazabilidad y el mantenimiento dependen de esos proyectos upstream.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- El tamano del repo figura como 0.0 GB, lo que puede indicar que la plataforma no ha calculado el tamano real; verificar el fichero por hash antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/silero-vad
- Repositorio upstream ggml-org/whisper-vad: https://huggingface.co/ggml-org/whisper-vad
- Proyecto original Silero VAD: https://github.com/snakers4/silero-vad
