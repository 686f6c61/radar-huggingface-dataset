# ArifiLabs/WeSpeaker-ResNet34-LM-GGUF

## Resumen

WeSpeaker ResNet34-LM (GGUF) es una conversión al formato GGUF del modelo de reconocimiento de locutor Wespeaker/wespeaker-voxceleb-resnet34-LM, publicada por ArifiLabs para su motor de inferencia nativo en C++20 sobre ggml, denominado llama-voice.cpp. No se trata de un modelo generativo de lenguaje, sino de un extractor de embeddings de locutor (speaker embeddings) de 256 dimensiones que permite verificar identidades vocales, inscribir voces de usuarios y realizar diarización de hablantes en grabaciones con múltiples interlocutores.

El modelo resuelve un problema concreto en el despliegue local de asistentes de voz: saber quién habla sin enviar audio a la nube, bloquear ecos y voces de televisión que disparan palabras de activación de forma espuria, y etiquetar transcripciones multi-hablante. Según la model card, la diarización de una grabación completa se completa en 0,3 segundos (37,3x en tiempo real) al emparejarse con un modelo STT como Cohere-Transcribe-2.0-GGUF.

La relevancia actual radica en su naturaleza ligera (12,7 MiB en F16, 6.630.080 parámetros) y en que ofrece una vía sin Python para pipelines de voz en producción sobre hardware modesto. Está publicado bajo licencia Apache-2.0 y hereda la arquitectura ResNet34-LM del proyecto wenet-e2e/wespeaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34-LM (red neuronal convolucional residual con pooling estadístico, del proyecto WeSpeaker) |
| Parametros totales | 6.630.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16 (único archivo publicado) |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Dimension del embedding | 256 dimensiones |
| Tamano del archivo | 12,7 MiB (F16) |
| Motor de inferencia | llama-voice.cpp (C++20 + ggml) |
| Modelo base | Wespeaker/wespeaker-voxceleb-resnet34-LM |

## Arquitectura y entrenamiento

El modelo subyacente es un ResNet34-LM de WeSpeaker, una arquitectura convolucional residual diseñada para extracción de embeddings de locutor. La variante LM incorpora una capa de pooling estadístico (mean y standard deviation) sobre los mapas de activación convolucionales, que produce un vector de 256 dimensiones por segmento de audio. Este embedding se emplea típicamente con similitud coseno para tareas de verificación e identificación de locutor.

La información disponible no detalla el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de fine-tuning adicionales; el modelo base se asocia al corpus VoxCeleb (según el nombre del checkpoint upstream). La conversión a GGUF realizada por ArifiLabs preserva los pesos en F16 y los adapta al formato de llama-voice.cpp, pero no introduce cambios en la arquitectura ni en el entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, dado que no es un modelo transformer generativo.

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones a partir de audio.
- Verificación de locutor (speaker verification): comparar dos segmentos y decidir si pertenecen a la misma persona.
- Identificación de locutor (speaker recognition): asignar un hablante conocido a un segmento.
- Diarización de hablantes: etiquetar múltiples interlocutores en una grabación y exportar a SRT, VTT o JSON.
- Inscripción de voces domésticas (household voice enrollment) para que el asistente reconozca al usuario.
- Bloqueo de eco propio y de voces de televisión que podrían disparar palabras de activación.
- Integración con STT (Cohere-Transcribe-2.0-GGUF) para transcripciones etiquetadas por hablante.
- Ejecución local nativa sin Python mediante la CLI de llama-voice.cpp.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de audio.

## Casos de uso

- Diarización de reuniones y entrevistas: procesar un archivo WAV con varios participantes y generar un SRT con cada intervención etiquetada por hablante, útil para actas automáticas y subtitulado. La velocidad reportada de 0,3 s por grabación (37,3x tiempo real) lo hace viable en lotes.
- Asistente de voz doméstico con identificación de usuario: inscribir la voz de cada miembro del hogar y hacer que el asistente adapte respuestas o permisos según quién habla, sin enviar audio a servidores externos.
- Filtrado de falsos positivos de wake word: descartar activaciones provocadas por la propia voz del asistente (eco) o por la televisión, comparando el segmento entrante con los embeddings de locutores conocidos.
- Transcripción médica o legal con trazabilidad de hablante: en entornos con requisitos de privacidad, ejecutar STT y diarización en local mantiene el audio dentro de la infraestructura del cliente.
- Análisis de grabaciones de atención al cliente: separar agente y cliente en llamadas grabadas para métricas de tiempo de habla, turnos y calidad de la conversación.
- Subtitulado automático de contenido multi-hablante (podcasts, vídeos, clases): generar VTT o SRT con etiquetas de hablante en pipelines de postproducción.
- Sistemas de autenticación por voz de baja seguridad: verificación de locutor como segundo factor en aplicaciones de acceso local, dado el tamaño reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica de rendimiento operativo: diarización en 0,3 segundos (37,3x tiempo real) al combinarse con Cohere-Transcribe-2.0-GGUF, sin especificar el hardware empleado ni el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MiB para el archivo F16 de 12,7 MiB más buffers de inferencia; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ggml (RTX 4090, RTX 3060, GTX 1650, e incluso iGPU); no requiere A100 ni H100.
- Cabe en GPU consumer y también en CPU: el motor llama-voice.cpp está pensado para ejecución local nativa.
- Opciones de despliegue: llama-voice.cpp (CLI `llama-voice-cli`); no se documenta soporte para vLLM, TGI, llama.cpp estándar ni Ollama.
- Latencia y throughput: 0,3 s por grabación en el flujo de diarización reportado (37,3x tiempo real), sin detalle de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Embedding | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/WeSpeaker-ResNet34-LM-GGUF | 6,63 M | 256 dim | GGUF | Apache-2.0 | Hugging Face, 0 descargas |
| Wespeaker/wespeaker-voxceleb-resnet34-LM (upstream) | 6,63 M | 256 dim | PyTorch (safetensors/bin) | Apache-2.0 | Hugging Face |
| Modelos de diarización tipo pyannote | no disponible | no disponible | PyTorch | no disponible | Hugging Face |

La comparación con alternativas de diarización como pyannote no puede completarse con datos verificados en la información proporcionada; se indica "no disponible" para sus especificaciones.

## Limitaciones y advertencias

- Modelo de audio, no de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Idioma: la model card solo declara inglés; el rendimiento en castellano no está documentado y podría degradarse.
- Sin benchmarks publicados de precisión (EER, DER) en la información disponible; no se puede validar su calidad frente a alternativas.
- Riesgo de confusión entre locutores con voces similares o en condiciones de ruido, propio de los sistemas de verificación de locutor.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-10): madurez y soporte comunitario no verificables.
- Dependencia de un motor propietario del ecosistema (llama-voice.cpp); no hay soporte documentado en llama.cpp, Ollama, vLLM ni TGI.
- Única cuantización disponible (F16); no se ofrecen variantes Q4, Q5 u Q8.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base upstream antes de producción.
- Uso para autenticación biométrica: la verificación de locutor no debe emplearse como factor de seguridad fuerte sin medidas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Modelo base: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Modelo STT complementario: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Bundle todo-en-uno: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Repositorio upstream WeSpeaker: https://github.com/wenet-e2e/wespeaker
