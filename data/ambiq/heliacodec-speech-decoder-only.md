# Ambiq/heliaCODEC-speech-decoder-only

## Resumen

heliaCODEC-speech (decoder only) es el decodificador del códec neuronal de voz de Ambiq, diseñado para audio de 16 kHz y un único canal. El repositorio contiene exclusivamente la parte de decodificación: transforma un flujo de unidades codificadas en muestras de audio de 16 bits, pero no incluye el codificador. Está orientado a la ejecución en navegador mediante LiteRT.js y WebAssembly, con el objetivo de reproducir voz codificada en páginas web.

El modelo se publica en cuatro puntos de operación (8, 15, 29 y 68 canales), cada uno con su propio grafo TFLITE de aproximadamente 138-141 MB. Forma parte del proyecto heliaCODEC-speech de Ambiq para síntesis y compresión de voz en el borde, y es relevante porque permite decodificación neuronal de voz directamente en el cliente, sin servidor, usando un runtime ligero (LiteRT) y un Wasm pequeño para la decodificación entrópica y la síntesis.

La licencia es restrictiva: no se concede ningún derecho fuera del uso del decodificador desde la Space correspondiente (`Ambiq/ces27-station4-replay`), lo que limita su uso a ese contexto y no a producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de decodificación de códec de audio (TFLite/LiteRT), con decodificación entrópica y síntesis en WebAssembly |
| Parametros totales | No disponible (pesos en grafo TFLITE de 138-141 MB por punto de operación) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (códec de audio); una unidad codifica 80 ms (1280 muestras) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (códec de voz; no se especifica cobertura lingüística) |
| Licencia | `other` / `corresponding-space-only` (uso restringido a la Space correspondiente) |
| Formato de pesos | TFLITE (`.tflite`) para LiteRT; tablas binarias (`.cklf`, `.e2ad`); Wasm (`.wasm`) para decodificación entrópica y síntesis |

## Arquitectura y entrenamiento

El repositorio contiene el decodificador de heliaCODEC-speech, un códec neuronal de voz a 16 kHz y mono. El decodificador recibe un flujo de unidades (cada una codifica 80 ms, es decir, 1280 muestras) y produce audio de 16 bits a 16 kHz. El flujo no indica la longitud en bytes de las unidades, que depende del transporte. El decodificador es causal con lookahead: la red mira hacia delante y la síntesis retiene sus últimas tramas, por lo que la salida va por detrás de la entrada en el tiempo.

Hay cuatro puntos de operación: 8, 15, 29 y 68 canales, que consumen más bits a medida que aumenta el número de canales. El receptor debe conocer el punto de operación del flujo. La fase no se codifica: el decodificador la estima, de modo que la forma de onda difiere de la original aunque el espectro la siga. Las unidades perdidas se pasan al decodificador como `null`, lo que mantiene la temporización. El componente WebAssembly incluye partes de la librería C de Emscripten (musl) bajo licencia MIT; LiteRT.js no se incluye. No se dispone de información sobre la composición del dataset de entrenamiento, número de tokens, uso de RLHF o DPO, ni innovaciones de entrenamiento.

## Capacidades

- Decodificación de voz codificada a audio PCM de 16 bits, 16 kHz, mono.
- Manejo de cuatro puntos de operación (8, 15, 29 y 68 canales) con distinto consumo de bits.
- Decodificación entrópica y síntesis en WebAssembly; red neuronal en LiteRT.js en el navegador.
- Tolerancia a unidades perdidas: se inserta `null` para conservar la temporización.
- Gestión de lookahead y retardo de síntesis inherente al diseño del códec.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento; es un componente de audio.

## Casos de uso

- Reproducción de audio en el navegador: decodificar un flujo heliaCODEC-speech en una página web con LiteRT.js y Wasm, sin necesidad de servidor de inferencia, usando `web/heliacodec_speech.js` y `web/example.html` como base.
- Streaming de voz de baja tasa en el borde: usar los puntos de operación de 8 o 15 canales para transmitir voz a 16 kHz con menor consumo de bits y decodificarla en el cliente.
- Verificación de implementaciones: emplear `test/units.json` y `test/expected.wav` como flujo sintético de referencia codificado a 15 canales, comparando la salida por SNR (al menos `min_snr_db`) y no bit a bit.
- Integración en pipelines de audio web: cargar los TFLITE y tablas desde el repositorio y ejecutar decodificación y síntesis en el hilo del procesador mediante el Wasm incluido.
- Evaluación de puntos de operación: comparar calidad y consumo de bits entre 8, 15, 29 y 68 canales para seleccionar el compromiso adecuado en una aplicación de voz.
- Reproducción de demostraciones de Ambiq: usar el decodificador dentro de la Space `Ambiq/ces27-station4-replay`, único contexto autorizado por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el test de referencia: el flujo sintético `test/units.json` codificado a 15 canales debe decodificarse con una SNR de al menos `min_snr_db` frente a `test/expected.wav`.

## Requisitos de hardware

- VRAM/almacenamiento: cada grafo TFLITE ocupa entre 138,8 MB (8 canales) y 141,6 MB (68 canales); el repo completo ocupa 0,6 GB.
- Ejecución en navegador: LiteRT.js sobre WebAssembly, sin GPU dedicada requerida según la documentación del repositorio.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el diseño apunta a ejecución en CPU/navegador.
- Opciones de despliegue: LiteRT (LiteRT.js en web) y WebAssembly; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un decodificador de audio).
- Latencia y throughput: no disponibles; el decodificador tiene lookahead y la síntesis retiene sus últimas tramas, lo que introduce retardo.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos de operación | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heliaCODEC-speech decoder | Decodificador de códec neuronal de voz 16 kHz mono | 8, 15, 29, 68 canales | Unidad de 80 ms | `corresponding-space-only` | Hugging Face (Ambiq) |
| Alternativas de códecs neuronales de voz | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: no se concede ningún derecho fuera del uso del decodificador desde la Space `Ambiq/ces27-station4-replay`; no es apto para uso comercial general sin autorización.
- Solo incluye el decodificador; el codificador no está en el repositorio, por lo que no se puede codificar audio con este paquete.
- La fase no se codifica y el decodificador la estima: la forma de onda difiere de la original aunque el espectro la siga.
- El receptor debe conocer el punto de operación del flujo; el flujo no indica la longitud en bytes de las unidades.
- El decodificador tiene lookahead y la síntesis retiene tramas: la salida va por detrás de la entrada.
- Las unidades perdidas deben pasarse como `null` para mantener la temporización.
- Las diferencias de redondeo entre procesadores se amplifican por la estimación de fase; la comparación debe hacerse por SNR, no bit a bit.
- No hay información sobre sesgos, cobertura lingüística, calidad subjetiva ni latencia medida.
- El repositorio no incluye LiteRT.js; debe obtenerse por separado (`@litertjs/core`).
- El Wasm incorpora partes de musl (Emscripten) bajo MIT; consultar `THIRD_PARTY_NOTICES.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/Ambiq/heliaCODEC-speech-decoder-only
- Space correspondiente: https://ambiq-ces27-station4-replay.static.hf.space/
- LiteRT.js: https://www.npmjs.com/package/@litertjs/core
- Emscripten: https://emscripten.org
- Licencia en el repo: `LICENSE`
- Avisos de terceros: `THIRD_PARTY_NOTICES.txt`
- Ejemplo web: `web/example.html`
- Decodificador web: `web/heliacodec_speech.js`
- Wasm de decodificación y síntesis: `web/heliacodec_speech.wasm`
- Flujo de test: `test/units.json`
- Salida esperada: `test/expected.wav`
