# kikyo0114/Sarashina-FD-STS

## Resumen
Sarashina-FD-STS es un modelo experimental de dialogo por voz en japones con arquitectura full-duplex, desarrollado por el usuario kikyo0114 sobre el modelo de lenguaje sbintuitions/sarashina2.2-1b-instruct-v0.1. Su caracteristica principal es que mantiene la escucha y el habla de forma simultanea: en lugar de segmentar turnos con un detector de actividad vocal (VAD), el modelo decide cada 80 ms si habla, calla o empieza a hablar, y emite audio directamente sin pasar por una etapa de transcripcion intermedia.

El sistema encadena un codificador de audio congelado (Nemotron 3.5 ASR Streaming, con 480 ms de lookahead), dos adaptadores de "oido" (texto y audio), el LM base afinado en su totalidad (24 capas), un modulo Voicer que construye representaciones latentes de voz a partir de los estados internos de las capas 6 y 24, y un decodificador Semantic-DACVAE-Japanese-32dim que genera onda a 48 kHz. Los pesos publicados suman aproximadamente 1,5B de parametros (1,43B en `lm.safetensors`, 66,5M en `voicer.safetensors`) y el repositorio ocupa 6,0 GB.

Es relevante porque demuestra un flujo audio-a-audio en tiempo real (unos 28 ms de computo por trama de 80 ms en una RTX 3090) sin arquitectura de turnos, algo poco habitual en modelos abiertos de este tamano. No obstante, es un experimento no oficial de un autor individual, entrenado con audio sintetico y orientado a charla informal en japones, no a tareas de conocimiento o instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline full-duplex audio-a-audio: encoder de audio congelado (Nemotron 3.5 ASR Streaming, lookahead 480 ms) + adaptadores de oido + LM transformer de 24 capas + Voicer (transformer con cabeza de rectified flow) + decoder Semantic-DACVAE-Japanese-32dim (48 kHz) |
| Parametros totales | Aproximadamente 1,5B (LM con adaptadores de oido: ~1,43B; Voicer: ~66,5M). El encoder y el decoder no se publican en el repo y se descargan aparte |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors sin cuantizar) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 (pesos); el modelo base sarashina2.2-1b-instruct-v0.1 es MIT |
| Formato de pesos | safetensors (`lm.safetensors`, `voicer.safetensors`) |

## Arquitectura y entrenamiento
El modelo hereda el LM Sarashina 2.2 de 1B y lo reentrena por completo con adaptadores de entrada. La voz del interlocutor entra a 16 kHz, se codifica con el encoder de Nemotron 3.5 ASR Streaming y se proyecta mediante dos adaptadores ("oido de texto" y "oido de audio"). El LM genera tokens de texto, PAD y EPAD; a partir de sus estados internos, el Voicer crea una representacion latente de voz que decodifica a 48 kHz con un VAE de audio. Los dos ficheros de pesos estan entrenados conjuntamente y no son intercambiables. El modelo decide acciones a una cadencia de 80 ms y no usa VAD externo.

Los datos son enteramente sinteticos (generados con Irodori-TTS-600M-v3-VoiceDesign y similares, sin referenciar personas reales). Se usan 13.583 dialogos de RealPersonaChat (CC BY-SA 4.0) para texto, de los cuales 6.000 se transforman en audio para LM, adaptadores y Voicer; 1.410 pares de spoken-magpie-ja (Apache 2.0), reescritos en lenguaje hablado con Gemma 4, para texto y texto de lectura del Voicer; y guiones propios de dos hablantes generados con Gemma 4 26B-A4B, incluidas discusiones. A RealPersonaChat se le anaden marcas de tiempo de emision y backchannels sinteticos. No se informa de RLHF ni DPO.

## Capacidades
- Dialogo full-duplex en japonés: escucha y habla simultaneamente, sin segmentacion de turnos ni VAD.
- Audio-a-audio directo: no transcribe la voz del usuario antes de generar la respuesta (salvo la salida textual que el propio modelo emite).
- Generacion conjunta de voz (48 kHz) y texto transcrito de lo que el modelo dice.
- Decision autonoma de accion cada 80 ms (hablar, callar, empezar a hablar).
- Interrupciones: el modelo puede solaparse con la voz del usuario (se observo solapamiento superior a 0,32 s en 42 de 135 respuestas).
- No dispone de tool calling, function calling, capacidades de vision ni modo de razonamiento extendso; su perfil es exclusivamente conversacional.

## Casos de uso
- Investigacion en dialogos full-duplex: banco de pruebas abierto para estudiar deteccion de turnos implicita, backchannels e interrupciones sin VAD.
- Prototipos de asistente por voz en japones: interacciones de charla informal sobre RTX 3090 con respuestas en menos de 1,6 s en el 90% de los pares, segun la evaluacion del autor.
- Evaluacion de pipelines audio-a-audio: permite medir latencia, precipitacion y tasa de solapamiento de una arquitectura sin etapa ASR intermedia.
- Demos web locales de conversacion hablada: el repositorio de inferencia incluye aplicacion `app.web` en localhost con entrada por microfono (requiere auriculares).
- Generacion de datos conversacionales sinteticos de bajo coste: sirve como interlocutor ruidoso para pipelines de evaluacion o como generador de jardines de datos en japones.
- Pruebas de TTS integrado sobre un LM compacto: combina LM de 1B y decoder de VAE, lo que permite experimentar con destilacion o susticion de componentes en laboratorio.

Nota: no es adecuado para atencion al cliente en produccion, agentes multi-paso ni tareas que requieran exactitud factual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta las siguientes metricas de evaluacion propias (no comparables con MMLU, HumanEval o GSM8K):

| Metrica | Resultado |
|---|---|
| Coherencia de respuesta | 85,6% (evaluacion con Gemma 4 26B-A4B, sin juicio humano) |
| Latencia tras fin de turno | Mediana 1,20 s; 90% de pares en menos de 1,60 s |
| Solapamiento superior a 0,32 s | 42 de 135 pares (sin condicion de interrupcion) |
| CER (inteligibilidad de la voz) | 17,0% dialogo / 19,8% lectura (12,8% / 13,9% con audio de referencia) |
| Coste de computo | Aproximadamente 28 ms por trama de 80 ms en RTX 3090 |
| Coherencia con interrupciones (articulo Qiita) | 85,2% |

## Requisitos de hardware
- VRAM estimada para inferencia: no se indica cifra explicita; el autor confirma funcionamiento en RTX 3090 de 24 GB con el pipeline completo (LM 1,43B, Voicer 66,5M, encoder ASR 0,6B y decoder de audio), lo que deja margen por debajo de ese limite.
- GPU recomendadas: NVIDIA con 24 GB o mas (RTX 3090 confirmada). No se mencionan pruebas en A100, H100 o GPUs de 16 GB.
- La model card indica que se requiere GPU de NVIDIA; no se documenta soporte en CPU.
- Opciones de despliegue: unicamente el repositorio RyotaroNumata/sarashina-sts (Apache-2.0). No hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un formato GGUF y depende de componentes y codigo propios).
- Latencia observada: 28 ms por paso de 80 ms; latencia total fija de aproximadamente 0,8 s mas el tiempo de computo; mediana de 1,20 s desde el final del turno del interlocutor.
- Throughput agregado: no disponible.

## Comparativa con modelos similares
No se han identificado modelos comparables con la misma configuracion full-duplex y licencia abierta en la informacion proporcionada. Como referencia de los componentes reutilizados:

| Modelo | Rol | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| kikyo0114/Sarashina-FD-STS | Dialogo voz full-duplex en japones | ~1,5B | CC BY-SA 4.0 | Hugging Face |
| sbintuitions/sarashina2.2-1b-instruct-v0.1 | LM base (texto) | 1B | MIT | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | Encoder ASR (dependencia) | 0,6B | OpenMDW-1.1 | Hugging Face |
| Aratako/Semantic-DACVAE-Japanese-32dim | Decoder de audio (dependencia) | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias
- El modelo esta entrenado para charla de primer encuentro: no es fiable para conocimiento preciso, explicaciones extendidas ni instrucciones complejas; su rendimiento de recuperacion de conocimiento es inferior al LM base.
- Se documentan errores de escucha, respuestas incoherentes, alucinaciones factuales e interrupciones involuntarias.
- Latencia fija de aproximadamente 0,8 s, a la que se suma el computo.
- Una sola voz sintetica, no seleccionable ni configurable.
- Supone un entorno silencioso: no fue entrenado para ruido ni para realimentacion por altavoces. El autor recomienda auriculares.
- No se aplico ajuste de seguridad adicional; los guiones de discusion incluyen provocaciones, por lo que puede generar expresiones inapropiadas.
- La salida de audio no lleva marcas de agua.
- La evaluacion se realiza con LLM juez (Gemma 4) y no con evaluacion humana; las cifras de CER se miden volviendo a transcribir la voz generada con Nemotron.
- Licencia CC BY-SA 4.0: cualquier redistribucion de los pesos o de modelos derivados debe mantener la misma licencia y atribuir. Las dependencias descargadas aparte tienen licencias distintas (OpenMDW-1.1, MIT) que deben respetarse.
- El autor solicita no usarlo para suplantar personas reales ni difundir desinformacion; los audios publicados deben identificarse como sinteticos.
- Proyecto no oficial de un investigador individual, con 0 descargas y 0 "likes" en el momento de la consulta; no cuenta con mantenimiento garantizado.

## Enlaces
- Hugging Face: https://huggingface.co/kikyo0114/Sarashina-FD-STS
- Codigo de inferencia: https://github.com/RyotaroNumata/sarashina-sts
- Articulo explicativo (Qiita): https://qiita.com/Taaroo/items/a4f19f879c15c38d20d1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Encoder de audio: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Decoder de audio: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Dataset RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Dataset spoken-magpie-ja: https://huggingface.co/datasets/Atotti/spoken-magpie-ja
- TTS usado para sintetizar voz: https://huggingface.co/Aratako/Irodori-TTS-600M-v3-VoiceDesign
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Repositorio DACVAE: https://github.com/facebookresearch/dacvae
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
