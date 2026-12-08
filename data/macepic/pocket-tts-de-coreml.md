# MacEpic/pocket-tts-de-coreml

## Resumen

Pocket TTS German for Core ML es una conversión del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante alemana, al formato Core ML para su ejecución nativa en dispositivos Apple. Lo desarrolla MacEpic a partir de los pesos originales de `kyutai/pocket-tts-without-voice-cloning` (concretamente el subconjunto `languages/german`), sin modificaciones más allá de la propia conversión. El modelo resuelve la generación de audio hablado en alemán a partir de texto, empaquetado para inferencia local en macOS e iOS mediante Core ML.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: mantiene los pesos de Kyutai y añade un bundle Core ML con 15 ficheros (398.574.273 bytes en total) y voces precomputadas en formato `emb`. La arquitectura subyacente es una red de seis capas del modelo Pocket TTS, orientada a síntesis ligera, y el repositorio ocupa 0,2 GB, lo que lo hace apto para distribución en dispositivos con recursos limitados.

El modelo está pensado para un único idioma (alemán), no soporta clonación de voz (la variante base es explícitamente "without voice cloning") y se distribuye bajo licencia CC BY 4.0. Su utilidad principal es integrar TTS en alemán dentro de aplicaciones Apple sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (Pocket TTS de Kyutai), 6 capas; empaquetada en Core ML |
| Parametros totales | no disponible (el bundle Core ML ocupa 398.574.273 bytes en 15 ficheros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tag de Hugging Face indica `base_model:quantized`) |
| Idiomas soportados | aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (bundle con `bundle.json` que lista tamano y SHA-256 de cada fichero); voces en formato `emb` de xn-ptts |

## Arquitectura y entrenamiento

El modelo original es Pocket TTS de Kyutai, una arquitectura de síntesis de voz descrita por el autor como un modelo de seis capas. Esta publicación no entrena nada: toma los pesos y el tokenizer de la carpeta `languages/german` del repositorio `kyutai/pocket-tts-without-voice-cloning` y los convierte a Core ML mediante el ejemplo `export_coreml` de la herramienta `xn-ptts` 0.6.0 (licencia Apache 2.0 / MIT). El bundle resultante incluye `bundle.json`, que documenta cada fichero con su tamano y hash SHA-256 para verificación de integridad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. La variante base excluye explícitamente la clonación de voz. Las cuatro voces incluidas (estelle, alba, anna y bill) se generaron con el codificador de voz de `kyutai/pocket-tts` a partir de grabaciones de `kyutai/tts-voices`, recortadas de silencio y con el token `bos_before_voice` antepuesto.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán a partir de texto de entrada.
- Generación de audio con cuatro voces predefinidas: estelle, alba, anna y bill.
- Ejecución nativa en el ecosistema Apple mediante Core ML (macOS, iOS y plataformas compatibles).
- Lectura del bundle por parte de la herramienta `xn-ptts` 0.6.0, que también realizó la exportación.
- Verificación de integridad del bundle mediante los hashes SHA-256 de `bundle.json`.
- No soporta clonación de voz (la variante base es "without voice cloning").
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura por voz de interfaces en aplicaciones macOS e iOS: el bundle Core ML permite sintetizar texto alemán en local, sin llamadas a servicios externos, aprovechando la integración nativa con Core ML.
- Accesibilidad para usuarios con discapacidad visual en alemán: integración en lectores de pantalla o apps de asistencia que necesiten una voz local y de baja latencia en dispositivo.
- Audiolibros y contenido narrado en alemán: las cuatro voces incluidas permiten alternar narradores; la voz bill procede de LibriVox, lo que encaja con contenido literario.
- Asistentes de voz embebidos: al ejecutarse en Core ML y ocupar 0,2 GB, puede incorporarse en apps de asistente personal que funcionen sin conexión.
- Prototipado de productos de voz en alemán: el formato `emb` de las voces y la herramienta `xn-ptts` facilitan iterar sobre la selección de voces antes de pasar a producción.
- Sistemas de anuncios o avisos en aplicaciones alemanas: generación de mensajes hablados cortos en local para notificaciones, con verificación de integridad del bundle en el despliegue.
- Investigación en TTS sobre Apple Silicon: sirve como referencia de conversión Core ML de un modelo Kyutai para comparar latencia y calidad frente a la implementación original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser Core ML, la inferencia se ejecuta sobre CPU, GPU o Neural Engine de Apple según la configuración del dispositivo.
- GPU recomendadas: no aplica en el sentido de GPU NVIDIA; el destino son chips Apple (series M y A con Neural Engine). No se documentan requisitos mínimos.
- Cabe en hardware de consumo: el repositorio ocupa 0,2 GB y el bundle 398.574.273 bytes, por lo que es apto para dispositivos Apple con almacenamiento limitado; no se especifica el consumo de memoria en ejecución.
- Opciones de despliegue: Core ML (librería declarada) y la herramienta `xn-ptts` 0.6.0, que lee el bundle. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MacEpic/pocket-tts-de-coreml | no disponible (6 capas) | no disponible | aleman | CC BY 4.0 | Core ML | Hugging Face, 34 descargas |
| kyutai/pocket-tts-without-voice-cloning (base) | no disponible (6 capas) | no disponible | multilingue segun carpetas | CC BY 4.0 | pesos originales Kyutai | Hugging Face |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible en la informacion | pesos originales Kyutai | Hugging Face |

La comparación se limita al linaje directo del modelo, ya que la información proporcionada no incluye otros sistemas TTS comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta alemán; no es multilingüe pese a que el modelo base contiene otras carpetas de idioma.
- No incluye clonación de voz: la variante base es explícitamente "without voice cloning".
- Es un artefacto de conversión, no un modelo reentrenado; cualquier sesgo del modelo base de Kyutai se hereda sin cambios.
- Riesgo de alucinación y errores de pronunciación no cuantificado: no se publican métricas de calidad (MOS, WER) en la información disponible.
- Las voces tienen licencias propias que deben respetarse además de la CC BY 4.0 del modelo: estelle y bill son CC0, mientras que alba y anna son CC BY 4.0 y requieren atribución a sus fuentes.
- La licencia CC BY 4.0 permite uso comercial con atribución a Kyutai y a las fuentes de las voces; no se documentan restricciones adicionales.
- Dependencia del ecosistema Apple: el formato Core ML limita el despliegue a plataformas compatibles y a la herramienta `xn-ptts` para su lectura.
- El repositorio tiene 34 descargas y 0 likes, por lo que la validación comunitaria es muy limitada.
- No se documentan requisitos de memoria en ejecución ni latencia, lo que impide garantizar comportamiento en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MacEpic/pocket-tts-de-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Modelo de voces de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Blog de Kyutai sobre Pocket TTS: https://kyutai.org/blog/2026-01-13-pocket-tts
- Web de Kyutai: https://kyutai.org
- Repositorio de la herramienta de conversión xn-ptts: https://github.com/gradium-ai/xn-ptts
- Grabaciones de voz de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Repositorio Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
