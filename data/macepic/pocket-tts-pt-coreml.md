# MacEpic/pocket-tts-pt-coreml

## Resumen

Pocket TTS Portuguese for Core ML es la conversión a Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante para portugués. El modelo original, desarrollado por Kyutai, es un sistema text-to-speech ligero de seis capas que genera audio a partir de texto sin necesidad de clonación de voz: las voces se seleccionan entre un conjunto predefinido de embeddings. Esta versión ha sido convertida por MacEpic mediante la herramienta `xn-ptts` 0.6.0 y empaquetada con el formato `emb` de dicha herramienta.

La relevancia de esta ficha radica en que permite ejecutar un TTS de calidad en hardware Apple (macOS, iOS, iPadOS) a través del framework Core ML, sin depender de GPUs dedicadas ni de servicios en la nube. El repositorio ocupa 0,2 GB y contiene 16 ficheros que suman 399.091.497 bytes, con pesos y tokenizador idénticos a los del modelo original salvo por la conversión de formato.

Al tratarse de una conversión y no de un modelo entrenado desde cero, sus capacidades, limitaciones y licencia heredan directamente las del modelo base de Kyutai. La licencia es CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (Pocket TTS, seis capas) convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible; pesos empaquetados en formato Core ML (`bundle.json` con SHA-256 por fichero) |
| Idiomas soportados | portugués (pt) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (paquete `bundle.json`, 16 ficheros, 399.091.497 bytes); voces en formato `emb` de xn-ptts |

## Arquitectura y entrenamiento

Pocket TTS es un modelo de síntesis de voz de Kyutai con una arquitectura de seis capas, diseñado para ser ligero y ejecutable en dispositivos. La variante portuguesa incluida aquí corresponde a `languages/portuguese` dentro del repositorio `kyutai/pocket-tts-without-voice-cloning`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla.

La conversión a Core ML se realizó con el ejemplo `export_coreml` de `xn-ptts` 0.6.0 (licencia Apache 2.0 / MIT). El paquete resultante incluye un `bundle.json` que lista cada fichero con su tamaño y hash SHA-256, lo que facilita la verificación de integridad. Las voces se generaron con el codificador de voz de `kyutai/pocket-tts` a partir de grabaciones de `kyutai/tts-voices`, recortadas de silencio y con el token `bos_before_voice` antepuesto en formato `emb`.

## Capacidades

- Síntesis de voz a partir de texto en portugués.
- Selección entre cinco voces predefinidas: estelle, alba, anna, bill y rafael.
- Generación de audio sin clonación de voz (el modelo base es explícitamente "without voice cloning").
- Ejecución en dispositivos Apple mediante Core ML, sin necesidad de GPU dedicada.
- Integración con la herramienta `xn-ptts`, que lee el bundle y gestiona las voces en formato `emb`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad; es un modelo especializado exclusivamente en TTS.

## Casos de uso

- Lectura por voz en aplicaciones iOS y macOS: el modelo se integra como bundle Core ML y permite narrar texto en portugués dentro de apps nativas, aprovechando la aceleración por hardware de Apple (Neural Engine o GPU integrada).
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de asistencia a personas con discapacidad visual, con voces predefinidas y licencia CC BY 4.0 que permite distribución comercial.
- Generación de audiolibros y pódcasts: síntesis por lotes de textos largos en portugués con una de las cinco voces disponibles, ejecutada localmente para evitar costes de API y preservar la privacidad del contenido.
- Asistentes de voz offline: integración en apps de productividad o domótica que necesitan respuestas habladas sin conexión a internet, gracias a la ejecución local en Core ML.
- Prototipado de interfaces conversacionales: evaluación rápida de la calidad de voces en portugués antes de invertir en un servicio TTS en la nube, usando el bundle de 0,2 GB en un portátil Apple.
- Localización de contenido: conversión de guiones o documentación al portugués hablado para vídeos internos o material formativo, con atribución a Kyutai y a las fuentes de las voces según la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el bundle ocupa 0,2 GB en disco y se ejecuta en memoria unificada en hardware Apple.
- GPU recomendadas: no se especifican; al ser Core ML, se ejecuta en Apple Silicon (M1, M2, M3, M4 y posteriores) y en dispositivos iOS/iPadOS compatibles.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: Core ML (framework nativo de Apple) y la herramienta `xn-ptts` para leer el bundle y gestionar voces.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MacEpic/pocket-tts-pt-coreml | no disponible (6 capas) | no aplica | pt | CC BY 4.0 | Hugging Face, formato Core ML |
| kyutai/pocket-tts-without-voice-cloning | no disponible (6 capas) | no aplica | varios (incluye pt) | CC BY 4.0 | Hugging Face, formato original |
| kyutai/pocket-tts | no disponible | no aplica | varios | no disponible en la información | Hugging Face, incluye clonación de voz |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos TTS alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta portugués; no es multilingüe.
- No permite clonación de voz: las voces están fijadas a las cinco incluidas.
- La voz `rafael` procede de una grabación de Kyutai cuya licencia no está declarada; la model card indica que se retirará a petición. Conviene verificar su estatus antes de usarla en producción.
- La licencia CC BY 4.0 exige atribución a Kyutai, a MacEpic por la conversión y a las fuentes de las voces (VCTK, LibriVox/Voice-Zero, Alba MacKenna, Kyutai).
- Al ser una conversión, cualquier sesgo o artefacto del modelo original se hereda sin cambios.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas o entonación antinatural en textos con nombres propios, siglas o puntuación compleja.
- No se documentan métricas de calidad (MOS, WER) ni latencia, por lo que la evaluación en producción requiere pruebas propias.
- El formato Core ML limita el despliegue a hardware Apple; no es portable a servidores Linux con GPU NVIDIA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MacEpic/pocket-tts-pt-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Modelo Pocket TTS con clonación de voz: https://huggingface.co/kyutai/pocket-tts
- Blog de Kyutai sobre Pocket TTS: https://kyutai.org/blog/2026-01-13-pocket-tts
- Herramienta xn-ptts: https://github.com/gradium-ai/xn-ptts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio de Kyutai: https://kyutai.org
