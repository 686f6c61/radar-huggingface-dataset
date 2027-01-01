# luxfi/zen-asr

## Resumen

Zen ASR es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos desarrollado por Hanzo AI y Zoo Labs Foundation dentro de la suite independiente Zen LM. Su propósito es la transcripción multilingüe, la construcción de agentes de voz y el procesamiento de audio en streaming, cubriendo inglés y chino como idiomas declarados.

El modelo se publica en el Hub bajo el identificador `luxfi/zen-asr`, aunque la model card conserva el slug `zenlm/zen-asr` por compatibilidad de enlaces. Cuenta con aproximadamente 2.349 millones de parámetros y un repositorio de 4,7 GB en formato safetensors, lo que sitúa sus pesos en torno a 4-5 GB en precisión completa y en el rango de 1,2-2,5 GB con cuantización de 4-8 bits.

Su relevancia inmediata radica en que es un modelo Apache-2.0 sin restricciones de uso comercial, con soporte declarado de streaming y transcripción, lo que facilita su integración en pipelines de voz propios sin depender de APIs cerradas. La información pública sobre entrenamiento, benchmarks y arquitectura interna es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `qwen3_asr` en transformers) |
| Parametros totales | 2.349.217.408 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. El tag de transformers `qwen3_asr` indica que la implementación de referencia pertenece a la familia de modelos ASR de Qwen 3, pero no se documentan detalles sobre el encoder de audio, el decoder, el número de capas, la dimensión de los estados ocultos ni si emplea mecanismos de atención lineal o híbrida.

Tampoco se publican datos sobre el corpus de entrenamiento: número de horas de audio, composición del dataset, proporción entre inglés y chino, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. No hay mención a innovaciones técnicas concretas como decodificación especulativa o alineación forzada en este repositorio; la model card remite a un modelo hermano, Zen Aligner, para tareas de alineación.

## Capacidades

- Reconocimiento automático del habla para inglés y chino.
- Transcripción de audio con soporte declarado de streaming, según los tags del repositorio.
- Integración nativa con la librería `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo en infraestructuras de inferencia gestionada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión, audio generativo ni modo de pensamiento.
- No se documenta la longitud máxima de audio procesable ni si admite segmentación automática de audio largo.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede alimentar pipelines que convierten audio en texto para actas y búsqueda posterior, aprovechando su soporte de streaming para emitir texto parcial mientras el audio llega.
- Agentes de voz en tiempo real: al ser un modelo de 2,35 mil millones de parámetros con licencia Apache-2.0, puede desplegarse en infraestructura propia y acoplarse a un TTS para construir asistentes conversacionales sin coste por API.
- Subtitulado de contenido en inglés y chino: útil para generar subtítulos automáticos en vídeos o podcasts, con la salvedad de que no hay datos publicados sobre marcas de tiempo ni alineación palabra a palabra (la model card remite a Zen Aligner para esa función).
- Atención al cliente automatizada: transcripción de llamadas para clasificación de intenciones, resumen o cumplimiento normativo, con la ventaja de mantener el audio dentro de la infraestructura del operador.
- Indexación y búsqueda de archivos de audio: convertir grandes volúmenes de grabaciones en texto para búsqueda semántica o por palabras clave.
- Investigación en ASR multilingüe: al ser Apache-2.0 y estar publicado en el Hub, sirve como línea base reproducible para experimentos comparativos en inglés y chino.
- Preprocesado para pipelines de datos: transcripción masiva de audio para construir datasets de texto o entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de WER o CER sobre conjuntos como Common Voice, LibriSpeech, AISHELL ni comparaciones con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamaño de pesos (2,35 mil millones de parámetros, repositorio de 4,7 GB), se estima en torno a 5-6 GB en FP16/BF16 y aproximadamente 1,5-2,5 GB con cuantización de 4-8 bits, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría esperar funcionamiento en GPU de consumo con 8 GB o más en FP16, y en GPUs de 4-6 GB con cuantización; no hay datos del autor que lo confirmen.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más en precisión completa; con cuantización, posiblemente en 4-6 GB. No confirmado.
- Opciones de despliegue: `transformers` es la librería declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados en la información disponible, llama.cpp y Ollama no están verificados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características publicadas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen ASR (`luxfi/zen-asr`) | 2,35 mil millones | no disponible | en, zh | Apache-2.0 | Hugging Face |
| Zen ASR 0.6B (`zenlm/zen-asr-0.6b`) | 0,6 mil millones (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Zen Aligner (`zenlm/zen-aligner`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Otras alternativas de ASR abierto de tamaño comparable no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no cuantificado; los modelos ASR pueden generar texto plausible en segmentos con ruido o silencio, pero no hay evaluación publicada para este modelo.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en otros idiomas, incluido el español, no está verificado.
- Longitud de audio y contexto: no documentados, por lo que no se conoce el comportamiento en audios largos ni la necesidad de segmentación.
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Caveat de producción: el repositorio figura bajo el autor `luxfi` mientras que la model card referencia `zenlm/zen-asr`, lo que puede generar confusión en la trazabilidad y en la descarga; verificar el origen antes de integrarlo en sistemas críticos.
- Ausencia de benchmarks y de documentación de entrenamiento: no es posible evaluar calidad, latencia ni robustez sin pruebas propias.
- Fecha de creación y actualización del repositorio muy reciente, sin descargas ni likes registrados: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-asr
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
