# fdaler/dsh-mobile-silero-vad

## Resumen

`dsh-mobile-silero-vad` es un repositorio de Hugging Face que reempaqueta el detector de actividad de voz (VAD) Silero VAD v4 en formato ONNX a 16 kHz, con el fichero `silero_vad.onnx` de 643.854 bytes. Lo publica el usuario `fdaler` bajo licencia MIT y no entrena ningún modelo nuevo: se limita a redistribuir el export ONNX oficial de Silero VAD (original de Silero Team) procedente de la release `asr-models` de `k2-fsa/sherpa-onnx`.

El propósito declarado en la model card es servir como etapa previa a un reconocedor de voz local (GigaAM) en la aplicación iOS DSH Mobile: solo el audio confirmado como voz por el VAD pasa al ASR, de modo que toques de pantalla, golpes en la mesa y silencio no se transcriben. El modelo se descarga desde la propia app tras pulsar el botón «Скачать Silero VAD» en Ajustes, en lugar de venir embebido en el binario.

Su relevancia es operativa más que de investigación: reduce cómputo y falsos positivos en pipelines de ASR en dispositivo con un fichero de menos de 1 MB, entradas de audio mono a 16 kHz con ventanas de 512 muestras (32 ms) y el estado v4 habitual (`x`, `h`, `c`). El repositorio no incluye documentación adicional ni ficha técnica de versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (VAD Silero v4) exportada a ONNX; el detalle de capas no está documentado en la información disponible |
| Parametros totales | No disponible (el único dato de tamaño es el fichero ONNX: 643.854 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; la entrada se procesa en ventanas de 512 muestras (32 ms) a 16 kHz, con estado recurrente (`x`, `h`, `c`) persistido entre ventanas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el VAD detecta actividad de voz independientemente del idioma; la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`silero_vad.onnx`, SHA-256 `9e2449e1087496d8d4caba907f23e0bd3f78d91fa552479bb9c23ac09cbb1fd6`) |

## Arquitectura y entrenamiento

El modelo es Silero VAD v4, un detector de actividad de voz recurrente. Según la model card, la exportación a ONNX corresponde a la release `asr-models` del proyecto `k2-fsa/sherpa-onnx` y consume audio mono a 16 kHz en ventanas de 512 muestras (32 ms), manteniendo el estado de la variante v4 identificado como (`x`, `h`, `c`) entre inferencias consecutivas. Esto implica que el consumo de memoria es residual y que el modelo está pensado para ejecutarse en streaming, ventana a ventana, sin necesidad de buffér completo de la locución.

No se proporciona información sobre el dataset de entrenamiento original de Silero VAD v4, el número de tokens ni el uso de técnicas de ajuste como RLHF o DPO, dado que no es un modelo generativo de texto. Tampoco hay innovaciones técnicas propias de esta reexportación: el único artefacto adicional es el empaquetado ONNX y el fichero de `k2-fsa/sherpa-onnx`.

## Capacidades

- Detección de actividad de voz (VAD) en audio mono a 16 kHz.
- Procesamiento en ventanas de 512 muestras (32 ms) bajo esquema recurrente con estado (`x`, `h`, `c`).
- Ejecución en ONNX, orientada a inferencia en dispositivo móvil o servidor sin dependencias de framework de alto nivel.
- Integración como filtro previo a un ASR local (en la app DSH Mobile se usa antes de GigaAM) para descartar silencio, ruidos breves y pulsaciones de pantalla.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento.
- Capacidades multilingües: no documentadas (la detección de voz no depende del idioma, pero no se enumeran idiomas soportados).

## Casos de uso

- Filtrado previo a ASR local en iOS: evitar que el reconocedor GigaAM procese silencios, toques de pantalla o golpes en la mesa; el modelo opera en ventanas de 32 ms y mantiene estado recurrente, por lo que puede ejecutarse en tiempo real en el propio dispositivo antes de cada segmento de transcripción.
- Ahorro energético en dispositivos móviles: al descartar audio no vocal antes del ASR, se reduce el número de inferencias del modelo de reconocimiento, un patrón habitual en asistentes siempre activos.
- Segmentación de audio para pipelines de ASR en servidor: usar las salidas de VAD para trocear grabaciones largas en tramos de voz y enlazarlos a un decoder como Whisper o ASR basado en ONNX Runtime.
- Transcripción de reuniones o notas de voz: eliminar silencios prolongados antes de transcribir largos archivos de audio y reducir el coste de cómputo del ASR.
- Automatización de llamadas y atención al cliente: detectar turnos de habla en una grabación mono a 16 kHz para marcar los límites de cada intervención antes de la transcripción.
- Preprocesado de datasets de voz: filtrar automáticamente segmentos sin voz en corpus de entrenamiento o evaluación antes de pasar por un modelo de reconocimiento.
- Sistemas de pulsador vigilado (push-to-talk) o wake-word: combinación del VAD con un detector de palabra de activación para evitar activaciones espurias por ruido mecánico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el fichero ONNX ocupa 643.854 bytes, por lo que la inferencia cabe en CPU sin aceleración dedicada y el consumo de memoria del modelo es inferior a 1 MB.
- GPU recomendadas: no aplica; no hay GPU recomendadas en la model card. El uso declarado es en dispositivo (iOS) y en pipelines con ONNX Runtime.
- Compatibilidad con GPU de consumo: es irrelevante para un modelo de este tamaño; cualquier GPU (o CPU) puede ejecutarlo.
- Opciones de despliegue: ONNX Runtime (incluido en iOS y en el stack de `k2-fsa/sherpa-onnx`); también puede servirse mediante los runtime de sherpa-onnx que ya integran el modelo Silero VAD.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño por ventanas de 512 muestras (32 ms) a 16 kHz impone un paso temporal de 32 ms por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fdaler/dsh-mobile-silero-vad` (este) | VAD Silero v4 exportado a ONNX | 643.854 bytes | Ventanas de 32 ms (512 muestras) a 16 kHz | MIT | Hugging Face, 0 descargas, 0 likes |
| Silero VAD v4 (original, Silero Team) | VAD | No disponible en la información | 16 kHz, ventana 512 muestras | MIT | GitHub `snakers4/silero-vad` |
| `silero_vad.onnx` de `k2-fsa/sherpa-onnx` | VAD ONNX | 643.854 bytes (coincide en tamaño y SHA-256) | 16 kHz, ventana 512 muestras | MIT | GitHub Releases de `k2-fsa/sherpa-onnx` |
| Otros VAD (p. ej. WebRTC VAD, pyannote VAD) | VAD | No disponible en la información | Variable | Variable | No evaluado en la información disponible |

La diferencia práctica entre este repositorio y el `silero_vad.onnx` de sherpa-onnx es de empaquetado: el fichero y su hash coinciden, por lo que este repo actúa como espejo del artefacto de sherpa-onnx dentro del proyecto DSH Mobile.

## Limitaciones y advertencias

- No es un modelo propio de `fdaler`: se trata de una reexportación del Silero VAD v4 de Silero Team. La licencia MIT debe respetarse tanto en este artefacto como en el modelo original.
- No se especifica la versión ni el commit exacto del export de sherpa-onnx; el SHA-256 del fichero es la única referencia de integridad.
- No hay idiomas ni dominios documentados; el comportamiento con acentos, audio telefónico o ruido de fondo no está evaluado en la información disponible.
- Al ser un VAD, puede cometer falsos positivos y falsos negativos que, en este caso, se propagan a la app: un falso positivo lleva ruido al ASR y un falso negativo descarta voz real. No hay métricas publicadas de error.
- No se documenta ninguna técnica de entrenamiento, dataset ni umbrales de decisión recomendados; la integración debe ajustar el umbral por su cuenta.
- No dispone de capacidades generativas, de razonamiento ni de tool calling; no debe emplearse fuera de su tarea de detección de voz.
- En la model card aparece texto en ruso («Скачать Silero VAD»): se refiere al botón de la app iOS DSH Mobile, no a documentación del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/fdaler/dsh-mobile-silero-vad
- Silero VAD (modelo original, Silero Team): https://github.com/snakers4/silero-vad
- Export ONNX de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/silero_vad.onnx
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales.
