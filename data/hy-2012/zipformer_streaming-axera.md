# HY-2012/zipformer_streaming.axera

## Resumen

Zipformer-Streaming.AXERA es un paquete de inferencia cuantizada para el chip AX650N de AXERA, construido a partir de un modelo Zipformer de reconocimiento automatico del habla (ASR) en streaming, bilingue chino-ingles. Lo publica el usuario HY-2012 y deriva del checkpoint original de pfluo (`k2fsa-zipformer-chinese-english-mixed`), entrenado con la receta `pruned_transducer_stateless7_streaming` del framework icefall. El modelo resuelve el problema de ejecutar ASR de baja latencia en hardware de borde (edge) sin GPU, mediante la conversion de los pesos a grafos estaticos `.axmodel` y su cuantizacion con Pulsar2.

La relevancia del paquete es practica: no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que demuestra que un Zipformer streaming puede correr en la NPU del AX650N con un factor de tiempo real (RTF) de aproximadamente 0,11 en C++ y con una degradacion de precision de tan solo 0,735 % en tokens frente a la referencia FP32. Incluye runtime en Python y C++ precompilado para aarch64, scripts de un solo comando y calibracion real de los estados de streaming.

El modelo usa una arquitectura transducer (encoder-decoder-joiner) con atencion por chunks de 320 ms, 35 estados recurrentes por chunk y decodificacion greedy. El repositorio pesa 0,2 GB y esta bajo licencia Apache-2.0 para el codigo de inferencia, mientras que los pesos heredan la licencia del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer streaming (transducer: encoder + decoder + joiner), receta `pruned_transducer_stateless7_streaming` de icefall |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunk de 32 frames (320 ms); encoder con T=39 frames y 7 frames de contexto izquierdo; left context por stage 64/32/16/8/32 |
| Tipos de cuantizacion | U16 activaciones + S8 pesos (encoder y joiner); decoder en FP32; proyecciones key/value de atencion en FP32 |
| Idiomas soportados | chino e ingles (mezcla bilingue, `zh`/`en`) |
| Licencia | Apache-2.0 (codigo de inferencia); pesos sujetos a la licencia del upstream pfluo/icefall |
| Formato de pesos | `.axmodel` (grafo compilado para NPU AX650N); ONNX intermedio en el proceso de conversion |

## Arquitectura y entrenamiento

El modelo es un Zipformer streaming con estructura de transducer. El encoder procesa ventanas de 39 frames (80 dimensiones de fbank) y devuelve 8 frames de salida de 512 dimensiones, manteniendo 35 estados recurrentes (`cached_len`, `avg`, `key`, `val`, `val2`, `conv1`, `conv2`) distribuidos en 5 stages con recuentos de capas 2, 4, 3, 2 y 4. El decoder consume los dos ultimos tokens (`y [1,2] int32`) y produce un vector de 512; el joiner combina encoder y decoder y emite logits sobre un vocabulario de 6254 tokens, con blank=0 y context=2.

El entrenamiento original corresponde al checkpoint de pfluo, no incluido ni documentado en esta ficha mas alla de la referencia. La innovacion tecnica del paquete es el pipeline de conversion: exportacion a ONNX estatico (chunk 32 / T 39), verificacion de coseno por particion contra el jit de pfluo (coseno 1,0), calibracion con estados de streaming reales y cuantizacion U16 con Pulsar2. Se ofrece tambien una variante compilada para un solo nucleo NPU (`models_npu1/`) pensada para coexistir con otros modelos en el mismo chip.

## Capacidades

- Reconocimiento automatico del habla en streaming bilingue chino-ingles, con mezcla de idiomas dentro de una misma frase (code-switching).
- Decodificacion incremental por chunks de 320 ms con relleno de estado entre chunks, apta para dictado y transcripcion continua.
- Inferencia en NPU AX650N en dos modos: tres nucleos (por defecto) y un nucleo (`models_npu1/`).
- Runtime en Python (`streaming_asr.py`, con `axengine` y `kaldi-native-fbank`) y binario C++ precompilado para aarch64.
- Soporte de entrada WAV de 16 kHz mono 16-bit PCM y de caracteristicas fbank precalculadas en `.npy [T,80]`.
- No incluye deteccion de actividad de voz (VAD) ni captura de microfono en tiempo real; el demo es de inferencia a nivel de fichero.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion bilingue en dispositivos de borde: el modelo corre en la NPU del AX650N con RTF de 0,11, por lo que puede transcribir audio en tiempo real sin GPU ni conexion a la nube, util para grabadoras o terminales de dictado.
- Subtitulado en directo de reuniones con mezcla chino-ingles: la ventana de 320 ms y el soporte de code-switching permiten generar subtitulos incrementales en entornos donde los hablantes alternan idiomas.
- Asistentes de voz embebidos: la variante `models_npu1/` deja dos nucleos NPU libres para otros modelos (por ejemplo, TTS o wake-word), lo que facilita integrar ASR junto a otras etapas del pipeline en el mismo SoC.
- Control por voz en electrodomesticos o equipos industriales: el bajo consumo y la ejecucion local evitan enviar audio a servidores, lo que simplifica el cumplimiento de privacidad.
- Post-procesado de reuniones y notas de voz: el binario C++ procesa directorios completos de WAV (`--audio-dir`), adecuado para lotes de transcripcion en un dispositivo empotrado.
- Prototipado e investigacion en ASR de borde: el paquete incluye el pipeline de conversion (ONNX, calibracion, Pulsar2) y los informes de precision y rendimiento, lo que sirve de base para portar otros modelos Zipformer al AX650N.
- Evaluacion de cuantizacion U16 en NPU: los informes de coseno por tensor y de error de token permiten estudiar el impacto de la cuantizacion en un transducer real.

## Benchmarks y rendimiento

Precision en AX650N frente a ONNX FP32 (comparacion de secuencias de tokens, sin anotacion humana):

| Test set | Error de token | Detalle |
|---|---|---|
| 20 WAV del dominio | 0,735 % (2/272) | 2 ficheros con 1 token de diferencia cada uno |
| 8 WAV de prueba publicos | 2,27 % (6/264) | 4 tokens al final de 3.wav; 1 token en 46.wav y en 8k |

Coseno por tensor:

| Tensor | Coseno |
|---|---|
| encoder_out (nuevos estados) | 0,9992 |
| encoder_out (state carry) | 0,946 |
| decoder_out | 0,99998 |
| joiner logit | 0,999999 |

Velocidad en AX650N (C++):

| Metrica | Valor |
|---|---|
| RTF (incluye fbank) | 0,103 – 0,121 (media 0,114 en 6 ficheros) |
| Carga del modelo | ~0,7 s |
| Extremo a extremo (audio de 10 s) | ~1,0 s |
| Python (audio de 10,35 s) | ~0,87 s (RTF ≈ 0,084) |
| NPU1 C++ (0.wav) | RTF 0,108 |
| NPU1 Python (sin fbank) | RTF 0,078 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech o AISHELL) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC AXERA AX650N con NPU; el binario C++ es aarch64 y requiere `LD_LIBRARY_PATH=/soc/lib`.
- VRAM: no aplica; el modelo ocupa unos 97 MB en disco (encoder 80 MB, decoder 14 MB, joiner 3,3 MB) y reside en la NPU y memoria del SoC.
- GPU: no se requiere GPU; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en hardware de borde, no en GPU de consumo convencional por tratarse de un formato `.axmodel` propietario.
- Despliegue: runtime `axengine` (Python) o binario C++ incluido; scripts `run_ax650.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: RTF 0,103–0,121 en C++ y ~0,084 en Python; carga del modelo ~0,7 s; extremo a extremo ~1,0 s para 10 s de audio.
- AX630C no verificado; el codigo C++ puede recompilarse para AX620E desde el repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zipformer-Streaming.AXERA (este) | Zipformer transducer cuantizado para NPU AX650N | zh, en | chunk 320 ms, T=39 | Apache-2.0 (codigo); pesos segun upstream | Hugging Face, 11 descargas |
| pfluo/k2fsa-zipformer-chinese-english-mixed | Zipformer transducer original (PyTorch/ONNX) | zh, en | streaming, receta icefall | segun upstream | Hugging Face |
| sherpa-onnx zipformer bilingual (2023-02-20) | Zipformer exportado a ONNX para sherpa-onnx | zh, en | streaming | Apache-2.0 (tipicamente) | GitHub / Hugging Face |

La comparativa con modelos de la misma categoria en otros formatos (por ejemplo, Whisper small/medium o Parakeet) no esta disponible en la informacion proporcionada; ademas, esos modelos no son directamente equiparables porque este paquete esta atado al hardware AX650N.

## Limitaciones y advertencias

- Solo decodificacion greedy con `context_size=2` y chunk fijo de 32 frames (320 ms); no se documentan otros modos.
- El demo es de inferencia a nivel de fichero; no incluye VAD ni captura de microfono en tiempo real.
- El binario C++ solo acepta WAV de 16 kHz mono 16-bit PCM; rechaza directamente 8 kHz y exige remuestreo previo.
- AX630C no esta verificado; el soporte en otros SoC AXERA requiere recompilacion.
- No hay conjunto de prueba con anotacion humana: las cifras de precision comparan contra una referencia FP32 asumida, no contra transcripciones ground truth.
- El estado `state carry` del encoder presenta un coseno de 0,946, el punto de mayor divergencia de la cuantizacion; puede acumular error en audios largos.
- Riesgo de alucinacion y errores en segmentos ruidosos o con acentos no representados en el entrenamiento original; no se documentan sesgos especificos.
- La licencia Apache-2.0 cubre el codigo de inferencia; los pesos heredan la licencia del upstream pfluo/icefall y deben revisarse antes de uso comercial.
- El modelo tiene muy poca traccion (11 descargas, 0 likes) y no se ha validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/zipformer_streaming.axera
- GitHub del paquete: https://github.com/ZY-2012/zipformer_streaming.axera
- Modelo upstream: https://huggingface.co/pfluo/k2fsa-zipformer-chinese-english-mixed
- icefall: https://github.com/k2-fsa/icefall
- Pulsar2: https://huggingface.co/AXERA-TECH/Pulsar2
- Runtime pyaxengine: https://github.com/AXERA-TECH/pyaxengine
- BSP AX650N: https://github.com/AXERA-TECH/ax650n_bsp_sdk
- kaldi-native-fbank: https://github.com/csukuangfj/kaldi-native-fbank
