# Ambiq/heliaCODEC-audio-decoder-only

## Resumen

heliaCODEC-audio (decoder only) es el decodificador del códec neuronal de audio desarrollado por Ambiq, diseñado para sonidos cotidianos a 16 kHz y un solo canal. El repositorio de Hugging Face contiene únicamente la parte de decodificación del códec: transforma un flujo de unidades codificadas en muestras PCM de 16 bits, 16 kHz y mono. No incluye el codificador.

El modelo se distribuye en formato LiteRT/TFLite, con cuatro variantes de red (operating points de 16, 30, 50 y 90 canales) que permiten ajustar el compromiso entre tasa de bits y calidad de reconstrucción. Cada unidad codifica 80 ms (1.280 muestras) y el flujo no incluye la longitud en bytes de cada unidad, ya que esta proviene del transporte.

Su relevancia radica en que está pensado para ejecutarse en navegador mediante LiteRT.js y WebAssembly, lo que permite decodificar audio sin servidor y con un peso de repositorio reducido (0,3 GB). La licencia es restrictiva ("corresponding-space-only") y solo autoriza el uso del decodificador desde el espacio de Hugging Face correspondiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de decodificación de audio (codec neuronal); detalles internos no disponibles |
| Parámetros totales | No disponible (pesos TFLite de ~68-70 MB por variante; número de parámetros no declarado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; unidad de 80 ms (1.280 muestras), flujo secuencial con look-ahead |
| Tipos de cuantización | No disponible (redes LiteRT/TFLite; esquema de cuantización no declarado) |
| Idiomas soportados | No disponible (es un códec de audio, no un modelo de lenguaje) |
| Licencia | Otra: "corresponding-space-only" (solo uso desde el espacio correspondiente) |
| Formato de pesos | TFLite / LiteRT (.tflite), más tablas de codificador de entropía (.cklf), JavaScript y WebAssembly |

## Arquitectura y entrenamiento

El repositorio contiene el decodificador de un códec neuronal de audio monocanal a 16 kHz. Se ofrecen cuatro redes TFLite, una por punto de operación: 16 canales (Ultra low), 30 canales (Low), 50 canales (Balanced) y 90 canales (High). A mayor número de canales, mayor tasa de bits y mayor calidad. El tamaño de cada red oscila entre 68,3 MB y 69,9 MB.

El decodificador funciona por unidades: cada unidad codifica 80 ms (1.280 muestras) y el flujo es una secuencia de unidades cuyas longitudes en bytes proviene del transporte. La red tiene look-ahead y la síntesis retiene sus últimos fotogramas, por lo que la salida va por detrás de la entrada. La fase no se codifica: el decodificador la estima, de modo que la forma de onda difiere de la original aunque el espectro la sigue. Las unidades perdidas se pasan al decodificador como `null` para mantener la temporización.

La decodificación de entropía y la síntesis se implementan en WebAssembly, mientras que la red se ejecuta en LiteRT.js. No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF/DPO). El archivo WebAssembly incluye partes de la librería C de Emscripten (musl) bajo licencia MIT.

## Capacidades

- Decodificación de audio de 16 bits, 16 kHz, mono a partir de flujos de unidades codificadas.
- Cuatro puntos de operación seleccionables (16, 30, 50 y 90 canales) para ajustar bits frente a calidad.
- Tolerancia a unidades perdidas mediante el marcador `null`, que preserva la temporización.
- Ejecución en navegador mediante LiteRT.js y WebAssembly, sin dependencia de servidor.
- Estimación de fase para reconstruir la forma de onda a partir del espectro codificado.
- Decodificación de entropía mediante tablas de códigos incluidas (`tables/audio_codes.cklf`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es exclusivamente un decodificador de audio.

## Casos de uso

- Reproducción de audio en el navegador: el flujo codificado se decodifica en el cliente con LiteRT.js y WebAssembly, evitando el coste de servidor y reduciendo el ancho de banda frente a PCM sin comprimir.
- Aplicaciones web de voz en tiempo real: con unidades de 80 ms y cuatro puntos de operación, se puede elegir 16 canales para conexiones limitadas o 90 canales para mayor fidelidad en llamadas o notas de voz.
- Streaming con pérdida de paquetes: el soporte de unidades `null` permite mantener la temporización cuando se pierden fragmentos en redes poco fiables.
- Integración en demos y pruebas de concepto: el repositorio incluye `web/example.html` y un flujo sintético de prueba (`test/units.json`) con su salida esperada (`test/expected.wav`) para validar la decodificación.
- Evaluación de códecs neuronales para sonidos cotidianos: los cuatro puntos de operación permiten medir el compromiso tasa-calidad en un mismo códec.
- Uso en dispositivos con recursos limitados: el decodificador está pensado para ejecutarse en el procesador vía WebAssembly y LiteRT, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un flujo de prueba sintético (tonos deslizantes y ruido, codificado a 30 canales) y su salida esperada; la comparación se realiza por relación señal-ruido (al menos `min_snr_db`) y no bit a bit, porque el redondeo varía entre procesadores y la estimación de fase lo amplifica. No se indica el valor concreto de `min_snr_db` en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el decodificador está orientado a ejecución en CPU vía WebAssembly y LiteRT.js. No se declara requisito de GPU.
- GPU recomendadas: no disponible (no se especifican GPU; el diseño apunta a ejecución en procesador).
- GPU de consumo: no disponible; el caso de uso declarado es el navegador con LiteRT.js y WebAssembly.
- Despliegue: LiteRT.js (`@litertjs/core`) para la red y WebAssembly para decodificación de entropía y síntesis; el repositorio incluye `web/heliacodec_audio.js`, `web/heliacodec_audio.wasm` y `web/example.html`.
- Latencia y throughput: no disponibles. Se conoce que la salida va por detrás de la entrada por el look-ahead de la red y la retención de los últimos fotogramas en la síntesis.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / unidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heliaCODEC-audio (decoder only) | Decodificador de códec neuronal de audio | No disponible (~68-70 MB por red TFLite) | Unidad de 80 ms; flujo secuencial | corresponding-space-only | Hugging Face (Ambiq) |
| Alternativas de códecs neuronales | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia muy restrictiva: no se concede licencia fuera del uso del decodificador desde el espacio de Hugging Face correspondiente (`Ambiq/ces27-station4-replay`). Cualquier uso comercial o fuera de ese espacio requiere autorización expresa.
- Solo incluye el decodificador; el codificador no está en el repositorio, por lo que no se pueden generar flujos codificados con este paquete.
- El flujo no declara la longitud en bytes de las unidades; esta debe venir del transporte.
- El receptor debe conocer el punto de operación del flujo (16, 30, 50 o 90 canales) para seleccionar la red correcta.
- La fase no se codifica y se estima, por lo que la forma de onda difiere de la original aunque el espectro la siga.
- La salida va por detrás de la entrada debido al look-ahead de la red y a la retención de fotogramas en la síntesis.
- Las comparaciones de salida deben hacerse por relación señal-ruido y no bit a bit, por diferencias de redondeo entre procesadores amplificadas por la estimación de fase.
- No se declaran sesgos, idiomas ni datos de entrenamiento; el modelo es un códec de audio, no un modelo de lenguaje.
- El archivo WebAssembly incorpora partes de musl (Emscripten) bajo MIT; los textos están en `THIRD_PARTY_NOTICES.txt`. LiteRT.js no está incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Ambiq/heliaCODEC-audio-decoder-only
- Espacio correspondiente: https://ambiq-ces27-station4-replay.static.hf.space/
- LiteRT.js (npm): https://www.npmjs.com/package/@litertjs/core
- Emscripten: https://emscripten.org
- Archivos relevantes del repositorio: `web/example.html`, `web/heliacodec_audio.js`, `web/heliacodec_audio.wasm`, `test/units.json`, `test/expected.wav`, `tables/audio_codes.cklf`, `config.json`, `THIRD_PARTY_NOTICES.txt`, `LICENSE`
