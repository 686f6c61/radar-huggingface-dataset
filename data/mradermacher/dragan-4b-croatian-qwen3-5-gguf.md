# mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF

## Resumen

Dragan-4B-Croatian-Qwen3.5-GGUF es la version cuantizada en formato GGUF del modelo xtools-at/Dragan-4B-Croatian-Qwen3.5, un modelo de lenguaje de aproximadamente 4.326 millones de parametros derivado de la familia Qwen3.5 y ajustado mediante SFT para croata (hr) y fines conversacionales, de razonamiento, codigo y uso de herramientas. La cuantizacion la realiza mradermacher, un empaquetador conocido de modelos GGUF orientados a inferencia local con llama.cpp y derivados.

El modelo base esta afinado con un conjunto heterogeneo de datos sinteticos y de destilacion de trazas de razonamiento procedentes de modelos como Gemini 4 Neon, DeepSeek V4 y Claude Opus 4.6/4.7, ademas de datasets croatas (wiki instruct, NER, aritmetica) y trazas de agentes Hermes. Una caracteristica relevante es que el autor lo etiqueta como "uncensored", "decensored" y "heretic", lo que implica un ajuste orientado a reducir rechazos en la generacion, algo que conviene tener en cuenta en produccion.

La publicacion es muy reciente (diciembre de 2026) y acumula 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia publica de calidad ni benchmarks. Su interes practico es doble: por un lado, ofrece soporte nativo de croata en un tamano de 4B; por otro, el empaquetado GGUF con 13 cuantizaciones distintas permite desplegarlo en GPU de consumo y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, segun tags; no se detallan detalles internos) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (sin indicacion de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | hr (croata), en, zh, es, ru, ja |
| Licencia | other (no especificada en la model card) |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas por mradermacher); el modelo base en Hugging Face esta en formato transformers |

## Arquitectura y entrenamiento

La cartula de modelo no describe explicitamente la arquitectura interna ni el procedimiento de entrenamiento, pero los tags y metadatos indican que se trata de un modelo de 4.326 millones de parametros de la familia Qwen3.5, afinado mediante SFT sobre un conjunto de datos en su mayoria sintetico. Los datasets declarados incluyen:

- `xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x`: datos sinteticos croatas de razonamiento generados con Gemini 4 Neon.
- `croguana/hy4-croatian-synthetic-v1`, `croguana/hr-wiki-instruct`, `croguana/hr-ner-chat` y `croguana/hr-arithmetic`: instrucciones, wikis, NER y aritmetica en croata.
- `Jackrong/DeepSeek-V4-Distill-8000x`, `Jackrong/Claude-opus-4.6-TraceInversion-9000x` y `Jackrong/Claude-opus-4.7-TraceInversion-5000x`: trazas de razonamiento destiladas de modelos propietarios.
- `lambda/hermes-agent-reasoning-traces`: trazas de razonamiento de agentes.

No se indican el numero total de tokens de entrenamiento, la composicion porcentual del dataset, ni si se aplicaron RLHF, DPO o tecnicas de alineacion adicionales. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor marca el modelo con etiquetas como `distilled` y `uncensored`, lo que sugiere que parte del ajuste busca reducir los comportamientos de rechazo tipicos de modelos alineados.

## Capacidades

- Generacion de texto conversacional en croata y en los demas idiomas declarados (en, zh, es, ru, ja).
- Razonamiento y cadenas de pensamiento: el entrenamiento con trazas de modelos como DeepSeek V4 y Claude Opus 4.6/4.7 esta orientado a habilidad de razonamiento; la model card no menciona las etiquetas literales que se usan para activar el modo pensamiento.
- Generacion de codigo: etiqueta `coding` explicita y datos de entrenamiento orientados a tareas tecnicas.
- Uso de herramientas (tool calling / function calling): etiqueta `tool-use` y trazas de agentes Hermes.
- Capacidades de agente y razonamiento multi-paso: implícitas en las trazas de agentes incluidas en el conjunto de datos.
- Capacidades multilingues limitadas a los idiomas declarados; el croata es el idioma objetivo principal.
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (multi-modal supplement), lo que indica que existe soporte de vision, aunque la model card no documenta el detalle.
- Modo "uncensored"/"decensored": entrenamiento orientado a reducir rechazos; no es una capacidad funcional per se, pero afecta a su comportamiento.

## Casos de uso

- Atencion al cliente en croata: el modelo puede gestionar conversaciones multi-turno en croata con un tamano de 4B que cabe en una RTX 4090 o incluso en una GPU de gama media. Al no publicarse la longitud de contexto, conviene validar el margen real antes de usarlo en produccion.
- Procesamiento de documentos y wikis en croata: los datos `hr-wiki-instruct` lo hacen adecuado para tareas de instrucciones sobre contenido enciclopedico, resumen y reescritura.
- Extraccion de entidades nombradas (NER): el dataset `hr-ner-chat` sugiere afinado para extraccion de entidades en conversaciones; util en pipelines de analisis documental en croata.
- Razonamiento aritmetico y resolucion de problemas: el dataset `hr-arithmetic` esta orientado a calculos; util como asistente de calculo en aplicaciones de educacion y banca.
- Agentes con tool calling: la etiqueta `tool-use` y las trazas de agentes Hermes permiten integrarlo en flujos que llamen a APIs, aunque la fiabilidad de las llamadas debe validarse en pruebas propias.
- Despliegue local y en el borde: las cuantizaciones Q4_K_M (2,9 GB) y Q4_K_S (2,7 GB) permiten ejecutarlo en portatiles con GPU de consumo o en CPU, lo que facilita aplicaciones de privacidad en local para usuarios croatas.
- Generacion de codigo en pipelines de desarrollo: la etiqueta `coding` y la cuantizacion Q6_K/Q8_0 permiten usarlo como asistente de codigo en entornos donde no se quieran enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead, redondeado):
  - Q2_K (2,1 GB): ~3 GB.
  - Q3_K_M (2,5 GB): ~3,5 GB.
  - IQ4_XS / Q4_K_S (2,7 GB): ~3,7 GB.
  - Q4_K_M (2,9 GB): ~4 GB.
  - Q5_K_M (3,3 GB): ~4,4 GB.
  - Q6_K (3,7 GB): ~4,8 GB.
  - Q8_0 (4,7 GB): ~5,8 GB.
  - f16 (8,8 GB): ~10 GB.
  - Si se usan ficheros mmproj para vision, anadir ~0,5-0,8 GB adicionales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 24 GB, A100 40/80 GB o H100. Cualquier GPU con 6-8 GB de VRAM soporta cuantizaciones Q4 y superiores.
- Cabe en GPU de consumo: si. La mayoria de portatiles con 6-8 GB de VRAM pueden ejecutar Q4_K_M; en CPU, Q4_K_S/Q4_K_M son las opciones rapidas recomendadas por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier servidor compatible con GGUF (vLLM requiere el modelo en formato safetensors, no GGUF; el repo base si tiene pesos transformers). El modelo usa el formato GGUF y la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles, no se han publicado datos. El autor recomienda Q4_K_S y Q4_K_M como opciones rapidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Croatian-Qwen3.5-GGUF (este) | ~4,3B | no disponible | hr, en, zh, es, ru, ja | other | GGUF en HF, 0 descargas |
| xtools-at/Dragan-4B-Croatian-Qwen3.5 (modelo base) | ~4,3B | no disponible | hr, en, zh, es, ru, ja | other | formato transformers en HF |
| Qwen3.5 base (familia) | ~4B (segun corresponda) | no disponible | multilingue | no disponible en la informacion | no disponible en la informacion |
| Otros modelos croatas de 4B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

Observaciones: la informacion disponible no incluye comparativas oficiales frente a otros modelos croatas, ni benchmarks que permitan situar a Dragan-4B frente a Qwen3.5 original o frente a otros modelos de 3-7B. La comparativa mas directa es contra el propio modelo base sin cuantizar.

## Limitaciones y advertencias

- Licencia "other": no se especifica el texto de la licencia en la model card; es imprescindible consultar el repositorio del modelo base antes de usar en produccion o con fines comerciales.
- Sesgos conocidos: no se documentan; al estar entrenado predominantemente con datos sinteticos generados por Gemini 4 Neon y trazas de modelos propietarios como Claude Opus y DeepSeek, puede heredar sesgos de esos modelos.
- Riesgo de alucinacion: propio de un modelo de 4B; sin benchmark de evaluacion no se puede cuantificar, pero se recomienda validacion humana en tareas de alta precision.
- Modelo "uncensored"/"decensored"/"heretic": el ajuste busca reducir rechazos, lo que puede producir respuestas inapropiadas o inseguras en entornos sensibles; requiere filtros adicionales en produccion.
- Longitud de contexto no documentada: impide planificar tareas de contexto largo sin pruebas propias.
- Datos de entrenamiento sinteticos y destilados: la calidad del modelo dependera fuertemente de la calidad de las trazas generadas por los modelos docentes.
- Cero descargas y cero likes en el momento de la ficha: no existe evidencia de la comunidad sobre su calidad ni de su estabilidad.
- Idioma: fuera de croata y de los idiomas declarados, el rendimiento no esta garantizado.
- Ficheros mmproj para vision presentes pero sin documentacion sobre capacidades visuales, resolucion de imagen ni contexto multimodal.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF
- Modelo base en Hugging Face: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Dragan-4B-Croatian-Qwen3.5-GGUF
- Instrucciones generales de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
