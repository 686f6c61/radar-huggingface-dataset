# mradermacher/HY-MT2-1.8B-Manga-JaZh-GGUF

## Resumen

HY-MT2-1.8B-Manga-JaZh es un modelo de traduccion automatica especializado en la conversion de japones (ja) a chino (zh) en el dominio del manga y el contenido ACGN (anime, comic, games, novels). El modelo original fue desarrollado por DXTO y esta construido sobre la familia Hunyuan-MT2 de Tencent, con un ajuste fino mediante LoRA orientado especificamente a dialogos y textos de manga. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

Con 1.791.080.448 parametros (aproximadamente 1,8 mil millones), el modelo esta pensado para despliegues ligeros donde la latencia y el coste computacional importan mas que la cobertura multilingue amplia. Su foco es una unica direccion de traduccion (ja a zh) en un dominio muy concreto, lo que lo hace relevante para plataformas de escaneo de manga, grupos de fansub y herramientas de localizacion que necesitan traducir grandes volumenes de texto con terminologia especializada.

La relevancia actual radica en la combinacion de tres factores: un tamano reducido que cabe en GPUs de consumo, una especializacion de dominio que supera a modelos genericos en jerga de manga, y la disponibilidad de cuantizaciones GGUF que facilitan su integracion en pipelines locales sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Hunyuan-MT2), ajuste fino con LoRA |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (ja), chino (zh) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 16,4 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Hunyuan-MT2, un transformer de traduccion automatica desarrollado por Tencent. Sobre esta base, DXTO aplico un ajuste fino mediante LoRA (Low-Rank Adaptation) utilizando el dataset OpenSakura/OpenSakura-DS-260220-LN-ja-zh-COT-Lilith, orientado a pares japones-chino en el dominio del manga y las novelas ligeras. El nombre del dataset sugiere el uso de cadenas de razonamiento (COT, chain-of-thought) durante el entrenamiento, aunque no se detalla en la informacion disponible el numero exacto de tokens ni la composicion completa del corpus.

La cuantizacion GGUF fue realizada por mradermacher con la version 2 del proceso de cuantizacion, generando cuantizaciones estaticas (no ponderadas ni con imatrix). El autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles por el momento. No se dispone de informacion detallada sobre el proceso de RLHF, DPO u otras tecnicas de alineacion empleadas en el modelo original.

## Capacidades

- Traduccion automatica japones-chino especializada en manga, novelas ligeras y contenido ACGN.
- Manejo de dialogos multi-turno (el tag `conversational` esta presente en el modelo).
- Comprension de terminologia especifica del dominio: onomatopeyas, honorificos japoneses, jerga otaku y expresiones coloquiales del manga.
- Capacidad de razonamiento intermedio (COT) inferida del nombre del dataset de entrenamiento, aunque no confirmada explicitamente en la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, vision, audio ni agentes multi-paso.
- Capacidades multilingues limitadas a japones y chino.

## Casos de uso

- Traduccion de scans de manga: el modelo puede procesar los globos de dialogo de paginas escaneadas (tras OCR) y generar traducciones al chino con terminologia consistente, gracias a su ajuste fino sobre corpus de manga.
- Localizacion de novelas ligeras: util para traducir grandes volumenes de texto narrativo japones a chino manteniendo el registro y los honorificos, con un coste computacional bajo que permite procesar lotes extensos.
- Herramientas de fansub: integracion en pipelines de subtitulado donde se necesita traducir dialogos de anime o manga de forma rapida y local, sin depender de APIs externas.
- Plataformas de lectura online: traduccion bajo demanda de capitulos nuevos en tiempo casi real, ejecutando el modelo en servidores modestos o incluso en el dispositivo del usuario con cuantizaciones Q4.
- Investigacion en traduccion de dominio: comparacion de estrategias de ajuste fino (LoRA) frente a modelos genericos en tareas de traduccion especializada ja-zh.
- Procesamiento por lotes en local: con la cuantizacion Q4_K_M (1,2 GB) se puede desplegar en una GPU de consumo para traducir catalogos completos de obras sin coste por token.
- Prototipado de asistentes de lectura: integracion en aplicaciones de lectura que ofrezcan traduccion instantanea de texto seleccionado, aprovechando el formato conversacional del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con cuantizaciones Q4 (1,2 GB de pesos mas overhead de contexto); alrededor de 4-5 GB con f16 (3,7 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 1,8B, se espera una latencia baja en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| HY-MT2-1.8B-Manga-JaZh (este) | 1,8B | no disponible | ja, zh | other | GGUF, safetensors |
| Hunyuan-MT2 (base) | no disponible | no disponible | multilingue | no disponible | safetensors |
| Modelos de traduccion genericos (p. ej. NLLB-200) | 600M-54B | variable | multilingue | CC-BY-NC (segun variante) | safetensors, GGUF |
| Modelos LLM genericos pequenos (p. ej. Qwen2.5-1.5B) | 1,5B | 32K (tipico) | multilingue | Apache 2.0 (tipico) | safetensors, GGUF |

La comparativa directa con alternativas especializadas en traduccion ja-zh de manga no esta disponible en la informacion proporcionada. Frente a modelos genericos multilingues, este modelo sacrifica cobertura de idiomas a cambio de especializacion de dominio y un tamano reducido.

## Limitaciones y advertencias

- Solo traduce de japones a chino; no soporta otras direcciones ni otros pares de idiomas.
- La licencia es "other", lo que implica que las condiciones exactas de uso comercial no estan claras en la informacion disponible; es necesario consultar la model card del modelo base (DXTO/HY-MT2-1.8B-Manga-JaZh) antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en textos ambiguos o con jerga muy especifica no cubierta en el entrenamiento.
- El ajuste fino esta orientado a manga y ACGN; el rendimiento en otros dominios (tecnico, legal, medico) puede degradarse significativamente.
- No se documentan la longitud de contexto ni el proceso de alineacion, lo que dificulta evaluar el comportamiento en entradas largas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la fidelidad de la traduccion; se recomienda Q4_K_M o superior para uso en produccion.
- No hay informacion sobre sesgos especificos del modelo; al entrenarse sobre corpus de manga, puede reflejar estereotipos presentes en ese material.
- El modelo tiene 0 likes y 703 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/HY-MT2-1.8B-Manga-JaZh-GGUF
- Modelo base (adaptador LoRA): https://huggingface.co/DXTO/HY-MT2-1.8B-Manga-JaZh
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenSakura/OpenSakura-DS-260220-LN-ja-zh-COT-Lilith
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#HY-MT2-1.8B-Manga-JaZh-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
