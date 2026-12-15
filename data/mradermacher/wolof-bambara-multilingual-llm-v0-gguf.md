# mradermacher/wolof-bambara-multilingual-llm-v0-GGUF

## Resumen

`mradermacher/wolof-bambara-multilingual-llm-v0-GGUF` es la version cuantizada en formato GGUF del modelo `soynade-research/wolof-bambara-multilingual-llm-v0`, un LLM multilingue orientado a la traduccion y el procesamiento de lenguaje natural entre wolof, bambara, frances e ingles. El modelo base fue desarrollado por soynade-research y esta construido sobre la familia Qwen3, segun las etiquetas de la model card. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source.

El modelo cuenta con aproximadamente 8.190 millones de parametros y esta disenado especificamente para lenguas de Africa Occidental (wolof y bambara) junto con frances e ingles, un nicho poco cubierto por los LLM generalistas. Su relevancia radica en que ofrece una alternativa open source para tareas de traduccion, educacion y procesamiento linguistico en lenguas africanas de bajos recursos, con licencia AGPL-3.0.

La version GGUF facilita el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles, ofreciendo cuantizaciones desde Q2_K (3,4 GB) hasta f16 (16,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (segun etiquetas de la model card) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Wolof (wo), bambara (bm), frances (fr), ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (cuantizacion de safetensors del modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Las etiquetas indican que el modelo esta construido sobre Qwen3, lo que sugiere una arquitectura transformer decoder-only de la familia Qwen3 con aproximadamente 8.190 millones de parametros. No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

Los datasets citados en la model card son `soynade-research/Bambara-Speech-Translation-Data` y `soynade-research/FineWeb2-HQ-50k-Wolof`, lo que indica entrenamiento con datos de traduccion de bambara (incluyendo datos de voz) y datos web de alta calidad en wolof. No se proporciona el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta `oolel-trainer` sugiere el uso de un framework de entrenamiento propio de soynade-research.

## Capacidades

- Traduccion multilingue entre wolof, bambara, frances e ingles (pipeline declarado: translation).
- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de lenguas de Africa Occidental de bajos recursos (wolof y bambara).
- Aplicaciones educativas (etiqueta `education`).
- Capacidad multilingue limitada a los cuatro idiomas declarados (wo, bm, fr, en).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion automatica wolof-frances e ingles-wolof: el modelo esta disenado especificamente para pares de idiomas que incluyen lenguas de Africa Occidental, un nicho con poca cobertura en modelos generalistas. Puede integrarse en pipelines de traduccion para documentos, noticias o contenido web.
- Traduccion bambara-frances para servicios publicos: en contextos de administracion y atencion ciudadana en Mali, donde el bambara es lengua vehicular, el modelo puede facilitar la comunicacion con hablantes que no dominan el frances.
- Material educativo multilingue: la etiqueta `education` sugiere uso en generacion de contenido pedagogico y ejercicios en wolof y bambara, apoyando la ensenanza en lenguas locales.
- Procesamiento de datos de voz transcritos: dado el dataset `Bambara-Speech-Translation-Data`, el modelo puede emplearse en pipelines de transcripcion y traduccion de audio en bambara, combinado con sistemas ASR.
- Chatbots de atencion al cliente en wolof: la etiqueta `conversational` permite desplegar asistentes conversacionales en wolof para servicios locales, con cuantizaciones Q4_K_M que caben en GPUs de consumo.
- Investigacion linguistica y creacion de corpus: el modelo puede usarse para generar y anotar datos en wolof y bambara, contribuyendo a reducir la brecha de recursos para estas lenguas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (3,4 GB) y Q4_K_S (4,9 GB) permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,4 GB; Q3_K_S ~3,9 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB.
- GPU recomendadas: no disponible (no se especifican en la model card). Por tamano, el modelo en Q4_K_M cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB; en f16 requeriria GPUs de 24 GB o superiores (RTX 4090, A100, H100).
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q8_0 en GPUs de 8-12 GB; f16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/vLLM, aunque no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base pertenece a la familia Qwen3 con ~8,19 B de parametros, pero no se han publicado metricas que permitan compararlo con alternativas como Qwen3-8B, Llama-3.1-8B o modelos especializados en lenguas africanas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wolof-bambara-multilingual-llm-v0 (este) | ~8,19 B | No disponible | AGPL-3.0 | GGUF en HF |
| Qwen3-8B | ~8 B | No disponible en esta ficha | No disponible | No disponible |
| Llama-3.1-8B | ~8 B | No disponible en esta ficha | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Los modelos entrenados con datos web (FineWeb2) pueden heredar sesgos de las fuentes.
- Riesgo de alucinacion: no se documenta; como LLM de ~8 B, es esperable en tareas generativas abiertas.
- Limitaciones de contexto o idioma: el soporte multilingue se limita a wolof, bambara, frances e ingles; no se especifica la longitud de contexto maxima.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; el uso comercial en servicios en red puede obligar a liberar el codigo fuente de la aplicacion que lo integra. Revisar implicaciones legales antes de produccion.
- Caveat de cuantizacion: los quants Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se dispone de informacion sobre evaluacion de calidad de traduccion ni sobre el proceso de entrenamiento del modelo base.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/wolof-bambara-multilingual-llm-v0-GGUF
- Modelo base: https://huggingface.co/soynade-research/wolof-bambara-multilingual-llm-v0
- Pagina de overview de quants: https://hf.tst.eu/model#wolof-bambara-multilingual-llm-v0-GGUF
- Dataset Bambara Speech Translation: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- Dataset FineWeb2-HQ-50k-Wolof: https://huggingface.co/datasets/soynade-research/FineWeb2-HQ-50k-Wolof
- FAQ de mradermacher sobre cuantizaciones: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
