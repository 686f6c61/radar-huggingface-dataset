# gradium/phonon-31m-en

## Resumen

phonon-31m-en es un modelo de texto a voz (TTS) en inglés desarrollado por Gradium, una startup francesa especializada en IA vocal. Con 31 millones de parámetros (excluyendo el tokenizador de audio), el modelo genera voz natural a 24 kHz en mono y está diseñado para ejecutarse en dispositivos con recursos limitados: navegadores, móviles o CPU de portátil.

Técnicamente, el modelo es un transformer de flow-matching que predice latentes de audio a partir del texto, un frame de 80 ms cada vez, y el decodificador del códec Mimi (de Kyutai) convierte esos latentes en audio. La innovación clave es el streaming: el audio empieza a reproducirse mientras se sigue generando, lo que reduce la latencia percibida.

Su relevancia actual radica en que combina un tamaño muy reducido (64,5 MB en cuantización q8 GGUF) con licencia Apache 2.0, lo que lo hace apto para uso comercial y despliegue en entornos edge sin depender de APIs en la nube. Además, forma parte de la familia Phonon, que incluye variantes en francés, alemán, español y portugués (estas con licencia CC BY-NC 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching con decodificador del codec Mimi |
| Parametros totales | 31M (excluyendo el tokenizador de audio); 41.096.035 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8 (GGUF, 64,5 MB); safetensors en el repo |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (model.q8.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer de flow-matching que predice latentes de audio a partir del texto, generando un frame de 80 ms por paso. El decodificador del códec Mimi (desarrollado por Kyutai) transforma esos latentes en audio a 24 kHz en mono. El modelo se construye sobre Pocket TTS de Kyutai.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no proporciona estos datos. La innovación técnica destacable es la capacidad de streaming: el audio se genera y se reproduce de forma incremental, lo que permite baja latencia en aplicaciones en tiempo real. El runtime `ptts` y la librería `phonon-tts` (npm) gestionan la normalización de texto (números, símbolos, fechas) cuando se usa `lang=en`.

## Capacidades

- Generación de voz en inglés a 24 kHz en mono.
- Streaming de audio: los chunks llegan mientras el modelo sigue generando.
- Ejecución on-device: navegador, móvil (Core ML en iOS, Android, NPU Snapdragon en preview) y CPU de portátil.
- Selección de voz mediante ficheros de voz externos (repositorio `gradium/phonon-voices`).
- Integración con la librería `transformers` (v5.21 o superior) mediante `GradiumPhononTTSForConditionalGeneration`.
- Normalización de texto configurable por idioma (`lang=en`).
- No dispone de capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en navegador: el modelo se ejecuta en una pestaña del navegador gracias a su tamaño (64,5 MB en q8) y su runtime WASM (`phonon-tts`), permitiendo interfaces conversacionales sin backend.
- Lectura de notificaciones en aplicaciones móviles: en iOS (Core ML) y Android, el modelo sintetiza avisos en local con streaming, reduciendo la latencia y evitando enviar texto a la nube.
- Atención al cliente automatizada en edge: integrado en un agente conversacional, genera respuestas habladas en tiempo real con baja latencia gracias al streaming de audio.
- Accesibilidad en aplicaciones de escritorio: lectura en voz alta de contenido en CPU de portátil sin GPU, útil para herramientas de accesibilidad que deben funcionar en equipos modestos.
- Generación de audio para contenido educativo: producción de narraciones en inglés para cursos o tutoriales, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Prototipado rápido de interfaces de voz: el paquete `ptts` en PyPI y el binario standalone permiten generar WAV desde línea de comandos con `uvx ptts`, ideal para pruebas y demos.
- Sistemas embebidos con NPU: la preview para Snapdragon NPU permite desplegar TTS en dispositivos IoT o wearables con aceleración hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en q8 ocupa 64,5 MB; en safetensors, el repo completo pesa 0,2 GB. La VRAM necesaria es mínima (menos de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier GPU moderna es suficiente (RTX 4090, A100, H100 son innecesarias pero compatibles).
- Cabe en cualquier GPU consumer y en CPU de portátil, móvil y navegador.
- Opciones de despliegue: runtime `ptts` (Python, binario standalone, Homebrew), `phonon-tts` (npm para navegador), Core ML (iOS/macOS), Android, Snapdragon NPU (preview), y `transformers` (v5.21+) con safetensors.
- Latencia y throughput: no se proporcionan cifras concretas para este modelo. La model card destaca el streaming como mecanismo para reducir la latencia percibida. Gradium menciona 74 ms hasta el primer audio para su API de TTS, pero no se especifica si corresponde a este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phonon-31m-en | 31M | No disponible | Ingles | Apache 2.0 | Hugging Face, runtime ptts, npm, Core ML, Android |
| phonon-40m-en | 40M | No disponible | Ingles | CC BY-NC 4.0 | Hugging Face, mismo runtime |
| phonon-40m-multilingual | 40M | No disponible | 5 idiomas (en, fr, de, es, pt) | CC BY-NC 4.0 | Hugging Face, mismo runtime |
| Pocket TTS (Kyutai) | No disponible | No disponible | No disponible | No disponible | GitHub kyutai-labs/pocket-tts |

La ventaja diferencial de phonon-31m-en frente a las variantes de 40M es la licencia Apache 2.0 (uso comercial permitido) y un tamaño ligeramente menor. Las variantes de 40M ofrecen más idiomas pero con licencia no comercial.

## Limitaciones y advertencias

- Solo soporta inglés; no genera voz en otros idiomas.
- No se han publicado datos sobre sesgos del modelo (acentos, género, etc.).
- Riesgo de alucinación en TTS: puede producir pronunciaciones incorrectas o artefactos en texto ambiguo; la normalización de texto del runtime ayuda pero no elimina el problema.
- La tokenización en `transformers` no expande números, importes, símbolos ni direcciones; para texto largo debe usarse `processor.split_text`.
- La licencia Apache 2.0 permite uso comercial, pero las variantes de 40M de la familia Phonon tienen licencia CC BY-NC 4.0 (no comercial).
- No hay información sobre la longitud máxima de texto soportada ni sobre el contexto del modelo.
- El soporte para NPU Snapdragon está en preview, por lo que puede no ser estable en producción.
- No se dispone de benchmarks públicos que permitan comparar su calidad objetiva frente a otros modelos TTS.

## Enlaces

- Hugging Face: https://huggingface.co/gradium/phonon-31m-en
- Demo en navegador: https://huggingface.co/spaces/gradium/phonon
- Colección Phonon: https://huggingface.co/collections/gradium/phonon
- Runtime en GitHub: https://github.com/gradium-ai/xn-ptts
- Paquete Python (PyPI): https://pypi.org/project/ptts/
- Paquete navegador (npm): https://www.npmjs.com/package/phonon-tts
- Discord: https://discord.gg/T85yt8kD33
- Repositorio de voces: https://huggingface.co/gradium/phonon-voices
- Documentación Transformers: https://huggingface.co/docs/transformers/model_doc/gradium_phonon_tts
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Web de Gradium: https://gradium.ai/
- Guía Python: https://github.com/gradium-ai/xn-ptts/blob/main/ptts-pyo3/README.md
- Guía navegador: https://github.com/gradium-ai/xn-ptts/blob/main/ptts-wasm/js/README.md
- Guía Swift (Core ML): https://github.com/gradium-ai/xn-ptts/blob/main/ios/PhononTTS/README.md
- Guía Android: https://github.com/gradium-ai/xn-ptts/blob/main/android/README.md
- Preview NPU Snapdragon: https://github.com/gradium-ai/xn-ptts/blob/main/qnn/android/README.md
- Releases del binario ptts: https://github.com/gradium-ai/xn-ptts/releases
