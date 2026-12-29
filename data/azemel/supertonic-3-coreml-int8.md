# azemel/supertonic-3-CoreML-int8

## Resumen

`azemel/supertonic-3-CoreML-int8` es una conversión no oficial a Core ML del modelo de texto a voz (TTS) Supertonic 3, desarrollado originalmente por Supertone Inc. El paquete redistribuye las redes del modelo original en formato Core ML compilado (`.mlmodelc`) con cuantización mixta: estimador y vocoder en int8 con tres longitudes preparadas para el Neural Engine, codificador de texto en uint8 y predictor de duración en fp16.

La relevancia de esta versión radica en que permite ejecutar el TTS de Supertonic 3 en dispositivos Apple (iPhone, iPad, Mac) aprovechando el Neural Engine y la API `MLModel(contentsOf:)`, con un repositorio de apenas 0,1 GB. No obstante, se trata de una conversión no respaldada por Supertone Inc. y hereda las restricciones de uso de la licencia Open RAIL-M, por lo que su uso comercial está condicionado a lo establecido en la sección 5 y el anexo A de dicha licencia.

Los archivos auxiliares `voice.bin` y `unicode_indexer.bin` provienen de otro paquete de terceros (`csukuangfj2/sherpa-onnx-supertonic-3-tts-int8-2026-05-11`), lo que conviene tener en cuenta al auditar la procedencia del paquete completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (TTS con estimador, vocoder, codificador de texto y predictor de duración según los componentes citados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (estimador y vocoder), uint8 (codificador de texto), fp16 (predictor de duración) |
| Idiomas soportados | No disponible |
| Licencia | Open RAIL-M (openrail) |
| Formato de pesos | Core ML compilado (`.mlmodelc`) con archivos auxiliares `voice.bin` y `unicode_indexer.bin` |
| Modelo base | Supertone/supertonic-3 |
| Libreria | coreml |
| Tamano del repositorio | 0,1 GB |
| Carga en Apple | `MLModel(contentsOf:)` |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base Supertonic 3 ni de su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO o cualquier otra técnica). La model card de esta conversión únicamente documenta la transformación a Core ML: las operaciones del grafo fueron reescritas y las distintas redes del TTS (estimador, vocoder, codificador de texto y predictor de duración) se cuantizaron a int8, uint8 y fp16 respectivamente.

La innovación técnica de este paquete es la preparación para el Neural Engine mediante tres longitudes precalculadas en el estimador y el vocoder, más la compilación directa a `.mlmodelc` para carga nativa desde Swift. El resto de decisiones de arquitectura y entrenamiento corresponden al modelo original de Supertone Inc. y no se documentan aquí.

## Capacidades

- Sintesis de voz (texto a voz) en formato Core ML para ejecución on-device en plataformas Apple.
- Carga directa mediante `MLModel(contentsOf:)` sobre modelos compilados `.mlmodelc`.
- Uso de Neural Engine con tres longitudes preparadas para el estimador y el vocoder.
- Indexación de voz mediante `voice.bin` y mapeo de caracteres Unicode mediante `unicode_indexer.bin`.
- Inferencia local sin dependencia de servicios en la nube.
- No se documentan capacidades multilingües, clonación de voz, control de emociones ni otras funciones adicionales.

## Casos de uso

- Accesibilidad en apps iOS/macOS: integrar la síntesis de voz en lectores de pantalla o funciones de lectura en voz alta dentro de una aplicación nativa, aprovechando la carga con `MLModel(contentsOf:)` y el Neural Engine.
- Asistentes de voz offline: generar respuestas habladas en dispositivos sin conexión a red, con la latencia baja que ofrece la ejecución on-device en Apple Silicon.
- Narración de contenido en apps de lectura: convertir articulos, notas o libros electrónicos en audio localmente, sin enviar texto a servidores externos.
- Sistemas de navegación o avisos por voz en apps de conducción: producir anuncios cortos en el dispositivo para evitar la dependencia de red y reducir la exposición de datos.
- Prototipado de interfaces conversacionales en macOS/iOS: generar respuestas habladas durante el desarrollo de asistentes y agentes de voz, con el paquete de 0,1 GB integrado en el proyecto Xcode.
- Complemento en flujos de sherpa-onnx en dispositivos Apple: los archivos `voice.bin` y `unicode_indexer.bin` provienen de un paquete sherpa-onnx, por lo que resulta coherente reutilizarlos en tuberias que ya usan esa familia de herramientas.
- Evaluación de conversiones cuantizadas a Core ML: como referencia técnica para equipos que estudian el impacto de int8/uint8/fp16 en calidad y rendimiento de TTS sobre Neural Engine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecucion prevista en dispositivos Apple con Neural Engine (iPhone, iPad y Mac con chip de Apple Silicon); no se detallan requisitos minimos en la informacion disponible.
- Almacenamiento: el repositorio ocupa 0,1 GB, por lo que el espacio en disco necesario es reducido.
- VRAM: no disponible, ya que en Apple Silicon se comparte memoria unificada y la model card no especifica consumo.
- Cuantizacion: int8 (estimador y vocoder), uint8 (codificador de texto) y fp16 (predictor de duración), lo que reduce el consumo de memoria frente al modelo base.
- Aceleracion: las redes estan preparadas para el Neural Engine con tres longitudes dedicadas.
- Carga: mediante `MLModel(contentsOf:)` sobre archivos `.mlmodelc` compilados; no se mencionan formatos de despliegue alternativos (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo TTS en Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| azemel/supertonic-3-CoreML-int8 | TTS (Core ML) | int8 / uint8 / fp16 | `.mlmodelc` | Open RAIL-M | Conversion no oficial, on-device Apple |
| Supertone/supertonic-3 | TTS (modelo base) | No disponible | No disponible | Open RAIL-M | Modelo original; parametros y contexto no disponibles |
| csukuangfj2/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 | TTS (sherpa-onnx) | int8 | sherpa-onnx | No disponible | Fuente de `voice.bin` y `unicode_indexer.bin` |

No se dispone de datos sobre parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: la model card indica expresamente que no está respaldada por Supertone Inc.
- Restricciones de licencia: el uso y la redistribución están sujetos a la sección 5 y el anexo A de la Open RAIL-M; cualquiera que transmita el modelo debe transmitir también esas restricciones.
- Obligación de avisar: entre las condiciones citadas figura informar de que la voz es generada por una máquina.
- Idiomas: la model card no los documenta, por lo que no se puede garantizar el soporte de un idioma concreto.
- Procedencia mixta de archivos: `voice.bin` y `unicode_indexer.bin` proceden de un paquete de terceros distinto del autor, lo que afecta a la trazabilidad.
- Sin benchmarks publicados: no hay datos de calidad, latencia ni rendimiento en la información disponible.
- Riesgo de usos inadecuados inherente a cualquier sistema TTS (suplantación, contenido engañoso), agravado por la exigencia de transparencia de la licencia.
- Al ser un paquete Core ML, no es portable a entornos Linux o Windows sin herramientas adicionales.
- No se documentan sesgos de voz ni características del conjunto de datos de entrenamiento.

## Enlaces

- [Repositorio en Hugging Face: azemel/supertonic-3-CoreML-int8](https://huggingface.co/azemel/supertonic-3-CoreML-int8)
- [Modelo base: Supertone/supertonic-3](https://huggingface.co/Supertone/supertonic-3)
- [Paquete sherpa-onnx origen de voice.bin y unicode_indexer.bin: csukuangfj2/sherpa-onnx-supertonic-3-tts-int8-2026-05-11](https://huggingface.co/csukuangfj2/sherpa-onnx-supertonic-3-tts-int8-2026-05-11)
