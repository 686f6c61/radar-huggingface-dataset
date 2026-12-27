# bnosac/whisper-tstt

## Resumen

`bnosac/whisper-tstt` es un repositorio de distribucion que recopila los modelos de reconocimiento automatico del habla (ASR) de OpenAI Whisper, desde `tiny` hasta `large-v3` y `large-v3-turbo`, convertidos al formato `.tstt` del motor en C99 `tstt` desarrollado por Spelabs y cuantizados a int8 con pesos almacenados en formato q8. El autor del repositorio es BnOSAC, y los ficheros estan pensados para ser consumidos desde el paquete de R `audio.tstt` o desde la linea de comandos de `tstt` (version 0.4.0 o posterior).

El problema que resuelve es el despliegue de Whisper fuera del ecosistema Python habitual: el motor `tstt` es una implementacion en C99 sin dependencias pesadas, por lo que permite ejecutar transcripcion y traduccion de voz en entornos donde no se quiere arrastrar PyTorch ni ONNX Runtime (procesos en servidor, integracion en R, herramientas de linea de comandos). Los ficheros van desde 41 MB para `whisper-tiny` hasta 1,6 GB para `whisper-large-v3`, con `whisper-large-v3-turbo` en 823 MB.

No es un modelo nuevo ni reentrenado: es una redistribucion cuantizada de los checkpoints oficiales de OpenAI, lo que condiciona la licencia (hereda la del checkpoint original) y la disponibilidad de datos de idiomas, arquitectura y rendimiento, que se pueden consultar en los repositorios de OpenAI, ya que la model card del repositorio solo documenta el proceso de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (el detalle concreto depende del checkpoint de origen) |
| Parametros totales | no disponible en la informacion proporcionada (varia por variante: tiny, base, small, medium, large-v3, large-v3-turbo) |
| Parametros activos | no aplica / no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no documentada en el repositorio) |
| Tipos de cuantizacion | int8 por canal (sufijo `q8` en todos los ficheros `.tstt`) |
| Idiomas soportados | 99 idiomas en `tiny`, `base`, `small` y `medium`; 100 en `large-v3` y `large-v3-turbo`; solo ingles en `tiny.en` |
| Licencia | `apache-2.0-and-mit` segun la model card: `large-v3-turbo` bajo MIT y el resto bajo Apache-2.0 |
| Formato de pesos | `.tstt` (formato propietario del motor C99 `tstt`) cuantizado a int8 |

Tabla de variantes del repositorio:

| Fichero | Checkpoint de origen | Idiomas | Tamano |
|---|---|---|---:|
| `0.4.0/whisper-tiny.q8.tstt` | `openai/whisper-tiny` | 99 | 41 MB |
| `0.4.0/whisper-tiny.en.q8.tstt` | `openai/whisper-tiny.en` | ingles | 41 MB |
| `0.4.0/whisper-base.q8.tstt` | `openai/whisper-base` | 99 | 77 MB |
| `0.4.0/whisper-small.q8.tstt` | `openai/whisper-small` | 99 | 250 MB |
| `0.4.0/whisper-medium.q8.tstt` | `openai/whisper-medium` | 99 | 777 MB |
| `0.4.0/whisper-large-v3.q8.tstt` | `openai/whisper-large-v3` | 100 | 1,6 GB |
| `0.4.0/whisper-large-v3-turbo.q8.tstt` | `openai/whisper-large-v3-turbo` | 100 | 823 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OpenAI Whisper, un modelo de secuencia a secuencia basado en transformer encoder-decoder que consume espectrogramas log-Mel de 16 kHz y genera texto (transcripcion o traduccion al ingles). La informacion proporcionada no detalla configuracion de capas, cabezas de atencion ni dimensiones por variante; esos datos deben consultarse en los repositorios de `openai/whisper-*`. El articulo de referencia citado por el autor es "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., arXiv:2212.04356).

Respecto al entrenamiento, este repositorio no reentrena nada: parte de los checkpoints publicados por OpenAI y aplica tres transformaciones explicitas. Primera, cambio de formato a `.tstt`. Segunda, cuantizacion de las matrices de pesos a int8 por canal. Tercera, escalado de las proyecciones query por `1/sqrt(d_k)`. La conversion se realiza con `tools/convert_whisper.py` de `tstt` v0.4.0 y se documentan sumas de comprobacion en `0.4.0/SHA256SUMS`. La model card advierte de forma explicita que no se ha medido la exactitud de los ficheros convertidos sobre ningun benchmark, por lo que las metricas publicadas para los checkpoints originales de OpenAI no son necesariamente extrapolables a esta version cuantizada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) sobre ficheros WAV de 16 kHz.
- Traduccion directa de voz a texto en ingles en los modelos multilingues (no en `tiny.en` ni en `large-v3-turbo`, que no fue entrenado para traducir segun la model card).
- Deteccion y transcripcion multilingue: hasta 99 idiomas en las variantes `tiny`, `base`, `small` y `medium`, y hasta 100 en `large-v3` y `large-v3-turbo`; el parametro `language` se selecciona en la llamada.
- Ejecucion multi-hilo configurable mediante el parametro `threads` (funcion R y opcion `-t` de la CLI).
- Consumo ligero sin Python: el motor `tstt` es C99 y no requiere PyTorch, Transformers ni ONNX Runtime.
- Integracion en instrumentacion en R mediante el paquete `audio.tstt` (version 0.4.0 o superior).
- No se documentan capacidades de razonamiento, codigo, tool calling, agentes, vision ni procesamiento de audio en streaming.

## Casos de uso

- Transcripcion de entrevistas o reuniones en entornos sin Python: se lanza `tstt -m whisper-medium.q8.tstt -t 4 --lang es audio.wav` desde la linea de comandos o desde un script de shell, sin instalar cadenas de dependencias de aprendizaje profundo.
- Flujos analiticos en R con datos de audio: el paquete `audio.tstt` expone `tstt("whisper-small", threads = 4)` y `predict(model, newdata = audio, language = "nl")`, lo que permite integrar transcripcion en pipelines de investigacion ya escritos en R.
- Traduccion de audio a ingles en un servicio interno: usando `predict(...)` con `type = "translate"`, se transforman grabaciones en otros idiomas a texto en ingles sin pasar por un traductor externo.
- Despliegue en servidor con recursos limitados: los ficheros van de 41 MB (`tiny`) a 250 MB (`small`), lo que permite elegir una variante que quepa en memoria de un contenedor modesto o en un nodo de CPU.
- Transcripcion en ingles puro sobre hardware minimo: `whisper-tiny.en` (41 MB) cubre escenarios donde el idioma esta fijado y no se necesita traduccion, reduciendo carga computacional.
- Procesado por lotes de archivos WAV en un servidor o en un equipo de escritorio: la CLI admite `threads` para ajustar paralelismo al numero de nucleos, y la conversion a un formato binario compacto simplifica la distribucion de los modelos a traves de un artefacto unico.
- Integracion en aplicaciones embebidas o de escritorio en C/C++: al estar los pesos en `.tstt`, un programa puede enlazar el motor `tstt` directamente y evitar el coste de Python en el arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la exactitud de los ficheros convertidos no se midio sobre ningun benchmark. Las cifras habituales de Whisper (WER sobre LibriSpeech o Common Voice) corresponden a los checkpoints originales de OpenAI y no estan recogidas en este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el tamano del fichero en disco oscila entre 41 MB (`tiny`) y 1,6 GB (`large-v3`); la memoria en ejecucion sera algo mayor que el fichero porque no se reporta.
- GPU recomendadas: no se especifican en el repositorio. El fichero `whisper-large-v3.q8.tstt` (1,6 GB) y `whisper-large-v3-turbo` (823 MB) son candidatos para GPU con 4-8 GB de memoria o superiores, pero no hay datos oficiales de consumo.
- Cabe en GPU de consumo: no se documenta; por tamano de fichero, las variantes `tiny`, `base`, `small` y `medium` y posiblemente `large-v3-turbo` caben en tarjetas de 8 GB o menos, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: `tstt` (CLI, en C99) y el paquete R `audio.tstt`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es propietario de `tstt`, no GGUF.
- Latencia y throughput: no disponibles.
- Requisitos de version: `tstt` 0.4.0 o posterior y `audio.tstt` 0.4.0 o posterior. Audio de entrada a 16 kHz en WAV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bnosac/whisper-tstt` (whisper-large-v3-turbo q8) | no disponible por variante | no disponible | no medido sobre benchmark en esta version | `apache-2.0-and-mit` (MIT para turbo; Apache-2.0 para el resto) | Hugging Face (`.tstt`), uso via `tstt` / `audio.tstt` |
| `openai/whisper-large-v3-turbo` | no disponible en la informacion proporcionada | no disponible | publicadas por OpenAI en su repositorio (no recogidas aqui) | MIT | Hugging Face, Transformers, formato safetensors |
| `openai/whisper-small` (original) | no disponible en la informacion proporcionada | no disponible | publicadas por OpenAI en su repositorio (no recogidas aqui) | Apache-2.0 | Hugging Face, Transformers, formato safetensors |
| `openai/whisper-base` (original) | no disponible en la informacion proporcionada | no disponible | publicadas por OpenAI en su repositorio (no recogidas aqui) | Apache-2.0 | Hugging Face, Transformers, formato safetensors |

La principal diferencia frente a los checkpoints originales no es de arquitectura ni de parametros, sino de formato y motor de ejecucion: `.tstt` int8 con el runtime en C99 `tstt`, en contraste con los `safetensors` originales pensados para PyTorch. No se dispone de datos adicionales de modelos comparables.

## Limitaciones y advertencias

- La conversion a int8 no tiene evaluacion de exactitud publicada; las metricas de los checkpoints originales de OpenAI no deben asumirse intactas.
- El formato `.tstt` exige `tstt` 0.4.0 o posterior y el paquete `audio.tstt` 0.4.0 o posterior; no funciona con llama.cpp, vLLM, Ollama ni la carga estandar de Transformers.
- La entrada debe ser un fichero WAV a 16 kHz; no se documentan codecs adicionales ni streaming.
- `whisper-tiny.en` solo admite ingles y no traduce.
- `whisper-large-v3-turbo` no fue entrenado para traducir voz a ingles segun la model card.
- Licencia distinta por variante: `large-v3-turbo` bajo MIT y el resto bajo Apache-2.0; hay que revisar la condicion concreta antes de uso comercial.
- No es un repositorio oficial de OpenAI; cualquier incidencia sobre calidad de transcripcion debe contrastarse con el checkpoint original correspondiente.
- No hay datos de consumo de memoria, latencia ni throughput en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentado en el repositorio; son los propios de los modelos Whisper originales y deben consultarse en sus model cards.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bnosac/whisper-tstt
- Motor C99 `tstt`: https://github.com/spelabs-ai/tstt
- Paquete R `audio.tstt`: https://github.com/bnosac/audio.tstt
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Articulo "Robust Speech Recognition via Large-Scale Weak Supervision": https://arxiv.org/abs/2212.04356
- Checkpoints base en Hugging Face: `openai/whisper-tiny`, `openai/whisper-tiny.en`, `openai/whisper-base`, `openai/whisper-small`, `openai/whisper-medium`, `openai/whisper-large-v3`, `openai/whisper-large-v3-turbo`
- Licencia (referencia en la model card): https://huggingface.co/bnosac/whisper-tstt/blob/main/README.md#license
- Fichero de sumas de comprobacion: `0.4.0/SHA256SUMS` en el repo
