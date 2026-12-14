# freemanjiang/cohere-transcribe-2.0-nano-metal

## Resumen

Cohere Transcribe 2.0 Nano (Metal `q8-q8`) es una exportación cuantizada del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, empaquetada específicamente para su ejecución en Apple Silicon mediante el runtime Metal de `BradleyFarquharson/cohere-metal`. Lo publica el usuario `freemanjiang` como un bundle listo para usar, con pesos enteros de 8 bits simétricos por fila tanto en el codificador como en el decodificador.

El paquete elimina las cabeceras de alineación temporal de palabras (pensado para dictado) y rellena `weights.bin` hasta un límite de 16 KiB para permitir `mmap` sin copias en ARM64 (iOS y macOS). El repositorio ocupa unos 0,5 GB, lo que refleja la cuantización a 8 bits del modelo base.

Su relevancia radica en que ofrece una vía de despliegue local en dispositivos Apple con 14 idiomas soportados y licencia Apache 2.0, sin depender de servicios en la nube. No obstante, se trata de un artefacto derivado y no del modelo original, por lo que el soporte, la documentación y las métricas de rendimiento dependen del proyecto base y del exportador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de reconocimiento automático del habla; codificador y decodificador) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entero de 8 bits simétrico por fila (`i8`, `q8-q8`) en codificador y decodificador, incluida `dec.head.w` |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 (modelo base y bundle); exportador y runtime `cohere-metal` con licencia MIT |
| Formato de pesos | `weights.bin` (binario propietario del runtime Metal, relleno a 16 KiB) acompañado de `index.json` y `vocab.json` |
| Tamano del repositorio | 0,5 GB (archivo `weights.bin` de 486.522.880 bytes) |
| Pipeline | automatic-speech-recognition |
| Modelo base | `CohereLabs/cohere-transcribe-2.0-nano` (commit `bb5db01cc62986c11ea68c7e141ca95a262cc35b`) |
| Exportador | `BradleyFarquharson/cohere-metal` (commit `0a2e85f3abf74b46d0f82753abc59349310830d7`) |
| Comando de exportacion | `tools/export.py --encoder-quant q8 --decoder-quant q8 --skip-alignment` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. El bundle corresponde a un modelo de reconocimiento automático del habla con codificador y decodificador, exportado con cuantización `q8` en ambos componentes. El proceso de exportación omite las cabeceras de alineación temporal de palabras (`--skip-alignment`), por lo que el artefacto está orientado a dictado y transcripción sin marcas de tiempo por palabra.

No se proporcionan datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de audio procesados ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Orientado a dictado y transcripción continua (sin alineación temporal de palabras por la omisión de las cabeceras correspondientes).
- Ejecución local en Apple Silicon mediante Metal (etiquetas `metal` y `apple-silicon`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Dictado en macOS e iOS: el bundle está diseñado para integrarse en aplicaciones nativas de Apple Silicon mediante `mmap` sin copias, lo que permite transcripción en tiempo real con latencia reducida en dispositivos con memoria unificada.
- Transcripción de reuniones y notas de voz: al soportar 14 idiomas y ejecutarse localmente, permite procesar grabaciones sin enviar audio a servicios externos, útil en entornos con requisitos de privacidad.
- Subtitulado y accesibilidad: puede generar transcripciones de contenido audiovisual en varios idiomas para añadir subtítulos o alimentar lectores de pantalla.
- Procesamiento por lotes en servidores Apple: en granjas de Mac con chips de la serie M, el formato cuantizado a 8 bits reduce el uso de memoria y facilita el despliegue de pipelines de transcripción masiva.
- Aplicaciones de atención al cliente con grabaciones: transcripción de llamadas para su posterior análisis o indexación, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación en ASR multilingüe: como punto de partida para experimentos de ajuste fino o evaluación comparativa en entornos Apple, dado el tamaño reducido del artefacto (0,5 GB).
- Integración en herramientas de productividad: transcripción de entrevistas, podcasts o clases para generar borradores de texto editables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo de pesos ocupa 486.522.880 bytes (aproximadamente 464 MiB); con el índice y el vocabulario, el bundle completo ronda los 0,5 GB. La memoria total necesaria en ejecución no está documentada.
- GPU recomendadas: exclusivamente Apple Silicon con soporte Metal (etiquetas `metal` y `apple-silicon`); no se indica compatibilidad con GPU NVIDIA, AMD u otras.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon (Mac, iPhone, iPad) por el tamaño reducido y el uso de `mmap` sin copias en ARM64.
- Opciones de despliegue: runtime `BradleyFarquharson/cohere-metal` (MIT). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es específico del runtime Metal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Metal `q8-q8`) | No disponible | No disponible | 14 | Apache 2.0 | `weights.bin` (Metal) | Hugging Face (este repo) |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | No disponible | Hugging Face (modelo base) |
| Alternativas de ASR de codigo abierto (p. ej. Whisper) | No disponible en esta busqueda | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia directa es el modelo base del que deriva este bundle.

## Limitaciones y advertencias

- Es un artefacto derivado y cuantizado: la precisión puede diferir respecto al modelo base en punto flotante, y no se han publicado métricas que lo cuantifiquen.
- Las cabeceras de alineación temporal de palabras se han omitido, por lo que no se pueden obtener marcas de tiempo por palabra; solo es apto para dictado o transcripción sin alineación.
- Dependencia exclusiva del runtime `cohere-metal`: no es portable a otros motores de inferencia sin reconversión.
- Exclusivo para Apple Silicon con Metal; no funciona en GPU NVIDIA/AMD ni en CPU genéricas sin adaptación.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto o idioma en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; el runtime exportador es MIT.
- El repositorio no tiene descargas ni likes registrados, por lo que no hay evidencia comunitaria de validación en producción.
- No se especifican requisitos de memoria en ejecución ni latencia; conviene validar el rendimiento en el dispositivo objetivo antes de desplegar.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/freemanjiang/cohere-transcribe-2.0-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportador y runtime: https://github.com/BradleyFarquharson/cohere-metal
