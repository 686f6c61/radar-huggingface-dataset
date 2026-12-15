# cserb/cohere-transcribe-2.0-metal

## Resumen

`cserb/cohere-transcribe-2.0-metal` es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0` de Cohere, empaquetada en el formato que consume la librería Swift `cohere-metal` para ejecutarse en Apple Silicon (macOS 26). No ha sido entrenada ni ajustada: se trata exclusivamente de una cuantización y reempaquetado de los pesos originales en tres ficheros (`weights.bin`, `index.json`, `vocab.json`) con el encoder a 8 bits y el decoder a 4 bits, lo que reduce el repositorio a 2,1 GB.

Su relevancia es práctica: permite a aplicaciones nativas de macOS descargar los pesos ya exportados en lugar de ejecutar el script de exportación en Python, y ejecutar transcripción de voz en local sobre hardware Apple. Al ser una conversión de terceros (autor `cserb`), no está respaldada por Cohere y hereda la licencia Apache 2.0 de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (arquitectura concreta del modelo base: no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder a 8 bits (q8), decoder a 4 bits (q4) |
| Idiomas soportados | no disponible (la API de transcripción acepta un parámetro `language`, p. ej. `"de"`) |
| Licencia | Apache 2.0 (pesos y conversión); el código de `cohere-metal` es MIT |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` (formato propio de cohere-metal; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es `CohereLabs/cohere-transcribe-2.0`, un sistema de reconocimiento automático del habla con estructura encoder-decoder (el pipeline declarado es `automatic-speech-recognition`). Esta conversión no aporta entrenamiento ni ajuste fino: parte de la revisión `e317dfd3fbb332e2478a9d8f6672a5a73731ce6b` del modelo original y aplica el exportador `tools/export.py --encoder-quant q8 --decoder-quant q4` de `cohere-metal` (revisión `e7611bee7006809b59dbf3233b163e1f16e95718`).

Los cambios respecto al original son de plegado y cuantización de pesos: se fusiona BatchNorm en la convolución previa, se concatenan las matrices Q, K y V en una sola, y se integra la proyección encoder-decoder en las claves y valores de la atención cruzada. El detalle de datos de entrenamiento, número de tokens y uso de RLHF/DPO del modelo base no está disponible en la información proporcionada.

## Capacidades

- Transcripción de voz a texto (ASR) en local sobre Apple Silicon mediante la librería Swift `cohere-metal`.
- Selección de idioma en la llamada de transcripción (`language: "de"` en el ejemplo de la model card).
- API asíncrona (`try await transcriber.transcribe(...)`) pensada para integrarse en aplicaciones macOS.
- Soporte de marcas de tiempo desactivado en este modelo: `cohere-metal` no devuelve tiempos por palabra para esta variante (la variante Nano sí los ofrece).
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni agentes.

## Casos de uso

- Transcripción local en apps de notas de voz para macOS: la app descarga los tres ficheros y llama a `CohereTranscriber(folder:)` para convertir audio en texto sin enviar datos a la nube, aprovechando la cuantización q8/q4 para reducir el espacio en disco a 2,1 GB.
- Subtitulado de grabaciones en aplicaciones de edición de vídeo nativas: se transcribe el audio en el propio Mac y se insertan los textos en la línea de tiempo; al no haber marcas de tiempo por palabra, el alineado debe hacerse por segmentos o con otra herramienta.
- Dictado por voz en herramientas de productividad: integración del transcriber en un campo de entrada que pasa las muestras de audio y el código de idioma elegido por el usuario.
- Archivado y búsqueda de reuniones en entornos con requisitos de privacidad: al ejecutarse en local en Apple Silicon, el audio no sale del dispositivo, lo que encaja en sectores con restricciones de tratamiento de datos.
- Prototipado de pipelines ASR en Swift: sirve como punto de partida para desarrolladores que quieren evaluar el modelo de Cohere sin montar un entorno Python, pasando directamente del repositorio a la app.
- Transcripción multilingüe en aplicaciones de viaje o atención presencial: el parámetro `language` permite fijar el idioma de la transcripción según el contexto del usuario, siempre que el modelo base cubra ese idioma (la lista de idiomas no está disponible en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon con macOS 26 (requisito explícito de `cohere-metal`).
- VRAM/tamaño en disco: el repositorio ocupa 2,1 GB con encoder a 8 bits y decoder a 4 bits; la memoria unificada necesaria para inferencia no está cuantificada en la información disponible.
- GPU recomendadas: no disponible; el modelo no está pensado para GPU NVIDIA ni para despliegue en servidores x86.
- Opciones de despliegue: exclusivamente la librería Swift `cohere-metal` (https://github.com/BradleyFarquharson/cohere-metal). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `cserb/cohere-transcribe-2.0-metal` | no disponible | no disponible | cohere-metal (q8/q4) | Apache 2.0 | Conversión no oficial; solo Apple Silicon con macOS 26; sin marcas de tiempo por palabra |
| `CohereLabs/cohere-transcribe-2.0` | no disponible | no disponible | original (no disponible) | Apache 2.0 | Modelo base oficial; requiere exportación en Python para cohere-metal |
| `cserb/cohere-transcribe-2.0-nano-metal` | no disponible | no disponible | cohere-metal | no disponible | Variante Nano del mismo autor; sí ofrece marcas de tiempo por palabra |
| Otros modelos ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Cohere; posibles diferencias de comportamiento frente al modelo original tras la cuantización q8/q4 y el plegado de capas.
- Sin marcas de tiempo por palabra en esta variante; si se necesitan, la model card remite a la variante Nano.
- Requiere macOS 26 y Apple Silicon; no es desplegable en Linux, Windows ni GPU NVIDIA con el formato proporcionado.
- La lista de idiomas soportados no está documentada en esta ficha; el parámetro `language` existe, pero no se garantiza cobertura de todos los códigos.
- Riesgo de errores de transcripción inherente a los modelos ASR, especialmente con audio ruidoso, acentos o vocabulario técnico; no se han publicado métricas (WER) en la información disponible.
- Licencia Apache 2.0 en pesos y conversión, con código de `cohere-metal` bajo MIT: uso comercial permitido, pero conviene conservar los avisos de licencia y atribución a Cohere.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cserb/cohere-transcribe-2.0-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/cserb/cohere-transcribe-2.0-nano-metal
- Librería cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
