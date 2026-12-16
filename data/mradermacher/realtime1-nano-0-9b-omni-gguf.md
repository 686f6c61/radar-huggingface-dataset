# mradermacher/realtime1-nano-0.9b-omni-GGUF

## Resumen

realtime1-nano-0.9b-omni es un modelo de lenguaje de audio (audio-language model) de tipo full-duplex orientado a transcripcion de voz en tiempo real, deteccion de turnos de conversacion y agentes de voz. El modelo original lo desarrolla el usuario edwixx, y esta ficha corresponde a una coleccion de cuantizaciones GGUF generadas por mradermacher a partir de ese modelo base. Con 752.393.024 parametros (aproximadamente 0,75 mil millones), esta pensado para despliegue en el borde (edge AI), incluido iPhone, con un tamano de archivo cuantizado de entre 0,5 GB y 1,6 GB.

La relevancia del modelo radica en su enfoque full-duplex: a diferencia de los modelos de voz por turnos clasicos, esta disenado para procesar audio y generar respuestas de forma simultanea, lo que permite conversaciones naturales con deteccion de turno integrada. Los tags del repositorio lo relacionan con la familia qwen3.5, aunque no se dispone de detalles tecnicos de la arquitectura en la informacion proporcionada.

La distribucion se realiza bajo la licencia fish-audio-community-license-1.1, que no es una licencia open source estandar y requiere revision antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags indican qwen3.5; modelo de audio-lenguaje full-duplex) |
| Parametros totales | 752.393.024 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | GGUF (cuantizaciones estaticas derivadas del modelo base en transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de las etiquetas del repositorio, que lo clasifican como audio-language-model, full-duplex, speech-to-text, realtime, voice-agent y turn-detection, y lo asocian a la familia qwen3.5. No se especifican el numero de capas, la dimension del modelo, el mecanismo de atencion ni la composicion del dataset de entrenamiento.

Tampoco se documenta el proceso de entrenamiento (numero de tokens, datos de audio o texto utilizados, tecnicas de alineacion como RLHF o DPO). La innovacion principal que sugiere el nombre y los tags es el procesamiento full-duplex con deteccion de turno integrada, orientado a interacciones de voz en tiempo real en dispositivos de borde, pero no hay informacion tecnica publicada en la model card proporcionada que permita verificar los detalles de implementacion.

## Capacidades

- Reconocimiento de voz (speech-to-text) y modelado de audio-lenguaje.
- Procesamiento full-duplex: capacidad de escuchar y responder de forma simultanea, segun los tags del repositorio.
- Deteccion de turnos de conversacion (turn-detection) integrada.
- Orientado a agentes de voz y conversaciones en tiempo real.
- Soporte de despliegue en el borde, con mencion explicita a iPhone y edge-ai.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun los metadatos.
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Agente de voz en tiempo real para atencion al cliente: el modelo puede gestionar conversaciones de voz con deteccion de turno integrada, lo que reduce la latencia percibida al evitar esperas artificiales entre el fin del habla del usuario y el inicio de la respuesta.
- Asistente de voz en aplicaciones moviles: con 752 millones de parametros y cuantizaciones de 0,5 a 0,9 GB, puede ejecutarse en dispositivos de borde como iPhone, permitiendo asistentes de voz sin conexion a la nube.
- Transcripcion en directo de reuniones o llamadas: el soporte de speech-to-text y full-duplex lo hace adecuado para capturar audio continuo y generar transcripciones en tiempo real.
- Sistemas de intercomunicacion o kioscos interactivos: la deteccion de turnos permite gestionar interacciones donde varios usuarios hablan o donde el sistema debe saber cuando intervenir.
- Prototipado de pipelines de voz con llama.cpp u Ollama: las cuantizaciones GGUF permiten integrar el modelo en entornos de desarrollo locales para experimentar con agentes de voz sin infraestructura GPU dedicada.
- Filtrado y enrutado de llamadas: un modelo de voz ligero con deteccion de turnos puede clasificar intenciones y decidir si derivar la llamada a un agente humano o a otro sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0) para los pesos cuantizados; 1,6 GB para f16. Hay que sumar el consumo adicional del procesador de audio y del contexto.
- GPU recomendadas: no se especifican; por el tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM, incluidas GTX 1650, RTX 3060, RTX 4090, etc.
- Cabe en dispositivos de borde: los tags mencionan iPhone y edge-ai, aunque no se detallan requisitos concretos.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el modelo base usa transformers. No se menciona soporte especifico de vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas objetivas de los metadatos:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realtime1-nano-0.9b-omni (GGUF) | 752 M | No disponible | Audio-lenguaje full-duplex, voz en tiempo real | fish-audio-community-license-1.1 | Hugging Face (GGUF) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no hay indicacion de capacidades multilingues.
- La licencia fish-audio-community-license-1.1 no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo.
- El modelo esta orientado especificamente a audio y voz; no hay evidencia de capacidades de codigo, matematicas o razonamiento general.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.
- No se documenta la longitud de contexto, lo que impide evaluar su idoneidad para conversaciones largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se especifican requisitos de hardware para el procesamiento de audio en tiempo real, que puede ser el cuello de botella en dispositivos de borde.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/realtime1-nano-0.9b-omni-GGUF
- Modelo base: https://huggingface.co/edwixx/realtime1-nano-0.9b-omni
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#realtime1-nano-0.9b-omni-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
