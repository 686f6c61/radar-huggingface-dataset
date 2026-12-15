# ARTPARK-IISc/SraVaani-1.0-live

## Resumen

SraVaani-1.0-live es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por ARTPARK-IISc, orientado a lenguas indicias y a escenarios de cambio de código (code-switching) con el inglés. Se publica bajo la arquitectura `sravaani_streaming_tdt`, una variante de FastConformer con decodificación TDT (Token-and-Duration Transducer) y mecanismos cache-aware que permiten procesar audio de forma incremental con latencia reducida, en lugar de requerir la utterance completa.

El modelo cubre 22 idiomas (asamés, bengalí, bodo, dogri, guyaratí, hindi, kannada, konkani, maithili, malayalam, manipuri, maratí, nepalí, oriya, panyabí, sánscrito, santali, sindhi, tamil, telugu, inglés y otros), lo que lo convierte en una pieza relevante para despliegues de transcripción en tiempo real en el subcontinente indio. Su licencia MIT y su empaquetado en `transformers` con código personalizado facilitan la integración, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Con un tamaño de repositorio de 1,0 GB y tan solo 5 descargas en el momento de la consulta, se trata de un lanzamiento muy reciente (creado en diciembre de 2026) y de adopción todavía incipiente, por lo que la información pública disponible sobre entrenamiento y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SraVaani streaming TDT (FastConformer + Token-and-Duration Transducer, cache-aware) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; ventana dependiente del chunk configurado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | as, bn, brx, doi, gu, hi, kn, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, en (22 idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,0 GB en transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, un encoder de tipo Conformer con subsampling agresivo que reduce la longitud de la secuencia de audio antes de entrar en las capas de atención. Sobre ese encoder se aplica una cabeza de decodificación TDT (Token-and-Duration Transducer), que predice conjuntamente el token emitido y su duración, lo que permite saltar frames durante la decodificación y reduce el coste computacional frente a un transducer clásico. La etiqueta `cache-aware` indica que el encoder mantiene estado en caché entre chunks, condición necesaria para transcribir audio de forma continua sin recalcular todo el histórico.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá del propio diseño streaming TDT. El identificador `arxiv:2608.08235` asociado a los tags sugiere la existencia de un artículo técnico, pero su contenido no está incluido en la información disponible.

## Capacidades

- Reconocimiento automático del habla en streaming, con procesamiento incremental por chunks y estado en caché.
- Transcripción en 22 idiomas, con especial cobertura de lenguas indicias y del inglés.
- Manejo de code-switching (alternancia de idiomas dentro de una misma emisión), según indican los tags del repositorio.
- Extracción de características de audio (`feature-extraction`) además de la tarea principal de ASR.
- Compatibilidad con la librería `transformers` mediante código personalizado (`custom_code`), lo que implica cargar el modelo con `trust_remote_code`.
- No se ha documentado soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo de retransmisiones: el modelo puede consumir audio por chunks y emitir transcripciones parciales con baja latencia, adecuado para televisiones o eventos en hindi, tamil, telugu o bengalí.
- Atención al cliente telefónica: integrado en un pipeline de VoIP, transcribe llamadas en tiempo real en idiomas indicios y con mezcla de inglés, permitiendo enrutar o analizar la conversación al vuelo.
- Actas y notas de reuniones multilingües: al soportar code-switching, es útil en entornos laborales indios donde los hablantes alternan inglés y lengua regional dentro de la misma frase.
- Accesibilidad y subtítulos para vídeo bajo demanda: la licencia MIT permite incrustar el modelo en productos comerciales de transcripción sin restricciones de atribución más allá de la propia licencia.
- Sistemas de búsqueda y archivado de audio: la extracción de características y la transcripción permiten indexar grabaciones de archivo en bibliotecas, radios públicas o repositorios educativos.
- Asistentes de voz en dispositivos con recursos limitados: el diseño streaming con caché evita reprocesar audio completo, lo que reduce el consumo de memoria frente a modelos offline de transcripción por utterance.
- Análisis de contenidos regulatorios o de medios: transcripción masiva de emisiones en varios idiomas para detección de temas, cumplimiento o monitorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, lo que da una cota superior aproximada del espacio en disco de los pesos, pero no se especifica la precisión ni el consumo en memoria en ejecución.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; no se confirma que quepa en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: al estar empaquetado para `transformers` con `custom_code`, el despliegue natural es mediante la propia librería; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modo streaming y el decodificador TDT están diseñados para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este modelo que permitan una comparación cuantitativa rigurosa con alternativas como Whisper (OpenAI), IndicWhisper o modelos ASR de AI4Bharat. A continuación se ofrece una comparación únicamente cualitativa, marcando como "no disponible" los campos no confirmados.

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SraVaani-1.0-live | no disponible | streaming cache-aware (TDT) | 22 (indicios + inglés) | MIT | Acceso gated en Hugging Face |
| Whisper (OpenAI) | 39M–1,55B según variante | offline por utterance | ~99 | MIT | No es streaming nativo |
| IndicWhisper (AI4Bharat) | no disponible | offline | indicios | no disponible | Enfocado a lenguas indicias |
| Modelos ASR de AI4Bharat (p. ej. Conformer) | no disponible | offline o semi-streaming | indicios | no disponible | Ecosistema distinto |

La ventaja diferencial de SraVaani-1.0-live es la combinación de streaming nativo con cobertura de 22 idiomas y licencia MIT; la desventaja es la ausencia de benchmarks públicos y su adopción todavía mínima.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar pipelines automatizados.
- Requiere `trust_remote_code` al usar código personalizado, con el riesgo de seguridad que ello implica en entornos de producción.
- No hay benchmarks publicados, por lo que no es posible validar la calidad de transcripción frente a alternativas consolidadas.
- No se documentan sesgos conocidos ni el comportamiento del modelo ante acentos, ruido o dialectos poco representados.
- Se desconoce el número de parámetros y los requisitos de VRAM, lo que dificulta planificar el despliegue.
- La licencia MIT permite uso comercial, pero conviene revisar los términos de acceso del repositorio gated por si imponen condiciones adicionales.
- El modelo es exclusivamente de ASR y extracción de características; no cubre generación de texto, razonamiento ni otras tareas.
- La fecha de creación (diciembre de 2026) y el bajo número de descargas indican que el ecosistema y la documentación pueden estar todavía en evolución.

## Enlaces

- Hugging Face: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0-live
- Referencia arXiv asociada en los tags: arxiv:2608.08235 (no se ha podido verificar el contenido en la información disponible)
