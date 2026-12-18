# debdut/sensevoice-small-bf16

## Resumen

SenseVoiceSmall (MLX BF16) es una conversion al formato MLX en precision bfloat16 del modelo upstream `FunAudioLLM/SenseVoiceSmall`, un modelo de reconocimiento automatico del habla (ASR) desarrollado por FunAudioLLM. El repositorio, publicado por el usuario `debdut`, contiene unicamente los pesos convertidos para su ejecucion en Apple Silicon mediante MLX, con un total de 233.999.167 parametros y un tamano en disco de 468,1 MB.

El modelo resuelve tareas de transcripcion de audio a texto en cinco idiomas (chino, ingles, japones, coreano y cantonés), con soporte para marcas de tiempo, inverso de normalizacion de texto (ITN) y deteccion automatica o forzada de idioma mediante un prompt. Es relevante para desarrolladores que necesitan un ASR ligero y de alta velocidad en hardware Apple, dado que el autor reporta un RTFx de 152,1 y un pico de memoria de 661,0 MB.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio, que es muy escueta y no documenta arquitectura interna, datos de entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el upstream SenseVoiceSmall emplea SAN-M CTC segun la model card) |
| Parametros totales | 233.999.167 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (formato MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (`zh`), ingles (`en`), japones (`ja`), coreano (`ko`), cantonés (`yue`) |
| Licencia | no disponible |
| Formato de pesos | MLX (BF16), safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo emplea SAN-M CTC (Self-Attention Network with Memory y Connectionist Temporal Classification), una arquitectura de atencion con memoria orientada a transcripcion de voz. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el proceso de entrenamiento: no hay informacion sobre volumen de tokens de audio, composicion del dataset, ni sobre si se aplico RLHF, DPO o alguna tecnica de ajuste supervisado.

La unica innovacion tecnica documentada en el repositorio es la conversion a MLX en bfloat16 para ejecucion nativa en Apple Silicon, junto con el soporte de prompt de idioma (`--lang`), conmutador de ITN (`--no-itn`) y marcas de tiempo (`--timestamps`). No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino, ingles, japones, coreano y cantonés.
- Deteccion de idioma automatica o forzada mediante el parametro `--lang`.
- Generacion de marcas de tiempo por segmento con la opcion `--timestamps`.
- Inverso de normalizacion de texto (ITN) activable o desactivable con `--no-itn`.
- Decodificacion CTC (SAN-M CTC) segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio generativo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y entrevistas en ingles o chino: el modelo puede procesar audio de forma local en un Mac con Apple Silicon gracias a su formato MLX y a un pico de memoria de 661,0 MB, sin necesidad de GPU dedicada.
- Subtitulado automatico de video: la opcion `--timestamps` permite obtener marcas temporales por segmento, utiles para generar ficheros de subtitulos en pipelines de postproduccion.
- Dictado y entrada de voz en aplicaciones de escritorio para macOS: el bajo tiempo de carga (0,02 s) y el RTFx de 152,1 lo hacen adecuado para transcripcion casi en tiempo real en local.
- Procesamiento por lotes de archivos de audio en servidores Apple: el modelo puede integrarse en scripts que recorran directorios de audio y generen transcripciones con el idioma forzado mediante `--lang`.
- Normalizacion de transcripciones para analitica: el conmutador `--no-itn` permite elegir entre texto normalizado (numeros, fechas) o transcripcion literal, lo que facilita tareas de busqueda y mineria de texto.
- Prototipado de sistemas ASR multilingues en entornos de investigacion: al cubrir cinco idiomas con un unico checkpoint de 469 MB, sirve para comparar calidad por idioma antes de escalar a modelos mayores.
- Evaluacion comparativa de ASR en Apple Silicon: el repositorio incluye metricas de WER y CER por idioma, lo que permite reproducir y comparar el rendimiento frente a otras implementaciones.

## Benchmarks y rendimiento

La model card del repositorio publica las siguientes metricas:

| Metrica | Valor |
|---|---|
| Tamano en disco | 468,1 MB |
| Memoria pico | 661,0 MB |
| Tiempo de carga | 0,02 s |
| RTFx | 152,1 |
| WER global | 36,86 % |
| CER global | 11,08 % |
| WER / CER en `en` | 5,77 % / 2,40 % |
| WER / CER en `ja` | 95,45 % / 11,05 % |
| WER / CER en `ko` | 44,64 % / 12,89 % |
| WER / CER en `yue` | 100,00 % / 38,16 % |
| WER / CER en `zh` | 72,50 % / 9,55 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 661,0 MB segun la model card; el tamano en disco de los pesos es de 468,1 MB.
- Hardware objetivo: Apple Silicon (formato MLX); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en cualquier Mac con Apple Silicon, incluidos equipos con 8 GB de memoria unificada.
- Opciones de despliegue: el repositorio incluye un script de inferencia (`scripts/sensevoice_mlx_infer.py`) y descarga mediante `hf download` con `HF_ENDPOINT` local; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 152,1 y tiempo de carga de 0,02 s segun la model card; no se detallan condiciones de medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall (MLX BF16) | 233.999.167 | no disponible | WER global 36,86 %; CER global 11,08 % | no disponible | Hugging Face (repo `debdut/sensevoice-small-bf16`) |
| SenseVoiceSmall (upstream) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (`FunAudioLLM/SenseVoiceSmall`) |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos ASR concretos.

## Limitaciones y advertencias

- El WER global es alto (36,86 %) y especialmente elevado en `ja` (95,45 %), `yue` (100,00 %) y `zh` (72,50 %), lo que indica un rendimiento muy desigual entre idiomas; solo el ingles presenta cifras competitivas (5,77 % WER).
- No se documenta la licencia del modelo ni del repositorio, por lo que el uso comercial no puede verificarse.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto.
- El formato MLX restringe la ejecucion a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- La model card no documenta el dataset de evaluacion ni las condiciones bajo las que se obtuvieron las metricas, lo que limita la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta pipeline en el Hub.
- Al ser una conversion de terceros del modelo upstream, el mantenimiento y la actualizacion dependen del autor del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/debdut/sensevoice-small-bf16
- Modelo upstream: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
