# Jmica/Haru-GGUF-audiocpp

## Resumen

Haru-GGUF-audiocpp es una distribucion de pesos en formato GGUF del modelo Haru, un sistema audio-a-audio desarrollado por higurashi-ai y empaquetado por Jmica para su uso con la libreria audio.cpp. El repositorio incluye dos variantes: una version densa de 4.000 millones de parametros (Haru-4B) cuantizada en Q8_0, y una version de mezcla de expertos (MoE) de 122.000 millones de parametros totales con 10.000 millones activos (Haru-122B-A10B-Preview), distribuida en un paquete combinado con cuantizaciones IQ2_S e IQ4_XS. El modelo resuelve la tarea de conversion audio-a-audio, es decir, transformar una entrada de audio en una salida de audio procesada.

La relevancia de esta publicacion reside en el empaquetado autocontenido: cada archivo GGUF incluye los pesos del modelo, el tokenizador, el codec de audio y la especificacion del modelo, lo que elimina la dependencia de componentes externos y simplifica el despliegue en entornos de inferencia locales. El repositorio esta pensado para integrarse con el cargador Haru disponible en el PR #1560 de audio.cpp, una implementacion de inferencia optimizada para modelos de audio.

La licencia de los pesos Haru es Apache 2.0, mientras que el codec acustico VibeVoice embebido usa licencia MIT. El repositorio tiene 61,2 GB de tamano total y registra 776 descargas en el momento de la consulta, con fecha de creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio-a-audio, pesos en GGUF) |
| Parametros totales | 4B (variante densa) / 122B (variante MoE) |
| Parametros activos | 10B (solo variante 122B-A10B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (4B), IQ2_S e IQ4_XS (122B) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); MIT (codec VibeVoice) |
| Formato de pesos | GGUF (archivos autocontenidos con pesos, tokenizador, codec y spec) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los tags y la model card indican que se trata de un modelo de audio-a-audio con pipeline `audio-to-audio`, lo que implica un sistema que procesa audio de entrada y genera audio de salida. La variante de 122B emplea una arquitectura de mezcla de expertos (MoE) con 122.000 millones de parametros totales y 10.000 millones activos por token, mientras que la variante de 4B es presumiblemente densa. El empaquetado incluye un codec acustico denominado VibeVoice, con licencia MIT, que forma parte del pipeline de conversion audio-a-audio.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. La model card menciona que el paquete de 122B preserva los pesos de expertos IQ2_S/IQ4_XS del modelo upstream y combina los dos shards del backbone con los archivos de audio, y que el cargador Haru carga todas las capas de expertos del modelo 122B en un unico backend.

## Capacidades

- Conversion audio-a-audio: transformacion de una senal de audio de entrada en una salida de audio procesada, segun el pipeline declarado.
- Procesamiento de audio autocontenido: cada archivo GGUF incluye pesos, tokenizador, codec de audio y especificacion del modelo, lo que permite inferencia sin dependencias externas.
- Dos escalas de modelo: variante densa de 4B para entornos con recursos limitados y variante MoE de 122B con 10B activos para mayor capacidad.
- Integracion con audio.cpp: compatible con el cargador Haru del PR #1560 de audio.cpp.
- Soporte de cuantizaciones mixtas: Q8_0 para la variante 4B, IQ2_S e IQ4_XS para la variante 122B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio de entrada adicional o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de audio en local: la variante 4B en Q8_0 (6,62 GB) permite ejecutar conversion audio-a-audio en estaciones de trabajo sin GPU de datacenter, usando el cargador Haru de audio.cpp.
- Experimentacion con modelos de gran escala: la variante 122B-A10B en IQ2_S/IQ4_XS (54,56 GB) permite probar un modelo MoE de gran tamano con requisitos de memoria reducidos gracias a la cuantizacion agresiva.
- Investigacion en codecs acusticos: el empaquetado incluye el codec VibeVoice (MIT), lo que facilita el estudio y la sustitucion del componente de codificacion en pipelines de investigacion.
- Desarrollo de herramientas de audio: la naturaleza autocontenida de los GGUF simplifica la integracion en aplicaciones de escritorio o servidor que necesiten conversion de audio sin infraestructura de nube.
- Evaluacion comparativa de cuantizaciones: disponer de Q8_0, IQ2_S e IQ4_XS en el mismo repositorio permite medir el impacto de la cuantizacion en la calidad de la salida de audio.
- Despliegue en pipelines de audio.cpp: el modelo se integra directamente con el PR #1560, lo que permite incorporarlo a flujos de inferencia ya basados en esta libreria.
- Pruebas de concepto de audio-a-audio en produccion: la variante 4B ofrece un equilibrio entre calidad y requisitos de memoria para prototipos desplegables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante 4B Q8_0: aproximadamente 6,62 GB solo para los pesos, mas memoria adicional para el codec, los grafos de inferencia y las caches de conversacion.
- VRAM estimada para la variante 122B-A10B IQ2_S/IQ4_XS: aproximadamente 54,56 GB solo para los pesos, mas memoria adicional para codec, grafos y caches. La model card indica que el cargador carga todas las capas de expertos en un unico backend, por lo que se requiere un dispositivo con memoria suficiente para el conjunto completo.
- GPU recomendadas: no especificadas en la informacion disponible. Por el volumen de memoria, la variante 122B requiere GPUs de datacenter (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; la variante 4B puede caber en GPUs de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: la variante 4B Q8_0 es viable en GPUs consumer con al menos 8 GB de VRAM; la variante 122B no es viable en GPU de consumo.
- Opciones de despliegue: audio.cpp con el cargador Haru (PR #1560). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (audio-a-audio) con datos de parametros, contexto, rendimiento o licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos de audio-a-audio, la fidelidad de la salida depende del codec y de la cuantizacion.
- Limitaciones de contexto e idioma: no disponibles. La model card no especifica idiomas soportados ni longitud de contexto.
- La variante 122B en IQ2_S/IQ4_XS emplea cuantizaciones muy agresivas, lo que puede degradar la calidad de la salida de audio en comparacion con precisiones mayores.
- El modelo depende del cargador Haru del PR #1560 de audio.cpp, que puede no estar fusionado en la rama principal; conviene verificar el estado del PR antes de desplegar.
- La licencia Apache 2.0 aplica a los pesos Haru, pero el codec VibeVoice embebido usa MIT; es necesario revisar los avisos de terceros incluidos en el repositorio (THIRD_PARTY_NOTICES.md) para cumplir con ambas licencias en uso comercial.
- El repositorio tiene 61,2 GB, por lo que la descarga y el almacenamiento requieren planificacion de recursos.
- No se han publicado datos de rendimiento ni benchmarks que permitan validar la calidad del modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jmica/Haru-GGUF-audiocpp
- Descarga Haru-4B Q8_0: https://huggingface.co/Jmica/Haru-GGUF-audiocpp/resolve/main/Haru-4B-Q8_0.gguf
- Descarga Haru-122B-A10B-Preview IQ2_S/IQ4_XS: https://huggingface.co/Jmica/Haru-GGUF-audiocpp/resolve/main/Haru-122B-A10B-Preview-IQ2_S-IQ4_XS.gguf
- Modelo base Haru-4B: https://huggingface.co/higurashi-ai/Haru-4B/tree/8d6e83bcd3701a76fc27a764965665da1df7da78
- Modelo base Haru-122B-A10B-Preview-GGUF: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF/tree/97aac210069b78574ab89e7be5c2f31525f4274b
- PR #1560 de audio.cpp (cargador Haru): https://github.com/0xShug0/audio.cpp/pull/1560
- Guia de configuracion de Haru: https://github.com/JarodMica/audio.cpp/blob/16fd7964bd7d6ad1517cf12451ca4a69b4596d57/docs/community_models/haru.md
