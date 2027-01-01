# hanzoai/zen-aligner

## Resumen

Zen Aligner es un modelo de alineamiento forzado de voz a texto (forced alignment) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite de especialistas Zen LM. Su funcion principal es asignar marcas temporales precisas a palabras ya transcritas sobre un audio, lo que permite generar subtitulos y leyendas sincronizadas. Esta edicion, publicada bajo el identificador `hanzoai/zen-aligner`, es una distribucion derivada del modelo maestro `zenlm/zen-aligner` orientada a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo se presenta con el pipeline `automatic-speech-recognition` y la etiqueta de arquitectura `qwen3_asr` en los metadatos del Hub, con 917.728.896 parametros totales y un repositorio de 1,8 GB en formato safetensors. Soporta ingles y chino, y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que resuelve una tarea complementaria a la transcripcion automatica: no transcribe audio, sino que alinea un texto conocido con el audio para obtener timestamps a nivel de palabra. Es util en pipelines de subtitulado, doblaje y analisis de audio donde se requiere sincronizacion fina sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (etiqueta del Hub); detalles de arquitectura interna no disponibles |
| Parametros totales | 917.728.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos del Hub etiquetan el modelo con la arquitectura `qwen3_asr`, lo que sugiere una base de modelo de reconocimiento de voz de la familia Qwen3 ASR adaptada a la tarea de alineamiento forzado. No se dispone de informacion detallada sobre la configuracion de capas, mecanismos de atencion ni dimensiones internas en la informacion proporcionada.

El modelo es un finetune del modelo base `zenlm/zen-aligner` (relacion `finetune` declarada en la model card). No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La tarea objetivo es el alineamiento forzado con marcas temporales para subtitulos, segun las etiquetas `forced-alignment`, `timestamps` y `subtitles`.

## Capacidades

- Alineamiento forzado de texto a audio: asigna marcas temporales a palabras de una transcripcion existente.
- Generacion de timestamps a nivel de palabra para subtitulos y leyendas.
- Soporte multilingue limitado a ingles y chino.
- Integracion con el ecosistema `transformers` y con el pipeline `automatic-speech-recognition`.
- Distribucion orientada a agentes y entorno empresarial (Hanzo Cloud, `api.hanzo.ai`, `hanzo-engine`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.

## Casos de uso

- Subtitulado automatico de video: dado un audio y su transcripcion, el modelo genera timestamps por palabra para producir subtitulos sincronizados (SRT/VTT) en ingles o chino.
- Doblaje y localizacion: alinear el texto traducido con el audio original permite ajustar duraciones y sincronizar locuciones en estudios de doblaje.
- Busqueda y navegacion dentro de audio: los timestamps por palabra permiten construir indices navegables para podcasts y grabaciones largas.
- Edicion de video basada en texto: con marcas temporales precisas, los editores pueden cortar y montar clips seleccionando fragmentos de la transcripcion.
- Analisis de reuniones y clases: alinear transcripciones con audio facilita la revision, citas con marca de tiempo y auditoria de contenido.
- Pipeline de accesibilidad: generacion de subtitulos para contenido educativo o corporativo en ingles y chino sin depender de APIs propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 917,7 millones de parametros, en precision completa (fp32) se requeririan aproximadamente 3,7 GB solo para pesos; en fp16/bf16, unos 1,8 GB; en cuantizacion de 8 bits, en torno a 0,9 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4-8 GB de VRAM o mas, segun precision.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-aligner | 917,7 M | no disponible | en, zh | Apache-2.0 | Hugging Face |
| zenlm/zen-aligner (base) | no disponible | no disponible | no disponible | Apache-2.0 (segun model card) | Hugging Face |
| zenlm/zen-asr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| zenlm/zen-asr-0.6b | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los modelos comparables citados en la model card pertenecen a la misma suite Zen LM; no se dispone de datos de parametros, contexto ni rendimiento de ellos en la informacion proporcionada. No se dispone de comparativas con modelos de terceros.

## Limitaciones y advertencias

- Solo soporta ingles y chino; otros idiomas no estan cubiertos.
- Es un modelo de alineamiento forzado, no de transcripcion: requiere un texto de entrada ya transcrito.
- No hay datos publicados de benchmarks, por lo que el rendimiento real no esta cuantificado.
- Riesgo de alucinacion o desalineacion no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y avisos correspondientes; revisar `LICENSE` y `NOTICE` del repositorio.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Es una distribucion derivada (Hanzo AI Edition) del modelo maestro; conviene verificar diferencias respecto al original antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen-aligner
- Modelo base: https://huggingface.co/zenlm/zen-aligner
- Zen ASR: https://huggingface.co/zenlm/zen-asr
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
