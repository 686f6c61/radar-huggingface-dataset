# binarychase/TinyASR-Kinyarwanda-v1

## Resumen

TinyASR-Kinyarwanda-v1 es un modelo de reconocimiento automático del habla (ASR) especializado en kinyarwanda, desarrollado por el usuario binarychase como un ajuste fino de TelegramMessenger/TinyASR, el paquete rumano-albanés (`ro-sq`) de Telegram. El modelo transcribe audio en kinyarwanda y genera texto con puntuación, mayúsculas y marcas de tiempo a nivel de palabra, todo ello en CPU sin necesidad de GPU.

El modelo se basa en un encoder Zapformer de 66,5 millones de parámetros con un decodificador transducer TDT, almacenado en INT4. El archivo pesa 37 MB y requiere entre 150 y 220 MB de RAM, transcribiendo aproximadamente 30 veces más rápido que el tiempo real en un solo núcleo de CPU. Se entrenó sobre 1.390 horas de audio en kinyarwanda del conjunto de datos kinyarwanda_asr_clean_v1.

Es relevante porque demuestra que es posible adaptar un modelo ASR multilingüe compacto a un idioma de bajos recursos como el kinyarwanda manteniendo un despliegue totalmente local y ligero, con WER normalizado del 8,1% en el conjunto Digital Umuganda y del 24,8% en Common Voice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer encoder (66,5 M de parámetros) con decodificador transducer TDT |
| Parametros totales | 66,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | kinyarwanda (`rw`); el código de idioma de la API debe ser `sq` (ranura albanesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (formato de runtime TinyASR); safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de TelegramMessenger/TinyASR, un modelo con dos ranuras de idioma (rumano `ro` y albanés `sq`). La arquitectura combina un encoder Zapformer de 66,5 millones de parámetros con un decodificador transducer TDT (Token-and-Duration Transducer), cuantizado en INT4. Kinyarwanda se entrenó en la ranura `sq` porque el tokenizador divide las palabras en kinyarwanda en el menor número de piezas con esa ranura.

El ajuste fino se realizó sobre 1.390 horas de audio en kinyarwanda procedentes del conjunto de datos almugabo/kinyarwanda_asr_clean_v1. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. El modelo está diseñado para funcionar en CPU, con detección de voz mediante Silero VAD y soporte para transcripción en tiempo real (streaming) y de archivos de audio de cualquier longitud.

## Capacidades

- Transcripción de voz a texto en kinyarwanda con puntuación y mayúsculas automáticas.
- Generación de marcas de tiempo a nivel de palabra.
- Detección de actividad de voz (VAD) integrada mediante Silero VAD.
- Transcripción de archivos de audio en formatos MP3, WAV, FLAC, OGG, M4A y vídeo.
- Modo streaming para transcripción en tiempo real de audio PCM de 16 kHz mono a 16 bits.
- Ejecución offline sin conexión a red ni GPU.
- Elevado rendimiento en CPU: aproximadamente 30 veces más rápido que el tiempo real en un solo núcleo.
- Soporte de múltiples hilos (`threads` configurable).

## Casos de uso

- Transcripción local de reuniones y entrevistas en kinyarwanda: el modelo procesa archivos de audio de cualquier longitud en CPU con marcas de tiempo de palabra, lo que permite generar actas o subtítulos sin enviar datos a servicios en la nube.
- Subtitulado y transcripción de contenido audiovisual en kinyarwanda: con marcas de tiempo por palabra y transcripción 30 veces más rápida que el tiempo real en CPU, es adecuado para procesar lotes de vídeos o pódcast en un servidor modesto.
- Aplicaciones móviles y de escritorio offline: el archivo de 37 MB y el consumo de 150-220 MB de RAM permiten integrar el modelo en apps de Android, iOS o navegador (mediante el motor TinyASR en Rust con WebAssembly) para usuarios sin conectividad estable.
- Reconocimiento de voz para servicios públicos de Ruanda: el modelo puede integrarse en sistemas de atención al ciudadano para dictar formularios o consultas por voz en kinyarwanda, con despliegue local que evita costes de API y problemas de privacidad.
- Transcripción de audio con música de fondo: el ejemplo de la model card (un cuento infantil con música de fondo de 1,3 minutos transcrito en 2,6 segundos en un núcleo) muestra su utilidad en contenido educativo y radiofónico.
- Generación de corpus y evaluación de ASR para idiomas de bajos recursos: investigadores pueden usar el modelo como línea base para comparar sistemas ASR en kinyarwanda, con métricas publicadas en Digital Umuganda y Common Voice.

## Benchmarks y rendimiento

| Conjunto de prueba | Clips | WER norm | CER norm | WER raw | Punct. F1 |
|---|---|---|---|---|---|
| Digital Umuganda, equilibrado en 5 dominios | 1.342 (7,3 h) | 8,1% | 2,2% | 15,1% | 0,70 |
| Common Voice 28.0 test, muestra aleatoria | 2.000 (3,2 h) | 24,8% | 9,7% | 30,0% | 0,85 |

Notas de la model card: WER norm y CER norm se calculan tras pasar a minúsculas y eliminar puntuación; WER raw cuenta errores de puntuación y mayúsculas; Punct. F1 mide la puntuación tras palabras reconocidas correctamente, y los datos de entrenamiento son inconsistentes en este aspecto. En streaming con 50 clips por conjunto, el WER norm fue del 6,3% en Digital Umuganda (frente al 6,4% en transcripción completa) y aproximadamente 2 puntos peor en Common Voice (25,6% frente a 23,4%). Sin `language="sq"`, el rendimiento cae a 16-20 veces el tiempo real frente a 27-31 veces, y el WER norm en Common Voice es del 28,2% frente al 27,2% (200 clips).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU con 150-220 MB de RAM.
- GPU recomendadas: no aplica; no se necesita GPU.
- Cabe en cualquier CPU de consumo: archivo de 37 MB en INT4 y aproximadamente 30 veces el tiempo real en un núcleo.
- Opciones de despliegue: paquete `tinyasr` de Python (ruedas para Linux x86-64 y macOS arm64, Python 3.12+, probado con 0.2.0) con modo Python y línea de comandos; el motor upstream en Rust (github.com/dkaraush/tinyasr) soporta Android, iOS y navegador vía WebAssembly, aunque solo la librería de Python fue probada con este modelo.
- Latencia y throughput: aproximadamente 0,3 s de carga del modelo; transcripción de un archivo de 1,3 minutos en 2,6 s en un núcleo de CPU; 27-31 veces el tiempo real con `--language sq`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en kinyarwanda en la información proporcionada.

| Modelo | Parametros | Contexto | WER norm (Digital Umuganda) | Licencia |
|---|---|---|---|---|
| TinyASR-Kinyarwanda-v1 | 66,5 M | no disponible | 8,1% | Apache 2.0 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El código de idioma debe ser `sq` (no `rw`); sin él, el runtime elige entre `ro` y `sq`, lo que reduce la velocidad y empeora ligeramente la precisión en Common Voice.
- El WER en Common Voice (24,8% normalizado) es notablemente superior al de Digital Umuganda (8,1%), lo que refleja el dominio más diverso y ruidoso de Common Voice.
- 1.068 de las 2.000 frases de Common Voice test también aparecen en el conjunto de entrenamiento, lo que puede sesgar al alza las métricas en ese conjunto.
- La puntuación no es perfecta: Punct. F1 de 0,70 en Digital Umuganda, en parte porque los datos de entrenamiento son inconsistentes en puntuación.
- Los nombres propios se escriben fonéticamente, lo que puede generar errores en topónimos o marcas.
- El modelo no tiene capacidades de razonamiento, generación de texto libre ni visión; es exclusivamente ASR.
- La dirección del repo de descarga en el ejemplo de uso (`almugabo/TinyASR-Kinyarwanda-v1`) difiere del ID del modelo (`binarychase/TinyASR-Kinyarwanda-v1`), lo que puede causar confusión al descargar.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binarychase/TinyASR-Kinyarwanda-v1
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset: https://huggingface.co/datasets/almugabo/kinyarwanda_asr_clean_v1
- Paquete `tinyasr` en PyPI: https://pypi.org/project/tinyasr/
- Motor upstream en GitHub: https://github.com/dkaraush/tinyasr
