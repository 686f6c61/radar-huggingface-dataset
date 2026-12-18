# giddynaya/Chopstick-v1

## Resumen

Chopstick v1 es un sistema de voz a voz en tiempo real publicado por el usuario giddynaya en Hugging Face, pensado para ejecutarse en dispositivo (movil, hardware de consumo) con un peso total de 929 MB. No es una red neuronal unica, sino una cascada empaquetada como un unico modelo detras de una interfaz `from_pretrained` / `generate` / `stream`: reconocimiento de voz Moonshine Tiny en 8 bits, deteccion de turno basada en reglas, razonamiento con Llama 3.2 1B Instruct en GGUF Q4_K_M y sintesis de voz Gradium Phonon 31m en GGUF q8 con 42 voces en ingles.

El modelo resuelve el problema de construir un asistente conversacional por voz completamente local, sin depender de APIs de ASR o TTS en la nube, con soporte de streaming y full duplex (el usuario puede interrumpir al asistente). Su relevancia radica en la combinacion de latencia baja, huella de memoria reducida y un pipeline unificado, algo poco habitual en cascadas ASR-LLM-TTS de codigo abierto.

Los metadatos del Hub indican 1.235.814.432 parametros de pesos completos y un tamano de repositorio de 0,9 GB, coherente con la suma de los tres componentes cuantizados descritos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de tres redes: Moonshine Tiny (ASR, streaming) + Llama 3.2 1B Instruct (razonamiento) + Gradium Phonon 31m (TTS). Deteccion de turno por reglas adaptativas sin pesos |
| Parametros totales | 1.235.814.432 (metadatos del Hub); 929 MB en disco tras cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ASR: 8 bits (.ort, 45 MB); LLM: Q4_K_M GGUF (808 MB); TTS: q8 GGUF (75 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | other / mixed-see-notice (ver NOTICE en el repositorio) |
| Formato de pesos | GGUF (LLM y TTS), .ort (ASR); repo de 0,9 GB |

## Arquitectura y entrenamiento

Chopstick v1 es una cascada, no un modelo extremo a extremo. La etapa de entrada usa Moonshine Tiny en modo streaming, cuantizado a 8 bits en formato ONNX Runtime (.ort), que produce texto y actividad de voz. Sobre esa salida opera un detector de turno adaptativo basado en reglas, sin parametros entrenados. La etapa de razonamiento es Llama 3.2 1B Instruct en GGUF Q4_K_M, y la etapa de salida es Gradium Phonon 31m en GGUF q8, que sintetiza audio mono a 24 kHz con 42 voces en ingles (15 americanas, 15 britanicas y 12 personajes).

La entrada acepta audio mono a cualquier frecuencia de muestreo, con preferencia por 16 kHz. El diseno prioriza el despliegue en dispositivo: todas las etapas estan cuantizadas y soportan streaming. La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; los componentes base son modelos preentrenados de terceros (meta-llama/Llama-3.2-1B-Instruct y gradium/phonon-31m-en), por lo que el trabajo del autor se centra en el empaquetado, la cuantizacion y la orquestacion de la cascada.

## Capacidades

- Voz a voz en tiempo real: audio de entrada en ingles, audio de salida en ingles a 24 kHz, con un paso de razonamiento intermedio.
- Streaming de la respuesta: `generate_stream` emite trozos de audio sintetizado a medida que se generan.
- Full duplex: el modelo detecta el fin de turno del hablante, empieza a responder mientras razona y se detiene si el usuario lo interrumpe.
- Eventos de streaming: `speech_start`, `partial` (transcripcion en vivo), `user`, `text`, `audio`, `interrupted` y `done` con tiempos.
- Seleccion de voz: 42 voces en ingles incluidas en el repositorio, con cambio de voz a mitad de conversacion.
- Historial de conversacion: `generate` acepta `history` para mantener el contexto entre turnos.
- Configuracion por secciones: cualquier campo de `config.json` se puede sobrescribir en carga con `seccion__campo` (por ejemplo `llm__n_gpu_layers`, `llm__system_prompt`, `tts__speed`, `turn__hold_complete`).
- Ejecucion en CPU: soporta `llm__n_gpu_layers=0` para inferencia sin GPU.
- No se documentan capacidades de vision, tool calling, agentes multi-paso ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente de voz en movil sin conexion: la cascada completa ocupa 929 MB y soporta ejecucion en CPU, por lo que puede integrarse en aplicaciones Android o iOS que necesiten conversacion por voz sin enviar audio a la nube.
- Atencion al cliente con interrupcion natural: el modo full duplex y los eventos `interrupted` permiten que el usuario corte al asistente a mitad de frase, algo necesario en dialogos telefonicos o de soporte.
- Domotica y control por voz en el hogar: el streaming de ASR y la deteccion de turno basada en reglas reducen la latencia percibida en comandos cortos, y el cambio de voz permite personalizar el asistente por usuario.
- Kioscos y terminales interactivos: la sintesis con 42 voces (incluidas 12 voces de personaje) permite asignar una voz distinta a cada contexto o marca sin descargar pesos adicionales.
- Educacion de idiomas y lectura asistida: el evento `partial` expone la transcripcion en vivo y el evento `text` la respuesta escrita, lo que facilita mostrar subtitulos sincronizados junto al audio.
- Prototipado de agentes conversacionales: la interfaz unica `from_pretrained` / `generate` / `stream` y la sobrescritura de `llm__system_prompt` permiten cambiar el rol del asistente sin tocar el pipeline de audio.
- Demos en navegador: la model card menciona un ejemplo de navegador en el repositorio de GitHub, util para validar el comportamiento antes de portar a dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso total en disco es de 929 MB (45 MB ASR + 808 MB LLM + 75 MB TTS), por lo que la huella en memoria es inferior a 1 GB en CPU o GPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para hardware de consumo como telefonos moviles y admite ejecucion en CPU con `llm__n_gpu_layers=0`.
- Cabe en GPU de consumo: si, por el tamano inferior a 1 GB, en cualquier GPU con al menos 1-2 GB de memoria libre, aunque la model card no da cifras concretas.
- Opciones de despliegue: el repositorio de codigo propio `GiddyNaya/chopstick` (instalable con `pip install git+https://github.com/GiddyNaya/chopstick`); el LLM y el TTS usan formato GGUF, y el ASR usa ONNX Runtime (.ort). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el diseno es de tiempo real y streaming, sin cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopstick v1 | 1.235.814.432 (929 MB cuantizado) | No disponible | Audio a audio (cascada ASR-LLM-TTS) | other / mixed-see-notice | Hugging Face, codigo en GitHub |
| Llama 3.2 1B Instruct | 1B | No disponible en la informacion | Texto a texto | Licencia Llama 3.2 | Hugging Face |
| Gradium Phonon 31m | 31M | No aplica (TTS) | Texto a audio | No disponible en la informacion | Hugging Face |
| Moonshine Tiny | No disponible en la informacion | No disponible | Audio a texto | No disponible en la informacion | Hugging Face |

La comparativa directa con otros sistemas de voz a voz de codigo abierto no esta disponible en la informacion proporcionada; los tres modelos de la tabla son los componentes base de la propia cascada, no alternativas equivalentes.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte documentado de otros idiomas.
- La licencia es mixta (`mixed-see-notice`) y remite a un fichero NOTICE en el repositorio; es obligatorio revisarlo antes de cualquier uso comercial, ya que las condiciones de los componentes base (Llama 3.2, Phonon, Moonshine) pueden imponer restricciones adicionales.
- Al ser una cascada de tres modelos, los errores de ASR se propagan al razonamiento y a la sintesis; no se documenta ninguna mitigacion.
- Riesgo de alucinacion heredado del LLM base (Llama 3.2 1B Instruct), especialmente en preguntas factuales o con audio ruidoso.
- La deteccion de turno es basada en reglas y adaptativa, sin pesos entrenados; su comportamiento en entornos con ruido, acentos marcados o habla solapada no esta documentado.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- No hay benchmarks publicados que permitan comparar calidad de transcripcion, fidelidad de respuesta o naturalidad de la voz frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- La longitud de contexto del LLM dentro de la cascada no se especifica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giddynaya/Chopstick-v1
- Aviso de licencia (NOTICE): https://huggingface.co/giddynaya/Chopstick-v1/blob/main/NOTICE
- Codigo en GitHub: https://github.com/GiddyNaya/chopstick
- Demo de conversacion: https://huggingface.co/giddynaya/Chopstick-v1/resolve/main/samples/demo_conversation.wav
- Modelo base LLM: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Modelo base TTS: https://huggingface.co/gradium/phonon-31m-en
