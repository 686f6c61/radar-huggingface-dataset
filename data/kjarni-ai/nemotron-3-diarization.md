# kjarni-ai/Nemotron-3-Diarization

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificación de quién habla y cuándo) desarrollado originalmente por NVIDIA y redistribuido sin modificaciones por kjarni-ai para su uso dentro de la librería Kjarni. El modelo etiqueta cada segmento y cada palabra de una transcripción generada por Whisper o Qwen3-ASR con el hablante correspondiente, soportando hasta ocho hablantes simultáneos. Su propósito es resolver el problema de atribución de voz en pipelines de transcripción automática, un paso crítico para actas de reuniones, subtitulado y análisis de audio multi-hablante.

Con aproximadamente 99,2 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto pensado para ejecutarse en CPU sin necesidad de NeMo, PyTorch ni CUDA. La arquitectura se basa en un Sortformer en streaming, una variante de diarización que procesa el audio de forma secuencial y mantiene el estado entre fragmentos, lo que permite asignar identificadores estables a los hablantes a lo largo de toda la grabación. Esta redistribución es relevante porque elimina la dependencia del ecosistema NVIDIA y expone el modelo a través de enlaces nativos en Rust, Python, C#, C++, Go y línea de comandos.

La licencia es OpenMDW-1.1, una licencia de pesos abiertos con condiciones específicas que conviene revisar antes de un uso comercial. El modelo se distribuye en formato safetensors y su integración principal es la librería Kjarni, aunque al ser una copia sin cambios del modelo de NVIDIA, los pesos subyacentes son los originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (diarizacion de hablantes) |
| Parametros totales | 99.226.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Pipeline | voice-activity-detection |
| Libreria | kjarni |
| Modelo base | nvidia/Nemotron-3-Diarization |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Sortformer en modo streaming, diseñada específicamente para diarización de hablantes. A diferencia de los enfoques tradicionales de clustering (que agrupan embeddings de voz tras procesar el audio completo), el Sortformer procesa el audio de forma secuencial y produce directamente probabilidades de actividad por hablante en cada trama. Esto permite asignar identificadores estables en el tiempo: un hablante conserva su número aunque vuelva a intervenir tras una pausa, como se observa en el ejemplo de la model card con Kennedy reapareciendo tras la lectura de LibriVox. El modelo soporta hasta ocho hablantes.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens de audio procesados ni si hubo etapas de ajuste fino con RLHF o DPO. La model card indica que los pesos son idénticos a los de NVIDIA y que las probabilidades de hablante de Kjarni están dentro de 0,002 de las de transformers 5.25.1 usando `Nemotron3DiarizationForAudioFrameClassification` en f32 sobre CPU, lo que sugiere una implementación fiel de la inferencia original. La innovación principal es la capacidad de streaming con estado persistente, que evita reclasificar hablantes al procesar audio largo y permite etiquetar palabra por palabra, dividiendo un segmento cuando el hablante cambia a mitad de frase.

## Capacidades

- Diarización de hablantes con soporte de hasta ocho hablantes simultáneos.
- Etiquetado a nivel de segmento y a nivel de palabra, con división automática de turnos cuando el hablante cambia dentro de un mismo segmento.
- Asignación estable de identificadores: los hablantes se numeran desde 0 en orden de primera aparición y conservan su número en intervenciones posteriores.
- Integración con transcripciones de Whisper y Qwen3-ASR dentro de Kjarni, independientemente del modelo de reconocimiento de voz elegido.
- Generación de salidas en SRT y WebVTT con el nombre del hablante en cada cue.
- Ejecución en CPU sin NeMo, PyTorch ni CUDA; opción de mover el modelo de voz (no el de diarización) a GPU mediante Vulkan, Metal o DirectX 12.
- API nativa en Rust, Python, C#, C++, Go y línea de comandos.
- No soporta tool calling ni razonamiento multi-paso: es un modelo discriminativo de clasificación de tramas de audio, no generativo.

## Casos de uso

- Actas de reuniones: el modelo etiqueta cada intervención con su hablante sobre la transcripción de Whisper, permitiendo generar actas con atribución correcta y distinguir quién propuso cada acción. Es adecuado por su soporte de hasta ocho hablantes y su capacidad de mantener identificadores estables en reuniones largas.
- Subtitulado de entrevistas y podcasts: combinado con Whisper o Qwen3-ASR, produce archivos WebVTT o SRT donde cada cue indica el hablante, listo para publicación o accesibilidad.
- Análisis de llamadas de atención al cliente: permite separar la voz del agente y del cliente en grabaciones mono, habilitando métricas de tiempo de habla, turnos y cumplimiento de guiones sin infraestructura GPU.
- Investigación cualitativa: transcripción diarizada de entrevistas semiestructuradas para análisis temático, con la ventaja de ejecutarse en CPU en un portátil convencional.
- Documentación clínica o legal: atribución de intervenciones en consultas o declaraciones grabadas, donde distinguir quién dijo qué es un requisito probatorio.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU (unos 2,7 segundos adicionales sobre 35 segundos de audio en un Intel Core i7-13700), encaja en pipelines de transcripción masiva donde el coste de GPU es prohibitivo.
- Integración en aplicaciones de escritorio o móviles: las APIs nativas en C#, C++, Go y Rust permiten incorporar diarización en herramientas locales sin depender de Python ni de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comparación de fidelidad numérica: las probabilidades de hablante de Kjarni están dentro de 0,002 de las de transformers 5.25.1 con `Nemotron3DiarizationForAudioFrameClassification` en f32 sobre CPU. Como referencia de rendimiento práctico, el modelo añade aproximadamente 2,7 segundos al procesamiento de un audio de 35 segundos en un Intel Core i7-13700.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo corre en CPU por defecto; con 99,2 millones de parámetros en f32 ocupa aproximadamente 0,4 GB de memoria, por lo que en GPU requeriría menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte Vulkan, Metal o DirectX 12 para el modelo de voz asociado; el modelo de diarización en sí se ejecuta en CPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++, Go); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: en CPU, aproximadamente 2,7 segundos adicionales sobre 35 segundos de audio en un Intel Core i7-13700; el resto del tiempo lo consume el modelo de reconocimiento de voz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hablantes | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Nemotron-3-Diarization (kjarni-ai) | 99,2 M | no disponible | hasta 8 | OpenMDW-1.1 | CPU nativa, streaming |
| pyannote/speaker-diarization-3.1 | no disponible | no disponible | no disponible | MIT (con condiciones de acceso) | PyTorch, CPU/GPU |
| NVIDIA NeMo diarization | no disponible | no disponible | no disponible | Apache 2.0 (segun version) | NeMo/PyTorch, GPU recomendada |

La comparación cuantitativa de precisión (DER, error de diarización) no está disponible en la información proporcionada. Frente a pyannote y NeMo, la ventaja de esta distribución es la ausencia de dependencias de PyTorch y CUDA y la integración nativa multi-lenguaje; la desventaja es el ecosistema más reducido y una licencia menos permisiva que MIT o Apache 2.0.

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 no es equivalente a MIT o Apache 2.0; es imprescindible revisar sus términos antes de un uso comercial o de redistribución.
- El límite de ocho hablantes puede ser insuficiente en reuniones grandes o audio con muchas voces superpuestas.
- No se documentan sesgos específicos, pero al ser un modelo de NVIDIA sin ajuste adicional, hereda las limitaciones de su dataset de entrenamiento, no disponible en la información.
- Riesgo de confusión entre hablantes con voces similares o en condiciones de ruido, solapamiento de voces y audio de baja calidad; no se publican métricas de error de diarización.
- La diarización depende de la calidad de la transcripción previa: errores de Whisper o Qwen3-ASR en los límites de palabra pueden propagarse al etiquetado.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento; su uso está restringido a clasificación de tramas de audio.
- La información sobre idiomas soportados no está disponible; el modelo opera sobre características acústicas, pero el rendimiento multilingüe no está documentado.
- El repositorio tiene solo 127 descargas y 0 likes, por lo que la validación comunitaria es escasa; conviene probar el modelo en el dominio concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Paper de referencia: arxiv:2611.12246
