# Ambiq/heliaCODEC-audio-decoder-only

## Resumen

heliaCODEC-audio (decoder only) es el decodificador neuronal de audio de Ambiq, un codec neuronal disenado para sonidos cotidianos muestreados a 16 kHz en un solo canal. Este repositorio contiene unicamente la parte decodificadora: convierte un flujo de unidades codificadas en muestras de audio de 16 bits, 16 kHz y mono. El codificador no se distribuye aqui.

El modelo se publica en formato LiteRT/TFLite con tres puntos de operacion (30, 50 y 90 canales), cada uno con su propia red decodificadora de aproximadamente 68 a 70 MB. El repositorio incluye ademas las tablas del codificador de entropia (`audio_codes.cklf`), un modulo WebAssembly para la decodificacion de entropia y la sintesis, y un envoltorio JavaScript que ejecuta la red sobre LiteRT.js en el navegador.

Su relevancia radica en que es una pieza ligera y ejecutable en navegador (WebAssembly + LiteRT.js) orientada a la reproduccion de audio comprimido con codecs neuronales en el borde, sin dependencia de infraestructura de servidor. Ambiq es conocida por sus microcontroladores de bajo consumo, y este decoder encaja en ese perfil de despliegue en dispositivos y clientes web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal decodificadora para codec de audio (no se detalla el tipo concreto: transformer, convolucional, etc.) |
| Parametros totales | no disponible (pesos por variante: 68.395.008, 68.886.528 y 69.869.568 bytes para 30, 50 y 90 canales) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no aplica en el sentido de LLM; una unidad codifica 80 ms (1.280 muestras) y el decodificador tiene lookahead y retiene los ultimos frames |
| Tipos de cuantizacion | no disponible; pesos entregados como redes LiteRT/TFLite (precision interna no especificada) |
| Idiomas soportados | no disponible (audio, no texto; senal de 16 kHz, mono) |
| Licencia | "corresponding-space-only" (otorgada solo para usar el decoder desde el Space correspondiente, `Ambiq/ces27-station4-replay`) |
| Formato de pesos | TFLite/LiteRT (`.tflite`), mas modulo WASM y tablas `.cklf` |

## Arquitectura y entrenamiento

El decoder transforma una secuencia de unidades codificadas en muestras PCM de 16 bits a 16 kHz, mono. Una unidad representa 80 ms (1.280 muestras) y la longitud en bytes de cada unidad no se indica en el flujo: la determina el transporte. El decodificador mantiene un lookahead (mira hacia delante) y la sintesis retiene sus ultimos frames, por lo que la salida va por detras de la entrada.

Se ofrecen tres puntos de operacion: 30, 50 y 90 canales. Mas canales implican mas bits por unidad; el receptor debe conocer el punto de operacion del flujo. La fase de la senal no se codifica: el decoder la estima, de modo que la forma de onda difiere de la original aunque el espectro la sigue. Una unidad perdida se entrega al decodificador como `null`, lo que preserva la temporizacion.

La decodificacion de entropia y la sintesis se implementan en WebAssembly (31.323 bytes), mientras que la red se ejecuta con LiteRT.js en el procesador. El archivo WASM incluye partes de la libc de Emscripten (musl) bajo licencia MIT. No se dispone de informacion sobre datos de entrenamiento, numero de tokens o tecnicas de ajuste (RLHF/DPO no aplica a un decoder de audio).

## Capacidades

- Decodificacion de audio neuronal a PCM de 16 bits, 16 kHz, mono.
- Tres puntos de operacion (30, 50 y 90 canales) para ajustar tasa de bits frente a calidad.
- Manejo de unidades perdidas mediante `null`, preservando la sincronizacion temporal.
- Ejecucion en navegador mediante LiteRT.js (GPU/CPU del cliente) y WebAssembly (entropia y sintesis).
- Estimacion de fase, lo que permite reconstruir la senal sin transmitir informacion de fase.
- Ejecucion independiente del codificador (solo requiere el flujo codificado y conocer el punto de operacion).
- No es un modelo de lenguaje: no realiza generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reproduccion de audio en paginas web: integrar el decoder con `web/heliacodec_audio.js` y LiteRT.js para decodificar un flujo codificado en el cliente, sin transcodificar en servidor.
- Audio comprimido en dispositivos de bajo consumo: al ser una red de ~68-70 MB por variante y con el componente critico en WASM, encaja en clientes con recursos limitados.
- Telemetria y sonido ambiental a 16 kHz: el codec esta pensado para "sonidos cotidianos" en un canal, util en deteccion y clasificacion de eventos acusticos en el borde.
- Streaming con tolerancia a perdidas: el uso de `null` para unidades perdidas permite continuar la reproduccion manteniendo el tiempo aunque se descarten paquetes.
- Aplicaciones de grabacion/transmision de voz y sonido de baja tasa: los puntos de 30/50/90 canales permiten escoger el compromiso entre bits y fidelidad espectral.
- Pruebas de integracion y verificacion: el repositorio incluye `test/units.json` y `test/expected.wav`, con comparacion por SNR minima (`min_snr_db`) en lugar de comparacion bit a bit.
- Prototipos de evaluacion de codecs neuronales: el ejemplo `web/example.html` sirve de base para validar el decodificador en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento objetivo es el test incluido: el flujo sintetico `test/units.json` (tonos deslizantes y ruido, codificado a 30 canales) se compara con `test/expected.wav` mediante una SNR minima (`min_snr_db`), ya que el redondeo difiere entre procesadores y la estimacion de fase lo amplifica.

## Requisitos de hardware

- VRAM/tamano por variante: ~68,4 MB (30 canales), ~68,9 MB (50 canales) y ~69,9 MB (90 canales) en `.tflite`; el repositorio completo ocupa ~0,2 GB.
- Ejecucion en consumer: el diseno apunta a ejecucion en cliente (navegador) con LiteRT.js, por lo que no requiere GPUs de datacenter; el modulo WASM ocupa 31.323 bytes.
- GPUs recomendadas: no disponible; no se especifican modelos de GPU concretos.
- Despliegue: LiteRT.js en navegador (`@litertjs/core`) junto con WebAssembly; el repositorio no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplica a un decoder de audio).
- Latencia y throughput: no disponible; la model card solo indica que la salida va retrasada respecto a la entrada por el lookahead y la retencion de frames.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos de operacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heliaCODEC-audio (decoder only) | Codec neuronal de audio 16 kHz mono | 30 / 50 / 90 canales | ~68-70 MB por variante | corresponding-space-only | Repo HF + Space |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: no se otorga licencia fuera del uso del decoder desde el Space correspondiente (`Ambiq/ces27-station4-replay`); el uso comercial fuera de ese contexto no esta permitido segun la model card.
- Solo se distribuye el decoder: no hay codificador, por lo que no se puede generar el flujo a partir de audio original con este repositorio.
- La fase no se codifica y se estima; la forma de onda reconstruida difiere de la original aunque el espectro la siga.
- Salida con retardo: el lookahead y la retencion de frames impiden una reproduccion estrictamente en tiempo real sin compensar la latencia.
- El receptor debe conocer el punto de operacion (30, 50 o 90 canales) del flujo; no se deduce del propio flujo.
- La longitud en bytes de cada unidad no viene indicada en el flujo y depende del transporte.
- Diferiencias de redondeo entre procesadores, amplificadas por la estimacion de fase, obligan a comparar por SNR y no bit a bit.
- No hay informacion sobre sesgos, alucinacion (no aplica a un decoder), idiomas ni datos de entrenamiento.
- El archivo WASM incluye componentes de Emscripten/musl (MIT); LiteRT.js no se incluye en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambiq/heliaCODEC-audio-decoder-only
- Space correspondiente: https://ambiq-ces27-station4-replay.static.hf.space/
- LiteRT.js (npm): https://www.npmjs.com/package/@litertjs/core
- Emscripten: https://emscripten.org
