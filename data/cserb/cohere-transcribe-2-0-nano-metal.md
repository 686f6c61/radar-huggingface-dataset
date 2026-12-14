# cserb/cohere-transcribe-2.0-nano-metal

## Resumen

Cohere Transcribe 2.0 Nano Metal es una conversión no oficial del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, empaquetada en el formato que consume la biblioteca cohere-metal para ejecutarse en Apple Silicon. El autor de la conversión es el usuario de Hugging Face cserb, y no está respaldada ni producida por Cohere. El objetivo es permitir que una aplicación descargue los pesos ya convertidos en lugar de ejecutar el script de exportación en Python.

La conversión aplica cuantización mixta (encoder a 8 bits y decoder a 4 bits) y pliega operaciones (BatchNorm dentro de la convolución previa, fusión de Q, K y V en una sola matriz, y proyección encoder-decoder dentro de las claves y valores de cross-attention). No se ha entrenado ni ajustado nada: es únicamente un cambio de formato y precisión.

Su relevancia es práctica: ofrece una vía de despliegue local de transcripción con marcas de tiempo a nivel de palabra en macOS sobre Apple Silicon, con un repositorio de apenas 0,5 GB y licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automático del habla (según la model card, con cabezas de marcas de tiempo a nivel de palabra) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder a 8 bits, decoder a 4 bits (cuantización mixta aplicada en la exportación) |
| Idiomas soportados | no disponible en la información proporcionada; la model card menciona el parámetro `language` en la API y que las marcas de tiempo por palabra funcionan en todos los idiomas soportados por cohere-metal excepto chino y japonés |
| Licencia | Apache 2.0 (pesos de Cohere y conversión); el código de cohere-metal es MIT |
| Formato de pesos | `weights.bin` (pesos cuantizados y plegados), `index.json` (configuración y mapa de tensores), `vocab.json` (tokenizer) y `alignment.json` (vocabulario de la cabeza de marcas de tiempo) |

## Arquitectura y entrenamiento

El modelo subyacente es CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automático del habla con arquitectura encoder-decoder. La conversión no altera la arquitectura lógica, pero sí reorganiza los pesos: el encoder se cuantiza a 8 bits y el decoder a 4 bits, se pliega la BatchNorm en la convolución anterior, se fusionan las matrices Q, K y V en una sola, y se integra la proyección encoder-decoder en las claves y valores de la atención cruzada. Las cabezas de marcas de tiempo a nivel de palabra se conservan al final de `weights.bin`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias del modelo base. La conversión se realizó con la herramienta `tools/export.py --encoder-quant q8 --decoder-quant q4` de cohere-metal, sobre la revisión `bb5db01cc62986c11ea68c7e141ca95a262cc35b` del modelo original y la revisión `e7611bee7006809b59dbf3233b163e1f16e95718` de cohere-metal.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante la API `CohereTranscriber`.
- Selección de idioma en la llamada de transcripción (parámetro `language`).
- Marcas de tiempo a nivel de palabra mediante el parámetro `timestamps: true`, disponibles en todos los idiomas soportados por cohere-metal excepto chino y japonés.
- Ejecución local en Apple Silicon bajo macOS 26.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el pipeline declarado es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripción local de reuniones en macOS: una aplicación de escritorio en Apple Silicon puede cargar los cuatro archivos y transcribir audio con marcas de tiempo por palabra, sin depender de servicios en la nube ni de Python.
- Subtitulado de vídeo: el soporte de marcas de tiempo a nivel de palabra permite generar subtítulos sincronizados directamente desde la salida del modelo, útil en herramientas de edición en Mac.
- Dictado por voz en aplicaciones nativas: la API Swift (`CohereTranscriber`) se integra en apps macOS para convertir voz en texto en tiempo real con un paquete de 0,5 GB.
- Archivado y búsqueda de audio: transcribir grabaciones históricas y almacenar el texto con marcas temporales para indexación y búsqueda posterior.
- Accesibilidad: generación de transcripciones para contenido de audio y vídeo en aplicaciones de accesibilidad que se ejecutan íntegramente en el dispositivo.
- Prototipado e investigación en ASR: el formato compacto (encoder 8 bits, decoder 4 bits) facilita experimentar con el modelo en equipos de sobremesa Apple sin infraestructura GPU dedicada.
- Notas de voz en aplicaciones de productividad: conversión de grabaciones cortas a texto estructurado con tiempos por palabra para segmentar y resumir posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (macOS 26), según la model card.
- Tamaño del repositorio: 0,5 GB, lo que sugiere un requisito de memoria y almacenamiento muy reducido en comparación con modelos ASR de mayor tamaño.
- VRAM estimada: no disponible; al ejecutarse en Apple Silicon, la memoria unificada del chip es el recurso relevante, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el formato está pensado para Apple Silicon, no para GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon; no se indica compatibilidad con GPU NVIDIA ni AMD.
- Opciones de despliegue: biblioteca cohere-metal (Swift), cargando la carpeta con `weights.bin`, `index.json`, `vocab.json` y `alignment.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cserb/cohere-transcribe-2.0-nano-metal (esta conversión) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, formato cohere-metal para Apple Silicon |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos sin cuantizar |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Conversión no oficial: no está producida ni respaldada por Cohere; el autor es un tercero (cserb).
- Dependencia de plataforma: requiere macOS 26 en Apple Silicon y la biblioteca cohere-metal; no es portable a otros entornos sin reconversión.
- Marcas de tiempo por palabra no disponibles en chino ni en japonés.
- La cuantización a 4 bits del decoder y a 8 bits del encoder puede degradar la precisión respecto al modelo original; no se documentan evaluaciones comparativas.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR; no se aportan tasas de error (WER) en la información disponible.
- Idiomas soportados no listados explícitamente; la disponibilidad depende de lo que soporte cohere-metal.
- Licencia Apache 2.0 en pesos y conversión, con código de cohere-metal bajo MIT; conviene verificar los términos de uso comercial del modelo base antes de producción.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy incipiente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cserb/cohere-transcribe-2.0-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Biblioteca cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
