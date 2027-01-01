# litetune/tinyasr-onnx

## Resumen

TinyASR for ONNX Runtime es una conversion cuantizada del proyecto de reconocimiento automatico del habla TinyASR de Telegram (`TelegramMessenger/TinyASR`), publicada por litetune. El modelo resuelve transcripcion de voz a texto en dispositivo (on-device) para clips de hasta 30 segundos, con un diseno de transductor (encoder, decoder y joiner) que permite decodificacion incremental sobre hardware modesto.

La relevancia de esta publicacion radica en que ofrece los mismos pesos que el modelo original en formato ONNX, con variantes para CPU y para GPU via WebGPU, y en cuatro precisiones (fp32, fp16, int8, int4). Esto reduce el tamano de descarga hasta 49 MB en el pack `en-ru-uk` y 48 MB en `ko`, lo que hace viable la transcripcion local en navegador, moviles y equipos sin GPU dedicada.

Se distribuye en dos packs independientes: uno para ingles, ruso y ucraniano, y otro para coreano. Cada pack contiene los ficheros `encoder.onnx`, `decoder.onnx` y `joiner.onnx`, junto con un `stt_profile.json` que define el vocabulario, los idiomas permitidos, las duraciones de la decodificacion TDT y las reglas de post-procesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (encoder, decoder, joiner) con encoder tipo Zipformer/Zapformer y decodificacion TDT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada limitada a clips de hasta 30 segundos) |
| Tipos de cuantizacion | fp32, fp16, int8, int4 |
| Idiomas soportados | ingles, ruso, ucraniano, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime); variantes para CPU y WebGPU |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transductor de extremo a extremo con tres grafos ONNX separados: un encoder que procesa la secuencia acustica, un decoder que modela el contexto previo de tokens y un joiner que combina ambos para predecir el siguiente token y una duracion. La decodificacion es de tipo TDT (Token and Duration Transducer): en cada paso el modelo emite un token o un blank y una duracion que avanza la posicion temporal `t`, con un limite `max_symbols_per_step` para evitar bucles. El encoder esta etiquetado en el repositorio como TinyASR/Zipformer, aunque la model card menciona tambien Zapformer en las etiquetas; no se detalla la configuracion exacta de capas ni la dimension de los estados.

Las caracteristicas acusticas no se calculan dentro del grafo: el codigo de ejemplo del autor implementa un filtro de banco log-mel de Kaldi de 80 bandas, con ventana de 25 ms, paso de 10 ms y ventana de Povey, mas normalizacion cepstral y muestreo a 16 kHz. Los datos de entrenamiento, el numero de tokens vistos y si hubo etapas de ajuste supervisado o preferencias no se especifican en la informacion disponible. La conversion fue realizada por litetune; el autor indica que en sus pruebas el WER de ningun fichero convierte en claramente superior al del modelo original.

## Capacidades

- Transcripcion de voz a texto en ingles, ruso, ucraniano y coreano, con seleccion explicita del idioma en tiempo de inferencia.
- Procesamiento de clips de audio de hasta 30 segundos, en WAV mono a 16 kHz.
- Decodificacion greedy TDT con control de duraciones y de emision por paso.
- Restriccion del espacio de salida a los tokens del idioma seleccionado mediante la lista `allowed` del perfil.
- Filtrado de tokens especiales y marcadores de fin de turno segun las reglas `drop` del perfil.
- Ejecucion en CPU con onnxruntime y en GPU mediante WebGPU.
- No se documentan capacidades de traduccion, diarizacion, puntuacion avanzada, marcas de tiempo por palabra, tool calling ni razonamiento multi-paso.

## Casos de uso

- Subtitulado local de reuniones y videollamadas: el pack `en-ru-uk` transcribe fragmentos cortos a 16 kHz en CPU con onnxruntime, sin enviar audio a servidores externos, lo que facilita el cumplimiento de requisitos de privacidad.
- Dictado en aplicaciones de escritorio multiplataforma: la variante `int8` de 77 MB cabe en el instalador de una aplicacion y se ejecuta en CPU, permitiendo transcripcion bajo demanda con latencia baja en clips de pocos segundos.
- Transcripcion en el navegador: las carpetas `webgpu-*` estan pensadas para ejecutarse en GPU a traves de WebGPU, de modo que un editor web o un formulario pueden transcribir notas de voz sin backend.
- Asistentes de voz para dispositivos con recursos limitados: la variante `int4` de 48-49 MB puede embeberse en moviles o equipos embebidos para comandos y consultas cortas.
- Pipeline de moderacion o indexado de audio: transcripcion por lotes de grabaciones de 30 segundos o menos para generar texto buscable, combinando `cpu-fp16` o `cpu-int8` para equilibrar precision y coste.
- Aplicaciones orientadas al mercado coreano: el pack `ko` cubre transcripcion en coreano con el mismo esquema de despliegue, util para asistentes de atencion al cliente o notas de voz en esa lengua.
- Pruebas y evaluacion de modelos ASR en entornos sin GPU: los grafos ONNX y el perfil JSON permiten reproducir la decodificacion completa con dependencias minimas (`onnxruntime`, `soundfile`, `numpy`).

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que la metrica evaluada es WER y que, en las pruebas del autor, ningun fichero convirtio en un WER claramente superior al del modelo original `TelegramMessenger/TinyASR`, pero no se incluyen cifras concretas por idioma ni por precision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El tamano de los ficheros ONNX es un indicador practico: 256 MB (fp32), 130-136 MB (fp16), 77 MB (int8) y 48-49 MB (int4) para `en-ru-uk`; 269 MB (fp32), 136 MB (fp16) y 48 MB (int4) para `ko`.
- GPU recomendadas: no se especifican modelos concretos. Las carpetas `webgpu-*` requieren un navegador o entorno con soporte de WebGPU; las carpetas `cpu-*` no requieren GPU.
- Compatibilidad con GPU de consumo: si, en la medida en que las variantes `cpu-*` funcionan sin GPU y las `webgpu-*` pueden ejecutarse en GPU de consumo con WebGPU. No se documentan requisitos minimos de VRAM.
- Opciones de despliegue: onnxruntime (CPU y WebGPU) con los tres grafos `encoder.onnx`, `decoder.onnx` y `joiner.onnx`; el autor distribuye tambien variantes LiteRT en `litetune/tinyasr-litert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La decodificacion greedy con limite de simbolos por paso acota el coste por clip, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| `litetune/tinyasr-onnx` | Transductor ONNX cuantizado | en, ru, uk, ko | Hasta 30 s por clip | Apache 2.0 | ONNX (CPU/WebGPU) |
| `TelegramMessenger/TinyASR` | Modelo original de referencia | en, ru, uk, ko (por packs) | Hasta 30 s por clip | no disponible | Checkpoints float32 |
| `litetune/tinyasr-litert` | Mismos packs en LiteRT | en, ru, uk, ko | Hasta 30 s por clip | no disponible | LiteRT |

No se dispone de datos de benchmarks ni de parametros que permitan comparar el rendimiento frente a otros modelos ASR de la misma categoria.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas y los separa en dos packs: `en-ru-uk` y `ko`; cualquier otro idioma requerira otro modelo.
- La duracion maxima por clip es de 30 segundos; no se documenta segmentacion automatica de audios largos.
- La entrada debe ser WAV mono a 16 kHz; el ejemplo no incluye conversion de formato ni remuestreo.
- El etiquetado del encoder combina Zapformer y Zipformer en el repositorio, sin detallar la arquitectura exacta, lo que dificulta reproducir el entrenamiento.
- No se publican resultados numericos de WER por idioma ni por precision; la afirmacion del autor sobre el WER es cualitativa.
- Se desconocen sesgos por idioma, acentos y dominios, asi como el comportamiento ante ruido o audio fuera de las condiciones de entrenamiento.
- No se documenta la calidad de la puntuacion ni de las marcas de tiempo por palabra, ya que la salida es texto concatenado con un separador de palabras.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo base debe verificarse por separado (`TelegramMessenger/TinyASR`), ya que su licencia no aparece en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y esta creado recientemente, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/tinyasr-onnx
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Variantes LiteRT: https://huggingface.co/litetune/tinyasr-litert
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Sitio web: https://litetune.dev
- Instalacion: `pip install litetune` (y `pip install  soundfile huggingface_hub` para el ejemplo en Python)
