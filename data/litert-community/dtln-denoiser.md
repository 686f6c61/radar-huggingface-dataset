# litert-community/dtln-denoiser

## Resumen

DTLN Denoiser es una conversión a LiteRT (`.tflite`) del modelo Dual-Signal Transformation LSTM Network (DTLN), publicado originalmente por Nils L. Westhausen y Bernd T. Meyer (INTERSPEECH 2020) y disponible como pesos abiertos en `breizhn/DTLN`. El modelo resuelve la supresión de ruido de voz en tiempo real a 16 kHz en un único grafo de streaming autocontenido. La aportación de esta conversión de `litert-community` es fusionar las dos subredes originales (máscara espectral y filtrado en dominio temporal) junto con los estados recurrentes persistentes y el frontend/backend de audio (`SignalFramer`, `SignalRfft`, `SignalIrfft`, `SignalOverlapAdd`) en un solo `.tflite`.

Arquitectónicamente es una red LSTM dual de dos etapas con transformada de señal integrada, pensada para ejecución on-device en microcontroladores y dispositivos móviles mediante LiteRT o TensorFlow Lite Micro (TFLM). El modelo procesa tramas de 512 muestras (32 ms) con un hop de 128 muestras (8 ms, 75 % de solapamiento) y ventana rectangular, ofreciendo una salida PCM desruidificada en `float32` normalizado en `[-1.0, 1.0]`. Se distribuye en dos variantes: FP32 (~3.8 MB) y cuantización dinámica INT8 en pesos con activaciones FP32 (~997 KB).

Su relevancia radica en que elimina la necesidad de gestionar manualmente STFT/iSTFT, overlap-add y estados recurrentes en el host, lo que simplifica la integración en pipelines de audio de baja latencia. Los pesos no han sido reentrenados ni ajustados: son los checkpoints originales de DTLN, entrenados con el dataset del INTERSPEECH 2020 DNS Challenge. La paridad numérica frente al DTLN de dos etapas original está verificada (SNR de paridad de 131.5 dB en FP32 y 46.0 dB en la variante cuantizada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Signal Transformation LSTM Network (DTLN), dos etapas LSTM con STFT/iSTFT integrada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de streaming por tramas; 512 muestras por trama, hop de 128) |
| Tipos de cuantizacion | FP32; INT8 dinámico en pesos con activaciones FP32 |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT / TensorFlow Lite Micro) |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura DTLN descrita en arXiv:2005.07551, formada por dos etapas secuenciales de tipo LSTM con transformada de señal integrada. La primera etapa estima una máscara espectral en el dominio de la frecuencia; la segunda opera en el dominio temporal para refinar la señal. En esta conversión, ambas etapas se fusionan en un único grafo con estado persistente: dos variables de recurso TFLite (`dtln_stage1_state` y `dtln_stage2_state`, cada una `float32[1, 2, 128, 2]`, inicializadas a cero mediante `CALL_ONCE`), un buffer circular en `SignalFramer` (frame_size=512, frame_step=128, prefill=true) y un acumulador en `SignalOverlapAdd` (frame_step=128). La firma de servicio es `serving_default`, con entrada `pcm_in` de tipo `int16[1, 128]` y salida `pcm_out` de tipo `float32[1, 128]`.

No se realizó entrenamiento ni ajuste adicional: los pesos provienen sin modificar de los checkpoints públicos de `breizhn/DTLN` (commit `1de1f15a8b5b7e1c44905618ff2ef70ca8277fbc`), entrenados originalmente con el dataset del INTERSPEECH 2020 DNS Challenge. La innovación técnica de esta versión es la fusión de los dos submodelos `.tflite` originales junto con los operadores de señal personalizados (`SignalFramer`, `SignalRfft`, `SignalIrfft`, `SignalOverlapAdd`) en un único grafo de streaming autocontenido, que requiere registrar dichos operadores mediante `SignalOpsRegisterer` en LiteRT o `MicroMutableOpResolver` (`AddFramer()`, `AddRfft()`, `AddIrfft()`, `AddOverlapAdd()`) en TFLM.

## Capacidades

- Supresión de ruido de voz en tiempo real a 16 kHz mono, con salida PCM normalizada en `float32`.
- Procesamiento por tramas de streaming: entrada de 128 muestras `int16`, salida de 128 muestras `float32`, con hop de 8 ms.
- Gestión interna de estado recurrente (dos estados LSTM persistentes) y del solapamiento de tramas, sin necesidad de lógica en el host.
- Frontend y backend de audio integrados (framing, RFFT, IRFFT y overlap-add) como operadores de señal.
- Ejecución on-device en LiteRT y TensorFlow Lite Micro.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo; es un modelo puramente de audio-a-audio.

## Casos de uso

- **Llamadas VoIP y videoconferencia en dispositivos móviles**: el modelo puede integrarse en el pipeline de captura de micrófono para reducir ruido de fondo (teclado, tráfico, ventiladores) antes de codificar el audio, aprovechando su latencia de hop de 8 ms y su tamaño inferior a 1 MB en la variante cuantizada.
- **Auriculares y dispositivos vestibles con DSP limitado**: la variante INT8 dinámica (~997 KB) cabe en microcontroladores con TFLM, permitiendo ejecutar la supresión de ruido localmente sin depender de la nube y con bajo consumo.
- **Preprocesado para ASR on-device**: como etapa previa a un reconocedor de voz embebido, el denoiser mejora la relación señal-ruido de la entrada y reduce las tasas de error de transcripción en entornos ruidosos.
- **Grabación de voz y notas de audio**: limpieza de grabaciones de 16 kHz en aplicaciones de notas de voz o dictado, procesando el audio en streaming conforme se captura.
- **Telefonía y sistemas de atención al cliente**: integración en centralitas o gateways de voz para mejorar la inteligencia de la señal antes de la transmisión o del análisis posterior.
- **Pipelines de audio en el borde con LiteRT**: despliegue en Android, Linux embebido o dispositivos IoT mediante LiteRT, registrando los operadores de señal y manteniendo el estado entre llamadas sucesivas al grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (PESQ, STOI, DNSMOS, etc.) en la información disponible. La model card únicamente reporta métricas de paridad numérica frente al DTLN de dos etapas original, verificadas sobre 400 hops consecutivos (51.200 muestras, 3,2 s de voz ruidosa a 16 kHz):

| Variante | Max Abs Diff | RMSE | Cosine Similarity | Parity SNR |
|---|---|---|---|---|
| `dtln_fused_fp32.tflite` vs. upstream FP32 Stage 1+2 | 1.34e-7 | 1.08e-8 | 1.00000000 | 131.5 dB |
| `dtln_fused_dynamic_wi8_afp32.tflite` vs. upstream `quant` Stage 1+2 | 2.84e-3 | 1.99e-4 | 0.99998747 | 46.0 dB |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para ejecución en CPU/DSP. El tamaño en memoria es de ~997 KB (INT8 dinámico) o ~3.8 MB (FP32) para los pesos, más los buffers de estado (dos estados LSTM `float32[1, 2, 128, 2]`, buffer circular de 512 muestras y acumulador de overlap-add).
- GPU recomendadas: no aplica; el modelo está orientado a CPU, DSP y microcontroladores.
- Cabe en consumer GPU: no aplica. Cabe en microcontroladores y dispositivos móviles con TFLM o LiteRT.
- Opciones de despliegue: LiteRT (con `SignalOpsRegisterer`) y TensorFlow Lite Micro (con `MicroMutableOpResolver` y los kernels `AddFramer()`, `AddRfft()`, `AddIrfft()`, `AddOverlapAdd()`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La geometría de trama implica un hop de 8 ms (128 muestras a 16 kHz) y una ventana de 32 ms (512 muestras).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLN Denoiser (LiteRT, este modelo) | no disponible | no aplica (streaming por tramas) | paridad verificada frente a DTLN original | MIT | Hugging Face (`litert-community/dtln-denoiser`) |
| DTLN original (`breizhn/DTLN`) | no disponible | no aplica | referencia upstream | MIT | GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; al ser un modelo de audio-a-audio, el riesgo es de artefactos o distorsión en la señal, no de contenido inventado.
- Limitaciones de contexto o idioma: el modelo opera a 16 kHz mono y no se especifican idiomas; el procesamiento de voz es independiente del idioma, pero no se documentan limitaciones por idioma.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y conservación del aviso de copyright.
- Caveats para producción: requiere registrar los operadores de señal personalizados (`SignalFramer`, `SignalRfft`, `SignalIrfft`, `SignalOverlapAdd`) en el runtime; sin ellos el grafo no se puede ejecutar. El estado persistente debe mantenerse entre llamadas sucesivas para un streaming correcto. La variante INT8 dinámica introduce una diferencia máxima absoluta de 2.84e-3 frente a la referencia, aceptable para voz pero a considerar en aplicaciones sensibles. El modelo no ha sido reentrenado ni ajustado; su calidad depende íntegramente de los checkpoints originales de DTLN.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/dtln-denoiser
- Repositorio upstream DTLN: https://github.com/breizhn/DTLN
- Paper (arXiv): https://arxiv.org/abs/2005.07551
