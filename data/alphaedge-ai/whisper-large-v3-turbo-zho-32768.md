# alphaedge-ai/whisper-large-v3-turbo-zho-32768

## Resumen

`whisper-large-v3-turbo-zho-32768` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, publicada por el usuario `alphaedge-ai`. La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, conservando unicamente los tokens relevantes para el idioma chino (`zh`), lo que reduce el numero de parametros del modelo en un 3,02 % (de 808.878.080 a 784.432.640) y su huella en memoria.

El modelo resuelve la transcripcion de audio a texto en chino con un coste de almacenamiento y de inferencia menor que el modelo original, manteniendo, segun el autor, un rendimiento similar para ese idioma. Es relevante para despliegues en produccion con restricciones de memoria o de latencia en los que solo se necesita transcripcion en chino, y para entornos con requisitos de residencia de datos en la UE (etiqueta `region:eu`).

Al tratarse de una poda de vocabulario y no de un reentrenamiento completo, el modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo y su licencia Apache 2.0, pero pierde capacidad para otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 1,6 GB) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano de vocabulario | 32.768 tokens (original: 51.865) |
| Modelo base | openai/whisper-large-v3-turbo |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es una version podada de `openai/whisper-large-v3-turbo`, que a su vez es una variante optimizada de Whisper large-v3 con menos capas en el decoder. La arquitectura es la de Whisper: un encoder que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con una ventana de audio de 30 segundos por segmento.

La poda se aplico mediante la tecnica de *trimming* descrita en el blog de Hugging Face, que reduce el vocabulario del tokenizador a 32.768 tokens seleccionados a partir de la frecuencia de uso en chino. Para minar los tokens se utilizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica que se haya realizado un reentrenamiento adicional, ajuste fino o RLHF tras la poda; el modelo conserva los pesos del modelo base para los tokens restantes. La reduccion de parametros es del 3,02 % y la del vocabulario del 36,82 %.

## Capacidades

- Transcripcion de audio a texto en chino (`task: transcribe`).
- Traduccion de audio a texto en ingles mediante la tarea `translate` de Whisper (heredada del modelo base, aunque no se garantiza su rendimiento tras la poda).
- Procesamiento de audio a 16 kHz, con ventana de 30 segundos por segmento.
- Integracion con la libreria `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de soporte de tool calling, agentes, vision ni modo de razonamiento, al ser un modelo especifico de ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en chino: el modelo convierte grabaciones de audio en texto para actas y resumenes, con una huella de memoria menor que el modelo original, lo que facilita su despliegue en servidores modestos.
- Subtitulado automatico de video en chino: se usa en pipelines de postproduccion para generar subtitulos a partir de la pista de audio, aprovechando la ventana de 30 segundos de Whisper para segmentar el contenido.
- Atencion al cliente con voz: integrado en un sistema de telefonia o VoIP, transcribe las llamadas en chino para alimentar un sistema de analisis de calidad o de busqueda sobre transcripciones.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de archivos de audio en chino para indexar y permitir busqueda por texto en un corpus de medios.
- Accesibilidad: generacion de subtitulos en tiempo casi real para personas con discapacidad auditiva en contenido en chino, con menor coste de inferencia que el modelo completo.
- Investigacion en ASR en chino: punto de partida ligero para experimentos de ajuste fino o comparacion de tecnicas de poda de vocabulario, con un modelo de 784 millones de parametros y licencia permisiva.
- Despliegue en entornos con requisitos de residencia de datos en la UE: la etiqueta `region:eu` y la licencia Apache 2.0 facilitan el uso en infraestructura europea sin dependencias de modelos con licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo podado "deberia rendir de forma similar al original" para chino, pero no aporta cifras de WER ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,1 GB solo para pesos (784 M de parametros), mas overhead de activaciones y del pipeline.
- VRAM estimada en fp16/bf16: aproximadamente 1,6 GB para pesos, mas overhead; el tamano del repo (1,6 GB) es coherente con pesos en precision reducida.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y el modelo queda sobradamente cubierto en todas ellas.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en fp16 (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: `transformers` con `pipeline`, `AutoModelForSpeechSeq2Seq`; compatible con endpoints de Hugging Face; no se indica soporte especifico de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-zho-32768 | 784.432.640 | 32.768 | chino | Apache 2.0 | 30 s |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 | multilingue | Apache 2.0 | 30 s |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | 30 s |

La diferencia principal frente al modelo base es el menor tamano de vocabulario y de parametros (3,02 % menos), a cambio de perder cobertura multilingue. Frente a Whisper large-v3, el modelo turbo reduce el numero de capas del decoder y, por tanto, la latencia, aunque no se aportan cifras concretas en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta chino de forma fiable; el autor advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens de su vocabulario.
- Al ser una poda de vocabulario sin reentrenamiento, pueden aparecer diferencias de rendimiento frente al modelo original que no se han cuantificado.
- Riesgo de alucinacion propio de Whisper en segmentos de audio con ruido, silencios largos o habla no inteligible.
- La ventana de audio de 30 segundos obliga a segmentar audios largos, lo que puede introducir errores en los cortes.
- No se han publicado benchmarks que respalden la afirmacion de rendimiento similar al original.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- El modelo tiene muy pocas descargas (31) y ningun like en el momento de la consulta, lo que limita la evidencia empirica de su calidad en produccion.
- No se indica soporte de cuantizacion GGUF ni de motores de inferencia alternativos a `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-zho-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
