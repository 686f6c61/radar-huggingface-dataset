# gradium/phonon-31m-en

## Resumen

phonon-31m-en es un modelo de síntesis de voz (text-to-speech) desarrollado por Gradium, diseñado para ejecutarse en dispositivos de consumo con recursos limitados. Convierte texto en inglés en audio mono a 24 kHz mediante un transformer de flow-matching que predice latentes de audio frame a frame (cada 80 ms), que posteriormente son decodificados por el códec Mimi de Kyutai. Su reducido tamaño y su capacidad de streaming lo hacen adecuado para aplicaciones en tiempo real.

El modelo forma parte de la familia Phonon, que incluye variantes de 31M y 40M parámetros en varios idiomas. phonon-31m-en es la única variante con licencia Apache 2.0, lo que permite uso comercial sin restricciones. Está pensado para ejecutarse en navegadores, teléfonos y CPUs de portátiles, con pesos cuantizados a 8 bits en formato GGUF de solo 64,5 MB.

Su relevancia actual radica en la combinación de un tamaño extremadamente pequeño (41M parámetros reales según safetensors), streaming de audio de baja latencia y un ecosistema de runtimes multiplataforma (Python, navegador, iOS, Android). Esto lo posiciona como una opción práctica para integración en aplicaciones de usuario final sin depender de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching (predice latentes de audio) + decodificador del códec Mimi |
| Parámetros totales | 41.096.035 (según safetensors); 31M excluyendo el tokenizador de audio |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q8 (8 bits, archivo `model.q8.gguf` de 64,5 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

phonon-31m-en emplea un transformer de flow-matching que genera latentes de audio a partir del texto de entrada, un frame de 80 ms cada vez. Estos latentes se transforman en audio mediante el decodificador del códec Mimi, desarrollado por Kyutai. El modelo se basa en Pocket TTS de Kyutai y hereda su enfoque de síntesis eficiente. La salida es audio mono a 24 kHz.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no especifica estos aspectos. La innovación principal es la capacidad de streaming: el audio se reproduce mientras se sigue generando, lo que reduce la latencia percibida. El runtime incluye normalización de texto (números, símbolos, fechas) cuando se usa la interfaz `ptts`, aunque el tokenizador de Transformers no realiza esta normalización y requiere dividir textos largos con `processor.split_text`.

## Capacidades

- Generación de voz en inglés a partir de texto, con salida mono a 24 kHz.
- Streaming de audio: los fragmentos se entregan mientras el modelo sigue generando, lo que permite reproducción inmediata.
- Selección de voz mediante identificadores (por ejemplo, "Easton" para inglés estadounidense); las voces se cargan desde el repositorio `gradium/phonon-voices`.
- Ejecución en dispositivos de consumo: navegador (WebAssembly), teléfonos (Core ML en iOS, Android), CPU de portátil y NPU Snapdragon (preview).
- Integración con la librería Transformers (v5.21 o superior) mediante `GradiumPhononTTSForConditionalGeneration` y `AutoProcessor`.
- Normalización de texto integrada en el runtime `ptts` para números, cantidades, símbolos y direcciones.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- **Lectura de artículos o notificaciones en aplicaciones móviles**: el modelo puede ejecutarse en el propio dispositivo (iOS/Android) y sintetizar texto en tiempo real sin conexión, gracias a su tamaño reducido y a los runtimes nativos.
- **Asistentes de voz en el navegador**: mediante el paquete npm `phonon-tts`, se puede integrar TTS en aplicaciones web sin servidor, con streaming de audio para respuestas conversacionales de baja latencia.
- **Sistemas de accesibilidad**: conversión de texto a voz para personas con discapacidad visual en entornos de escritorio o móvil, donde el modelo cabe en CPU y no requiere GPU.
- **Audioguías o kioscos interactivos**: generación de locuciones dinámicas en inglés para puntos de información, con la posibilidad de cambiar la voz según el contexto y sin depender de servicios en la nube.
- **Prototipado rápido de interfaces de voz**: desarrolladores que necesitan un TTS ligero para pruebas de concepto en Python (`pip install ptts`) o en scripts de línea de comandos (`uvx ptts`), con pesos de 64,5 MB que se descargan rápidamente.
- **Integración en pipelines de CI/CD para pruebas de audio**: generación automatizada de muestras de voz para validar sistemas de reconocimiento de voz o de procesamiento de audio, usando la API de Transformers o el binario `ptts`.
- **Aplicaciones de lectura de correo o mensajes en entornos empresariales**: el streaming permite empezar a reproducir la síntesis antes de que se genere todo el audio, mejorando la experiencia en la lectura de textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo cuantizado a 8 bits ocupa 64,5 MB en disco; en memoria, los pesos en q8 requieren aproximadamente esa misma cantidad, más el tokenizador de audio y las activaciones. No se especifica una VRAM mínima, pero por su tamaño es apto para entornos con menos de 1 GB de RAM.
- **GPU recomendadas**: no se indican GPU específicas; el modelo está diseñado para ejecutarse en CPU, navegador y dispositivos móviles. Cualquier GPU moderna (incluso integrada) puede ejecutarlo.
- **¿Cabe en GPU de consumo?**: sí, en cualquier GPU de consumo, e incluso en CPU sin GPU dedicada.
- **Opciones de despliegue**:
  - Python: paquete `ptts` (PyPI) y binario `ptts` (GitHub Releases, Homebrew).
  - Navegador: paquete npm `phonon-tts` (WebAssembly).
  - iOS/macOS: Core ML (guía Swift).
  - Android: guía Android y preview para NPU Snapdragon.
  - Transformers: `GradiumPhononTTSForConditionalGeneration` con `transformers>=5.21`.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. La arquitectura de streaming está pensada para baja latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| phonon-31m-en | 31M (41M reales) | No disponible | Inglés | Apache 2.0 | safetensors, GGUF | Hugging Face, runtimes multiplataforma |
| phonon-40m-en | 40M | No disponible | Inglés | CC BY-NC 4.0 | safetensors, GGUF | Hugging Face, mismo runtime |
| phonon-40m-multilingual | 40M | No disponible | 5 idiomas | CC BY-NC 4.0 | safetensors, GGUF | Hugging Face, mismo runtime |
| Pocket TTS (Kyutai) | No disponible | No disponible | No disponible | No disponible | No disponible | GitHub (referencia base) |

La comparativa se limita a la propia familia Phonon y a Pocket TTS, ya que no se han proporcionado datos de otros modelos TTS comparables en la información disponible. La principal diferencia entre phonon-31m-en y las variantes de 40M es la licencia (Apache 2.0 frente a CC BY-NC 4.0) y el número de idiomas.

## Limitaciones y advertencias

- **Idioma**: solo soporta inglés; no se ha entrenado para otros idiomas.
- **Sesgos**: no se documentan sesgos específicos, pero al ser un modelo entrenado con datos de voz, puede heredar sesgos de pronunciación o entonación según el hablante.
- **Riesgo de alucinación**: en TTS, el riesgo se manifiesta como pronunciaciones incorrectas o artefactos en el audio; no se proporcionan métricas de calidad objetiva.
- **Normalización de texto**: el tokenizador de Transformers no normaliza números, símbolos ni direcciones; es necesario usar el runtime `ptts` o preprocesar el texto manualmente. Los textos largos deben dividirse con `processor.split_text`.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones, pero las otras variantes de la familia (40M) tienen licencia CC BY-NC 4.0, lo que impide uso comercial. Es importante no confundir los modelos.
- **Dependencia de voces externas**: las voces se cargan desde el repositorio `gradium/phonon-voices`; la voz por defecto incluida en el repo es `default-voice.safetensors`, pero el runtime requiere especificar un ID de voz.
- **Compatibilidad**: la integración con Transformers requiere la versión 5.21 o superior, que puede no estar disponible en todos los entornos.
- **Rendimiento en producción**: no se han publicado cifras de latencia o throughput, por lo que se recomienda validar el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/gradium/phonon-31m-en)
- [Demo en el navegador](https://huggingface.co/spaces/gradium/phonon)
- [Colección de modelos Phonon](https://huggingface.co/collections/gradium/phonon)
- [Runtime en GitHub (xn-ptts)](https://github.com/gradium-ai/xn-ptts)
- [Paquete Python en PyPI](https://pypi.org/project/ptts/)
- [Paquete npm para navegador](https://www.npmjs.com/package/phonon-tts)
- [Repositorio de voces](https://huggingface.co/gradium/phonon-voices)
- [Documentación de Transformers para Gradium Phonon TTS](https://huggingface.co/docs/transformers/model_doc/gradium_phonon_tts)
- [Guía de Python](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-pyo3/README.md)
- [Guía de navegador](https://github.com/gradium-ai/xn-ptts/blob/main/ptts-wasm/js/README.md)
- [Guía de Swift (Core ML)](https://github.com/gradium-ai/xn-ptts/blob/main/ios/PhononTTS/README.md)
- [Guía de Android](https://github.com/gradium-ai/xn-ptts/blob/main/android/README.md)
- [Preview para NPU Snapdragon](https://github.com/gradium-ai/xn-ptts/blob/main/qnn/android/README.md)
- [Pocket TTS (Kyutai)](https://github.com/kyutai-labs/pocket-tts)
- [Discord de Gradium](https://discord.gg/T85yt8kD33)
