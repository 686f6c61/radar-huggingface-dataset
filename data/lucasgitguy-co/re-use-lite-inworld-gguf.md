# Lucasgitguy-co/RE-USE-Lite-Inworld-GGUF

## Resumen

RE-USE-Lite-Inworld-GGUF es la version cuantizada en formato GGUF del modelo RE-USE-Lite-Inworld, un sistema de mejora de voz (speech enhancement) que opera como tarea audio-a-audio: recibe una senal de voz con ruido y devuelve la misma senal con el ruido suprimido. Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia OpenMDW-1.1. El modelo base esta etiquetado con la familia `nemotron_reuse` y emplea una arquitectura basada en Mamba, lo que lo aleja de los transformers clasicos y lo orienta a procesamiento secuencial eficiente de audio.

La relevancia de esta ficha esta en su naturaleza: no es un modelo de lenguaje, sino un modelo de senal de audio con solo 2.382.659 parametros (unos 2,4 millones), extremadamente pequeno para los estandares actuales. Su interes practico reside en que puede ejecutarse en CPU mediante la herramienta audio.cpp (familia `reuse`), sin necesidad de GPU, lo que lo hace apto para entornos embebidos, preprocesado en pipelines de ASR o limpieza de audio en tiempo casi real.

La version GGUF se publico en diciembre de 2026 y esta pensada para inferencia ligera y portable. El autor reporta que la salida coincide estrechamente con la del modelo PyTorch original, de modo que las metricas de calidad del modelo base son aplicables a esta copia cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (familia `nemotron_reuse`), audio-a-audio |
| Parametros totales | 2.382.659 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW-1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (original en safetensors; tambien existe version MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura basada en Mamba, un modelo de espacio de estados (SSM) selectivo que procesa secuencias con coste lineal en lugar de la atencion cuadratica de los transformers. En el contexto de mejora de voz, esto permite manejar clips de audio de duracion variable de forma eficiente y con menor huella de memoria, algo coherente con un modelo de apenas 2,4 millones de parametros. La tarea declarada es audio-to-audio: la entrada y la salida son formas de onda, no texto.

El modelo base se entreno sobre el dataset VoiceBank-DEMAND-16k (JacobLinCool/VoiceBank-DEMAND-16k), un corpus estandar de mejora de voz con pares ruido/limpio a 16 kHz. El autor indica que el repositorio incluye documentacion de calibracion (`calibration/README.md`) y de entrenamiento y fine-tuning (`training/`), asi como herramientas de calibracion (lvw-calibrate) y scripts de entrenamiento y evaluacion en el repositorio de GitHub. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma tipica a un modelo de senal).

## Capacidades

- Mejora de voz (speech enhancement): suprime ruido de fondo de una senal de voz y devuelve el audio limpio.
- Procesamiento audio-a-audio: entrada y salida en formato de onda (WAV), sin conversion a texto.
- Operacion en CPU: disenado para ejecutarse sin GPU mediante audio.cpp.
- Procesamiento de clips de duracion variable (el benchmark usa clips de 3 a 11 segundos).
- Modelo de senal ligero (2,4 M de parametros), apto para entornos con recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de modo thinking, vision ni audio-texto.

## Casos de uso

- Preprocesado para ASR: limpiar el audio de entrada antes de pasarlo a un sistema de reconocimiento de voz, reduciendo el ruido y mejorando la tasa de acierto en entornos ruidosos; su ligereza permite encadenarlo sin coste apreciable.
- Limpieza de grabaciones de reuniones y llamadas: eliminar ruido ambiental de grabaciones de 3 a 11 segundos o clips mas largos procesados por tramos, ejecutandose en CPU en servidores sin GPU.
- Pipelines de voz en dispositivos embebidos: al pesar apenas 2,4 M de parametros y correr en CPU con audio.cpp, puede integrarse en dispositivos de borde (Raspberry Pi, moviles) para mejora de voz en tiempo casi real.
- Preparacion de datasets de audio: normalizar y limpiar corpus de voz ruidosos antes de usarlos para entrenar otros modelos de ASR o TTS.
- Transcripcion de podcasts y contenido web: limpiar el audio descargado antes de la transcripcion automatica, mejorando la calidad del texto resultante.
- Prototipado e investigacion en mejora de voz: servir como linea base reproducible y ligera para comparar tecnicas de enhancement, con scripts de evaluacion y calibracion disponibles en el repositorio.

## Benchmarks y rendimiento

El autor publica una unica metrica de fidelidad de formato, no de calidad de mejora. Se midio el 2026-12-08 contra el modelo PyTorch original (commit `cf82b44`) en CPU, sobre ocho clips de voz ruidosa (hablantes de LibriTTS-R test-clean mezclados con ruido MUSAN a 0-10 dB, de 3 a 11 s), usando la relacion senal-a-diferencia de la salida mejorada (mayor es mas cercano; a 40 dB la diferencia es el 1 % de la amplitud de la senal).

| Formato | Minimo | Media |
|---|---:|---:|
| GGUF (`model.gguf`, audio.cpp CPU) | 72,2 dB | 76,3 dB |

El autor indica que la salida coincide estrechamente con PyTorch y que, por tanto, los resultados de calidad de la model card de RE-USE-Lite-Inworld son aplicables a esta copia. No se han publicado en la informacion disponible resultados de benchmarks de calidad (PESQ, STOI, SI-SDR) para este repositorio concreto.

## Requisitos de hardware

- VRAM estimada: no aplica en la ruta principal; el modelo esta pensado para CPU y su tamano (2,4 M de parametros) implica una huella de memoria minima (del orden de decenas de MB segun cuantizacion, dato no confirmado en la informacion disponible).
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU consumer (por ejemplo, RTX 4090) seria sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: audio.cpp (`audiocpp_cli --task s2s --family reuse --model model.gguf --backend cpu --audio in.wav --out out.wav`); existe tambien una version MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RE-USE-Lite-Inworld-GGUF | 2,4 M | Mejora de voz (audio-a-audio) | no disponible | OpenMDW-1.1 | GGUF, MLX |
| RE-USE-Lite-Inworld (original) | 2,4 M | Mejora de voz | no disponible | OpenMDW-1.1 | safetensors |
| Modelos de speech enhancement de mayor tamano (p. ej., Demucs, DeepFilterNet) | no disponible | Mejora de voz / separacion | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativos con alternativas de la misma categoria; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Es un modelo de senal, no de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Entrenado sobre VoiceBank-DEMAND-16k; puede generalizar mal a dominios de ruido o tipos de microfono no representados en ese corpus.
- Riesgo de artefactos o sobre-suavizado en la senal mejorada, habitual en modelos de enhancement pequenos; no se documentan metricas perceptuales (PESQ/STOI) en esta ficha.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como "other" con nombre `openmdw-1.1`.
- Las variantes de cuantizacion GGUF concretas no estan detalladas en la informacion disponible; conviene verificar los archivos del repositorio.
- El repositorio figura con 0,0 GB de tamano y 129 descargas, lo que sugiere un proyecto de autor individual sin validacion comunitaria extensa (0 likes).
- No se han publicado resultados de benchmarks de calidad en la informacion disponible; el dato de 76,3 dB mide fidelidad respecto a PyTorch, no calidad de mejora.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-GGUF
- Modelo base (original): https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld
- Version MLX: https://huggingface.co/Lucasgitguy-co/RE-USE-Lite-Inworld-MLX
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/re-use-lite-inworld
- Herramienta de inferencia audio.cpp: https://github.com/0xShug0/audio.cpp
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Repositorio lvw-clone (scripts de benchmark): https://github.com/Gitguy268/lvw-clone
- Dataset VoiceBank-DEMAND-16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
