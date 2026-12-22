# Infinity-io/Voxtral-Mini-4B-Realtime-2602

## Resumen

Voxtral Mini 4B Realtime 2602 es un modelo de reconocimiento automatico del habla (ASR) multilingue y en tiempo real desarrollado por Infinity-io (con arquitectura y documentacion asociadas a Mistral AI). Combina un codificador de audio causal de aproximadamente 970 millones de parametros con un backbone de lenguaje de unos 3,4B de parametros, sumando 4.429.679.360 parametros totales. Su propuesta central es lograr precision comparable a sistemas offline con una latencia inferior a 500 ms.

El modelo esta disenado para transcripcion en streaming nativo: el codificador de audio se entreno desde cero con atencion causal, y tanto el encoder como el LLM emplean sliding window attention para permitir streaming "infinito". El retardo de transcripcion es configurable entre 80 ms y 2,4 s (multiplos de 80 ms, mas 2400 ms como valor aislado), lo que permite ajustar el compromiso entre latencia y precision. Con 480 ms de retardo iguala el rendimiento de los principales modelos offline de codigo abierto y de APIs en tiempo real.

Se publica en BF16 bajo licencia Apache-2.0, lo que facilita tanto la investigacion como el uso comercial, y esta optimizado para despliegue on-device con una tasa superior a 12,5 tokens por segundo. Soporta 13 idiomas: ingles, frances, espanol, aleman, ruso, chino, japones, italiano, portugues, neerlandes, arabe, hindi y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio causal (~970M) + LLM backbone (~3,4B), ambos con sliding window attention; arquitectura de streaming nativo |
| Parametros totales | 4.429.679.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por defecto en vLLM (equivalente a ~3 h de audio; 1 token de texto = 80 ms) |
| Tipos de cuantizacion | No disponible (se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | 13: en, fr, es, de, ru, zh, ja, it, pt, nl, ar, hi, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria vllm; tags: mistral-common, voxtral_realtime) |

## Arquitectura y entrenamiento

Voxtral Mini 4B Realtime se compone de dos bloques: un codificador de audio de aproximadamente 970M de parametros, entrenado desde cero con atencion causal para habilitar el procesamiento en streaming, y un backbone de lenguaje de aproximadamente 3,4B de parametros derivado de mistralai/Ministral-3-3B-Base-2512. Ambos componentes usan sliding window attention, lo que permite sesiones de audio de duracion practicamente ilimitada sin crecimiento cuadratico del coste de atencion.

El modelo procesa audio en tiempo real y emite tokens de texto a razon de un token cada 80 ms, de modo que la longitud de contexto en tokens se corresponde directamente con la duracion del audio (por ejemplo, una reunion de una hora requiere unos 45.000 tokens). El retardo de transcripcion se controla mediante el parametro `transcription_delay_ms` del fichero tekken.json, configurable en multiplos de 80 ms entre 80 y 1200 ms, ademas de 2400 ms como valor independiente. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de audio a texto de alta calidad en tiempo real, con streaming nativo.
- Multilingue: 13 idiomas (en, fr, es, de, ru, zh, ja, it, pt, nl, ar, hi, ko).
- Retardo configurable entre 80 ms y 2,4 s para equilibrar latencia y precision.
- Sesiones de audio de larga duracion gracias a la sliding window attention (hasta ~3 h con la configuracion por defecto de vLLM).
- Integracion con vLLM para despliegue en produccion.
- Soporte de streaming de audio via websockets (recomendado por el autor).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generation ni modo thinking.

## Casos de uso

- Subtitulado en directo: el modelo emite texto con retardos de 240-480 ms, adecuado para generar subtitulos casi sincronizados en retransmisiones, eventos y videoconferencias, con la opcion de reducir el retardo a 80-160 ms cuando prima la inmediatez sobre la precision.
- Asistentes de voz en tiempo real: al soportar streaming nativo y latencias inferiores a 500 ms, puede alimentar pipelines de reconocimiento de voz para asistentes conversacionales que requieren respuesta inmediata del usuario.
- Transcripcion privada de reuniones: con hasta ~3 h de audio por sesion en la configuracion por defecto de vLLM y despliegue on-device, permite transcribir reuniones localmente sin enviar audio a servicios en la nube.
- Actas y notas automaticas multilingues: los 13 idiomas soportados permiten transcribir reuniones internacionales y generar borradores de actas en el idioma original antes de su traduccion o resumen.
- Atencion al cliente por telefono: integrado en centralitas o sistemas IVR, transcribe llamadas en tiempo real para alimentar analitica, deteccion de intenciones o sistemas de agente aumentado.
- Accesibilidad: generacion de subtitulos en directo para personas con discapacidad auditiva en aulas, conferencias y plataformas de video, con despliegue en hardware modesto.
- Analisis de medios y monitorizacion: transcripcion continua de emisiones de radio, television o podcasts para indexacion, busqueda y moderacion de contenido, aprovechando la ventana de contexto larga para sesiones prolongadas.

## Benchmarks y rendimiento

Resultados en Fleurs (tasa de error de palabra, menor es mejor). Se comparan el modelo offline Voxtral Mini Transcribe 2.0 y Voxtral Mini 4B Realtime 2602 a distintos retardos:

| Modelo | Retardo | AVG | Arabe | Aleman | Ingles | Espanol | Frances | Hindi | Italiano | Neerlandes | Portugues | Chino | Japones | Coreano | Ruso |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Voxtral Mini Transcribe 2.0 | Offline | 5,90% | 13,54% | 3,54% | 3,32% | 2,63% | 4,32% | 10,33% | 2,17% | 4,78% | 3,56% | 7,30% | 4,14% | 12,29% | 4,75% |
| Voxtral Mini 4B Realtime 2602 | 480 ms | 8,72% | 22,53% | 6,19% | 4,90% | 3,31% | 6,42% | 12,88% | 3,27% | 7,07% | 5,03% | 10,45% | 9,59% | 15,74% | 6,02% |
| Voxtral Mini 4B Realtime 2602 | 160 ms | 12,60% | 24,33% | 9,50% | 6,46% | 5,34% | 9,75% | 15,28% | 5,59% | 11,39% | 10,01% | 17,67% | 19,17% | 19,81% | 9,53% |
| Voxtral Mini 4B Realtime 2602 | 240 ms | 10,80% | 23,95% | 8,15% | 5,91% | 4,59% | 8,00% | 14,26% | 4,41% | 9,23% | 7,51% | 13,84% | 15,17% | 17,56% | 7,87% |
| Voxtral Mini 4B Realtime 2602 | 960 ms | 7,70% | 20,32% | 4,87% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada se corta en la fila de 960 ms, por lo que solo se muestran los valores disponibles para esa fila. No se dispone de resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se publica en BF16 con 4.429.679.360 parametros, lo que supone aproximadamente 8,9 GB solo en pesos; con overhead de vLLM y la cache KV para contextos largos (hasta 131.072 tokens por defecto), se recomienda reservar del orden de 16-24 GB de VRAM para sesiones prolongadas.
- GPU recomendadas: el modelo esta optimizado para despliegue on-device con hardware minimo; para produccion con vLLM se recomiendan GPUs de datacenter como A100 o H100, aunque el tamano permite GPUs de consumo de gama alta.
- Cabe en GPU de consumo: si, con 4,4B de parametros en BF16 cabe en GPUs como RTX 4090 (24 GB) para sesiones de streaming tipicas; en GPUs con menos VRAM seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM es la libreria oficial (tags: vllm, voxtral_realtime); la model card recomienda websockets para streaming de audio. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: retardo de transcripcion configurable entre 80 ms y 2,4 s (recomendado 480 ms); throughput superior a 12,5 tokens por segundo en tiempo real sobre hardware modesto segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fleurs AVG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime 2602 | 4,43B (encoder ~970M + LLM ~3,4B) | Hasta 131.072 tokens (~3 h de audio) | 8,72% a 480 ms; 12,60% a 160 ms; 10,80% a 240 ms; 7,70% a 960 ms | Apache-2.0 | Hugging Face (Infinity-io), despliegue via vLLM |
| Voxtral Mini Transcribe 2.0 | No disponible | No disponible | 5,90% (offline) | No disponible | No disponible |
| Otros modelos ASR en tiempo real de codigo abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card indica que Voxtral Mini 4B Realtime supera a las lineas base de codigo abierto existentes en tiempo real y que, a 480 ms de retardo, iguala a los principales modelos offline de codigo abierto y a APIs en tiempo real. No se dispone en la informacion proporcionada de cifras concretas de esos modelos comparables.

## Limitaciones y advertencias

- La precision depende fuertemente del retardo configurado: a 160 ms la tasa de error media en Fleurs sube al 12,60%, frente al 8,72% a 480 ms; conviene ajustar el retardo segun el caso de uso.
- Existen diferencias notables entre idiomas: en la fila de 480 ms, el arabe (22,53%), el coreano (15,74%) y el hindi (12,88%) presentan tasas de error muy superiores al ingles (4,90%) o el espanol (3,31%).
- La longitud de contexto practica esta limitada por la preasignacion de parametros RoPE y otros factores de vLLM; aunque en teoria el streaming es ilimitado, en la practica se recomienda el valor por defecto de 131.072 tokens (~3 h).
- El modelo esta orientado exclusivamente a reconocimiento de voz (pipeline automatic-speech-recognition); no se documentan capacidades de generacion de texto libre, razonamiento, codigo ni tool calling.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas en la informacion proporcionada; como todo sistema ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la model card incluye un campo `extra_gated_description` que remite a la politica de privacidad de Mistral AI; conviene revisar las condiciones de acceso al repositorio.
- La informacion disponible no detalla el dataset de entrenamiento ni posibles sesgos derivados de su composicion.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado sin validacion amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Infinity-io/Voxtral-Mini-4B-Realtime-2602
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Blog post: https://mistral.ai/news/voxtral-transcribe-2
- Demo: https://huggingface.co/spaces/mistralai/Voxtral-Mini-Realtime
- Technical report: https://arxiv.org/abs/2602.11298
- Blog de vLLM sobre streaming input: https://blog.vllm.ai/2026/01/31/streaming-realtime.html
- Fichero de configuracion de retardo (tekken.json): https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602/blob/main/tekken.json
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
