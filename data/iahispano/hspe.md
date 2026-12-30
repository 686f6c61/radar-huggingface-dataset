# IAHispano/HSPE

## Resumen

HSPE (Harmonic-Spectral Pitch Estimation) es un estimador neuronal de frecuencia fundamental (F0) y confianza de sonoridad, desarrollado por IAHispano y publicado en Hugging Face bajo el identificador `IAHispano/HSPE`. Se distribuye en formato ONNX para ejecución con ONNX Runtime, con variantes offline (no causal) y causal con estado, y está orientado a audio de voz, canto y música a una tasa de análisis de 100 Hz (hop = 160 muestras a 16 kHz, equivalente a 10 ms).

El modelo cubre seis octavas completas (32,7–2134 Hz, C1–C7+) y su versión actual, v2.0.0, introduce una simplificación ablacionada (eliminación de FiLM temporal, sustitución de `Resize` bilineal por PixelShuffle 1D aprendido, entradas dBFS en bruto y eliminación de heurísticas espectrales de sonoridad) junto con invarianza de ganancia sobre un barrido de -40 dB. La variante offline reduce el retardo de chirp por debajo del milisegundo (0,96 ms en la banda media) sin coste de inferencia adicional, y la variante Fast mantiene coherencia exacta entre streaming y procesamiento por lotes.

Es relevante ahora porque ofrece una alternativa ligera (122.395–1.115.227 parámetros, 0,96–6,58 MB en ONNX) que se ejecuta a 62–277 veces el tiempo real en un solo núcleo de CPU, lo que permite extracción de F0 en dispositivos sin GPU y en pipelines de audio en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimacion de pitch (offline: `tcn_bigru` no causal; Fast: causal con estado y 40 ms de lookahead) |
| Parametros totales | Offline v2.0.0: 1.115.227; Fast v2.0.0: 122.395; Offline v1.1.0: 585.955; Fast v1.1.0: 122.787 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje; ventana de analisis de 10 ms por frame (hop 160 a 16 kHz) y memoria causal de 1,28 s en la variante Fast (`stream_left_frames = 151`) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX con fusión `Pad→Conv` y 9/9 operaciones fusionadas en Fast) |
| Idiomas soportados | No disponible (modelo acustico independiente del idioma) |
| Licencia | `research-weights-mit-code` (pesos bajo terminos de investigacion y evaluacion no comercial; codigo MIT) |
| Formato de pesos | ONNX (ejecucion con `onnxruntime`); se menciona PyTorch como tag de entrenamiento |

## Arquitectura y entrenamiento

La variante offline emplea una arquitectura `tcn_bigru` no causal, mientras que la variante Fast es estrictamente causal con un lookahead de 40 ms, fusión `Pad→Conv` en 9 de 9 casos y estado recursivo que expone `history` como inicializador sobrescribible (`[1, committed, 64]`) y `states` como salida (`[1, frames, 64]`). En v2.0.0 se eliminaron el FiLM temporal y el `Resize` bilineal, sustituido por un PixelShuffle 1D aprendido con factor 4x, se usaron entradas dBFS en bruto y se suprimieron seis heurísticas espectrales de sonoridad; el umbral `SILENCE_PEAK` bajó de `1e-3` a `1e-5`.

El entrenamiento de v2.0.0 incluye regularización KL de simetría temporal sobre audio limpio (inversión temporal, `λ_sym = 0.50`, entrenado desde cero), que reduce el retardo de chirp a 0,60 ms en 33–109 Hz, 0,96 ms en 109–361 Hz y 0,51 ms en 361–1200 Hz sin coste de inferencia, manteniendo `room = 0.8671` y `scene+room+mic = 0.6984`. La v1.1.0 añadió ajuste fino con modulación periodo-2/3 bloqueada en fase para robustez de rugosidad subarmónica. No se indica el volumen de tokens ni la composición del dataset de entrenamiento, aunque se mencionan corpora de `pitch-benchmark` v2.1 (APLAWD, AVID, Bach10Synth, FDA, KEELE, OSFGlottis, SVD, SpeechSynth, URMP, Vocadito) para evaluación.

## Capacidades

- Estimacion de F0 (frecuencia fundamental) a 100 Hz de resolucion temporal (10 ms por frame) en un rango de 32,7–2134 Hz (C1–C7+).
- Estimacion de confianza de sonoridad por frame.
- Procesamiento offline no causal de audio limpio, con reverberacion, ruido de escena y microfono (matriz degradada 2^3).
- Streaming causal con estado en la variante Fast, con coherencia entre streaming y procesamiento por lotes (0 desacuerdos de sonoridad en 39.312 frames).
- Robustez a nivel de ganancia: deriva menor de 0,011 cents y 0,0001 de confianza en offline y menor de 0,015 cents y 0,0009 de confianza en Fast sobre un barrido de -40 dB.
- Aplicable a voz hablada, canto (incluido `vocal_fry` y `lip_trill` en VocalSet) y musica.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Extraccion de F0 en tiempo real en dispositivos sin GPU: la variante Fast ejecuta a 277,2x tiempo real en un solo nucleo de CPU (Ryzen 5 5600), con 5,46 ms p95 por chunk de 10 ms, lo que permite integrarla en aplicaciones de escritorio o moviles para seguimiento de tono.
- Analisis de canto y afinacion: la cobertura de 32,7–2134 Hz y el bajo retardo de chirp (0,51–0,96 ms) permiten medir desviaciones de tono en tiempo real y detectar `vocal_fry` o `lip_trill` en evaluacion de interpretacion.
- Transcripcion melodica y anotacion de audio: el modelo puede generar contornos de F0 frame a frame sobre grabaciones de musica y voz para construir etiquetas de entrenamiento de modelos de transcripcion.
- Procesamiento por lotes de corpus de audio: la variante offline a 62x tiempo real permite anotar grandes conjuntos de grabaciones con reverberacion y ruido de microfono, con deriva de confianza muy baja ante cambios de nivel.
- Sistemas de correccion de tono en produccion musical: la estimacion a 100 Hz y el lookahead de 40 ms de la variante causal encajan en cadenas de efectos en tiempo real con baja latencia.
- Monitorizacion de calidad de voz en telefonia o VoIP: ante variaciones de -40 dB el modelo mantiene la estimacion estable, lo que sirve para detectar perdida de sonoridad o artefactos en flujos comprimidos.
- Alineacion y sincronizacion de audio: el retardo sub-milisegundo de la variante offline facilita la alineacion temporal precisa de pistas vocales e instrumentales.

## Benchmarks y rendimiento

Resultados reportados por el autor en `pitch-benchmark` v2.1 (10 corpora, matriz degradada 2^3):

| Modelo | Parametros | Pitch F1 (v2.1) | Clean F1 | MIR-1K F1 | Chirp Lag | Velocidad 1 nucleo CPU |
|---|---:|---:|---:|---:|---:|---:|
| HSPE V2 offline (`v2.0.0/hspe_offline.onnx`) | 1.115.227 | 0,8295 | 0,9506 | 0,9234 | 0,96 ms | 62,0 ± 0,7x RT |
| HSPE-Fast V2 (`v2.0.0/hspe_fast.onnx`) | 122.395 | 0,8177 | 0,9502 | 0,8929 | 9,02 ms | 277,2 ± 0,5x RT |
| HSPE v1.1.0 offline | 585.955 | 0,8247 | — | 0,9144 | 2,00 ms | 65,4x RT |
| HSPE-Fast v1.1.0 | 122.787 | 0,8116 | — | 0,8775 | 9,31 ms | 268,0x RT (264,9x retest con estado) |

Otros datos de robustez: en v2.0.0, las caidas simuladas de f0/3 en notas agudas quedan por debajo del 1% (0,82% offline, 0,59% fast); `scene+room+mic = 0.6984` y `room = 0.8671`; en la variante Fast, `vocal_fry` de VocalSet mejora +0,41 pp (0,9666 frente a 0,9625). No se han publicado comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: la variante Fast se ejecuta a 277,2x tiempo real y la offline a 62,0x tiempo real en un solo nucleo de AMD Ryzen 5 5600; no requiere GPU.
- Memoria: el artefacto ONNX pesa 6,58 MB (offline) y 0,96 MB (Fast), por lo que cabe en cualquier dispositivo con unos pocos MB de RAM libre.
- GPU recomendadas: no disponibles; al estar optimizado para CPU con ONNX Runtime, el uso de GPU solo aportaria aceleracion marginal no documentada.
- GPU de consumo: cabe en cualquier GPU e incluso en entornos sin GPU; no se reportan requisitos de VRAM.
- Opciones de despliegue: ONNX Runtime (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,46 ms p95 por chunk de 10 ms en streaming Fast; latencias de 2,63 ms mediana y 2,68 ms p95 por chunk en v1.1.0; coherencia maxima de confianza entre streaming y lote de 1,43x10^-6 en v2.0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Pitch F1 (v2.1) | MIR-1K F1 | Licencia | Velocidad 1 nucleo CPU |
|---|---:|---|---:|---:|---|---:|
| HSPE V2 offline (`v2.0.0/hspe_offline.onnx`) | 1.115.227 | ONNX | 0,8295 | 0,9234 | research-weights-mit-code | 62,0x RT |
| HSPE-Fast V2 (`v2.0.0/hspe_fast.onnx`) | 122.395 | ONNX | 0,8177 | 0,8929 | research-weights-mit-code | 277,2x RT |
| HSPE v1.1.0 offline | 585.955 | ONNX | 0,8247 | 0,9144 | research-weights-mit-code | 65,4x RT |
| HSPE-Fast v1.1.0 | 122.787 | ONNX | 0,8116 | 0,8775 | research-weights-mit-code | 268,0x RT |

No se dispone de datos de modelos comparables externos en la informacion proporcionada; la comparativa se limita a las versiones del propio HSPE.

## Limitaciones y advertencias

- Licencia `research-weights-mit-code`: los pesos estan restringidos a investigacion y evaluacion no comercial; el uso comercial requiere revisar los terminos del autor.
- Regresiones de calidad en v2.0.0 respecto a v1.1.0: `vocal_fry` offline (0,9655) y `lip_trill` (0,9565) quedan ligeramente por debajo de v1.1.0 (0,9709 / 0,9642).
- En registro bajo a -18 dB, las caidas de periodo 2 aumentan frente a v1.1.0 sin gate (17,11% / 16,99% frente a 0,21% / 2,66%), por lo que el detector de subarmonicos puede ser menos fiable en notas graves con ruido elevado.
- El modelo no genera texto ni soporta conversacion, tool calling o agentes; su unica funcion es estimacion de F0 y confianza de sonoridad.
- No se documentan los idiomas de entrenamiento ni sesgos; el rendimiento en idiomas o repertorios no representados en los corpora de evaluacion no esta garantizado.
- El procesamiento offline es no causal y no apto para streaming en tiempo real; para despliegues en directo debe usarse la variante Fast.
- Los consumidores de ONNX Runtime en modo lote deben solicitar explicitamente las salidas `["pitch", "confidence"]` por nombre.
- No se publican datos tecnicos de cuantizacion ni de rendimiento en GPU; las cifras de velocidad corresponden a un solo nucleo CPU concreto (Ryzen 5 5600).

## Enlaces

- Hugging Face: https://huggingface.co/IAHispano/HSPE
- Directorio v2.0.0: https://huggingface.co/IAHispano/HSPE/tree/main/v2.0.0
- Directorio v1.1.0: https://huggingface.co/IAHispano/HSPE/tree/main/v1.1.0
- Documentacion del paper v2.0.0: https://huggingface.co/IAHispano/HSPE/blob/main/v2.0.0/README.md
- Documentacion del paper v1.1.0: https://huggingface.co/IAHispano/HSPE/blob/main/v1.1.0/README.md
- Paper tecnico: https://huggingface.co/IAHispano/HSPE/blob/main/hspe_paper.pdf
