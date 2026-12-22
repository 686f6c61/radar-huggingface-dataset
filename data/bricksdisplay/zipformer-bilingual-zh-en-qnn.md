# BricksDisplay/zipformer-bilingual-zh-en-qnn

## Resumen

Zipformer bilingüe chino-inglés empaquetado para ejecución en la NPU Hexagon de Qualcomm mediante el execution provider QNN de ONNX Runtime. El autor, BricksDisplay, parte del checkpoint `pfluo/k2fsa-zipformer-chinese-english-mixed` (arquitectura icefall `pruned_transducer_stateless7_streaming`, 6254 tokens de vocabulario) y de los grafos precompilados de Qualcomm AI Hub (`qualcomm/Zipformer`, release v0.70.0), y los reempaqueta para que la librería `@fugood/bricks-transformers` pueda ejecutarlos con `model_type: "zipformer_transducer"`.

El modelo es un reconocedor de voz en streaming (transducer encoder-decoder-joiner) que procesa audio en fragmentos de 64 tramas de características más 7 de contexto derecho, con batch 1, y emite como máximo un token por trama de encoder (40 ms por trama, blank id 0). Cada compilación está ligada a una familia de chip concreta (HTP v69 a v85): Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, QCS8550, QCS9075 y QCS8275.

Su relevancia es de nicho pero clara: permite ASR bilingüe en tiempo real completamente en dispositivo sobre NPU Qualcomm, sin GPU ni nube, con pesos en precisión float y licencia Apache-2.0. El repositorio ocupa 1,7 GB e incluye diez carpetas de chip, cada una con sus propios binarios de contexto QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder-decoder-joiner), variante icefall `pruned_transducer_stateless7_streaming` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de streaming de 64 tramas de features (+7 de contexto derecho) por ejecución del encoder |
| Tipos de cuantizacion | float (esta build); existe build mixed-precision con encoder w8a16 en `BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed` |
| Idiomas soportados | chino (zh) e inglés (en), mezclados |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con nodo EPContext y binario de contexto QNN (`.onnx_data`); también existe exportación ONNX estándar en `BricksDisplay/zipformer-bilingual-zh-en-ONNX` |

## Arquitectura y entrenamiento

Se trata de un transducer de reconocimiento de voz en streaming: el modelo se divide en tres grafos ONNX independientes. El encoder recibe `x [1, 71, 80]` (64 tramas de features más 7 de contexto derecho, 80 bins de fbank) junto con 35 estados de caché (`cached_len_*`, `cached_avg_*`, `cached_key_*`, `cached_val_*`, `cached_val2_*`, `cached_conv1_*`, `cached_conv2_*`, inicializados a ceros) y devuelve `encoder_out [1, 16, 512]` más los estados actualizados. El decoder toma `y [1, 2]` (los dos últimos tokens, int32) y produce `decoder_out [1, 512]`. El joiner combina encoder y decoder para dar `logit [1, 6254]`.

La decodificación es greedy search en streaming: se alimentan las features de 64 en 64 tramas (rellenando con ceros el último bloque), se arrastran los estados entre fragmentos y se emite como máximo un token por trama de encoder. Las features son Kaldi fbank de 80 bins, ventana povey de 25/10 ms, `snip_edges=false`, `high_freq -400`, sin dither y muestras en [-1, 1], según `preprocessor_config.json` y `ZipformerFeatureExtractor`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. Los grafos provienen de Qualcomm AI Hub (qai-hub-models v0.70.0, QAIRT 2.51.0.260929181845) y solo se han renombrado ficheros y rutas de los binarios de contexto dentro de los wrappers ONNX.

## Capacidades

- Reconocimiento automático de voz en streaming con latencia de trama de 40 ms.
- Transcripción bilingüe chino-inglés con vocabulario mixto de 6254 tokens.
- Decodificación greedy incremental con gestión explícita de estados de caché entre fragmentos.
- Ejecución en la NPU Hexagon (HTP) de SoC Qualcomm mediante el execution provider QNN de ONNX Runtime.
- Integración con `@fugood/bricks-transformers` a través del pipeline `automatic-speech-recognition` y `model_type: "zipformer_transducer"`.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado y transcripción en tiempo real en dispositivos móviles Snapdragon: el modelo procesa bloques de 64 tramas (unos 640 ms de audio con salto de 10 ms) manteniendo los 35 estados de caché, lo que permite transcripción continua sin cortes en un smartphone.
- Subtitulado en directo de reuniones bilingües chino-inglés: al soportar mezcla de idiomas en un mismo vocabulario, evita cambiar de modelo cuando el hablante alterna entre ambos.
- Asistentes de voz embebidos en wearables y dispositivos IoT con QCS8275 o QCS9075: la ejecución en NPU libera CPU y GPU y reduce el consumo frente a inferencia en CPU.
- Transcripción offline en portátiles con Snapdragon X Elite o X2 Elite: las builds `sc8380xp` y `sc8480xp` permiten ASR local sin conexión en equipos Windows on ARM.
- Integración en aplicaciones web o Electron mediante transformers.js y `@fugood/bricks-transformers`, seleccionando la carpeta de chip como `subfolder` del pipeline.
- Evaluación y prototipado de pipelines ASR en dispositivo: la build ONNX estándar con las mismas entradas y salidas (`BricksDisplay/zipformer-bilingual-zh-en-ONNX`) permite validar la lógica de streaming en CPU antes de desplegar en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Ejecución exclusiva en NPU Hexagon (HTP) de Qualcomm: cada carpeta de chip contiene un binario de contexto QNN que solo carga en un HTP compatible con su compilación.
- Chips cubiertos: QCS8275 (HTP v75), QCS8550 Proxy (v73), QCS9075 (v73), Snapdragon 8 Elite Extreme Gen 6 / sm8975 (v85), Snapdragon 8 Elite for Galaxy / sm8750-ac (v79), Snapdragon 8 Elite Gen 5 for Galaxy / sm8850-ad (v81), Snapdragon 8 Elite Gen 6 / sm8950 (v85), Snapdragon 8 Gen 1 / sm8450 (v69), Snapdragon X Elite / sc8380xp (v73, también X Plus 8-Core) y Snapdragon X2 Elite / sc8480xp (v81).
- Requiere ONNX Runtime con execution provider QNN y QAIRT 2.51 o posterior, además de `@fugood/bricks-transformers` con soporte de `zipformer_transducer`.
- No cabe en GPU consumer ni en CPU con esta build: para CPU u otros providers hay que usar la exportación ONNX estándar del mismo autor.
- VRAM estimada: no disponible (no aplica; el modelo corre en NPU).
- Latencia y throughput estimados: no disponibles. El autor advierte de que estas builds todavía no se han ejecutado en dispositivo; el runtime se validó con la exportación ONNX estándar de los mismos grafos, que comparte entradas y salidas.
- Opciones de despliegue: ONNX Runtime con QNN EP (backend `HTP`, `backendPath: 'libQnnHtp.so'`) y `@fugood/bricks-transformers`; el pipeline se invoca con `subfolder` apuntando a la carpeta del chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BricksDisplay/zipformer-bilingual-zh-en-qnn | no disponible | streaming, 64 tramas (+7 contexto) por paso | zh, en | Apache-2.0 | Hugging Face, builds por chip Qualcomm |
| BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed | no disponible | igual que el anterior | zh, en | Apache-2.0 | Hugging Face, encoder w8a16 |
| BricksDisplay/zipformer-bilingual-zh-en-ONNX | no disponible | igual que el anterior | zh, en | Apache-2.0 | Hugging Face, ONNX estándar para CPU y otros providers |
| pfluo/k2fsa-zipformer-chinese-english-mixed | no disponible | streaming (icefall) | zh, en | Apache-2.0 | Hugging Face, checkpoint original |
| qualcomm/Zipformer | no disponible | streaming, grafos AI Hub | zh, en | Apache-2.0 | Hugging Face, builds QNN de Qualcomm AI Hub |

## Limitaciones y advertencias

- Las builds no se han probado en dispositivo real; solo se validó el runtime con la exportación ONNX estándar de los mismos grafos.
- Un binario de contexto QNN solo carga en un HTP que coincida con su compilación: hay que elegir la carpeta del SoC correcto o la inferencia fallará.
- El modelo es únicamente ASR: no genera texto libre, no hace tool calling ni razonamiento multi-paso.
- Solo cubre chino e inglés; no hay soporte declarado de otros idiomas.
- La decodificación es greedy search sin modelo de lenguaje externo, lo que limita la corrección de errores frente a sistemas con rescoring.
- El vocabulario de 6254 tokens y la ventana de 64 tramas imponen un límite práctico de precisión en audio ruidoso o con vocabulario muy específico; no hay datos de benchmarks publicados que lo cuantifiquen.
- El repositorio pesa 1,7 GB porque incluye diez compilaciones por chip; en producción conviene descargar solo la carpeta del SoC objetivo.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del checkpoint original y de los grafos de Qualcomm AI Hub; conviene revisar los avisos de ambos.
- Riesgo de sesgos y alucinaciones en transcripción: no hay información publicada sobre evaluación de sesgos ni tasas de error por acento o dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-qnn
- Build mixed-precision (encoder w8a16): https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed
- Exportación ONNX estándar: https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-ONNX
- Checkpoint base: https://huggingface.co/pfluo/k2fsa-zipformer-chinese-english-mixed
- Grafos de Qualcomm AI Hub: https://huggingface.co/qualcomm/Zipformer
- Qualcomm AI Hub: https://aihub.qualcomm.com/
- Repositorio de `@fugood/bricks-transformers`: https://github.com/mybigday
- icefall (k2-fsa): https://github.com/k2-fsa/icefall
