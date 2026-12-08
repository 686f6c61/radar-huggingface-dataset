# CohereLabs/cohere-transcribe-03-2026

## Resumen

Cohere Transcribe 03-2026 es un modelo especializado en reconocimiento automático del habla (ASR) desarrollado por CohereLabs. Con aproximadamente 2.070 millones de parámetros (2,07 B), se posiciona como un sistema de transcripción de tamaño medio, pensado para ser desplegado en infraestructura propia sin necesidad de GPUs de gama alta, a diferencia de los grandes modelos ASR propietarios. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, aunque el acceso en Hugging Face está restringido y requiere aceptar las condiciones de uso.

La relevancia de este lanzamiento radica en dos factores: por un lado, cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), lo que lo convierte en una opción multilingüe amplia para un modelo de su tamaño; por otro, su licencia permisiva y su integración nativa con `transformers` facilitan su adopción en pipelines de producción sin las restricciones habituales de los modelos ASR comerciales.

El modelo se publicó en marzo de 2026 y ha acumulado más de 73.000 descargas y 1.266 «likes» en pocos meses, lo que indica una adopción temprana significativa. Está etiquetado como compatible con endpoints y con despliegue en Azure, lo que sugiere que Cohere lo ha preparado para su uso en entornos gestionados además del despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `cohere_asr`; requiere código personalizado `custom_code` en `transformers`) |
| Parametros totales | 2.065.804.048 (≈2,07 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. La etiqueta `cohere_asr` y la dependencia de `custom_code` indican que el modelo utiliza una arquitectura propia de Cohere para ASR, no un transformer estándar de Hugging Face, y que requiere cargar código personalizado desde el repositorio para funcionar con la librería `transformers`. El tamaño del repositorio (4,1 GB) es coherente con un modelo de 2,07 B de parámetros en precisión de 16 bits.

Tampoco se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La ficha de Hugging Face está etiquetada con `eval-results`, lo que sugiere que existen resultados de evaluación publicados en la model card, pero no se han incluido en la información proporcionada.

## Capacidades

- Transcripción de audio a texto (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Reconocimiento de habla multilingüe, incluyendo idiomas con alfabetos no latinos (árabe, griego, japonés, coreano, chino).
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de Hugging Face y despliegue en Azure (etiquetas `endpoints_compatible` y `deploy:azure`).
- Evaluación en el leaderboard de ASR de Hugging Face (`hf-asr-leaderboard`), lo que permite comparación estandarizada con otros modelos.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio más allá de ASR, ni modos de razonamiento extendido.

## Casos de uso

- Subtitulado automático multilingüe: el modelo puede transcribir audio en cualquiera de los 14 idiomas soportados, lo que permite generar subtítulos para plataformas de vídeo con audiencias internacionales sin desplegar un modelo distinto por idioma.
- Actas de reuniones y notas de voz: con 2,07 B de parámetros, puede ejecutarse en infraestructura moderada para transcribir reuniones internas, entrevistas o notas de voz de forma local, evitando enviar audio sensible a servicios en la nube.
- Atención al cliente basada en voz: integrado en un pipeline de ASR más LLM, permite transcribir llamadas o mensajes de voz de clientes en español, inglés, francés, alemán, etc., y alimentar un sistema de análisis o respuesta automática.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio y vídeo para indexar y hacer buscable el contenido en archivos de medios, bibliotecas o repositorios corporativos.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones, webs o eventos, con cobertura de 14 idiomas y licencia Apache 2.0 que permite integrarlo en productos comerciales.
- Investigación lingüística y corpus: creación de corpus transcritos en varios idiomas para estudios de lingüística computacional o entrenamiento de otros modelos, aprovechando la licencia permisiva y el despliegue local.
- Despliegue en Azure o endpoints gestionados: gracias a las etiquetas `deploy:azure` y `endpoints_compatible`, puede integrarse en arquitecturas cloud gestionadas sin gestionar la infraestructura de GPU directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card está etiquetada con `eval-results` y el modelo figura en el `hf-asr-leaderboard`, por lo que es probable que existan métricas (WER, etc.) en la página de Hugging Face, pero no se han incluido en los datos proporcionados. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,07 B de parámetros, en FP16 se requieren aproximadamente 4,1 GB solo para los pesos, más memoria para activaciones y buffers de audio; en FP32, unos 8,3 GB. En cuantización de 8 bits, alrededor de 2,1 GB; en 4 bits, aproximadamente 1,1 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: una GPU consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) debería ser suficiente para inferencia en FP16. Para despliegues de alto throughput, A100 o H100 permiten mayor paralelismo y lotes más grandes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en FP16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (con `custom_code`), endpoints de Hugging Face, Azure (etiqueta `deploy:azure`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con cifras. Como referencia cualitativa, se puede comparar con:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 03-2026 | ≈2,07 B | no disponible | 14 | Apache 2.0 | Hugging Face (gated) |
| Whisper large-v3 (OpenAI) | ≈1,55 B | 30 s de audio por ventana | ~99 | MIT | Abierto |
| Whisper medium | ≈769 M | 30 s de audio por ventana | ~99 | MIT | Abierto |
| Alternativas ASR open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Whisper es solo orientativa: Whisper cubre más idiomas y tiene licencia MIT, mientras que Cohere Transcribe se centra en 14 idiomas con una arquitectura propia. No se dispone de datos de WER comparativos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es «gated» en Hugging Face; es necesario aceptar las condiciones de uso antes de descargarlo, lo que puede añadir fricción en pipelines automatizados.
- Requiere código personalizado (`custom_code`): no funciona con una carga estándar de `transformers` sin confiar en el código del repositorio, lo que implica revisar y auditar dicho código antes de usarlo en producción.
- Cobertura limitada a 14 idiomas: no cubre muchos idiomas presentes en Whisper u otros modelos ASR; para idiomas fuera de la lista, no es adecuado.
- Sin datos públicos de benchmarks en la información disponible: no se puede verificar el rendimiento real (WER) frente a alternativas sin consultar la model card o el leaderboard.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible pero incorrecto en audio con ruido, acentos no vistos o solapamiento de hablantes; se recomienda validación en dominios específicos.
- Sesgos: no se dispone de información sobre sesgos demográficos, acentos o dialectos; es probable que el rendimiento varíe entre variantes regionales de cada idioma (por ejemplo, español de España frente a latinoamericano).
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, pero conviene revisar las condiciones adicionales del acceso restringido en Hugging Face.
- Sin información sobre longitud máxima de audio: no se conoce la ventana de contexto de audio soportada, lo que dificulta planificar la transcripción de archivos largos (posible necesidad de segmentación).

## Enlaces

- Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- DOI: https://doi.org/10.57967/hf/8653
- Leaderboard ASR de Hugging Face: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard (referencia de la etiqueta `hf-asr-leaderboard`)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
