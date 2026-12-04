# changh95/Qwen3-TTS

## Resumen

Qwen3-TTS es un sistema de síntesis de voz (text-to-speech) desarrollado originalmente por el equipo Qwen de Alibaba, que convierte texto en audio de 24 kHz en diez idiomas. Esta ficha concreta, `changh95/Qwen3-TTS`, es un port de terceros que empaqueta los pesos oficiales sin modificar para ejecutarlos sobre hardware Tenstorrent p150, un acelerador de inferencia no-GPU. No es un modelo nuevo: es una distribución de despliegue que reúne cinco checkpoints (variantes Base, CustomVoice y VoiceDesign en 0,6B y 1,7B) más el códec compartido Tokenizer-12Hz.

La arquitectura combina un transformer Qwen3 de 28 capas (el "talker", con anchura 1024 o 2048 según variante) que predice el primer codebook de un códec de voz multi-codebook a 12,5 Hz, un predictor de códecs de 5 capas que completa los otros 15 codebooks de cada trama de 80 ms, y un decodificador de códec causal de 114M parámetros que genera la forma de onda. El audio se emite en streaming mientras se genera, con paquetes que transportan una trama inicial de 80 ms y cuatro tramas en los siguientes.

Su relevancia actual reside en dos frentes: por un lado, demuestra la viabilidad de servir TTS de calidad sobre silicio Tenstorrent con megakernels persistentes y muestreo en dispositivo; por otro, ofrece clonación de voz a partir de clips de 3-15 segundos y diseño de voz por descripción textual, capacidades habitualmente reservadas a modelos propietarios. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (talker, 28 capas) + predictor de códecs (5 capas) + decodificador de códec causal (114M parámetros) |
| Parámetros totales | 0,6B o 1,7B según checkpoint (talker); decodificador de códec 114M adicionales |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos servidos sin cuantización declarada) |
| Idiomas soportados | 10: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de Qwen descargados desde sus repositorios (no se especifica formato explícito; el paquete incluye imagen Docker y cachés compiladas) |

## Arquitectura y entrenamiento

El sistema se articula en tres etapas. El "talker" es un transformer Qwen3 de 28 capas que, a partir del texto y el contexto de prompt, predice el primer codebook de un códec de voz a 12,5 Hz. Un predictor de códecs de 5 capas completa los 15 codebooks restantes de cada trama de 80 ms. Finalmente, un decodificador de códec causal de 114M parámetros transforma los códigos en forma de onda a 24 kHz. El paquete incluye la construcción oficial de prompts (plantillas de chat, etiquetas de idioma y hablante, regla de dialecto, diseño de clonación en contexto), los procesadores de muestreo oficiales con sus valores por defecto, un decodificador de códec con estado que permite streaming con paquetes que encajan exactamente, división de textos largos en límites de frase y un registro de voces.

En el dispositivo p150, el talker, el predictor de códecs y el decodificador de códec se ejecutan como tres megakernels persistentes con muestreo en dispositivo y una traza reproducida por trama. La tokenización de texto, las filas de prompt, los codificadores de referencia de los perfiles Base y la codificación de audio se ejecutan en la CPU host. Los pesos son los originales de Qwen sin modificar; no se han publicado detalles de entrenamiento propios en esta distribución, que remite a las model cards originales. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz a 24 kHz con salida en streaming (primer paquete de 80 ms, siguientes de cuatro tramas).
- Diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Nueve voces predefinidas en los perfiles CustomVoice (0,6B y 1,7B).
- Instrucciones de estilo en el perfil 1.7B CustomVoice (por ejemplo, "hablar con entusiasmo").
- Diseño de voz a partir de una descripción textual en el perfil 1.7B VoiceDesign.
- Clonación de voz a partir de un clip de referencia de 3-15 segundos y su transcripción exacta en los perfiles Base (0,6B y 1,7B).
- API HTTP compatible con el endpoint `/v1/audio/speech` (formato WAV, PCM en streaming) y endpoint `/tts`.
- División automática de textos largos en límites de frase.
- Registro de voces para gestionar hablantes predefinidos y clonados.
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo especializado exclusivamente en TTS.

## Casos de uso

- Interfaces de voz de baja latencia: el streaming con paquetes de 80 ms permite empezar a reproducir audio casi inmediatamente tras la petición, adecuado para asistentes conversacionales donde la latencia percibida es crítica.
- Lectura de texto en aplicaciones de accesibilidad: la división en límites de frase y el soporte de diez idiomas permiten narrar documentos largos de forma natural en lectores de pantalla y aplicaciones de lectura.
- Audiolibros y contenido editorial: los perfiles CustomVoice con nueve voces predefinidas y control de estilo permiten generar narraciones consistentes por capítulo sin intervención manual.
- Localización de vídeo y pódcast: la cobertura de diez idiomas y la clonación de voz permiten doblar contenido manteniendo la identidad vocal del hablante original, siempre con derechos sobre la voz.
- Prototipado de personajes y videojuegos: el perfil VoiceDesign genera voces a partir de descripciones textuales, lo que agiliza la exploración de casting sin grabar actores.
- Atención al cliente automatizada: la clonación con clips de 3-15 segundos permite crear una voz de marca coherente y desplegarla en flujos IVR o respuestas de voz generadas.
- Investigación en TTS y evaluación de hardware: el despliegue sobre p150 con megakernels persistentes sirve como banco de pruebas para medir latencia y throughput de aceleradores Tenstorrent en cargas de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: una Tenstorrent p150 (acelerador no-GPU). No se contempla ejecución en GPU convencional en esta distribución.
- Espacio en disco: unos 15 GB libres para los pesos de los cinco checkpoints y el códec, más la imagen del contenedor.
- Cachés por perfil en el primer arranque: aproximadamente 2,6 GB para un perfil 1.7B y 1,3 GB para 0,6B.
- VRAM en GPU consumer: no aplica; esta distribución no está pensada para GPU. Para GPU habría que acudir a los repositorios originales de Qwen.
- Despliegue: `tt serve changh95/Qwen-TTS` (CLI de Tenstorrent) o `tt-model serve changh95/Qwen3-TTS`. Requiere Docker y la CLI `tt` (`uv tool install tenstorrent`).
- Tiempo de arranque: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: no se han publicado cifras concretas; el diseño de streaming con tramas de 80 ms sugiere baja latencia de primer paquete, pero no hay medidas oficiales en la información disponible.
- Perfiles Base: requieren una grabación de referencia de 3-15 segundos (WAV, FLAC, OGG o MP3) y su transcripción exacta.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS (esta distribución) | 0,6B / 1,7B + decodificador 114M | 10 | Sí (perfiles Base, 3-15 s) | Apache 2.0 | Tenstorrent p150 vía tt-model-manager |
| Qwen3-TTS original (Qwen) | 0,6B / 1,7B | 10 | Sí | Apache 2.0 | Hugging Face, GPU convencional |
| Alternativas TTS open source de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con los checkpoints originales de Qwen, que comparten pesos idénticos pero se sirven sobre GPU. No se dispone de datos de benchmarks para comparar rendimiento con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por Alibaba ni por el equipo Qwen; la responsabilidad de producción recae en el usuario.
- Solo se ejecuta sobre Tenstorrent p150; no hay soporte declarado para GPU, CPU u otros aceleradores en esta distribución.
- Un flujo de audio a la vez: el caso de uso previsto es una síntesis secuencial, no concurrencia masiva.
- La clonación de voz exige derechos sobre la voz de referencia; el autor advierte explícitamente de clonar solo voces que se tenga derecho a usar.
- Riesgo de alucinación y artefactos de pronunciación inherente a los modelos TTS; no se documentan tasas de error ni evaluaciones de calidad en la información disponible.
- Sesgos de idioma y acento no documentados; la cobertura de diez idiomas no garantiza calidad homogénea entre ellos.
- Longitud de contexto no especificada; los textos largos dependen de la división automática en frases del paquete.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los pesos originales de Qwen deben verificarse en sus repositorios.
- El primer arranque tarda varios minutos por compilación de kernels; no es adecuado para despliegues efímeros sin caché persistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/Qwen3-TTS
- Colección original Qwen3-TTS: https://huggingface.co/collections/Qwen/qwen3-tts
- Modelo base 0.6B Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base 1.7B Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base 0.6B CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo base 1.7B CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Modelo base 1.7B VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Códec Tokenizer-12Hz: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Código oficial: https://github.com/QwenLM/Qwen3-TTS
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
