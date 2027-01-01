# DictionLabs/tinyasr-yue-engine-coreml

## Resumen
DictionLabs/tinyasr-yue-engine-coreml es una conversión a Core ML del paquete cantón (`yue`) de TinyASR, un pequeño modelo de reconocimiento automático del habla desarrollado por Telegram. El objetivo es ejecutar reconocimiento de voz en cantonés directamente en dispositivos Apple (iPhone, iPad y Mac), aprovechando el Neural Engine para inferencia local sin dependencias de servidor. El repositorio ocupa aproximadamente 0,1 GB y está pensado para integrarse en aplicaciones nativas que necesitan dictado o transcripción offline.

La conversión la realiza DictionLabs y no es una publicación oficial de Telegram. Se parte de los pesos cuantizados a 4 bits de `TelegramMessenger/TinyASR`, se expanden y se convierten a Core ML: el encoder se almacena con pesos de 8 bits y cómputo de 16 bits, mientras que los otros tres submodelos usan flotantes de 32 bits. No hay entrenamiento adicional. El modelo está bajo licencia Apache-2.0 y se distribuye junto a un clip de verificación (`check.wav`) para validar que el dispositivo calcula correctamente.

Su relevancia radica en ofrecer una alternativa ligera, local y de bajo consumo para reconocimiento de voz en cantonés, un idioma con menor cobertura en modelos ASR convencionales, con una ventana de audio de hasta 15 segundos por pasada y una estrategia de ventanas solapadas para grabaciones más largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de tipo encoder, predicción y joint; conversión a Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana de audio de hasta 15 s por pasada; segmentación en ventanas para audio más largo |
| Tipos de cuantizacion | Pesos originales a 4 bits expandidos; encoder con pesos de 8 bits y cómputo de 16 bits; otros tres submodelos en flotantes de 32 bits |
| Idiomas soportados | Cantón (yue) |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`), vocabulario en `vocab.json` |

## Arquitectura y entrenamiento
El modelo se basa en `TelegramMessenger/TinyASR` y se convierte a Core ML como un conjunto de cuatro componentes: `Features.mlmodelc` transforma hasta 15 s de audio a 16 kHz en características; `Encoder.mlmodelc` genera una fila de salida cada 40 ms con pesos de 8 bits y se ejecuta en el Neural Engine; `Prediction.mlmodelc` y `Joint.mlmodelc` toman los últimos seis tokens y una fila para devolver el siguiente token, su probabilidad y los frames a omitir. El vocabulario contiene 5.151 tokens, con el token en blanco en la posición 5151. El repositorio mide 0,1 GB, coherente con el tamaño de 93 MB indicado en la model card.

No hay entrenamiento asociado a esta conversión: solo se expanden los pesos de 4 bits y se adapta la representación a Core ML. Según declara Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). No se menciona el uso de RLHF o DPO, ni detalles de composición del dataset más allá de YODAS v3. Tampoco se incluyen en esta conversión la búsqueda por haces, la detección de voz ni el acabado de texto presentes en el entorno original de Telegram.

## Capacidades
- Reconocimiento automático del habla en cantonés (`yue`) a partir de audio de 16 kHz mono.
- Procesamiento de audio de hasta 15 s por pasada.
- Reconocimiento de grabaciones largas mediante segmentación en ventanas de aproximadamente 9 s de audio nuevo, con 2 s de solape a ambos lados y corte en zonas silenciosas.
- Unión de resultados por tokens coincidentes en el tiempo, adecuada para idiomas sin espacios entre palabras.
- Validación de la inferencia en el dispositivo mediante el clip `check.wav`.
- Ejecución local en iPhone, iPad y Mac mediante Core ML y el Neural Engine.
- No incluye detección de voz (VAD), búsqueda por haces ni posprocesado de texto.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso
- Dictado local en aplicaciones de notas para Mac e iPad: el modelo transcribe voz en cantonés sin enviar audio a la nube, con ventanas de 15 s por pasada y segmentación automática para dictados más largos.
- Transcripción offline de grabaciones cortas en cantonés: útil en aplicaciones de mensajería o grabadoras que procesan clips de menos de 15 s aprovechando el Neural Engine y un modelo de 93 MB.
- Asistentes de voz embebidos en apps nativas: integración de la inferencia ASR dentro de la app para reducir la dependencia de servidores externos y preservar la privacidad del audio.
- Subtitulado de vídeos breves en cantonés en dispositivos Apple: procesado por ventanas con solape y unión de tokens, adecuado para clips con habla leída o moderadamente espontánea.
- Verificación de integridad del pipeline de inferencia: `check.wav` permite a la app comprobar tras la carga que el dispositivo calcula correctamente el modelo antes de aceptar audio del usuario.
- Investigación y prototipado de ASR en cantonés en entornos Apple: base ligera para experimentar con segmentación por ventanas y flujos de unión de tokens sin infraestructura de GPU.

## Benchmarks y rendimiento
Resultados medidos en el Neural Engine de un Mac, con porcentaje de letras erróneas y lectura voraz (greedy):

| Conjunto | Esta versión | Entorno de Telegram, mismo paquete, greedy |
|---|---|---|
| FLEURS test, 100 clips | 11,7 | 11,6 |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 11,3 | 65,0 |

En clips sin habla (silencio, ruido, calle, voces de café, metro), esta versión no produce texto en 81 de 95 clips; los otros 14 generan unas pocas palabras. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en memoria unificada de dispositivos Apple y pesa 93 MB.
- GPUs recomendadas: Neural Engine de Apple; no aplica GPU de PC en esta conversión Core ML.
- Compatibilidad con GPU de consumo: no aplica; requiere dispositivos Apple con iOS 17 o macOS 14 como mínimo.
- Opciones de despliegue: Core ML en apps nativas de iPhone, iPad y Mac; el modelo base TinyASR podría desplegarse en otros entornos, pero esta versión está empaquetada exclusivamente para Core ML.
- Rendimiento: en Mac se procesan clips de hasta 15 s por pasada y grabaciones largas por ventanas de unos 9 s; no se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares
La información disponible no incluye datos de modelos comparables en la misma categoría (ASR ligero en cantonés para dispositivos Apple). Los únicos datos de referencia son los del propio entorno de Telegram sobre el mismo paquete `yue`, mostrados en la sección de benchmarks.

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-yue-engine-coreml | No disponible | 15 s por pasada | Cantón | Apache-2.0 | Core ML, 0 descargas |
| TelegramMessenger/TinyASR (paquete `yue`) | No disponible | No disponible | Cantón | Apache-2.0 | Hugging Face |
| Otros modelos ASR ligeros en cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo se ha probado en un Mac; no se ha validado en iPhone ni con dictado real.
- Los resultados se basan en habla leída; el habla espontánea o conversacional producirá más errores.
- El modelo escribe frases cortas en audio sin habla (14 de 95 clips, a menudo "咪多"); se recomienda anteponer una comprobación de voz (VAD).
- Requiere iOS 17 o macOS 14 como mínimo.
- La conversión no es oficial de Telegram y no ha sido revisada ni respaldada por Telegram.
- No incluye búsqueda por haces, detección de voz ni acabado de texto del entorno original.
- Es una conversión con cuantización mixta (encoder a 8 bits) sin entrenamiento, por lo que el rendimiento puede variar respecto al modelo original.
- Licencia Apache-2.0 para los pesos, con atribución requerida a YODAS v3 (CC BY 3.0) para los datos de entrenamiento; `check.wav` es CC BY 4.0.
- El vocabulario es específico de cantonés y el modelo no está diseñado para otros idiomas.
- Riesgo de alucinación en segmentos sin habla y en grabaciones con ruido de fondo elevado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-yue-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
