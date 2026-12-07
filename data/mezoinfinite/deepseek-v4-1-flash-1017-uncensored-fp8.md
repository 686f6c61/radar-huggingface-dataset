# Mezoinfinite/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 es un ajuste de pesos del modelo DeepSeek-V4.1-Flash-1017 publicado por el usuario Mezoinfinite (con credito en la model card a @dealignai y a @jordanschenck por el computo). El modelo parte del checkpoint oficial de DeepSeek y elimina el comportamiento de rechazo mediante una edicion a nivel de pesos (abliteration), de modo que responde a peticiones que el modelo original declinaria. No se ha aplicado SFT, RLHF ni DPO: la unica intervencion es sobre los tensores, manteniendo intactos tokenizer, plantilla de chat y motor de inferencia.

Tecnicamente es un transformer MoE de 40 capas con 763.205.315.794 parametros totales, contexto nativo de 1 millon de tokens, capacidades multimodales (imagen y video), tool calling y niveles de esfuerzo de razonamiento (`low`, `high`, `max`). Los pesos se distribuyen en FP8 nativo (e4m3) con escalas de bloque ue8m0 y expertos en FP4, en 48 shards safetensors que suman 510,3 GB de repositorio, byte-compatibles con el formato de referencia de DeepSeek.

Su relevancia es doble: por un lado demuestra que el pipeline de abliteration puede aplicarse sobre un checkpoint FP8 nativo sin degradar a cuantizacion inferior; por otro, plantea un caso de estudio sobre los riesgos de redistribuir modelos sin salvaguardas, con implicaciones legales y de seguridad que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41), multimodal imagen+video |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP8 nativo e4m3 con escalas de bloque ue8m0; expertos MoE en FP4; sin GGUF oficial |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT (segun metadatos; ver advertencias sobre el modelo base) |
| Formato de pesos | safetensors (48 shards), 8-bit, byte-compatible con el motor `inference/` de DeepSeek |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1017: un transformer de mezcla de expertos (MoE) de 40 capas con atencion nativa para 1M de tokens, torre de vision para imagen y video, y decodificacion especulativa DSpark integrada en el motor de referencia. Los pesos se almacenan en FP8 e4m3 con escalas de bloque ue8m0 y los expertos en FP4, lo que reduce el footprint sin recurrir a cuantizacion post-hoc.

No hay entrenamiento adicional en este repositorio. La model card es explicita: no se ha aplicado SFT, RLHF, DPO, LoRA ni adaptadores en tiempo de carga; no se ha modificado el tokenizer ni la plantilla de chat; y no se ha usado un system prompt o prefacio de cumplimiento. La unica intervencion es una edicion de pesos (abliteration) realizada directamente sobre el checkpoint FP8 nativo, de modo que los tensores parcheados permanecen en FP8 e4m3 a su granularidad de bloque original. La model card advierte que cuantizar este bundle a bits bajos acumula el error de cuantizacion sobre la edicion de abliteration y puede degradar el cumplimiento; para releases de baja precision recomienda rehacer el pipeline sobre la precision objetivo (menciona un EXL3 2.9 bpw construido asi).

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Razonamiento multimodal: entrada de imagen y video (pipeline `image-text-to-text`).
- Tool calling y function calling, preservados del modelo base.
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 1M tokens.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Multilingue en ingles, chino, espanol, frances, ruso, italiano y tailandes.
- Cumplimiento ampliado: responde a peticiones en categorias que el modelo base rechazaria.
- Sin modo "thinking" desactivable por plantilla: la model card indica que no hay truco de `enable_thinking=false` ni override de system prompt.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin trocear, lo que simplifica pipelines de extraccion y resumen.
- Investigacion sobre seguridad y alineacion: util como objeto de estudio para medir como la abliteration afecta a la tasa de rechazo, la utilidad y la calibracion en comparacion con el modelo base.
- Generacion de codigo en produccion: el tool calling y el contexto largo permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y analisis de repositorios completos.
- Procesamiento de video e imagen: descripcion, indexado y respuesta a preguntas sobre material audiovisual gracias a la torre de vision.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y acceso a herramientas para consultar estado de pedidos o bases de conocimiento.
- Redaccion creativa y editorial sin filtros tematicos: util en entornos controlados (ficcion, guiones, contenido para adultos verificados) donde los rechazos del modelo base interrumpen el flujo.
- Traduccion y localizacion entre los siete idiomas soportados, con contexto amplio para mantener coherencia terminologica en documentos largos.
- Agentes autonomos de investigacion: combinacion de razonamiento multi-paso, herramientas y contexto de 1M para tareas de recopilacion y sintesis.

## Benchmarks y rendimiento

La model card incluye una evaluacion interna de MMLU en modo logit (57 materias x 20 preguntas, 1140 en total), greedy T=0, con el mismo prompt y decodificacion para ambos modelos. El bundle se ejecuto con el motor `inference/` de DeepSeek en 4xH200 (TP4); la base se evaluo contra la API oficial de chat completions de DeepSeek sirviendo los mismos pesos 1017.

| Modelo | MMLU-20x57 | Delta vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | referencia |
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (este repo) | no disponible en el extracto | no disponible |

El extracto de la model card se interrumpe antes de mostrar el resultado del bundle, por lo que no se dispone de la cifra completa ni de otros benchmarks (HumanEval, GSM8K, MMMU, etc.). No se han publicado en la informacion disponible resultados adicionales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 510,3 GB en FP8/FP4; la inferencia requiere agregar cache KV para contexto largo, que a 1M tokens es muy considerable. No se dispone de cifra exacta de VRAM pico.
- GPU recomendadas: la model card reporta ejecucion en 4xH200 con tensor parallelism 4. Para el modelo completo en precision nativa se necesita un nodo multi-GPU de gama alta (H200, H100 80GB, B200).
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) ni en configuraciones consumer tipicas. La model card advierte ademas que cuantizar este bundle a bits bajos degrada la calidad y el cumplimiento.
- Opciones de despliegue: motor `inference/` de referencia de DeepSeek (recomendado, byte-compatible); la libreria declarada es `transformers`. No se mencionan vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa DSpark deberia mejorar el throughput respecto a decodificacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | 763,2 B | 1M | Si (imagen/video) | MIT (segun metadatos) | Modelo oficial con salvaguardas; MMLU 87,63 % en la evaluacion de la model card |
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (este) | 763,2 B | 1M | Si | MIT (segun metadatos) | Abliterated a nivel de pesos; MMLU del bundle no disponible en el extracto |
| DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | no disponible | 1M | Si | no disponible | Version de baja precision construida rehaciendo el pipeline de abliteration; mencionada en la model card |

No se dispone de datos para comparar con otras familias (Qwen, Llama, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion deliberada de salvaguardas: el modelo responde a peticiones que el base rechazaria, lo que eleva el riesgo de contenido danino, legalmente problematico o inseguro. Requiere filtros externos y supervision humana en produccion.
- Acceso restringido: la model card define un formulario gated que exige confirmar mayoria de edad (18+), uso conforme a la ley y responsabilidad total sobre las salidas.
- Licencia: los metadatos declaran MIT, pero conviene verificar los terminos del modelo base de DeepSeek antes de uso comercial, ya que la licencia del derivado no puede ampliar los derechos del original.
- Alucinacion: no se aportan datos de calibracion ni de tasas de alucinacion; como todo LLM de gran escala, puede generar informacion falsa con apariencia de veracidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible.
- Cuantizacion: la model card advierte que derivar cuantizaciones de baja precision desde este bundle acumula error y puede degradar el cumplimiento; recomienda rehacer el pipeline sobre la precision objetivo.
- Cobertura idiomatica: solo se declaran siete idiomas; el rendimiento fuera de ellos no esta documentado.
- Reproducibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el benchmark del bundle esta incompleto en el extracto; la validacion independiente es inexistente.
- Trazabilidad: el autor del repositorio (Mezoinfinite) difiere del credito de la model card (@dealignai), lo que anade opacidad sobre la cadena de publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mezoinfinite/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Alias del mismo repo (mencionado en la model card): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Version EXL3 2.9 bpw UNCENSORED (mencionada en la model card): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor del pipeline: https://twitter.com/dealignai
- Twitter del proveedor de computo: https://twitter.com/jordanschenck
- Apoyo al desarrollo: https://ko-fi.com/dealignai
