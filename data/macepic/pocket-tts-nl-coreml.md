# MacEpic/pocket-tts-nl-coreml

## Resumen

Pocket TTS Dutch for Core ML es una conversión al formato Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante para neerlandés. El modelo original lo desarrolla Kyutai, un laboratorio de investigación francés, y MacEpic se encarga de la conversión a Core ML para permitir su ejecución nativa en el ecosistema Apple (macOS, iOS, iPadOS). El problema que resuelve es la generación de voz en neerlandés con un modelo compacto y ligero, pensado para despliegue local en dispositivos con recursos limitados.

El modelo subyacente es un TTS de seis capas, según indica la model card, derivado de `kyutai/pocket-tts-without-voice-cloning`. La conversión se realizó con la herramienta `export_coreml` de xn-ptts 0.6.0, que genera un bundle de 15 ficheros con un total de 398.573.513 bytes (aproximadamente 0,2 GB de repositorio). El modelo incluye cuatro voces predefinidas (estelle, alba, anna y bill) generadas con el codificador de voz del modelo original.

Es relevante ahora porque permite ejecutar TTS en neerlandés de forma local en hardware Apple sin depender de servicios en la nube, con una licencia permisiva (CC BY 4.0) que facilita su integración en aplicaciones comerciales siempre que se atribuya correctamente. El tamaño reducido del bundle lo hace adecuado para aplicaciones móviles y de escritorio con requisitos de latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en el modelo Pocket TTS de Kyutai (6 capas), convertido a Core ML |
| Parametros totales | no disponible (bundle de 398.573.513 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato Core ML nativo) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (bundle con `bundle.json`, 15 ficheros) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Pocket TTS de Kyutai, un sistema de síntesis de voz de seis capas según la model card. La conversión a Core ML no modifica los pesos ni el tokenizer del modelo original: se toman los pesos de `languages/dutch` del repositorio `kyutai/pocket-tts-without-voice-cloning` y se exportan mediante la herramienta `export_coreml` de xn-ptts 0.6.0. El bundle resultante incluye un `bundle.json` que lista cada fichero con su tamaño y hash SHA-256.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Las voces incluidas se generaron con el codificador de voz de `kyutai/pocket-tts` a partir de grabaciones de `kyutai/tts-voices`, recortadas de silencios y con el prefijo `bos_before_voice` del modelo (formato `emb` de xn-ptts). Las cuatro voces son estelle (grabación propia de Kyutai, CC0), alba (interpretada por Alba MacKenna, CC BY 4.0), anna (speaker p228 del corpus VCTK, CC BY 4.0) y bill (Voice-Zero/LibriVox, CC0).

## Capacidades

- Síntesis de voz (text-to-speech) en neerlandés a partir de texto de entrada.
- Cuatro voces predefinidas: estelle, alba, anna y bill.
- Ejecución local en el ecosistema Core ML (macOS, iOS, iPadOS) sin dependencia de servicios en la nube.
- Modelo compacto (bundle de ~0,2 GB) adecuado para aplicaciones con restricciones de tamaño.
- No se documenta soporte de clonación de voz (el modelo base es la variante "without voice cloning").
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al neerlandés en esta variante.

## Casos de uso

- Lectura de artículos y contenido web en neerlandés: el modelo puede integrarse en lectores de pantalla o aplicaciones de accesibilidad para convertir texto en voz con las cuatro voces disponibles, aprovechando la ejecución local en dispositivos Apple.
- Asistentes de voz para aplicaciones iOS/macOS: al ejecutarse como Core ML, permite generar respuestas habladas en neerlandés sin latencia de red ni costes de API, adecuado para asistentes personales o de domótica.
- Audiolibros y contenido educativo: la disponibilidad de cuatro voces permite alternar narradores en materiales formativos o narrativas, con la licencia CC BY 4.0 como base para uso comercial con atribución.
- Sistemas de navegación y avisos por voz: el tamaño reducido y la inferencia local lo hacen apto para indicaciones de navegación en tiempo real en dispositivos móviles sin conexión.
- Aplicaciones de aprendizaje de idiomas: generación de pronunciación neerlandesa para ejercicios de listening y repetición, con voces variadas para exponer al estudiante a distintos timbres.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten un TTS neerlandés para pruebas de concepto en el ecosistema Apple pueden desplegarlo rápidamente con el bundle Core ML y xn-ptts como lector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un bundle Core ML de ~0,2 GB, el uso de memoria es reducido y se gestiona mediante el framework Core ML en el dispositivo.
- GPU recomendadas: no se especifican; al ser Core ML, se ejecuta en el hardware Apple disponible (CPU, GPU o Neural Engine según el dispositivo).
- Compatibilidad con GPU de consumo: el modelo está pensado para hardware Apple (Apple Silicon y dispositivos iOS/iPadOS), no para GPU NVIDIA de consumo.
- Opciones de despliegue: Core ML nativo en macOS/iOS/iPadOS; lectura mediante la librería xn-ptts 0.6.0 (Apache 2.0 / MIT), que también lee el bundle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MacEpic/pocket-tts-nl-coreml | no disponible (bundle ~0,2 GB) | no disponible | neerlandés | CC BY 4.0 | Core ML | Hugging Face |
| kyutai/pocket-tts-without-voice-cloning | no disponible | no disponible | multilingüe (según variante) | CC BY 4.0 | safetensors / original | Hugging Face |
| kyutai/pocket-tts | no disponible | no disponible | multilingüe | CC BY 4.0 | original | Hugging Face |

La comparativa se limita a las variantes del propio modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas TTS comparables en la información proporcionada. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con otros sistemas TTS.

## Limitaciones y advertencias

- El modelo está limitado al neerlandés; no soporta otros idiomas en esta variante.
- No incluye clonación de voz (el modelo base es la variante "without voice cloning").
- Solo dispone de cuatro voces predefinidas; no se documenta la posibilidad de añadir voces nuevas sin herramientas adicionales.
- Al ser una conversión a Core ML, su uso está restringido al ecosistema Apple; no es directamente desplegable en otras plataformas sin reconversión.
- Riesgo de alucinación y errores de pronunciación inherentes a los modelos TTS, especialmente en palabras poco frecuentes, nombres propios o términos técnicos.
- La licencia CC BY 4.0 exige atribución a Kyutai y a las fuentes de las voces (kyutai/tts-voices, VCTK, Voice-Zero/LibriVox) en cualquier uso, incluido el comercial.
- No se han publicado datos de benchmarks ni métricas de calidad (MOS, WER) en la información disponible, lo que dificulta evaluar su rendimiento frente a alternativas.
- El repositorio tiene pocas descargas (47) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MacEpic/pocket-tts-nl-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Modelo original con clonación de voz: https://huggingface.co/kyutai/pocket-tts
- Blog de Kyutai sobre Pocket TTS: https://kyutai.org/blog/2026-01-13-pocket-tts
- Repositorio xn-ptts: https://github.com/gradium-ai/xn-ptts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Web de Kyutai: https://kyutai.org
