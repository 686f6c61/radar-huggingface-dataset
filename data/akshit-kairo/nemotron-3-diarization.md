# akshit-kairo/Nemotron-3-Diarization

## Resumen

Nemotron 3 Diarization es un modelo de diarización de hablantes ("quién habla y cuándo") publicado por NVIDIA dentro de su familia Nemotron. Se distribuye como pesos abiertos con licencia OpenMDW-1.1 y está pensado para audio real con hasta ocho hablantes simultáneos, tanto en modo offline como en streaming con latencias que bajan hasta los 80 ms. El modelo sigue el enfoque Sortformer: en lugar de un pipeline en cascada (segmentación, embedding y clustering), resuelve la asignación de hablantes de extremo a extremo mediante clasificación de frames de audio, ordenando sus canales de salida según la primera aparición de cada hablante.

Arquitectónicamente es un modelo de clasificación de frames de audio con aproximadamente 99,2 millones de parámetros (según los pesos en safetensors del repositorio, de 0,7 GB). Para el modo streaming adopta la Arrival-Order Speaker Cache (AOSC) y una cola FIFO introducidas en Streaming Sortformer: la caché conserva la identidad de los hablantes entre fragmentos y la FIFO aporta contexto reciente en cada paso de procesamiento. Un único checkpoint sirve para configuraciones de baja latencia y para inferencia de estilo offline con buffers de 30,4 s.

Su relevancia práctica está en que unifica diarización offline y en streaming en un solo modelo pequeño, con salida de resolución de frame configurable en múltiplos de 10 ms y sin límite de duración de audio cuando se usa inferencia por chunks. Esto lo hace atractivo para transcripción con etiquetado de hablante en reuniones, subtitulado en directo o análisis de llamadas, donde los pipelines clásicos añaden latencia y complejidad operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (clasificación de frames de audio de extremo a extremo) con AOSC y cola FIFO para streaming |
| Parametros totales | 99.226.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | buffer de entrada configurable: 80 ms mínimo, 0,32 s recomendado en streaming, 30,4 s en configuración offline; duración de audio ilimitada con inferencia por chunks |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | no disponible (modelo agnóstico al idioma, opera sobre audio) |
| Licencia | openmdw-1.1 (uso comercial y no comercial permitido según la model card) |
| Formato de pesos | safetensors, GGUF, .nemo |

## Arquitectura y entrenamiento

El modelo es un diarizador de extremo a extremo basado en Sortformer: recibe audio y produce, frame a frame, la probabilidad de actividad de cada hablante en hasta ocho canales de salida. La permutación de hablantes se resuelve por orden de llegada, de modo que el canal 1 corresponde al primer hablante que aparece en el audio, el canal 2 al segundo, y así sucesivamente. Esto elimina la necesidad de clustering posterior y de umbrales de similitud entre embeddings.

Para streaming, incorpora la Arrival-Order Speaker Cache (AOSC), que retiene información de hablantes de fragmentos anteriores para mantener la identidad a lo largo del tiempo, y una cola FIFO que aporta contexto de frames recientes en cada paso. La configuración se define con parámetros medidos en frames de 80 ms: `SPKCACHE_LEN`, `FIFO_LEN`, `CHUNK_LEN`, `RIGHT_CONTEXT` y `UPDATE_PERIOD`. La resolución de salida es configurable en múltiplos de 10 ms. No se dispone en la información proporcionada de detalles sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO; la model card remite al paper (arXiv:2611.12246) para esos detalles.

## Capacidades

- Diarización de hablantes ("who spoke when") con hasta ocho hablantes simultáneos.
- Inferencia en streaming con latencia de buffer de entrada desde 80 ms (mínimo recomendado 0,32 s) y en modo offline con buffer de 30,4 s.
- Inferencia por chunks sin límite máximo de duración de audio.
- Resolución temporal de salida configurable en múltiplos de 10 ms.
- Etiquetado de hablante a nivel de palabra cuando se combina con transcripción (por ejemplo, `nemo-speech transcribe --diarize --json`).
- Detección de actividad de voz (pipeline declarado: voice-activity-detection).
- Entrada flexible: archivos WAV individuales, listas de archivos, arrays de numpy (con sample_rate obligatorio) y manifiestos JSONL.
- Integración con NVIDIA NeMo Speech para entrenamiento, fine-tuning e inferencia, y con NeMo-Speech.cpp como runtime nativo en C++ para despliegue local.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablante: el modelo se combina con un ASR en streaming para producir actas donde cada intervención queda atribuida a su hablante, gracias al soporte de hasta ocho participantes y a la caché AOSC que mantiene identidades durante reuniones largas.
- Subtitulado en directo: con buffers de 0,32 s y salida cada 10 ms, encaja en pipelines de baja latencia para etiquetar quién habla en retransmisiones o eventos, sin esperar a procesar el audio completo.
- Análisis de llamadas de atención al cliente: al no tener límite de duración con inferencia por chunks, permite procesar grabaciones largas de centros de contacto y separar agente y cliente para métricas de tiempos de habla y solapamientos.
- Diarización de entrevistas y podcasts: en modo offline con buffer de 30,4 s se obtiene la mejor calidad para contenido pregrabado de dos a ocho locutores, alimentando después herramientas de edición que recortan por hablante.
- Investigación en lingüística y ciencias sociales: permite segmentar corpus de audio multihablante de forma reproducible y con resolución de 10 ms para estudiar turnos de palabra, interrupciones y solapamientos.
- Despliegue en dispositivos o entornos sin Python: mediante NeMo-Speech.cpp y pesos GGUF, el modelo puede ejecutarse como binario nativo para diarizar audio localmente en máquinas modestas.
- Preprocesado para pipelines de voz: la salida de actividad por hablante sirve como entrada para separación de fuentes, reconocimiento de hablante o resumen automático de reuniones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 99,2 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 0,4 GB; en fp16 unos 0,2 GB. El repositorio completo pesa 0,7 GB, por lo que la huella de memoria es muy reducida y el cuello de botella es el cómputo de audio, no la VRAM.
- GPU recomendadas: cualquier GPU NVIDIA moderna es suficiente; para streaming de baja latencia conviene una GPU dedicada (por ejemplo, serie A100, H100 o RTX 4090) para mantener el ritmo de chunks, aunque el modelo es lo bastante pequeño para ejecutarse en GPUs de gama media.
- Cabe en GPU de consumo: sí, con amplio margen, incluidas tarjetas con 4-8 GB de VRAM; también es viable en CPU mediante NeMo-Speech.cpp.
- Opciones de despliegue: NVIDIA NeMo Speech (Python, `nemo-toolkit[asr]`), NeMo-Speech.cpp (runtime C++ nativo, pesos GGUF), y carga directa con `SortformerEncLabelModel.from_pretrained`.
- Latencia y throughput: la model card indica latencia de buffer de entrada desde 80 ms y configuración recomendada de 0,32 s; no se proporcionan cifras de throughput (RTF) ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / buffer | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Diarization | 99,2 M | 80 ms a 30,4 s según configuración; audio ilimitado por chunks | Sortformer con AOSC y FIFO, hasta 8 hablantes | openmdw-1.1 | Hugging Face, NeMo, NeMo-Speech.cpp |
| Streaming Sortformer (referencia citada) | no disponible | streaming por chunks | Sortformer con AOSC y FIFO | no disponible | citado en la model card |
| Sortformer original (referencia citada) | no disponible | offline | Sortformer, orden por primera llegada | no disponible | citado en la model card |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos de referencia en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Límite de ocho hablantes simultáneos; con más participantes la asignación de canales puede degradarse o mezclar hablantes.
- El orden de canales depende de la primera aparición de cada hablante, por lo que las etiquetas no son identidades persistentes entre audios distintos.
- No se han publicado en la información disponible datos de sesgos, robustez frente a acentos, ruido o solapamientos intensos; conviene validar con audio propio antes de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos de actividad de voz y de confusión entre hablantes con voces similares.
- La model card no detalla el rendimiento por idioma; el modelo opera sobre características acústicas, pero no hay garantías publicadas para lenguas o condiciones acústicas concretas.
- La licencia openmdw-1.1 permite uso comercial según la model card, pero conviene revisar el texto completo de la licencia para obligaciones de atribución y redistribución.
- El repositorio consultado (akshit-kairo/Nemotron-3-Diarization) es una copia con 0 descargas; para producción debe referenciarse el repositorio oficial de NVIDIA y verificar la integridad de los pesos.
- El identificador de librería es `nemo`, no `transformers`, pese a la etiqueta; la integración estándar requiere NeMo Speech o NeMo-Speech.cpp.

## Enlaces

- Hugging Face (copia consultada): https://huggingface.co/akshit-kairo/Nemotron-3-Diarization
- Blog de NVIDIA sobre Nemotron Diarization: https://huggingface.co/blog/nvidia/nemotron-diarization
- Paper de referencia: https://arxiv.org/abs/2611.12246
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-diarization
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guía de diarización de NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/cli.md#diarize-audio
- NVIDIA NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Referencias citadas en la model card: arXiv:2409.06656, arXiv:2507.18446, arXiv:2605.15442, arXiv:2507.09226, arXiv:2408.13106
