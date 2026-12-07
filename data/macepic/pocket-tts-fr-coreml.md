# MacEpic/pocket-tts-fr-coreml

## Resumen

Pocket TTS French for Core ML es una conversión al formato Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante para francés y sin clonación de voz. El trabajo de conversión lo firma MacEpic y el modelo resultante se distribuye bajo licencia CC BY 4.0, la misma que el modelo original. El repositorio ocupa 0,2 GB y contiene los pesos convertidos junto con cuatro voces predefinidas en formato `emb`.

El modelo subyacente es la variante francesa de seis capas de `kyutai/pocket-tts-without-voice-cloning`, un sistema de text-to-speech ligero pensado para ejecutarse en hardware de consumo. La conversión a Core ML permite su despliegue nativo en el ecosistema Apple (macOS, iOS, iPadOS), lo que lo hace relevante para aplicaciones que necesitan síntesis de voz local sin depender de servicios en la nube.

La relevancia actual del modelo radica en su tamaño reducido y su integración con Core ML: es una opción práctica para TTS en francés embebido en aplicaciones Apple, con latencia baja y sin conexión. No obstante, la información pública disponible es escasa y no se han publicado resultados de benchmarks ni detalles completos de arquitectura más allá de la referencia a las seis capas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (Pocket TTS de Kyutai), seis capas; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio indica `base_model:quantized` sobre el modelo original, sin detallar el esquema) |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodel`), con voces en formato `emb` de xn-ptts; `bundle.json` con SHA-256 de 15 archivos (398.574.710 bytes) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de los pesos y el tokenizador de la variante francesa de `kyutai/pocket-tts-without-voice-cloning`, concretamente el modelo de seis capas. Según la model card, los pesos no se han modificado salvo por la conversión de formato; no se aportan detalles sobre la arquitectura interna (tipo de decoder, mecanismo de atención, representación acústica) más allá del número de capas.

La conversión se realizó con el ejemplo `export_coreml` de la herramienta `xn-ptts` 0.6.0 (licencia Apache 2.0 / MIT), que también se usa para leer el modelo. El repositorio incluye un `bundle.json` que lista cada archivo con su tamaño y hash SHA-256. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o ajuste fino; la model card no los detalla.

Las voces incluidas (`estelle`, `alba`, `anna`, `bill`) se generaron con el codificador de voz de `kyutai/pocket-tts` a partir de grabaciones de `kyutai/tts-voices`, recortadas de silencio y con el token `bos_before_voice` antepuesto en el formato `emb` de xn-ptts.

## Capacidades

- Síntesis de voz (text-to-speech) en francés a partir de texto de entrada.
- Cuatro voces predefinidas: estelle (femenina, grabación de Kyutai, CC0), alba (femenina, CC BY 4.0), anna (femenina, VCTK p228, CC BY 4.0) y bill (masculina, Voice-Zero/LibriVox, CC0).
- Ejecución local en el ecosistema Apple mediante Core ML, sin necesidad de conexión a red.
- Modelo ligero (repositorio de 0,2 GB), adecuado para dispositivos con recursos limitados.
- No incluye clonación de voz: la variante es explícitamente "without voice cloning".
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del francés.

## Casos de uso

- Lectura de textos en voz alta en aplicaciones iOS y macOS: el modelo se integra como modelo Core ML y permite convertir artículos, correos o notificaciones en audio en francés sin salir del dispositivo.
- Asistentes de accesibilidad: síntesis de voz local para usuarios con discapacidad visual, con latencia baja y funcionamiento offline gracias al tamaño reducido del paquete Core ML.
- Audiolibros y contenido editorial: generación de narraciones en francés con una de las cuatro voces incluidas, útil para prototipos de publicación o contenido interno.
- Aprendizaje de idiomas: reproducción de frases y ejercicios en francés con voces variadas (masculina y femenina) para prácticas de pronunciación.
- Sistemas de navegación o domótica: avisos hablados en francés generados en el propio dispositivo, sin depender de servicios cloud y con privacidad por diseño.
- Prototipado de interfaces conversacionales: integración en apps de demostración que necesitan TTS en francés con requisitos mínimos de infraestructura, aprovechando el formato Core ML y el manifiesto `bundle.json` para verificar integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: al ser Core ML, está orientado a la Neural Engine y GPU integradas de Apple (chips M1/M2/M3/M4 y A-series recientes); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, por su tamaño y su formato Core ML; está pensado para ejecutarse en dispositivos Apple.
- Opciones de despliegue: Core ML nativo (Xcode, Core ML Tools) y la librería `xn-ptts` 0.6.0, que lee el bundle. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MacEpic/pocket-tts-fr-coreml | no disponible (6 capas) | no disponible | fr | CC BY 4.0 | Core ML |
| kyutai/pocket-tts-without-voice-cloning | no disponible (6 capas en variante fr) | no disponible | múltiples (incl. fr) | CC BY 4.0 | pesos originales |
| kyutai/pocket-tts | no disponible | no disponible | múltiples | no disponible en la información | pesos originales |

No se dispone de datos de rendimiento ni de otros modelos TTS comparables en la información proporcionada; la comparación se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Solo soporta francés; no se documentan otros idiomas.
- No incluye clonación de voz, por lo que no permite personalizar la identidad vocal más allá de las cuatro voces incluidas.
- No se han publicado benchmarks ni métricas de calidad (MOS, WER) que permitan evaluar la fidelidad de la síntesis.
- La licencia CC BY 4.0 exige atribución a Kyutai y a las fuentes de las voces (Kyutai, Alba MacKenna, VCTK, Voice-Zero/LibriVox) en cualquier uso, incluido el comercial.
- Al ser una conversión de formato, hereda cualquier sesgo o limitación del modelo original de Kyutai, no documentados en esta ficha.
- Riesgo de alucinación o artefactos de pronunciación no evaluado en la información disponible.
- Dependencia del ecosistema Apple: el formato Core ML limita su uso fuera de macOS/iOS sin una nueva conversión.
- El repositorio tiene pocas descargas (68) y ningún "like", lo que sugiere una validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MacEpic/pocket-tts-fr-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Modelo original de voces: https://huggingface.co/kyutai/pocket-tts
- Blog de Kyutai sobre Pocket TTS: https://kyutai.org/blog/2026-01-13-pocket-tts
- Repositorio xn-ptts: https://github.com/gradium-ai/xn-ptts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
