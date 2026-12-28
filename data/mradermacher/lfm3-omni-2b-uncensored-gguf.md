# mradermacher/LFM3-Omni-2B-Uncensored-GGUF

## Resumen

LFM3-Omni-2B-Uncensored-GGUF es la version cuantizada en formato GGUF de LFM3-Omni-2B-Uncensored, un modelo multimodal any-to-any de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI con la censura eliminada mediante la tecnica de abliteration (etiqueta "heretic"). El modelo base ha sido modificado por OpenIntelligenceNet y las cuantizaciones las produce mradermacher, un conocido mantenedor de repositorios GGUF en Hugging Face.

El modelo maneja texto, vision, audio, reconocimiento de voz (ASR), sintesis de voz (TTS) y speech-to-speech, segun las etiquetas del repositorio, lo que lo posiciona como una opcion any-to-any orientada a edge-AI. Los metadatos del Hub indican 1.728.801.600 parametros (aproximadamente 1,73 mil millones), aunque el nombre comercial del modelo indica "2B".

Es relevante ahora porque ofrece capacidades multimodales completas en un tamano muy reducido, con cuantizaciones de entre 0,9 GB (Q2_K) y 3,6 GB (f16), lo que permite ejecutarlo en GPU de consumo e incluso en hardware de borde. El repositorio tiene 3642 descargas y 1 like, y fue creado el 27 de diciembre de 2026, por lo que se trata de un lanzamiento muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de Liquid AI; etiquetas indican multimodal any-to-any) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo size 17.3 GB total; fichero individual f16 de 3.6 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Las etiquetas del repositorio lo identifican como parte de la familia LFM3 de Liquid AI, con capacidades any-to-any, vision, audio, speech-to-speech, tts y asr. El modelo base es un modelo "abliterated"/"uncensored" (etiqueta "heretic") creado por OpenIntelligenceNet, lo que implica que las capas de rechazo fueron modificadas tras el entrenamiento original para suprimir comportamientos de negativa.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO ni similares) ni innovaciones tecnicas especificas. La cuantizacion realizada por mradermacher usa conversion de tipo hf y cuantizacion de tensores de salida (metadatos "quantize_version: 2" y "output_tensor_quantised: 1"), e incluye un adaptador mmproj separado para las capacidades multimodales. Existe tambien una variante i1-GGUF con cuantizaciones ponderadas/imatrix en otro repositorio.

## Capacidades

- Generacion de texto y conversacion (pipeline any-to-any, etiqueta "conversational").
- Capacidades multimodales: vision, audio, reconocimiento automatico de voz (ASR), sintesis de texto a voz (TTS) y speech-to-speech, segun las etiquetas del repositorio.
- Orientado a edge-AI: el tamano reducido permite despliegue en dispositivos de borde.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Modelo abliterated/uncensored: menor tendencia a rechazar peticiones que el modelo base original (comportamiento sujeto a la politica de uso del desplegador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles ("en") segun la model card.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de audio a texto en el borde: el modelo incluye ASR segun las etiquetas y cuantizaciones de ~1,2 GB (Q4_K_M), lo que permite transcribir en tiempo real en portatiles, moviles o dispositivos con hardware limitado sin depender de la nube.
- Asistentes de voz locales: con soporte speech-to-speech y TTS, puede construir un asistente conversacional por voz completamente offline en un equipo de consumo, evitando latencia de red y problemas de privacidad.
- Descripcion de imagenes y analisis visual en dispositivos: la combinacion de vision con un proyector mmproj de 0,6-1,0 GB permite clasificar o describir imagenes localmente en un mini-PC o una GPU de 4-8 GB.
- Prototipado rapido de aplicaciones multimodales: para desarrolladores que quieren validar pipelines any-to-any (texto+vision+audio) con un coste de hardware minimo antes de pasar a modelos mayores.
- Investigacion sobre alineacion y seguridad: al tratarse de una variante abliterated, resulta util para estudios comparativos sobre como la abliteration afecta a las tasas de rechazo, la utilidad y la seguridad del modelo.
- Despliegue embebido con GGUF: gracias a cuantizaciones desde Q2_K (0,9 GB) hasta Q8_0 (1,9 GB), puede integrarse en firmware o aplicaciones de borde con llama.cpp, Ollama o bindings compatibles con GGUF.
- Generacion de contenido creativo sin filtros de negativa: para usuarios que necesitan respuestas sin las restricciones de rechazo del modelo original, siempre cumpliendo con la legislacion aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada: entre 1,0 y 1,5 GB para cuantizaciones Q2_K-Q4_K_M (ficheros de 0,9-1,2 GB), 1,5-2,0 GB para Q5-Q6, y 2,0-4,0 GB para Q8_0 y f16 (ademas del proyector multimodal mmproj de 0,6-1,0 GB cuando se usan las modalidades vision/audio).
- GPU recomendadas: cualquier GPU NVIDIA consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090); A100, H100 o L40S para despliegue a escala aunque el modelo pequeno no las requiere.
- GPUs de consumo: si cabe en GPUs consumer, desde tarjetas de 4 GB con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, bindings compatibles con GGUF y servidores que soporten endpoints compatibles (el repo indica "endpoints_compatible"). La model card menciona tambien la etiqueta transformers, aunque el fichero distribuido es GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Uncensored-GGUF (este) | 1.728.801.600 (metadatos) | no disponible | Texto, vision, audio, ASR, TTS, speech-to-speech | no disponible | Hugging Face, GGUF, 3642 descargas |
| OpenIntelligenceNet/LFM3-Omni-2B-Uncensored (base) | 2B (seg. nombre) | no disponible | Iguales que la version GGUF (modelo fuente) | no disponible | Hugging Face |
| mradermacher/LFM3-Omni-2B-Uncensored-i1-GGUF (imatrix) | 2B (seg. nombre) | no disponible | Iguales, con cuantizaciones ponderadas/imatrix de mayor calidad | no disponible | Hugging Face |
| Otros modelos any-to-any del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar los terminos del modelo base (OpenIntelligenceNet/LFM3-Omni-2B-Uncensored) y de Liquid AI antes de usarlo en produccion.
- Modelo abliterated/uncensored: la supresion de las capas de rechazo aumenta el riesgo de generar contenido sensible, sesgado o inapropiado; requiere moderacion adicional si se expone a usuarios finales.
- Riesgo de alucinacion desconocido pero no documentado: al ser un modelo de ~1,7-2B parametros, la precision factica sera limitada en tareas abiertas; no hay benchmarks publicados que lo cuantifiquen.
- Soporte linguistico limitado: solo ingles ("en"); el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Longitud de contexto desconocida: el dato no esta disponible, lo que limita la planificacion de conversaciones largas o documentos extensos.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; la propia model card desaconseja Q3_K_M ("lower quality") y recomienda Q4_K_S/Q4_K_M como equilibrados.
- La arquitectura, los datos de entrenamiento y las tecnicas de alineacion no estan documentados en la informacion disponible, lo que dificulta auditar el comportamiento del modelo.
- En despliegues multimodales es necesario cargar el proyector mmproj ademas del fichero principal; omitirlo desactiva las capacidades de vision/audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-Omni-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/LFM3-Omni-2B-Uncensored
- Variante imatrix: https://huggingface.co/mradermacher/LFM3-Omni-2B-Uncensored-i1-GGUF
- Listado del modelo en el indice de mradermacher: https://hf.tst.eu/model#LFM3-Omni-2B-Uncensored-GGUF
- Guia de uso de ficheros GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Preguntas frecuentes y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
