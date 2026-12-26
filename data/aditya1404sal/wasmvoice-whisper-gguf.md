# Aditya1404Sal/wasmvoice-whisper-gguf

## Resumen

wasmvoice-whisper-gguf es una conversión a GGUF con cuantización Q8_0 de Whisper large-v3, el modelo de reconocimiento automático del habla de OpenAI presentado en diciembre de 2023. La publica el usuario Aditya1404Sal como artefacto auxiliar de wasmvoice, una aplicación que ejecuta la transcripción directamente en el navegador mediante WebGPU. El problema que resuelve es de distribución y despliegue: ofrece los pesos ya empaquetados en un único fichero de 1,7 GB listo para el motor audio.cpp (familia `crisperwhisper`), evitando al usuario la conversión desde los safetensors F16 originales.

No hay entrenamiento ni ajuste adicional: los pesos son los de `openai/whisper-large-v3` en la revisión `06f233fe06e710322aca913c1bc4249a0d71fce1`, únicamente reducidos a 8 bits. Esto permite cargar un modelo de ~1,55 mil millones de parámetros en entornos con memoria limitada, incluido un navegador con WebGPU, a cambio de una pérdida mínima de precisión frente al F16.

Su relevancia ahora es acotada pero clara: es un caso práctico de cuantización de un modelo de audio para inferencia local y en cliente, con licencia Apache-2.0 heredada del modelo fuente, lo que facilita su uso comercial y su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | ~1.550 millones (modelo base Whisper large-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | Q8_0 (8 bits) en el fichero publicado |
| Idiomas soportados | no disponible en la ficha; Whisper large-v3 cubre multitud de idiomas segun el modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `whisper-large-v3-q8_0.gguf`, 1.715.217.344 bytes, sha256 `82e11f1dc12381310e5db2f1420ccf34b28536aa388505d23a23f0708e056772`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3, un transformer encoder-decoder entrenado por OpenAI para transcripción y traducción de voz a texto. Esta publicación no modifica los pesos ni realiza entrenamiento adicional: toma los safetensors F16 de la revisión fijada y los convierte con la herramienta `audiocpp_gguf` en el commit `5c3becb5bbab461a4e5bc7ec9eb4d67fa81a3222`, usando la familia `crisperwhisper` y la especificación `model_specs/crisperwhisper.json` con `--type q8_0`.

Durante la conversión, el script `engine/whisper/convert.sh full` del repositorio wasmvoice descarga los ficheros fuente (config, generation config, tokenizer, vocabulary, merges y preprocessor config) y los incrusta en el propio GGUF, de modo que el fichero resultante es autosuficiente para el motor audio.cpp. No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineamiento, ya que corresponden al modelo original y no se reproducen en esta ficha.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo transcripción, heredado de Whisper large-v3.
- Ejecución en navegador sobre WebGPU dentro de la pestaña Transcribe de wasmvoice, descargando el GGUF y ejecutándolo en el cliente.
- Inferencia local mediante el motor audio.cpp, sin dependencias de servicios en la nube.
- Empaquetado autosuficiente: tokenizer, vocabulario y configuración de preprocesado quedan embebidos en el GGUF.
- Compatibilidad nominal con la familia `crisperwhisper` de audio.cpp.
- No se documentan capacidades de tool calling, agentes, visión ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción en el navegador sin servidor: wasmvoice descarga el GGUF y lo ejecuta en WebGPU, de forma que el audio del usuario no sale del dispositivo; adecuado para aplicaciones de privacidad estricta.
- Subtitulado de vídeo en aplicaciones web: integración en un editor o reproductor que necesite generar subtítulos al vuelo en el cliente.
- Prototipado de motores ASR en C/C++ o Rust: audio.cpp carga el GGUF directamente, lo que simplifica la evaluación de Whisper large-v3 en entornos nativos.
- Despliegue en portátiles o equipos de escritorio sin GPU de datacenter: el fichero Q8_0 de 1,7 GB cabe en memoria de CPU y GPU de consumo.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q8_0 frente a versiones F16 u otras cuantizaciones del mismo modelo base.
- Bases de dictado o asistentes de voz offline: aplicaciones de escritorio que requieren transcripción continua sin conectividad.
- Pruebas de integración en pipelines de audio: verificación de que el formato GGUF de la familia `crisperwhisper` carga y produce salidas coherentes con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER ni comparativas con el modelo F16 original.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 1.715.217.344 bytes (≈1,71 GB); la inferencia requiere además memoria para activaciones y tensores temporales, aunque no se especifica cifra concreta.
- GPU recomendadas: no se documentan modelos concretos; el caso de uso declarado es WebGPU en navegador, lo que implica GPUs de consumo compatibles con WebGPU.
- GPU de consumo: cabe en GPUs con 4 GB o más de VRAM; no se confirma lista concreta de modelos compatibles.
- Opciones de despliegue: audio.cpp (familia `crisperwhisper`) y el cliente wasmvoice sobre WebGPU. No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wasmvoice-whisper-gguf (esta ficha) | ~1.550 M (large-v3) | no disponible (Whisper: 30 s) | GGUF Q8_0 | Apache-2.0 | Conversión Q8_0 de Whisper large-v3 para audio.cpp y wasmvoice |
| openai/whisper-large-v3 (F16) | ~1.550 M | no disponible (Whisper: 30 s) | safetensors F16 | Apache-2.0 | Modelo fuente; mayor huella en disco (~3 GB en F16) |
| whisper.cpp (GGUF/GGML de Whisper) | ~1.550 M en large-v3 | no disponible | GGUF | Apache-2.0 (modelo) | Otra familia de conversión para un motor distinto (whisper.cpp); no compatible directamente con audio.cpp |
| Whisper large-v3-turbo | no disponible en esta información | no disponible | safetensors | Apache-2.0 | Variante con menor número de capas del decoder; no es el modelo base de esta ficha |

## Limitaciones y advertencias

- La model card no documenta evaluación de calidad tras la cuantización Q8_0; se asume degradación mínima pero no está verificada.
- No es un modelo nuevo: cualquier sesgo, alucinación conocida o limitación idiomática de Whisper large-v3 se hereda íntegramente.
- La lista de idiomas no está disponible en la ficha; se debe consultar la del modelo base `openai/whisper-large-v3`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación comunitaria de que la conversión funcione correctamente en todos los entornos.
- Compatibilidad restringida a la familia `crisperwhisper` de audio.cpp en un commit concreto (`5c3becb5...`); cambios en el motor pueden romper la carga.
- Verificar la integridad con el sha256 indicado (`82e11f1d...`) antes de desplegar.
- Whisper está entrenado sobre ventanas de audio de 30 segundos; no es un modelo de transcripción en streaming ni de contextos de audio largos por diseño.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución, pero se deben conservar avisos de copyright y el texto de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aditya1404Sal/wasmvoice-whisper-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Motor audio.cpp: https://github.com/0xShug0/audio.cpp
- Cliente wasmvoice: https://github.com/Aditya1404Sal/wasmvoice
- Revisión del modelo fuente: `06f233fe06e710322aca913c1bc4249a0d71fce1`
- Commit de audio.cpp: `5c3becb5bbab461a4e5bc7ec9eb4d67fa81a3222`
