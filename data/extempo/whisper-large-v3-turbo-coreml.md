# Extempo/whisper-large-v3-turbo-coreml

## Resumen

Extempo/whisper-large-v3-turbo-coreml es una copia sin modificaciones de la conversión a Core ML del modelo Whisper large-v3 turbo de OpenAI, realizada originalmente por Argmax para su framework WhisperKit. El repositorio lo mantiene el proyecto Extempo con el objetivo de que su aplicación de macOS pueda descargarlo directamente desde la sección de ajustes de modelos y utilizarlo para detectar cuándo empieza cada línea de letra cantada, todo ello en local y sin conexión.

Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper de OpenAI, en su variante "turbo" de large-v3. El repositorio pesa aproximadamente 0,6 GB e incluye los pesos convertidos a Core ML junto con el tokenizador de Whisper large-v3. No es un modelo entrenado ni ajustado por Extempo: todos los ficheros son idénticos byte a byte a los commits originales de Argmax y de OpenAI, verificados por SHA-256.

Su relevancia radica en que ofrece un empaquetado listo para usar en macOS mediante Core ML y WhisperKit, con licencia MIT, lo que facilita la integración de transcripción de audio de alta calidad en aplicaciones de escritorio sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos Core ML de 632 MB) |
| Idiomas soportados | no disponible (Whisper large-v3 es multilingue, pero la model card no detalla la lista) |
| Licencia | MIT (pesos Argmax/WhisperKit y OpenAI Whisper); tokenizador Apache 2.0 |
| Formato de pesos | Core ML (carpeta openai_whisper-large-v3-v20240930_turbo_632MB) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3 turbo de OpenAI, un modelo de reconocimiento automático del habla con arquitectura transformer encoder-decoder diseñada para transcripción y traducción de audio. La variante "turbo" reduce el coste computacional respecto a large-v3 estándar manteniendo una calidad cercana. En este repositorio, los pesos han sido convertidos a Core ML por Argmax para ejecutarse con WhisperKit en dispositivos Apple.

No se ha realizado ningún entrenamiento ni ajuste adicional por parte de Extempo: el repositorio es una copia exacta de la conversión de Argmax (commit 0f63a7800b00dd0226abd051b906c246e1907482) y del tokenizador de openai/whisper-large-v3 (commit 06f233fe06e710322aca913c1bc4249a0d71fce1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline automatic-speech-recognition.
- Detección de marcas temporales a nivel de palabra y de segmento, lo que permite alinear letras con audio (uso principal en la app Extempo).
- Ejecución local y offline en macOS mediante Core ML y WhisperKit.
- Capacidad multilingüe heredada de Whisper large-v3 (la model card no detalla los idiomas concretos).
- Soporte de traducción de audio a inglés implícito en la arquitectura Whisper (no detallado en la model card).
- No se menciona soporte de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Sincronización de letras en reproductores de música: la app Extempo utiliza el modelo para detectar cuándo empieza cada línea cantada y alinear la letra con la reproducción, aprovechando las marcas temporales por palabra.
- Transcripción de reuniones y notas de voz en macOS: al ejecutarse offline con Core ML, permite transcribir audio local sin enviar datos a la nube.
- Subtitulado automático de vídeos en aplicaciones de escritorio: el modelo genera texto con marcas temporales que pueden convertirse en ficheros de subtítulos.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones o contenido audiovisual en el propio Mac.
- Indexación y búsqueda de archivos de audio: transcribir grabaciones para hacerlas buscables por texto en aplicaciones de gestión documental.
- Prototipado rápido de funciones de voz en apps macOS: al estar empaquetado para WhisperKit, se integra con pocas líneas de código en proyectos Swift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que la inferencia requiere al menos ese espacio más el overhead de Core ML.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en hardware Apple (chips Apple Silicon y Mac con macOS) mediante Core ML.
- Compatibilidad con GPU consumer: no aplica directamente; está orientado a Mac, no a GPU NVIDIA/AMD.
- Opciones de despliegue: WhisperKit (framework de Argmax para Core ML en Apple), ejecución nativa con Core ML en macOS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Extempo/whisper-large-v3-turbo-coreml | no disponible | no disponible | Core ML | MIT (tokenizador Apache 2.0) | Hugging Face |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | Core ML | MIT | Hugging Face |
| openai/whisper-large-v3 | no disponible | no disponible | safetensors/PyTorch | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | safetensors/PyTorch | MIT | Hugging Face |

La diferencia principal frente a los modelos originales de OpenAI es el formato: este repositorio ofrece pesos Core ML listos para WhisperKit en macOS, mientras que openai/whisper-large-v3-turbo se distribuye en formato PyTorch/safetensors. Respecto a argmaxinc/whisperkit-coreml, es una copia idéntica de una de sus carpetas.

## Limitaciones y advertencias

- Es una copia sin cambios: cualquier limitación de Whisper large-v3 turbo aplica igualmente aquí (posibles errores en audio con ruido, acentos marcados o vocabulario muy específico).
- Riesgo de alucinación en pasajes de silencio o música sin voz, comportamiento conocido en modelos Whisper.
- La model card no detalla la lista de idiomas soportados ni la longitud de contexto, por lo que conviene consultar la documentación de Whisper large-v3 para esos datos.
- Restricción de plataforma: al estar en formato Core ML, está orientado a macOS/Apple Silicon y no es directamente desplegable en entornos Linux con GPU NVIDIA sin reconversión.
- Licencia MIT para los pesos y Apache 2.0 para el tokenizador; se debe conservar la atribución a OpenAI y Argmax.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado fuera de la app Extempo.
- Se distribuye "tal cual", sin garantía, según indica la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Extempo/whisper-large-v3-turbo-coreml
- Repositorio base (Argmax WhisperKit Core ML): https://huggingface.co/argmaxinc/whisperkit-coreml
- Tokenizador original: https://huggingface.co/openai/whisper-large-v3
- Código de Whisper (OpenAI): https://github.com/openai/whisper
