# MacEpic/pocket-tts-es-coreml

## Resumen

Pocket TTS Spanish for Core ML es la conversión al formato Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante para español. Lo desarrolla MacEpic a partir de los pesos originales de Kyutai (`kyutai/pocket-tts-without-voice-cloning`, rama `languages/spanish`), y su propósito es permitir la inferencia de texto a voz en el ecosistema de Apple (macOS, iOS, iPadOS) sin depender de frameworks de Python en tiempo de ejecución.

El modelo subyacente es un TTS neuronal de seis capas, ligero y pensado para ejecución local. La conversión se realizó con la herramienta `export_coreml` de xn-ptts 0.6.0, que además puede leer el bundle resultante. El repositorio ocupa 0,2 GB e incluye cuatro voces precalculadas (estelle, alba, anna y bill) generadas con el codificador de voz del modelo original.

Su relevancia actual radica en que cubre un hueco concreto: TTS en castellano de alta calidad, con licencia permisiva (CC BY 4.0) y empaquetado para hardware Apple, lo que facilita integrarlo en aplicaciones nativas sin infraestructura de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS de 6 capas (Pocket TTS de Kyutai), convertida a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el bundle Core ML se distribuye tal cual, sin indicar cuantización) |
| Idiomas soportados | español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (bundle con `bundle.json`, 15 archivos, 398.574.917 bytes) |
| Tamaño del repositorio | 0,2 GB |
| Voces incluidas | estelle (CC0), alba (CC BY 4.0), anna (CC BY 4.0), bill (CC0) |
| Modelo base | kyutai/pocket-tts-without-voice-cloning |

## Arquitectura y entrenamiento

El modelo es Pocket TTS de Kyutai, una arquitectura neuronal de síntesis de voz de seis capas. La model card no detalla la composición interna (tipo de encoder de texto, decoder acústico o vocoder), ni el número de tokens de entrenamiento, ni si hubo etapas de RLHF o ajuste por preferencias. Tampoco se especifica el dataset de entrenamiento más allá de que la variante empleada es la de español.

La innovación principal de esta ficha no está en el entrenamiento sino en el empaquetado: la conversión a Core ML con xn-ptts 0.6.0 permite ejecutar el modelo de forma nativa en dispositivos Apple. Las voces se generan con el codificador de voz de `kyutai/pocket-tts` a partir de grabaciones de referencia recortadas de silencio, con el token `bos_before_voice` antepuesto en el formato `emb` de xn-ptts. Los pesos y el tokenizador son idénticos a los originales de Kyutai; solo cambia el formato.

## Capacidades

- Síntesis de voz (texto a audio) en español a partir de texto escrito.
- Cuatro voces preentrenadas: estelle, alba, anna y bill, con distintos orígenes y licencias.
- Ejecución local en hardware Apple mediante Core ML, sin servidor ni Python en runtime.
- Integración con la librería xn-ptts, que lee el bundle directamente.
- No se documenta soporte de clonación de voz (el modelo base es explícitamente "without voice cloning").
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.
- No se documenta multilingüismo: la variante es solo para español.

## Casos de uso

- Lectura de artículos y documentos en apps iOS/macOS: el bundle Core ML se integra en una app nativa y sintetiza texto en castellano en el dispositivo, sin enviar contenido a la nube.
- Accesibilidad: convertir texto de interfaces, notificaciones o libros electrónicos en audio para usuarios con discapacidad visual, aprovechando la ejecución local y la licencia permisiva.
- Asistentes de voz embebidos: generar respuestas habladas en español dentro de un asistente de escritorio o móvil, con latencia baja al no requerir red.
- Audiolibros y pódcast automatizados: narrar textos largos con una de las cuatro voces, eligiendo la que mejor encaje con el tono del contenido.
- Aprendizaje de idiomas: reproducir frases y ejercicios en español con pronunciación consistente para apps de práctica.
- Prototipado rápido de productos de voz: al ser un bundle pequeño (0,2 GB) y con licencia CC BY 4.0, sirve para validar experiencias de TTS en español antes de invertir en infraestructura mayor.
- Sistemas de anuncios o lectura de datos en kioscos y paneles: síntesis local de mensajes dinámicos en dispositivos Apple sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible; al ser Core ML, el modelo se ejecuta en CPU, GPU o Neural Engine del dispositivo Apple según la configuración del runtime, y el consumo de memoria no se documenta.
- GPU recomendadas: no aplica en el sentido tradicional; está pensado para hardware Apple (Apple Silicon y, presumiblemente, dispositivos iOS/iPadOS compatibles con Core ML).
- GPU de consumo: no procede; no está orientado a GPUs NVIDIA o AMD.
- Opciones de despliegue: Core ML (runtime nativo de Apple) y la librería xn-ptts, que lee el bundle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MacEpic/pocket-tts-es-coreml | no disponible (6 capas) | no disponible | español | CC BY 4.0 | Core ML |
| kyutai/pocket-tts-without-voice-cloning (base) | no disponible (6 capas) | no disponible | multilingüe según variante | CC BY 4.0 | pesos originales de Kyutai |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base excluye clonación de voz, por lo que no se puede imitar una voz arbitraria a partir de una muestra.
- Solo cubre español; no se documenta soporte de otros idiomas en esta conversión.
- No hay datos publicados de calidad objetiva (MOS, WER) ni de benchmarks, lo que dificulta evaluar su fidelidad frente a alternativas.
- La licencia CC BY 4.0 exige atribución a Kyutai y a las fuentes de las voces (VCTK, Voice-Zero/LibriVox, grabaciones de Kyutai y Alba MacKenna); es compatible con uso comercial si se respeta la atribución.
- Algunas voces tienen licencias propias (alba y anna son CC BY 4.0; estelle y bill son CC0), por lo que conviene revisar la atribución por voz.
- El modelo está atado al ecosistema Core ML; no es directamente usable en Linux o Windows sin conversión adicional.
- Riesgo de alucinación acústica y errores de pronunciación en textos con números, siglas o extranjerismos no documentados.
- No se especifican sesgos demográficos ni lingüísticos del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MacEpic/pocket-tts-es-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Modelo de voces: https://huggingface.co/kyutai/pocket-tts
- Voces de referencia: https://huggingface.co/kyutai/tts-voices
- Blog de Kyutai sobre Pocket TTS: https://kyutai.org/blog/2026-01-13-pocket-tts
- Herramienta xn-ptts: https://github.com/gradium-ai/xn-ptts
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Kyutai: https://kyutai.org
