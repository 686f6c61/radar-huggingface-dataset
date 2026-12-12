# Knorrr/gigaam-v4-litert-npu

## Resumen

GigaAM v4 e2e RNN-T para LiteRT es una conversión del cabezal RNN-T "e2e" con puntuación del modelo de reconocimiento de voz ai-sage/GigaAM-v4, empaquetado en formato LiteRT (TFLite) para su ejecución en las NPU Qualcomm Hexagon de los SoC Snapdragon. Lo publica el usuario Knorrr y no es un modelo nuevo entrenado desde cero: los pesos son los del modelo original de ai-sage, únicamente almacenados en FP16 dentro del encoder compilado. El objetivo es claro: llevar un ASR de calidad a la inferencia en dispositivo (on-device) sobre hardware móvil Qualcomm, delegando el encoder completo a la NPU y dejando el extractor de características, la red de predicción y la red conjunta en CPU.

La arquitectura subyacente es un sistema híbrido: un encoder tipo conformer/transformer que procesa log-mel de 64 bins a 16 kHz, una red de predicción LSTM (estado h y c de dimensión 320) y una red conjunta que produce logits sobre un vocabulario de 1024 piezas más el token blank (id 1024). El encoder está compilado ahead-of-time (AOT) para cinco chips concretos (SM8450, SM8550, SM8650, SM8750 y SM8850), con una única operación de dispatch que delega todo el grafo a la NPU.

Su relevancia es práctica: demuestra un pipeline ASR completo en LiteRT con delegación total del encoder a la NPU Qualcomm, algo poco habitual en el ecosistema abierto. No obstante, las comprobaciones publicadas se han hecho en x86-64 con el simulador HTP de Qualcomm, no en un teléfono real, por lo que su rendimiento efectivo en dispositivo aún está por medir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + prediction network LSTM + joint network), exportado a LiteRT |
| Parámetros totales | no disponible (no se indica el recuento; dims: encoder 768, LSTM 320, vocab 1025) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio por ventana (T = 3000 frames mel, 750 frames de encoder a 40 ms) |
| Tipos de cuantización | FP16 en el encoder compilado; FP32 en el resto de grafos (mel, predict, joint); no se ofrecen GGUF ni INT8 |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (.tflite), más vocab.txt |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. Parte de ai-sage/GigaAM-v4 (revisión 180301a192bb45bc2b2ca122e0d4aab24ffe7a96) y, más concretamente, de su exportación ONNX en tdavron/gigaam-v4-onnx (revisión f3593533d23224e61377f6ad33664f02f6eccd73, carpeta fp32/). El pipeline se compone de cuatro grafos LiteRT: `gigaam_v4_mel.tflite` (extractor log-mel en CPU, entrada [1, 480160] f32 = 30 s a 16 kHz, salida [1, 64, 3000]), el encoder compilado para NPU (entrada [1, 64, 3000] f32 y [1] int32 de frames válidos, salida [1, 768, 750] y [1] int32), `gigaam_v4_predict.tflite` (LSTM en CPU, estados h y c de [1, 1, 320]) y `gigaam_v4_joint.tflite` (logits [1, 1025] en CPU).

La innovación técnica está en la conversión: los scripts `static.py`, `to_tflite2.py`, `aot.py` y `cpu_graphs.py` fijan la forma de entrada del ONNX (T = 3000) y hacen estáticas las operaciones de forma para que todo el encoder pueda ejecutarse en la NPU; después se compila AOT con `ai-edge-litert-sdk-qualcomm` 2.4.1 (QAIRT 2.52.0) para cada SoC. La decodificación es RNN-T voraz (greedy): se arranca con el token blank (1024) y estado LSTM a cero, se toma el argmax de la red conjunta, se emiten hasta 10 símbolos por frame de encoder y se avanza la red de predicción solo con tokens no blank. Las características siguen la configuración de GigaAM: 16 kHz, n_fft = win_length = 320, hop_length = 160, center = False, ventana Hann periódica, 64 bins mel HTK (0 a 8 kHz) y log(clamp(x, 1e-9, 1e9)). No se documentan en esta ficha los datos de entrenamiento originales de GigaAM-v4 (número de tokens, composición del dataset, RLHF/DPO), que corresponden al modelo base.

## Capacidades

- Reconocimiento de voz automático (ASR) en ruso e inglés, con salida de texto puntuado gracias al cabezal "e2e" con puntuación.
- Procesamiento de audio de hasta 30 s por ventana; para audios más cortos se rellena con ceros y se pasa el número de frames mel válidos, que el encoder enmascara.
- Decodificación RNN-T voraz con vocabulario de 1024 piezas (probablemente SentencePiece) más token blank.
- Ejecución en dispositivo: encoder delegado íntegramente a la NPU Qualcomm Hexagon; mel, predicción y joint en CPU.
- Soporte de cinco SoC Snapdragon: SM8450 (8 Gen 1), SM8550 (8 Gen 2), SM8650 (8 Gen 3), SM8750 (8 Elite) y SM8850 (8 Elite Gen 5).
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción; es un modelo puramente ASR.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de voz en aplicaciones móviles sin conexión: al ejecutarse en la NPU del teléfono, permite dictado y notas de voz offline en ruso e inglés sin enviar audio a la nube, con ventanas de 30 s por segmento.
- Subtitulado y actas de reuniones en ruso: el cabezal con puntuación genera texto listo para lectura, y la ventana de 30 s encaja con segmentos de habla típicos de reuniones.
- Asistentes de voz integrados en dispositivos: la baja latencia esperada de la NPU (aún no medida en teléfono) lo hace candidato para comandos de voz y confirmaciones habladas en apps de movilidad.
- Transcripción de llamadas y atención al cliente: procesamiento local de audio de llamadas en ruso para generar resúmenes o búsquedas, cumpliendo requisitos de privacidad al no salir el audio del dispositivo.
- Accesibilidad: dictado para personas con movilidad reducida en apps Android sobre Snapdragon, con el modelo empaquetado dentro de la aplicación.
- Investigación en ASR on-device: sirve como referencia reproducible para estudiar la delegación completa de un encoder RNN-T a la NPU Qualcomm y comparar con pipelines en CPU o GPU.
- Integración en aplicaciones de transcripción bilingüe ru/en: útil en contextos donde se mezclan ambos idiomas, como formación o soporte técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta comprobaciones cualitativas:

| Comprobación | Entorno | Resultado |
|---|---|---|
| Pipeline LiteRT CPU (mel → encoder FP32 → predict/joint) sobre clip ruso de 30 s y clip de 6 s | Linux x86-64 | Texto idéntico al pipeline ONNX de referencia |
| Encoder SM8650 en simulador HTP de Qualcomm | Simulador x86 | Diferencia relativa 0,038 frente a FP32; texto decodificado idéntico salvo una mayúscula |
| Inferencia en teléfono real | No realizada | No medida |

## Requisitos de hardware

- VRAM/RAM: el repositorio pesa 2,7 GB, dominado por los cinco encoders compilados (uno por SoC). El modelo no está pensado para GPU de escritorio sino para NPU móvil; no se especifica el consumo de memoria en dispositivo.
- NPU: Qualcomm Hexagon de los SoC SM8450, SM8550, SM8650, SM8750 y SM8850. Cada encoder requiere LiteRT 2.4.x con la librería de dispatch Qualcomm y un runtime QAIRT compatible en el teléfono.
- CPU: el extractor mel, la red de predicción y la red conjunta corren en CPU; en escritorio se puede ejecutar el pipeline completo en CPU con LiteRT (verificado en x86-64).
- GPU de escritorio (A100, H100, RTX 4090): no aplica; no hay pesos en formato para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Despliegue: LiteRT (TFLite) con el SDK `ai-edge-litert-sdk-qualcomm`; en escritorio, LiteRT CPU y el simulador HTP de Qualcomm.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se ha medido en teléfono.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Formato / despliegue | Licencia |
|---|---|---|---|---|---|
| Knorrr/gigaam-v4-litert-npu | RNN-T ASR (encoder en NPU) | ru, en | 30 s | LiteRT/TFLite, NPU Qualcomm | MIT |
| ai-sage/GigaAM-v4 (base) | RNN-T ASR (referencia) | ru, en | 30 s | PyTorch/ONNX | MIT |
| tdavron/gigaam-v4-onnx | RNN-T ASR (export ONNX) | ru, en | 30 s | ONNX (fp32) | MIT |
| Whisper (variantes de OpenAI) | Encoder-decoder ASR | multilingüe | 30 s | PyTorch, GGUF, etc. | MIT |

La comparación con Whisper es solo categórica: no se dispone de datos de rendimiento de esta conversión frente a Whisper en la información proporcionada. Frente a GigaAM-v4 y su export ONNX, la diferencia es el formato y el destino de ejecución (NPU móvil frente a CPU/GPU), no la calidad del modelo, ya que los pesos son los mismos.

## Limitaciones y advertencias

- No se ha medido en un teléfono real: las comprobaciones se hicieron en x86-64 y con el simulador HTP de Qualcomm; el rendimiento y la latencia en dispositivo son desconocidos.
- Dependencia fuerte del hardware: cada encoder está compilado para un SoC concreto y requiere LiteRT 2.4.x con dispatch Qualcomm y QAIRT compatible; no funcionará en otras NPU ni en versiones distintas del runtime.
- Solo ruso e inglés; no hay soporte multilingüe amplio.
- Ventana fija de 30 s: audios más largos requieren segmentación externa y gestión de solapamientos.
- Al ser un modelo ASR, hereda los sesgos y errores del modelo base GigaAM-v4 (no documentados en esta ficha) y puede producir transcripciones incorrectas en audio ruidoso, con acentos o con jerga.
- Licencia MIT, que permite uso comercial, pero la autoría y el copyright pertenecen a los autores de GigaAM; conviene conservar el aviso de licencia.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia de uso en producción ni validación comunitaria.
- No es un modelo de lenguaje: no admite tool calling, agentes ni generación de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Knorrr/gigaam-v4-litert-npu
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Export ONNX de referencia: https://huggingface.co/tdavron/gigaam-v4-onnx
