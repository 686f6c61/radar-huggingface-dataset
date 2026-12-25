# Ambiq/heliaCODEC-speech-decoder-only

## Resumen

heliaCODEC-speech (decoder only) es el decodificador del codec neuronal de voz de Ambiq, disenado para audio de 16 kHz y un solo canal. El repositorio contiene unicamente la parte que convierte un flujo codificado en muestras de audio; el codificador no se distribuye aqui. El modelo se publica en formato TFLite (LiteRT) y se acompana de un envoltorio en JavaScript y WebAssembly para ejecutarse directamente en el navegador.

La relevancia de este lanzamiento radica en su enfoque: un decodificador de red neuronal de aproximadamente 139 MB por punto de operacion, con cuatro puntos de operacion (8, 15, 29 y 68 canales) que permiten ajustar el compromiso entre tasa de bits y calidad. Cada unidad del flujo codifica 80 ms (1.280 muestras) y el decodificador incorpora lookahead, por lo que la salida va por detras de la entrada. La fase no se codifica: el decodificador la estima, de modo que la forma de onda difiere de la original aunque el espectro la siga.

El modelo esta pensado para reproduccion de voz en entornos muy restringidos (navegador, dispositivos con recursos limitados) y su licencia es extraordinariamente restrictiva: solo se concede uso del decodificador desde el Space correspondiente de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de decodificacion de audio (codec neuronal), empaquetada en TFLite/LiteRT; detalles internos de capas no disponibles |
| Parametros totales | No disponible (los ficheros TFLite pesan entre 138,8 MB y 141,6 MB segun el punto de operacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; cada unidad codifica 80 ms (1.280 muestras) y el decodificador tiene lookahead |
| Tipos de cuantizacion | No disponible (ficheros TFLite; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | No disponible (codec de voz, independiente de idioma en principio, pero no se declara) |
| Licencia | `other` / `corresponding-space-only`: no se concede licencia fuera del uso del decodificador desde el Space correspondiente |
| Formato de pesos | TFLite (LiteRT) en `litert/*.tflite`; tablas auxiliares `.cklf` y `.e2ad`; envoltorio JS + WASM |

## Arquitectura y entrenamiento

El repositorio contiene el decodificador de heliaCODEC-speech, un codec neuronal de voz para 16 kHz mono desarrollado por Ambiq. Se distribuyen cuatro redes TFLite, una por punto de operacion: `speech_op8.tflite` (8 canales), `speech_op15.tflite` (15 canales), `speech_op29.tflite` (29 canales) y `speech_op68.tflite` (68 canales). Mas canales implican mas bits por unidad. Ademas se incluyen dos tablas: `speech_codes.cklf` (tablas de codigos del codificador de entropia) y `speech_tables.e2ad` (disposicion de canales y mapa inverso de entrada).

El flujo se organiza en unidades: cada unidad codifica 80 ms (1.280 muestras) y el flujo no declara la longitud en bytes de las unidades, que proviene del transporte. La red del decodificador mira hacia delante (lookahead) y la sintesis retiene sus ultimas tramas, por lo que la salida va retrasada respecto a la entrada. Una unidad perdida se entrega al decodificador como `null`, lo que preserva la temporizacion. La salida es PCM de 16 bits, 16 kHz, mono; la fase no se codifica y la estima el decodificador, de modo que la forma de onda difiere de la original aunque el espectro la sigue.

No se dispone de informacion sobre el numero de tokens o horas de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento. El repositorio incluye un flujo de prueba sintetico (`test/units.json`, tonos deslizantes y ruido, codificado a 15 canales) y su salida esperada (`test/expected.wav`); la comparacion se hace por relacion senal-ruido (al menos `min_snr_db`) y no bit a bit, porque el redondeo varia entre procesadores y la estimacion de fase lo amplifica.

## Capacidades

- Decodificacion de flujos de voz codificados a 16 kHz mono en PCM de 16 bits.
- Cuatro puntos de operacion seleccionables (8, 15, 29 y 68 canales) para ajustar tasa de bits y calidad; el receptor debe conocer el punto de operacion del flujo.
- Gestion de unidades perdidas mediante `null`, manteniendo la temporizacion.
- Ejecucion en navegador: `web/heliacodec_speech.js` ejecuta la red sobre LiteRT.js (`@litertjs/core`) y el resto en WebAssembly sobre el procesador.
- Estimacion de fase en el decodificador (la fase no viaja en el flujo).
- No disponible: soporte de tool calling, agentes, razonamiento multietapa, vision, audio de entrada o generacion de texto. Es un componente de decodificacion de audio, no un modelo de lenguaje.

## Casos de uso

- Reproduccion de voz en el navegador: usar `web/heliacodec_speech.js` junto con LiteRT.js y el WASM para decodificar un flujo recibido por red y reproducirlo con Web Audio, sin dependencias de servidor.
- Validacion de la cadena de decodificacion: ejecutar `web/example.html`, que decodifica `test/units.json` y compara la salida con `test/expected.wav` usando el umbral `min_snr_db`, para verificar la integracion antes de desplegar.
- Telefonia o comunicacion de voz de bajo bitrate: seleccionar el punto de operacion de 8 o 15 canales para minimizar el ancho de banda en enlaces restringidos, aceptando la perdida de calidad asociada.
- Almacenamiento comprimido de voz: codificar voz de 16 kHz y decodificar bajo demanda con el punto de operacion de 68 canales cuando la fidelidad esprioritaria.
- Streaming tolerante a perdidas: entregar `null` al decodificador cuando falte una unidad, manteniendo la temporizacion en redes con perdida de paquetes.
- Dispositivos con recursos limitados: ejecutar el decodificador en entornos donde no cabe un runtime de audio completo, apoyandose en la huella relativamente contenida de los ficheros TFLite (aproximadamente 139 MB por punto de operacion) y en el WASM de 36 KB para la parte de entropia y sintesis.
- Pruebas de conformidad entre procesadores: comparar la salida por SNR en distintas arquitecturas, dado que el redondeo varia y la estimacion de fase lo amplifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es el test de conformidad del repositorio: `test/units.json` (15 canales) frente a `test/expected.wav`, comparado por relacion senal-ruido con un umbral minimo `min_snr_db` (el valor concreto no se indica en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los ficheros TFLite ocupan entre 138,8 MB (`speech_op8.tflite`) y 141,6 MB (`speech_op68.tflite`), lo que da una cota inferior del espacio de pesos; el pico de memoria de ejecucion no se detalla.
- GPU recomendadas: no disponible. El diseno apunta a ejecucion en procesador (WASM) y en navegador via LiteRT.js, no a GPU de datacenter.
- Compatibilidad con GPU de consumo: no disponible; no se documenta aceleracion por GPU.
- Opciones de despliegue: LiteRT/TFLite (ficheros `.tflite`), LiteRT.js (`@litertjs/core`) en navegador y WebAssembly (`web/heliacodec_speech.wasm`, 36.327 bytes). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de componente.
- Latencia y throughput: no disponibles. Se documenta que la salida va retrasada respecto a la entrada por el lookahead de la red y la retencion de las ultimas tramas en la sintesis, pero no se cuantifica.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a otros codecs neuronales.

## Limitaciones y advertencias

- Licencia muy restrictiva: `corresponding-space-only`. No se concede licencia fuera del uso del decodificador desde el Space `Ambiq/ces27-station4-replay`; cualquier uso comercial o redistribucion fuera de ese contexto requiere autorizacion expresa.
- Solo se distribuye el decodificador: el codificador no esta en el repositorio, por lo que no se puede construir un flujo codificado completo con estos ficheros.
- La fase no se codifica: la forma de onda decodificada difiere de la original aunque el espectro la siga; no es apta para aplicaciones que exijan reconstruccion bit a bit.
- El receptor debe conocer el punto de operacion (8, 15, 29 o 68 canales) del flujo; no se deduce del propio flujo.
- La longitud en bytes de las unidades no viene en el flujo, sino del transporte; un transporte que no la preserve rompe la decodificacion.
- Redondeo dependiente del procesador: la estimacion de fase amplifica las diferencias, por lo que las salidas deben compararse por SNR y no bit a bit.
- Lookahead y retencion de tramas implican latencia de salida no cuantificada.
- No se declaran idiomas soportados ni sesgos conocidos; no hay datos de evaluacion de calidad subjetiva (MOS) ni de robustez.
- El WASM incluye partes de la libc de Emscripten (musl) bajo licencia MIT; los textos estan en `THIRD_PARTY_NOTICES.txt`. LiteRT.js no se incluye y debe obtenerse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-25; no hay historial de uso que respalde su madurez.

## Enlaces

- Hugging Face: https://huggingface.co/Ambiq/heliaCODEC-speech-decoder-only
- Space correspondiente: https://ambiq-ces27-station4-replay.static.hf.space/
- LiteRT.js (npm): https://www.npmjs.com/package/@litertjs/core
- Emscripten: https://emscripten.org
- Repositorio de Ambiq en Hugging Face: https://huggingface.co/Ambiq
