# ivansouza/Zepequeno-TTS-ptBR

## Resumen

Zepequeno-TTS-ptBR es un modelo de sintesis de voz (text-to-speech) en portugues de Brasil, ajustado finamente por ivansouza a partir de KingNish/Chotu-TTS-v0.3, un TTS ultraligero de aproximadamente 1,7 millones de parametros. Su objetivo es ofrecer streaming de audio a 24 kHz en tiempo real con un pie de modelo inferior a 1 MB en su cuantizacion INT8 Min, apto para ejecucion en CPU, en navegadores moviles y de escritorio mediante WebAssembly y en dispositivos edge sin conexion.

El modelo incluye dos voces pt-BR (pf_dora, femenina, y pm_alex, masculina), pesos exportados en ONNX con opset 17 y un filtro causal de ecualizacion (`post_eq.py`) que corrige el exceso de energia en la banda 0-250 Hz propio de un vocoder tan reducido. El repositorio publica tres cuantizaciones (FP32, INT8 e INT8 Min) con medidas de TTFA y factor de tiempo real sobre una frase de prueba de ~4,5 s.

Su relevancia actual radica en demostrar que un TTS neuronal en portugues de Brasil puede caber en menos de un megabyte y funcionar en modo 100 % offline en el navegador, un perfil muy poco comun frente a modelos Kokoro (82M) o VITS de decenas de millones de parametros que requieren servidor o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS de Chotu-TTS v0.3 (encoder de duracion, decoder acustico + voice_table y predictor/vocoder end-to-end); no se detalla el tipo exacto de bloque en la documentacion disponible (no disponible) |
| Parametros totales | ~1,7 millones (~1.7M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (3,52 MiB / 3,69 MB), INT8 (1,19 MiB / 1,25 MB), INT8 Min (969 KiB / 0,99 MB); exportacion ONNX opset 17 |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ai.onnx` estandar) |
| Frecuencia de muestreo | 24 kHz |
| Voces | 2 (`pf_dora` femenina, `pm_alex` masculina) |
| Dependencia G2P | eSpeak-NG con mapeo de fonemas Misaki y normalizador de prestamos ingleses |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Chotu-TTS v0.3 (~1,7M parametros) y se entreno con la receta oficial de tres etapas del repositorio `KingNish24/chotu-tts` sobre una GPU NVIDIA L4. El dataset de entrenamiento fue de 2.878 frases diversas en portugues de Brasil, sintetizadas al 100 % con `hexgrad/Kokoro-82M` (Apache 2.0) para las dos voces y normalizadas a -20,0 dBFS RMS.

Los pasos fueron: etapa 1 (4.000 iteraciones en bf16) para duracion y encoder, con Pearson r ≈ 0,91 en duracion sobre el conjunto de validacion; etapa 2 (10.000 iteraciones en bf16) para el decoder acustico y la `voice_table`, descongelando esta ultima para adaptar los embeddings de hablante al timbre pt-BR; y etapa 3 (3.500 iteraciones) end-to-end con perdidas perceptuales diferenciables (WSS = 1,5, UTMOS = 1,5), perdida espectral multi-resolucion Linear + Log-STFT y una penalizacion de modulacion de trama a 80 Hz (`HopModulationLoss`). El mejor checkpoint se exporto en el paso 1.500, con UTMOS 3,00 en validacion y correlacion de 0,794 entre la forma de onda en streaming y la generacion completa.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion mas notable es la compactacion extrema del vocoder y la exportacion a un unico grafo ONNX compatible con ONNX Runtime CPU y ONNX Runtime Web WASM.

## Capacidades

- Sintesis de voz en portugues de Brasil a 24 kHz con dos voces (pf_dora, pm_alex).
- Generacion en streaming con TTFA medido entre 4,9 ms y 42,1 ms segun variante y entorno.
- Ejecucion en CPU y en navegadores (WebAssembly) con modelos por debajo de 1,25 MB en INT8.
- Modo 100 % offline en el navegador mediante ONNX Runtime Web + eSpeak-NG WASM.
- Normalizacion de prestamos ingleses (offline, streaming, megabytes, etc.) antes de la conversion grafema-fonema.
- Filtro causal de ecualizacion de 4 biquads (`post_eq.py`) compatible con streaming, con presets `natural` y `nitido`.
- No soporta tool calling, agentes, vision, audio bidireccional ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz embebidos en navegadores: el modelo corre integramente en el cliente via ONNX Runtime Web, por lo que un asistente web puede hablar sin enviar texto a un servidor TTS.
- Lectura por voz en aplicaciones moviles y web progresivas en portugues de Brasil: el peso INT8 Min (0,99 MB) cabe en el presupuesto de una first load y permite descarga rapida.
- Sistemas de accesibilidad offline: lectura de notificaciones, mensajes o articulos en terminales sin red usando el modo de avion (la demo del autor funciona sin conexion).
- Automatizacion de voz en dispositivos edge (Raspberry Pi, mini-PC, televisores): el throughput de 105-117x RT en CPU permite sostener streams sin GPU dedicada.
- Generacion de respuestas de voz en chatbots de atencion al cliente con GPU barata o CPU: TTFA de 5 ms en servidor con i7-13700T a 2 hilos.
- Prototipado rapido de interfaces conversacionales en pt-BR: el pipeline de inferencia es un script Python con dependencias pequenas (onnxruntime, numpy, scipy, misaki, phonemizer, espeakng-loader).
- Locucion sintetica de avisos breves en aplicaciones de transporte o comercio: el modelo genera audio con voces concretas (femenina y masculina) sin infraestructura dedicada.
- Evaluacion de TTS de bajo coste en investigacion sobre modelos compactos: el repo ofrece tres cuantizaciones y mediciones de RT para reproducir experimentos.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de rendimiento y calidad interna del autor, no comparativas contra modelos de terceros:

| Variante | Tamano | Navegador WASM (1 hilo SIMD) | Servidor CPU (i7-13700T, 2 hilos) |
|---|---:|---|---|
| FP32 | 3,52 MiB (3,69 MB) | TTFA 42,1 ms · 30,2x RT | TTFA 8,6 ms · 105,6x RT |
| INT8 | 1,19 MiB (1,25 MB) | TTFA 12,8 ms · 45,9x RT | TTFA 5,3 ms · 117,1x RT |
| INT8 Min | 969 KiB (0,99 MB) | TTFA 9,3 ms · 48,4x RT | TTFA 4,9 ms · 108,0x RT |

Prueba: frase pt-BR nasal de ~4,5 s ("Amanhã à tarde, João e Conceição vão caminhar na praia antes das cinco horas.") con voz `pf_dora` a 24 kHz. Calidad: UTMOS 3,00 en validacion y correlacion streaming vs completo de 0,794. Pearson r ≈ 0,91 en prediccion de duracion. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmark TTS extrinsico (no disponible).

## Requisitos de hardware

- VRAM estimada: 0 MB; el modelo esta disenado para ejecucion en CPU. En memoria, la variante INT8 Min ocupa menos de 1,3 MB de pesos y el grafo ONNX completo cabe en decenas de megabytes con overhead de runtime.
- GPU recomendadas: no requerida. Cualquier CPU de escritorio o portatil de ultima generacion; el autor midio en un Intel i7-13700T.
- Cabe en consumer GPU y en placas integradas: si, por su tamano (<4 MB en FP32) es viable en cualquier GPU, pero el caso de uso principal es CPU y WebAssembly.
- Opciones de despliegue: ONNX Runtime CPU, ONNX Runtime Web (WASM), scripts Python del repositorio (`infer_ptbr.py`). No se menciona compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI (no aplicables al ser un TTS ONNX).
- Latencia y throughput estimados: TTFA 4,9-42,1 ms y 30,2x-117,1x RT segun variante y entorno, en la frase de prueba del autor.
- Datos adicionales sobre memoria GPU, latencia en otros idiomas o throughput en otros procesadores: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / voz | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zepequeno-TTS-ptBR | ~1,7M | 2 voces pt-BR, 24 kHz, streaming | UTMOS 3,00 en validacion; hasta 117,1x RT en CPU | Apache 2.0 | Hugging Face y demo Space |
| Chotu-TTS v0.3 (base) | ~1,7M | multicapa, sin pt-BR especifico | no disponible | Apache 2.0 | Hugging Face |
| Kokoro-82M | 82M | ~54 voces, multiples idiomas (incluye pt-BR) | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros TTS neuronales de 80M-500M | 80M-500M | voces y calidades superiores | no disponible en la informacion | variable | varios |

La comparativa cuantitativa directa con Kokoro-82M o modelos equivalentes no esta publicada; el propio autor advierte que el diseno busca huella minima y TTFA instantaneo, no competitividad en expresividad frente a modelos de 80M-500M.

## Limitaciones y advertencias

- Capacidad muy limitada (~1,7M parametros): el autor indica explicitamente que no esta pensado para rivalizar con TTS de 80M-500M en expresividad de estudio.
- Solo dos voces (pf_dora, pm_alex) y unicamente portugues de Brasil; no se documenta soporte para portugues europeo ni otros idiomas.
- Audio sintetico: el dataset de entrenamiento fue generado 100 % con Kokoro-82M, de modo que los sesgos acusticos del profesor se heredan.
- Exceso de energia en 0-250 Hz en el audio crudo; requiere aplicar `post_eq.py` (presets `natural` o `nitido`) para acercarse a la referencia Kokoro.
- La pronunciacion depende de eSpeak-NG, que es GPL-3.0 y no se distribuye con el repo; hay que instalarlo por separado. Esto introduce una obligacion de licencia adicional para el usuario.
- El normalizador de prestamos ingleses es pequeno y esta pensado para casos concretos; no se garantiza pronunciacion correcta de terminos extranjeros fuera de ese conjunto.
- Las mediciones de calidad (UTMOS 3,00) y latencia corresponden a una unica frase de prueba del autor; no hay evaluacion sistematica publicada.
- Riesgo de alucinacion o artefactos de vocoder en frases muy largas o con caracteres no cubiertos por el G2P: no documentado, pero plausible por el tamano del modelo.
- Licencia Apache 2.0 del repositorio, pero la dependencia eSpeak-NG es GPL-3.0 y afecta a la redistribucion del pipeline completo.
- El modelo se creo y actualizo en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; falta validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ivansouza/Zepequeno-TTS-ptBR
- Demo Space offline: https://huggingface.co/spaces/ivansouza/Zepequeno-TTS-ptBR-Demo
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Receta de entrenamiento: https://github.com/KingNish24/chotu-tts
- Profesor sintetico: https://huggingface.co/hexgrad/Kokoro-82M
- Dependencia G2P: https://github.com/espeak-ng/espeak-ng
