# kjarni-ai/Nemotron-3-Diarization

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificación de "quién habla y cuándo") desarrollado originalmente por NVIDIA y redistribuido sin modificaciones por kjarni-ai para su ejecución local a través de la librería Kjarni. El modelo etiqueta cada segmento y cada palabra de una transcripción generada por Whisper o Qwen3-ASR con el hablante correspondiente, soportando hasta ocho hablantes simultáneos. Se basa en una arquitectura streaming Sortformer, un enfoque de transformer orientado a diarización en streaming, con aproximadamente 99,2 millones de parámetros y un tamaño de repositorio de 0,4 GB.

Su relevancia radica en que permite ejecutar diarización de hablantes completamente offline y en CPU, sin necesidad de NeMo, PyTorch ni CUDA, lo que facilita su integración en aplicaciones de escritorio, móviles o entornos con recursos limitados. La librería Kjarni ofrece bindings nativos en Python, Rust, C#, C++ y Go, además de una interfaz de línea de comandos, lo que reduce considerablemente la fricción de despliegue frente a las soluciones habituales basadas en el ecosistema NVIDIA NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (transformer para diarizacion) |
| Parametros totales | 99.226.504 (~99,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo es independiente del idioma; depende del modelo ASR) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Modelo base | nvidia/Nemotron-3-Diarization |
| Libreria | kjarni |
| Pipeline | voice-activity-detection |
| Hablantes maximos | 8 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura streaming Sortformer, un diseño de transformer especializado en diarización de hablantes que procesa audio de forma incremental, lo que permite identificar cambios de hablante en tiempo real o en modo offline. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo es una redistribución sin cambios del modelo original de NVIDIA (nvidia/Nemotron-3-Diarization), por lo que las innovaciones técnicas provienen del desarrollo original de NVIDIA.

Un aspecto destacable es que el modelo funciona de forma independiente del motor de reconocimiento de voz: se combina con cualquier modelo Whisper o Qwen3-ASR disponible en Kjarni para asignar hablantes a segmentos y palabras. La salida incluye numeración de hablantes desde 0 en orden de primera aparición, y mantiene la identidad del hablante cuando este reaparece tras una intervención de otro. Además, el modelo puede dividir un segmento si el cambio de hablante ocurre a mitad del mismo, y los formatos SRT y WebVTT incluyen el nombre del hablante en cada cue.

## Capacidades

- Diarización de hablantes hasta un máximo de ocho voces simultáneas.
- Asignación de hablante a nivel de segmento y de palabra individual.
- Detección de cambios de hablante dentro de un mismo segmento, con división automática del turno.
- Mantenimiento consistente de la identidad del hablante a lo largo de toda la grabación, incluso tras reapariciones.
- Integración con transcripciones de Whisper y Qwen3-ASR.
- Exportación a formatos de subtítulos SRT y WebVTT con etiquetas de hablante.
- Ejecución completamente offline, sin dependencias de NeMo, PyTorch ni CUDA.
- Ejecución en CPU (con opción de aceleración GPU vía Vulkan, Metal o DirectX 12 para el modelo de voz).
- Bindings nativos en Python, Rust, C#, C++ y Go, además de CLI.
- No dispone de capacidades de generación de texto, razonamiento, código ni visión; es un modelo especializado exclusivamente en diarización.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo etiqueta cada intervención con el hablante correspondiente, permitiendo generar actas con atribución precisa de cada participante en grabaciones de hasta ocho personas, algo habitual en reuniones de equipo o sesiones de consejo.
- Generación de subtítulos accesibles: al exportar a SRT o WebVTT con etiquetas de hablante, se obtienen subtítulos que identifican quién habla en cada momento, útil para vídeos educativos, entrevistas y contenido divulgativo.
- Análisis de llamadas de atención al cliente: en grabaciones de centros de contacto, el modelo separa las voces del agente y del cliente, facilitando la evaluación de calidad, la extracción de métricas de conversación y el cumplimiento normativo.
- Documentación clínica: en consultas médicas grabadas, la diarización permite separar las intervenciones del profesional sanitario y del paciente, mejorando la estructura de las notas clínicas generadas a partir de la transcripción.
- Investigación cualitativa y periodismo: en entrevistas y grupos focales, el modelo permite atribuir cada declaración a su autor, agilizando el análisis de transcripciones en estudios académicos y trabajos periodísticos.
- Sistemas de transcripción en dispositivos con recursos limitados: al ejecutarse en CPU sin CUDA ni PyTorch, el modelo es adecuado para aplicaciones de escritorio o embebidas que necesitan diarización offline, como grabadoras inteligentes o dispositivos de reunión sin conexión a internet.
- Procesamiento de archivos de audio históricos o de dominio público: la model card muestra el ejemplo de una grabación con Kennedy y un voluntario de LibriVox, lo que ilustra su uso en la atribución de voces en archivos de audio de archivo o divulgación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las probabilidades de hablante de Kjarni coinciden con la implementación de NVIDIA en el audio de ejemplo, pero no se proporcionan métricas cuantitativas como DER (Diarization Error Rate), MMLU u otros indicadores estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo ocupa aproximadamente 400 MB en disco y la model card indica que se ejecuta en CPU.
- GPU recomendadas: no se especifican modelos concretos. La aceleración GPU (opcional) se realiza a través de Vulkan, Metal o DirectX 12, lo que permite usar GPUs de distintos fabricantes.
- Cabe en GPU consumer: sí, dado su tamaño reducido (~99 M de parámetros y 0,4 GB de repositorio), aunque la ejecución por defecto es en CPU.
- Opciones de despliegue: librería Kjarni con bindings para Python, Rust, C#, C++ y Go, además de CLI (`kjarni transcribe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de audio, no de lenguaje.
- Latencia y throughput estimados: en un Intel Core i7-13700, el modelo añade aproximadamente 2,7 segundos al procesamiento de un audio de 35 segundos. No se dispone de datos de throughput para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/Nemotron-3-Diarization | ~99,2 M | No disponible | openmdw-1.1 | Hugging Face, via Kjarni | Redistribucion sin cambios de NVIDIA; ejecucion offline sin NeMo/PyTorch/CUDA |
| nvidia/Nemotron-3-Diarization | ~99,2 M | No disponible | openmdw-1.1 | Hugging Face (NVIDIA) | Modelo original; requiere ecosistema NeMo/PyTorch |
| pyannote/speaker-diarization (referencia) | No disponible | No disponible | No disponible | Hugging Face | Alternativa popular basada en PyTorch; no se dispone de comparacion cuantitativa en la informacion proporcionada |
| Diarizacion via WhisperX | No disponible | No disponible | No disponible | GitHub | Combina Whisper con diarizacion; no se dispone de comparacion cuantitativa en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento (DER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la informacion disponible; al ser un modelo de diarización, puede verse afectado por la calidad del audio, el solapamiento de voces y la similitud entre timbres.
- Riesgo de alucinacion: no aplica en el sentido habitual de generación de texto, pero la asignación de hablantes puede ser incorrecta en grabaciones con ruido, reverberación o voces muy similares.
- Límite de hablantes: el modelo soporta como máximo ocho hablantes simultáneos; en grabaciones con más participantes la atribución puede degradarse.
- Limitaciones de idioma: el modelo es independiente del idioma del habla, pero su precisión depende del modelo ASR subyacente (Whisper o Qwen3-ASR) y de la calidad de la transcripción.
- Restricciones de licencia: la licencia es openmdw-1.1 (etiquetada como "other" en el Hub). Es necesario revisar el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial y redistribución.
- Caveat para producción: el modelo se distribuye a través de la librería Kjarni, por lo que su uso en producción está ligado a las plataformas soportadas por dicha librería (Python, Rust, C#, C++, Go y CLI). No se mencionan integraciones con frameworks estándar de inferencia como ONNX Runtime o TensorRT.
- El modelo no incluye reconocimiento de voz; requiere un modelo ASR adicional (Whisper o Qwen3-ASR) para generar la transcripción que luego etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Guía de Kjarni: https://kjarni.ai/blog/nemotron-diarization-without-nemo/
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
- Instalador (Linux/macOS): https://kjarni.ai/install.sh
- Instalador (Windows): https://kjarni.ai/install.ps1
- Audio de ejemplo: https://github.com/kjarni-ai/kjarni/raw/main/crates/kjarni/tests/fixtures/two_speakers.flac
- Paper de referencia: arxiv:2611.12246
