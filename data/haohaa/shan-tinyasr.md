# haohaa/shan-tinyasr

## Resumen

Shan TinyASR (`haohaa/shan-tinyasr`) es un modelo de reconocimiento automatico del habla (ASR) de tipo on-device para el idioma shan (tai long, codigo ISO `shn`), desarrollado por HaoHaa como un ajuste fino del paquete Thai-Lao de TelegramMessenger/TinyASR. El modelo resuelve un problema especifico: no existian sistemas de transcripcion de bajo coste para el shan, una lengua tai de Birmania y zonas fronterizas, y este ajuste permite transcribir audio de 16 kHz en dispositivos modestos con un archivo INT4 de solo 35 MiB.

El modelo se entrena sobre el split de entrenamiento del dataset TTKeyboard Shan Speech v1 (64.409 clips, 82,6 horas, unos 3.900 hablantes) y alcanza un 6,6 % de CER sin espacios en el split de test, frente al 53,4 % de CER sin espacios que obtiene el modelo base sin entrenamiento en shan. Dado que TinyASR no tiene letras shan, el modelo escribe el shan con grafia tailandesa y un script auxiliar (`shan_thai.py`) convierte sin perdida entre ambas escrituras.

Es relevante ahora porque demuestra que un ajuste fino de 1,5 horas en una sola NVIDIA A40 sobre un modelo base GPL-3.0 permite llevar ASR a una lengua de bajos recursos con calidad util (CER sin espacios de un digito) y un tamano de 35 MiB apto para teclados, aplicaciones moviles y despliegues sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer con perdida TDT (arquitectura del modelo base TinyASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (audio procesado por segmentos con VAD Silero; los clips del dataset son de 1 a 15 s) |
| Tipos de cuantizacion | INT4 (archivo `shn.tzf.gz`) y pesos en coma flotante bf16/float (`shn-float.pt`, checkpoint icefall) |
| Idiomas soportados | shan (`shn`), transcrito con grafia tailandesa y convertido con `shan_thai.py` |
| Licencia | GPL-3.0 |
| Formato de pesos | tzf.gz (INT4 para el runtime TinyASR) y pt (checkpoint float de icefall) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zapformer de TinyASR con perdida TDT (Token-and-Duration Transducer) y se ajusta con la receta oficial de fine-tuning del proyecto: tokenizador Thai-Lao del modelo base, todas las capas congeladas en bf16, batches de 300 s, escala de learning rate 0,3 y perturbacion de velocidad 0,9/1,1. Se conserva el mejor checkpoint segun CER de validacion (2.400 pasos) y a continuacion se entrena 600 pasos adicionales con redondeo INT4 para preparar la cuantizacion.

Los datos de entrenamiento son el split de train de TTKeyboard Shan Speech v1, limitado a un maximo de 20 lecturas por frase, clips de 1 a 15 s, y con las frases que no se pueden escribir con letras tailandesas descartadas: 64.409 clips, 82,6 horas de audio y unos 3.900 hablantes. Se eliminaron los caracteres `။`, `၊` y `"`. El split de dev son 478 clips cuyas frases se excluyeron del entrenamiento. No consta el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en shan (tai long) sobre audio de 16 kHz mono.
- Salida en grafia tailandesa del shan, con conversion bidireccional exacta a la escritura shan mediante `shan_thai.py` (`shan_to_thai` y `thai_to_shan`).
- Integracion con VAD Silero (`silero_vad.onnx`) para segmentar audio largo en el runtime.
- Despliegue on-device mediante la libreria TinyASR en Rust con API C (`libtinyasr.so`).
- No construye textos; es un sistema de transcripcion, no un modelo generativo.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento.
- No dispone de capacidades multimodales, vision ni de traduccion.

## Casos de uso

- Teclados y dictado on-device para shan: con solo 35 MiB en INT4, el modelo cabe en el almacenamiento de un telefono y permite dictado local sin latencia de red ni envio de audio a la nube, orientado a usuarios que hoy escriben shan con grafia tailandesa en el teclado.
- Sistemas de subtitulado de podcasts, radio y archivos sonoros en shan: segmentando con Silero VAD y pasando los segmentos por el modelo se obtienen transcripciones de audio largo sin dependencia de servicios externos.
- Creacion de corpus para investigacion lingueistica: la combinacion de CER bajo y conversion `thai_to_shan` permite generar datos etiquetados en escritura shan a partir de grabaciones existentes.
- Traduccion indirecta de audio shan a tailandes: la salida en grafia tailandesa se puede alimentar directamente a lectores tailandeses o pasar por un modelo de traduccion sin un paso intermedio de transcripcion.
- Accesibilidad y conservacion de la lengua: transcripcion local de entrevistas y grabaciones de campo en comunidades shan donde no hay conectividad fiable, con ejecucion en portables.
- Formacion y evaluacion de ASR para lenguas de bajos recursos: el script `shan_thai.py`, el checkpoint float y la receta descrita permiten continuar el fine-tuning con nuevos datos o comparar con otras variantes Thai-Lao de TinyASR.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, evaluados sobre el split de test oficial de TTKeyboard Shan Speech v1 (701 clips, 122 hablantes, frases no vistas en entrenamiento):

| Modelo | Dev CER (sin espacios) | Test CER (sin espacios) | Test CER | Test WER |
|---|---|---|---|---|
| TinyASR Thai-Lao, sin entrenar en shan | 53,4 % | no disponible | no disponible | no disponible |
| Shan TinyASR (INT4) | 5,9 % | 6,6 % | 8,2 % | 68,8 % |

El autor indica que el CER sin espacios es la metrica principal porque la espaciacion de palabras en shan es inconsistente, lo que explica el WER elevado (68,8 %). Las cifras corresponden a habla leida y limpia como la del dataset, con mas errores esperados en habla espontanea, audio con ruido y vocabulario fuera del dataset. Los resultados estan marcados como no verificados (`verified: false`).

## Requisitos de hardware

- Archivo INT4 de 35 MiB, lo que permite ejecucion en CPU en dispositivos moviles y sistemas empotrados, y en GPU consumer con memoria residual minima.
- Tamaño del repositorio completo: 0,3 GB, por la presencia del checkpoint float `shn-float.pt`.
- Entrenamiento: el autor realizo el fine-tuning en una unica NVIDIA A40 durante unos 1,5 horas con bf16, lo que indica que el ajuste es viable en GPU de gama profesional (A40, A100, H100) y probablemente tambien en consumer de 24 GB.
- Despliegue: runtime TinyASR compilado con `cargo rustc --release --features c-api --crate-type cdylib` y cargado via API C desde Python o C; requiere ademas `silero_vad.onnx`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible, ya que es un modelo de ASR con runtime propio y no un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en shan | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shan TinyASR (INT4) | no disponible | no disponible | 6,6 % CER sin espacios (test) | GPL-3.0 | Hugging Face, runtime TinyASR |
| TinyASR Thai-Lao (base) | no disponible | no disponible | 53,4 % CER sin espacios (dev) | GPL-3.0 | Hugging Face, TelegramMessenger/TinyASR |
| Otros ASR multilingues para shan (por ejemplo Whisper o MMS) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos competidores en shan en la informacion proporcionada, ni de especificaciones de parametros del base TinyASR.

## Limitaciones y advertencias

- El modelo no conoce las letras shan: devuelve texto en grafia tailandesa y la conversion con `shan_thai.py` es obligatoria para obtener escritura shan.
- Rendimiento degradado previsible en habla espontanea, audio con ruido, acentos no representados en el dataset y vocabulario ausente del corpus.
- El WER de 68,8 % es elevado como consecuencia de la espaciacion inconsistente del shan; los derivados basados en palabras deben filtrar o normalizar espacios.
- Entrenado con al menos 20 lecturas por frase y clips de 1 a 15 s; las transcripciones largas dependen de esta segmentacion en el runtime.
- Requiere audio de 16 kHz mono y el modelo VAD Silero para la segmentacion.
- Licencia GPL-3.0 heredada de TinyASR, lo que impone obligaciones de distribucion copyleft a los productos que integren el modelo y el codigo del runtime; el uso comercial no esta prohibido, pero implica esas obligaciones.
- El dataset de entrenamiento es CC BY 4.0 y exige atribucion a TTKeyboard y a sus hablantes.
- Los benchmarks del `model-index` no estan verificados y se refieren a un split concreto (701 clips, 122 hablantes), por lo que no generalizan automaticamente a otros dominios.
- Autor con un solo modelo publicado y cero descargas en el momento de la ficha; sin referencia de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haohaa/shan-tinyasr
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset TTKeyboard Shan Speech v1: https://huggingface.co/datasets/ttkeyboard/shan-speech-v1
- Repositorio de runtime TinyASR: https://github.com/dkaraush/tinyasr
- Licencia del dataset (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
