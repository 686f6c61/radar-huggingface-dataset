# Muesli-HQ/muesli-pro-asr-v1-metal-q8

## Resumen

Muesli Pro ASR v1 (Metal 4 q8) es un paquete de pesos en formato nativo para Metal 4 del modelo Muesli Pro ASR v1, un sistema de reconocimiento automatico del habla (ASR) en ingles derivado de LFM3-Audio-2B mediante ajuste fino, orientado a dictado y limpieza de transcripciones. Lo publica el usuario Muesli-HQ en Hugging Face y esta pensado especificamente para ejecutarse en macOS 26 o superior sobre Apple Silicon, aprovechando las APIs de Metal 4.

El repositorio no distribuye un modelo en el sentido tradicional, sino un bundle de pesos cuantizados en `int8` simetrico por fila (`q8`) con alineacion de pagina en un fichero `weights.bin`, disenado para ejecucion GPU con `mmap` de copia cero. Segun la model card, el pico de RAM fisica es de aproximadamente 505 MB, frente a los aproximadamente 2,5 GB que requeriria una version en MLX, lo que lo hace atractivo para equipos con memoria unificada limitada.

La relevancia de esta publicacion es acotada: se trata de un artefacto de despliegue ligado a un runtime concreto (Metal 4), a una plataforma concreta (Apple Silicon con macOS 26+) y a un encoder de audio externo publicado por separado. No hay informacion publica sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: LFM3-Audio-2B, ajustado para ASR en ingles) |
| Parametros totales | No disponible (el modelo base se denomina "2B" en la model card, sin confirmacion de recuento exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `int8` simetrico por fila (`q8`), fichero `weights.bin` alineado a pagina para `mmap` de copia cero |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | Bundle nativo Metal 4 (`weights.bin`); encoder de audio separado en Core ML (`AudioEncoder-fp16.mlmodelc`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card indica que Muesli Pro ASR v1 es un ajuste fino de LFM3-Audio-2B para dictado en ingles y limpieza de texto, lo que implica un modelo multimodal audio-texto con un encoder de audio y un decodificador de lenguaje. El paquete distribuido en este repositorio contiene unicamente los pesos cuantizados del decodificador o del modelo principal en formato Metal 4; el encoder de audio se obtiene por separado del repositorio `FluidInference/lfm3-audio-2b-coreml`, con el artefacto `AudioEncoder-fp16.mlmodelc` y configuracion `n96`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas mas alla de la cuantizacion `int8` por fila y la alineacion de pagina para ejecucion GPU sin copias. Tampoco se documenta el proceso de ajuste fino que convierte el modelo base en un sistema de dictado con limpieza de transcripciones.

## Capacidades

- Reconocimiento automatico del habla en ingles (`automatic-speech-recognition`), orientado a dictado.
- Limpieza de transcripciones: la model card menciona explicitamente "English dictation and cleanup", es decir, normalizacion y correccion del texto transcrito.
- Ejecucion nativa en GPU mediante Metal 4 sobre Apple Silicon, con pesos `int8` y `mmap` de copia cero.
- Integracion con encoder de audio Core ML separado (`AudioEncoder-fp16.mlmodelc`, `n96`).
- Soporte multilingue: limitado a ingles segun los metadatos.
- Tool calling, function calling, agentes, vision, audio generativo, modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Dictado en macOS: integracion en aplicaciones nativas de macOS 26+ que necesiten transcripcion en tiempo real con un consumo de memoria de aproximadamente 505 MB, adecuado para MacBook Air y equipos con memoria unificada de 8 GB.
- Transcripcion de reuniones y notas de voz: el modelo esta ajustado para dictado y limpieza, por lo que puede producir texto con puntuacion y formato normalizados sin postprocesado adicional.
- Subtitulado de contenido en ingles: uso en pipelines locales de generacion de subtitulos donde la privacidad impide enviar audio a servicios en la nube.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse en GPU local con Metal 4 y pesos `q8`, permite mantener la transcripcion dentro del dispositivo.
- Herramientas de accesibilidad: dictado por voz para usuarios con movilidad reducida en entornos macOS, con baja latencia al evitar llamadas de red.
- Procesamiento por lotes de archivos de audio en ingles: el bajo pico de RAM permite procesar colas de ficheros en paralelo en un solo equipo Apple Silicon sin agotar la memoria unificada.
- Prototipado de pipelines ASR en investigacion: util para comparar la variante Metal 4 `q8` frente a la version MLX en terminos de memoria y velocidad en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una comparacion de consumo de memoria: aproximadamente 505 MB de pico de RAM fisica para la variante Metal 4 `q8`, frente a aproximadamente 2,5 GB para la variante MLX. No se proporcionan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- Plataforma: macOS 26 o superior sobre Apple Silicon (requisito explicito de Metal 4).
- VRAM/RAM estimada: aproximadamente 505 MB de pico de RAM fisica para los pesos `q8` segun la model card; el encoder de audio Core ML anade consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU integrada en chips Apple Silicon compatibles con Metal 4; no se especifican modelos concretos (M1, M2, M3, M4) en la documentacion.
- Compatibilidad con GPU de consumo: si, en el ecosistema Apple Silicon; no aplica a GPU NVIDIA o AMD de escritorio, ya que el bundle es especifico de Metal.
- Opciones de despliegue: runtime propio sobre Metal 4 con `mmap` de copia cero y encoder Core ML; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muesli Pro ASR v1 (Metal 4 q8) | No disponible (base "2B") | No disponible | Ingles | LFM Open License v1.0 | macOS 26+ / Apple Silicon |
| Whisper large-v3 | 1,55 mil millones | 30 s de audio por ventana | Multilingue | MIT | Multiplataforma (PyTorch, CTranslate2, etc.) |
| Muesli Pro ASR v1 (variante MLX) | No disponible (base "2B") | No disponible | Ingles | LFM Open License v1.0 | Apple Silicon via MLX |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y plataforma segun la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se debe esperar calidad en otros idiomas.
- La licencia es LFM Open License v1.0, no una licencia permisiva estandar; es necesario revisar el fichero `LICENSE` antes de cualquier uso comercial.
- El bundle esta atado a macOS 26+ y Metal 4, lo que excluye versiones anteriores de macOS y cualquier hardware que no sea Apple Silicon.
- Requiere un encoder de audio externo (`FluidInference/lfm3-audio-2b-coreml`); el repositorio no es autosuficiente para inferencia.
- No hay informacion publica sobre sesgos, tasas de alucinacion, robustez ante ruido o acentos, ni evaluacion de calidad de transcripcion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-12; no hay evidencia de uso o validacion por parte de la comunidad.
- Al ser una cuantizacion `int8`, es esperable una degradacion de precision frente a los pesos originales, aunque no se cuantifica en la informacion disponible.
- No se documentan limitaciones de longitud de audio ni de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Muesli-HQ/muesli-pro-asr-v1-metal-q8
- Encoder de audio Core ML: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Licencia LFM Open License v1.0: incluida en el fichero `LICENSE` del repositorio (no se proporciona URL externa en la informacion disponible)
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden al alimento "muesli" y no guardan relacion con este sistema ASR.
