# marcelolx/whistle-ptbr

## Resumen

Whistle PT-BR es un modelo de reconocimiento automatico del habla (ASR) en portugues de Brasil disenado para inferencia en dispositivo (on-device) y entornos de borde. Lo desarrolla el autor independiente marcelolx como un ajuste fino del modelo base Cactus-Compute/whistle, una arquitectura compacta de 55,15 millones de parametros publicada bajo licencia Apache-2.0. El resultado es un checkpoint cuantizado en formato CQ4 (W4A8) de apenas 28,10 MiB, pensado para ejecutarse en CPU sin GPU.

El modelo resuelve la transcripcion de voz en portugues brasileno con un coste computacional minimo: declara un 16,26 % de WER y un 6,99 % de CER en el conjunto de test completo de FLEURS pt_br (909 clips) y un 20,67 % de WER en Common Voice 17 pt (300 clips). Segun el autor, funciona a unas 22-27 veces el tiempo real en CPU y es 4,9 veces mas pequeno que faster-whisper-base (138,5 MiB). Es relevante ahora porque demuestra que un modelo ASR de calidad razonable para una lengua concreta puede caber en decenas de megabytes y ejecutarse localmente, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cactus-Compute/whistle, encoder-decoder de reconocimiento del habla) |
| Parametros totales | 55,15 M (base); 55,38 M tras QAT |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, no de lenguaje) |
| Tipos de cuantizacion | W4A8 (CQ4), KV8; checkpoint `.cact` de 29.468.063 bytes |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (formato nativo de Cactus Compute); el modelo base usa safetensors |

## Arquitectura y entrenamiento

Whistle PT-BR parte del checkpoint `whistle_cq4.safetensors` de Cactus-Compute/whistle (55,15 M de parametros, Apache-2.0) y se ajusta con un entrenamiento de cuantizacion consciente (QAT) multietapa de modelo completo en W4A8 mas KV8, implementado mediante un port en PyTorch CUDA del modelo original. El tokenizador se amplia con 436 piezas SentencePiece nativas de portugues (`pt_tokens.txt`) que cubren todos los caracteres acentuados y morfemas frecuentes del portugues brasileno, mas una etiqueta de idioma `<|pt|>`, hasta un total de 8.628 tokens de texto; segun el autor, esto reduce el numero de tokens PT-BR en torno a un 45 %.

El entrenamiento utiliza aproximadamente 622 horas de voz en portugues con licencias permisivas (CC-BY 3.0, CC-BY 4.0, CC0 1.0 y MIT), procedentes de FLEURS, YODAS-Granary, BRSpeech, Common Voice 17 y 22, Multilingual LibriSpeech y CETUC. Se aplican tecnicas de aumento de datos como SpecAugment, reverberacion de sala simulada, ecualizacion de hablante y microfono y ruido ambiental coloreado. Destacan el uso de EMA en RAM de CPU, Hybrid Muon CQ W4A8 QAT, una alineacion auxiliar CTC del encoder solo durante entrenamiento y una etapa de desruido de corpus guiada por perdida con reparacion mediante destilacion secuencial de `large-v3-turbo` (variante `v10_clean_ctc_muon`).

## Capacidades

- Transcripcion de voz a texto en portugues de Brasil, con soporte de todos los caracteres acentuados.
- Inferencia en dispositivo y en CPU, sin necesidad de GPU.
- Decodificacion voraz (greedy) con etiqueta de idioma explicita (`language="pt"`).
- Ejecucion a velocidad superior al tiempo real (22-27x RTF segun el autor).
- Robustez frente a ruido ambiental y variacion de hablante (entrenado con reverberacion simulada, ruido coloreado y ecualizacion).
- No dispone de tool calling, modo de razonamiento, vision, audio generativo ni capacidades de agente; es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado y transcripcion local en aplicaciones de escritorio: el modelo cabe en 28 MiB y corre en CPU, por lo que puede integrarse en un reproductor o editor de video para generar subtitulos en portugues sin enviar audio a la nube.
- Notas de voz transcritas en movil o dispositivo de borde: su tamano reducido y su RTF de 0,0367-0,0452 permiten transcribir grabaciones en tiempo real en hardware modesto.
- Atencion al cliente con grabaciones: transcripcion de llamadas o mensajes de voz para su indexacion y analisis posterior, con la ventaja de que los datos no salen del equipo.
- Sistemas de accesibilidad: dictado por voz en portugues para personas con movilidad reducida, ejecutandose en el propio dispositivo.
- Investigacion en ASR de bajo recurso: el repositorio incluye codigo de entrenamiento, benchmarks y guia de replicacion, lo que lo convierte en una base para experimentar con otras variantes linguisticas.
- Pipelines de datos a gran escala: transcripcion masiva de corpus de audio en portugues en servidores CPU sin GPU, aprovechando su bajo consumo de memoria (28 MiB de pesos).
- Prototipado de asistentes de voz embebidos: como componente ASR dentro de un sistema de comandos por voz en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Evaluacion en CPU con decodificacion voraz.

| Conjunto | WER (%) | CER (%) | RTF | p50 (ms) |
|---|---:|---:|---:|---:|
| FLEURS pt_br test (909 clips) | 16,26 | 6,99 | 0,0452 | 527,2 |
| Common Voice 17 pt test (300 clips) | 20,67 | 7,70 | 0,0367 | 167,1 |
| FLEURS pt_br Speaker-Sim (909 clips) | 20,92 | 9,27 | no disponible | no disponible |
| Common Voice 17 pt Speaker-Sim (300 clips) | 27,64 | 11,28 | no disponible | no disponible |
| Media de 4 benchmarks (2.418 clips) | 21,37 | no disponible | no disponible | no disponible |

Comparativa en subconjunto (150 clips limpios / 100 con simulacion de hablante por conjunto) frente a Whisper en CPU:

| Modelo | Tamano (MiB) | FLEURS limpio WER % | CV17 limpio WER % | FLEURS sim. WER % | CV17 sim. WER % | Media 4 WER % | CV17 p50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cactus-Compute/whistle (zero-shot `es`) | 16,90 | 97,63 | 92,73 | no disponible | no disponible | no disponible | 290,5 ms |
| faster-whisper-tiny (int8 CPU) | 72,04 | 25,21 | 40,86 | 35,99 | 51,60 | 38,42 | 367,8 ms |
| faster-whisper-base (int8 CPU) | 138,49 | 16,65 | 30,37 | 22,50 | 35,73 | 26,31 | 674,8 ms |
| whistle-ptbr (v5_soup, version anterior) | 28,10 | 18,90 | 22,46 | 24,42 | 25,65 | 22,86 | 152,1 ms |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint ocupa 29.468.063 bytes (28,10 MiB) en memoria.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna, incluso en dispositivos de borde.
- Opciones de despliegue: paquete `cactus-compute` (inferencia nativa) y descarga desde Hugging Face con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0367 en Common Voice 17 y 0,0452 en FLEURS, es decir, 22-27 veces mas rapido que el tiempo real en CPU. Latencia mediana de 167,1 ms (CV17) y 527,2 ms (FLEURS).

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | WER FLEURS limpio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| whistle-ptbr (v10) | 28,10 MiB | pt-BR | 16,26 % | Apache-2.0 | Hugging Face |
| faster-whisper-base | 138,49 MiB | multilingue | 16,65 % | MIT | Hugging Face |
| faster-whisper-tiny | 72,04 MiB | multilingue | 25,21 % | MIT | Hugging Face |
| Cactus-Compute/whistle (zero-shot) | 16,90 MiB | es | 97,63 % | Apache-2.0 | Hugging Face |

Whistle PT-BR ofrece un WER comparable a faster-whisper-base en FLEURS limpio con un tamano 4,9 veces menor, y supera ampliamente a faster-whisper-tiny y al modelo base sin ajuste en portugues. En Common Voice 17 limpio, faster-whisper-base obtiene 30,37 % frente al 20,67 % de whistle-ptbr, aunque la comparacion se realiza sobre subconjuntos distintos (150 clips frente a 300).

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente.
- El modelo solo cubre portugues (pt-BR); no soporta otros idiomas.
- En condiciones de simulacion de hablante (Speaker-Sim) el WER sube a 20,92 % en FLEURS y 27,64 % en Common Voice 17, lo que indica degradacion con variacion acustica.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no representados en el corpus de entrenamiento.
- El formato `.cact` es especifico de Cactus Compute; no es directamente compatible con ecosistemas estandar como GGUF o ONNX.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento tienen sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- No se dispone de informacion sobre sesgos demograficos ni sobre el rendimiento en dominios especializados (medico, legal, tecnico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcelolx/whistle-ptbr
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Codigo de entrenamiento y replicacion: https://github.com/marcelolx/whistle-ptbr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17: https://huggingface.co/datasets/fsicoli/common_voice_17_0
