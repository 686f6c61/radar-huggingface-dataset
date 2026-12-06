# kasparovabi/drama-3-tr-speaker

## Resumen

Drama 3 Turkish speaker es un modelo derivado de Fish Audio Drama 3, un sistema de texto a voz de 35.000 millones de parametros con arquitectura Mixture-of-Experts (MoE). El autor, kasparovabi, ha destilado el modelo original para conservar unicamente 32 de los 256 expertos enrutados por capa (un 12,5 %), lo que permite ejecutar el par completo (modelo base mas speaker) en una unica GPU de consumo de 16 GB, como una RTX 5070 Ti. El resultado es un speaker especializado en turco que mantiene las capacidades del modelo original, incluidas las indicaciones inline de emocion y direccion.

La relevancia de este trabajo reside en la tecnica de despliegue: los expertos se transmiten directamente desde una unidad NVMe, con los 6.000 expertos mas utilizados mantenidos en RAM fijada (pinned RAM), y el motor de inferencia se ha optimizado con `torch.compile`, captura de grafos CUDA y un head de logits reducido a 4.097 tokens. Esto permite alcanzar entre 2,7 y 3,4 veces velocidad en tiempo real en frases cortas y parrafos, respectivamente, con un pico de VRAM de 14,0 GiB en frases cortas y 15,0 GiB en parrafos.

El modelo se distribuye bajo la licencia comunitaria de Fish Audio y esta etiquetado como `text-to-speech` con idioma `tr`. El repositorio ocupa 4,1 GB y acumula 97 descargas y 7 likes en el momento de la consulta. No es un lanzamiento oficial de Fish Audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con destilacion de expertos; speaker derivado de Drama 3 |
| Parametros totales | 35.000 millones (modelo base Drama 3); speaker con 32 de 256 expertos enrutados por capa (12,5 %) |
| Parametros activos | No disponible (el speaker conserva 32 expertos enrutados por capa, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 en capas densas (opcional, `TTS_FP8=1`); pesos del speaker en FP8 segun tags; no se detallan otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | Fish Audio Community License (`license: other`) |
| Formato de pesos | No disponible (repositorio de 4,1 GB; no se especifica safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un transformer MoE de 35.000 millones de parametros que lee el prompt de texto una vez y genera cada frame de audio de forma autorregresiva. El speaker presentado aqui es un trabajo derivado que conserva 32 de los 256 expertos enrutados en cada capa (12,5 %), destilado a partir del modelo original. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en el entrenamiento sino en el motor de inferencia: los expertos se transmiten desde disco NVMe con una capa de 6.000 expertos en RAM fijada, se aplica `torch.compile` y captura de grafos CUDA al paso por frame (reduciendo de 22,7 ms a 13,6 ms por frame), se limita el calculo de logits a los 4.097 tokens que el head de audio puede muestrear (en lugar del vocabulario completo de 252k) y se agrupan las cargas de expertos en un unico slot contiguo de GPU. Ademas, se explora la intensidad emocional mediante activation steering.

## Capacidades

- Generacion de voz en turco a partir de texto, con sintesis de audio autorregresiva frame a frame.
- Soporte de indicaciones inline de direccion y emocion, heredado de Drama 3.
- Control de intensidad emocional mediante activation steering (experimento documentado por el autor).
- Destilacion de expertos que preserva la distribucion del profesor: KL de 0,066 y NLL de 4,984 frente a 4,973 del Drama 3 sin modificar.
- Ejecucion en una unica GPU de 16 GB con expertos en disco y tier caliente en RAM.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Sintesis de voz en turco para asistentes conversacionales: el modelo genera audio de forma autorregresiva con direcciones de emocion inline, adecuado para respuestas habladas en turco en entornos con GPU de 16 GB.
- Narracion de contenido largo en turco: con 3,2 a 3,4 veces velocidad en tiempo real en parrafos de 16 a 20 segundos, permite generar audiolibros o articulos narrados en una sola GPU de consumo.
- Prototipado de voces para videojuegos y medios: la capacidad de indicaciones inline de emocion permite variar el tono sin reentrenar, util para dialogos de personajes.
- Investigacion en destilacion de MoE para TTS: el trabajo documenta la reduccion de 256 a 32 expertos por capa con metricas de fidelidad al profesor (KL, NLL), sirviendo como referencia metodologica.
- Despliegue en estaciones de trabajo con NVMe: el modo de expertos en disco con tier caliente en RAM permite ejecutar un modelo de 35B en hardware de consumo, util para demos y evaluaciones locales.
- Evaluacion comparativa de TTS en turco: el modelo se ha puntuado con el benchmark publico Freya-TR-Eval (495 frases), lo que facilita comparaciones reproducibles con otros sistemas.
- Generacion de audio con control de emocion: mediante activation steering se puede ajustar la intensidad emocional, aplicable a doblaje y produccion de contenido.

## Benchmarks y rendimiento

Resultados en Freya-TR-Eval (495 frases cotidianas, protocolo de Freya con faster-whisper large-v3, beam 5, normalizacion turca):

| Sistema | WER | CER |
|---|---|---|
| Drama 3 + este speaker, sin guia, expertos en RAM | 2,68 % | 0,70 % |
| Drama 3 + este speaker, fuerza de guia 4, expertos desde disco | 2,78 % | 0,67 % |
| Mismo, con motor del 22 de octubre (compilado, tier caliente) | 2,27 % | 0,62 % |
| Mismo, con capas densas en block FP8 (`TTS_FP8=1`) | 3,29 % | 0,99 % |

Fidelidad al profesor (teacher-forced sobre 200 enunciados de ISSAI TSC):

| | KL al profesor | NLL |
|---|---|---|
| Drama 3 sin modificar | 0 | 4,973 |
| Este speaker | 0,066 | 4,984 |

Rendimiento del motor (fuerza de guia 4, expertos desde disco, motor del 22 de octubre):

| Metrica | Valor |
|---|---|
| Frases cortas (mediana 3,5 s), tier caliente, compilado | 2,7x tiempo real (mediana) |
| Parrafos de 16 a 20 s, mismo setup | 3,2 a 3,4x tiempo real en cinco de seis ejecuciones; 1,9x en una |
| Frases cortas sin tier caliente, compilado | 1,2x tiempo real (mediana) |
| Frases cortas, primera version, modo disco | 0,86x tiempo real |
| Pico de VRAM | 14,0 GiB en frases cortas; 15,0 GiB en parrafos |
| RAM del sistema | 25 GB con tier caliente; 4,9 GB sin el |

## Requisitos de hardware

- VRAM estimada: 14,0 GiB en frases cortas y 15,0 GiB en parrafos (pico medido en RTX 5070 Ti de 16 GB).
- GPU recomendadas: RTX 5070 Ti (16 GB) es la plataforma de referencia; cualquier GPU con al menos 16 GB de VRAM deberia ser suficiente, aunque no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5070 Ti de 16 GB; el modelo esta disenado explicitamente para una unica GPU de 16 GB.
- Almacenamiento: unidad NVMe (Samsung 990 EVO Plus en las pruebas) para transmitir expertos desde disco.
- RAM del sistema: 25 GB con tier caliente de 6.000 expertos; 4,9 GB sin el. En Windows, el commit charge anade unos 20 GB adicionales, por lo que conviene mantener habilitado el archivo de paginacion.
- Opciones de despliegue: motor propio del autor con `torch.compile` y captura de grafos CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,7x tiempo real en frases cortas (mediana) y 3,2 a 3,4x en parrafos con tier caliente; 1,2x sin tier caliente; 0,86x en la primera version en modo disco. El paso por frame paso de 22,7 ms a 13,6 ms tras la optimizacion.
- Space de demostracion en ZeroGPU disponible en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Freya-TR-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama 3 + este speaker | 35B (MoE, 32/256 expertos) | No disponible | 2,27 % (mejor config.) | Fish Audio Community License | Hugging Face, Space ZeroGPU |
| FreyaTTS-small | 183M | No disponible | 8,0 % | No disponible | Referencia en paper de Freya |
| XTTS-v2 | No disponible | No disponible | 11,1 % | No disponible | Referencia en paper de Freya |

Nota: FreyaTTS-small y XTTS-v2 son modelos mucho mas pequenos y rapidos, construidos para un proposito distinto, por lo que la comparacion no es equivalente en coste computacional.

## Limitaciones y advertencias

- El modelo solo soporta turco; no se documentan otros idiomas.
- La licencia es la Fish Audio Community License, no una licencia open source estandar; es necesario revisar sus terminos para uso comercial.
- No es un lanzamiento oficial de Fish Audio y la empresa no lo patrocina ni respalda.
- El modo FP8 en capas densas degrada el WER de 2,27 % a 3,29 % y el CER de 0,62 % a 0,99 %, por lo que viene desactivado por defecto.
- Cada fila de resultados corresponde a una unica ejecucion con temperatura 1,0, por lo que diferencias de decimas de punto estan dentro del ruido de muestreo.
- Los errores restantes se concentran en nombres propios y espaciado de sufijos.
- En una ejecucion con FP8, una frase de 495 se alargo hasta 25 s con transcripcion deficiente.
- El rendimiento depende fuertemente del almacenamiento NVMe y de la RAM del sistema; sin tier caliente la velocidad cae a 1,2x tiempo real.
- En Windows, el commit charge adicional de unos 20 GB exige mantener el archivo de paginacion activo.
- No se documentan sesgos especificos, riesgo de alucinacion en texto ni limitaciones de contexto mas alla de las indicadas.
- El prefetch de expertos de la siguiente capa acierta entre el 80 y el 90 %, pero los fallos desalojan expertos aun necesarios, lo que puede afectar a la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kasparovabi/drama-3-tr-speaker
- Space de demostracion: https://huggingface.co/spaces/kasparovabi/drama-3-tr-speaker
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Blog del autor (blog.md en el repo) y version en dev.to: https://dev.to/kasparovabi/teaching-a-35b-voice-model-to-speak-turkish-on-one-16-gb-card-1ppl
- Version en turco en Medium: https://medium.com/@snth9/35-milyar-parametrelik-ses-modelini-tek-16-gb-kartta-t%C3%BCrk%C3%A7e-konu%C5%9Fturmak-246e3f624260
- Dataset Freya-TR-Eval: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Paper de Freya-TR-Eval: https://arxiv.org/abs/2607.09530
