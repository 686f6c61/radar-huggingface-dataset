# mradermacher/LFM3-Omni-2B-Taigi-GGUF

## Resumen

LFM3-Omni-2B-Taigi-GGUF es la version cuantizada en formato GGUF del modelo justin0711/LFM3-Omni-2B-Taigi, un modelo multimodal de la familia LFM3-Omni (Liquid Foundation Model 3 Omni) desarrollada por Liquid AI y ajustada especificamente para taigi (hokkien taiwanes, tambien llamado minnan), chino tradicional e ingles. El modelo base cuenta con aproximadamente 1.728 millones de parametros y combina capacidades de audio, vision y texto, incluyendo reconocimiento automatico del habla (ASR), sintesis de voz (TTS) y conversion speech-to-speech.

La relevancia de esta ficha radica en que el autor mradermacher ha generado cuantizaciones estaticas en GGUF (desde Q2_K hasta f16, mas un proyector multimodal mmproj separado) que permiten ejecutar un modelo omni de 2B en hardware de consumo mediante llama.cpp y herramientas compatibles. El ajuste fino sobre taigi cubre un nicho linguistico poco representado en los modelos abiertos, orientado a aplicaciones de voz en Taiwan y comunidades de habla hokkien.

El repositorio ocupa 17,3 GB en total al incluir todas las variantes de cuantizacion, aunque cada fichero individual pesa entre 0,9 GB (Q2_K) y 3,6 GB (f16). La licencia es lfm1.0, una licencia propia de Liquid AI con condiciones especificas que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni (familia Liquid Foundation Model 3 Omni, multimodal audio/vision/texto) |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | nan (taigi/hokkien taiwanes), zh (chino tradicional), en (ingles) |
| Licencia | lfm1.0 (licencia propia de Liquid AI) |
| Formato de pesos | GGUF (cuantizado desde safetensors/transformers del modelo base) |

## Arquitectura y entrenamiento

El modelo base justin0711/LFM3-Omni-2B-Taigi pertenece a la familia LFM3-Omni de Liquid AI, disenada como modelo omni que procesa y genera texto, audio y vision en un unico modelo. La model card del repositorio cuantizado no detalla la arquitectura interna (tipo de transformer, mecanismos de atencion, etc.), por lo que esa informacion no esta disponible en la fuente proporcionada. El modelo se distribuye con codigo personalizado (`custom_code`), lo que indica que requiere confiar en implementaciones especificas para cargarlo en transformers.

El ajuste fino se realizo sobre dos conjuntos de datos orientados al hokkien taiwanes: `adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample` y `ceciliayl/SuiSiann_raw_tone`. Esto sugiere un entrenamiento orientado a ASR y procesamiento de voz en taigi, con etiquetas en romanizacion Tailo y chino tradicional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de cuantizacion de mradermacher es estatico (sin imatrix ni quants ponderados), con `quantize_version: 2` y `output_tensor_quantised: 1`.

## Capacidades

- Generacion de texto en chino tradicional, ingles y taigi (romanizado y caracteres).
- Reconocimiento automatico del habla (ASR) para taigi/hokkien taiwanes.
- Sintesis de voz (TTS) y conversion speech-to-speech.
- Procesamiento de vision (el repositorio incluye proyector multimodal mmproj).
- Capacidad multimodal omni: entrada y salida combinando audio, imagen y texto.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion de audio en taigi para servicios publicos en Taiwan: el modelo puede convertir grabaciones de voz en hokkien taiwanes a texto en chino tradicional o Tailo, aprovechando el ajuste fino sobre datasets de ASR de hokkien.
- Atencion al cliente en comunidades de habla hokkien: permite conversaciones de voz multi-turno en taigi con respuesta hablada, adecuado para call centers o asistentes locales donde el ingles o mandarin no son la lengua preferida del usuario.
- Subtitulado y archivado de contenido audiovisual en taigi: generacion de transcripciones y traduccion a chino tradicional o ingles para preservacion linguistica y accesibilidad.
- Asistentes de voz embebidos en dispositivos de consumo: al ser un modelo de ~1,7B en GGUF (Q4_K_M de 1,2 GB), puede desplegarse en GPUs consumer o incluso CPU con llama.cpp para aplicaciones de voz offline.
- Investigacion linguistica sobre hokkien taiwanes: uso del modelo para normalizacion de texto, romanizacion Tailo y analisis de corpus de audio en minnan.
- Prototipado de pipelines speech-to-speech multilingues: combinando ASR, razonamiento textual y TTS en un unico modelo omni para demos de traduccion o asistencia por voz.
- Evaluacion de cuantizaciones GGUF para modelos multimodales: el repositorio ofrece 12 variantes de cuantizacion mas dos proyectores mmproj, util para comparar calidad y rendimiento en despliegues reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB (Q2_K, 0,9 GB de pesos) y ~4 GB (f16, 3,6 GB), mas el proyector multimodal mmproj (0,6 GB en Q8_0 o 1,0 GB en f16) y el overhead de contexto.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En entornos de servidor, A100 o H100 estan sobredimensionadas para un modelo de 2B.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con al menos 4 GB de VRAM usando Q4_K_M o Q5_K_M; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio y otros frontends compatibles con GGUF. Para el modelo original en transformers se requiere `custom_code`. No se documenta compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la fuente proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-Omni-2B-Taigi (este) | ~1,73B | no disponible | Audio, vision, texto | nan, zh, en | lfm1.0 | GGUF en HF |
| LFM3-Omni-2B (base, sin ajuste taigi) | ~1,73B | no disponible | Audio, vision, texto | no disponible | lfm1.0 | HF (modelo base de Liquid AI) |
| Modelos ASR especificos para hokkien (p. ej. Whisper fine-tuned) | variable | no disponible | Solo audio | hokkien, zh | variable | HF |
| Modelos TTS multilingues open source | variable | no disponible | Solo audio | multiples | variable | HF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los modelos citados son referencias genericas de categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar ajustado sobre datasets especificos de Taiwan, el sesgo hacia variantes de taigi de esas fuentes es probable.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo de 2B, el riesgo existe especialmente en tareas fuera de dominio.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte linguistico se limita a taigi, chino tradicional e ingles, sin garantia para otros idiomas.
- Restricciones de licencia: la licencia lfm1.0 es propia de Liquid AI y puede imponer condiciones para uso comercial; es obligatorio revisar el fichero LICENSE antes de desplegar en produccion.
- Caveats para produccion: el modelo requiere `custom_code` en transformers, lo que implica ejecutar codigo no estandar; las cuantizaciones son estaticas (sin imatrix), por lo que la calidad en Q2_K y Q3 puede degradarse notablemente; el proyector multimodal mmproj debe descargarse por separado para usar audio o vision; no se han publicado benchmarks que permitan validar el rendimiento en tareas concretas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-Omni-2B-Taigi-GGUF
- Modelo base: https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LFM3-Omni-2B-Taigi-GGUF
- Dataset ASR hokkien: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample
- Dataset SuiSiann: https://huggingface.co/datasets/ceciliayl/SuiSiann_raw_tone
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
