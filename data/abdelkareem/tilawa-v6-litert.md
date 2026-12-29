# Abdelkareem/tilawa-v6-litert

## Resumen

Tilawa v6 LiteRT es un port optimizado a LiteRT (`.tflite`) con aceleración XNNPACK de la pareja de modelos Tilawa v6 para reconocimiento automático de recitación del Corán. Lo publica el usuario Abdelkareem en Hugging Face a partir de los checkpoints FP32 de PyTorch del proyecto MIT `yazinsai/tilawa`, con el backbone Zipformer2 de k2-fsa/icefall. Incluye dos piezas: un modelo acústico en streaming (`stream_int8.tflite`, Zipformer2 `c16_l128_r0`, chunks de 320 ms, 4 cabezas y 80 estados) y un verificador de palabras tipo Conformer (`verifier_multi_int8.tflite`, con cuatro firmas de 1,0 s a 6,0 s).

El problema que resuelve es el despliegue en dispositivo (Android, iOS, Flutter y web con `@litertjs/core`) de una comprobación de recitación coránica en tiempo real, con un arranque y una inferencia más rápidos que ONNX Runtime sin pérdida apreciable de precisión. El paquete móvil completo ocupa 41,1 MB en INT8. Es relevante ahora porque demuestra una conversión directa PyTorch → TensorFlow 2 → LiteRT que evita la fragmentación de XNNPACK que introduce una ruta vía ONNX (331 particiones frente a una sola partición en LiteRT 2.1).

La especialización es estrecha: entrada de audio en árabe para transcripción de fonemas y verificación de recitación, no un modelo de propósito general. Los datos de benchmarks publicados se centran en latencia, throughput y paridad de precisión frente a PyTorch FP32, no en métricas estándar como MMLU o WER general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 en streaming (modelo acustico) + Conformer (verificador de palabras) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; ventana por chunk de 320 ms en streaming y ventanas de 1,0 / 2,0 / 4,0 / 6,0 s en el verificador |
| Tipos de cuantizacion | INT8 simetrica por canal (QC8W) con XNNPACK QP8 |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`.tflite`), con manifiestos JSON de tensores y vocabulario |

## Arquitectura y entrenamiento

El modelo acústico es un Zipformer2 `c16_l128_r0` de k2-fsa/icefall con 4 cabezas y 80 estados internos, procesado en chunks de 320 ms y salida de fonemas sobre un vocabulario de 45 tokens. El verificador es un Conformer con cuatro firmas que comparten pesos (`verify_100`, `verify_200`, `verify_400` y `verify_600`, correspondientes a ventanas de 1,0 a 6,0 s), más una variante de firma única `verifier_200_int8.tflite` de 2,0 s. La arquitectura, el entrenamiento y los pesos originales son de `yazinsai/tilawa` (MIT), con backbone Zipformer2 de k2-fsa/icefall (Apache-2.0); esta publicación solo cubre la conversión y el empaquetado.

La conversión es directa de PyTorch a TensorFlow 2 y luego a LiteRT, sin pasar por ONNX, e incluye modificaciones de grafo orientadas a XNNPACK: sustitución de la activación Swoosh `log(1 + exp(z))` por `s = sigmoid(-|z|)` con un polinomio de Chebyshev de grado 5 (error máximo de 3e-5) y plegado de constantes en sesgos y pesos; recorte de taps de `chunkwise_conv` que solo multiplicaban padding (`ds=2: 31→15`, `ds=4: 15→7`, `ds=8: 15→3`); y fusión de proyecciones compartidas con estados en formato NHWC. La cuantización INT8 se aplica por canal y de forma simétrica.

## Capacidades

- Reconocimiento automático de voz en streaming para recitación coránica en árabe, con salida de fonemas y detección de voz (VAD).
- Verificación de palabras recitadas sobre ventanas de 1,0 a 6,0 s mediante el modelo Conformer.
- Inferencia en dispositivo con XNNPACK en LiteRT 2.1, en Android, iOS, Flutter y web (WASM SIMD con `@litertjs/core`).
- Ejecución streaming multi-chunk con estado persistente (4 cabezas, 80 estados).
- Evaluación end-to-end dentro de `@tilawa/core` con modo de recitación libre.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio de entrada fuera del ámbito de reconocimiento de recitación.

## Casos de uso

- Aplicación móvil de corrección de recitación en tiempo real: el modelo acústico en streaming procesa chunks de 320 ms con 3,27 ms de latencia mediana en un OnePlus Pad 3 (97,8x tiempo real con un hilo), lo que permite retroalimentación inmediata al usuario.
- Verificación de versículos recitados: el verificador de 2,0 s comprueba la correspondencia de palabras en 7,12 ms con dos hilos (281x tiempo real), adecuado para cerrar cada versículo antes de avanzar.
- Aplicación web progresiva sin backend: `@litertjs/core` sobre WASM SIMD arranca en 123,8 ms y procesa un chunk en 14,61 ms con un hilo, frente a 1.724,6 ms y 26,42 ms de `onnxruntime-web`, lo que viabiliza la inferencia en navegador sin servidor.
- Detección de voz y segmentación de sesiones de recitación: el modelo reporta coincidencia de VAD del 99,97% frente a PyTorch FP32 sobre 20 clips de `qdat_bench`, útil para cortar silencios y delimitar tomas.
- Evaluación de recitación libre en lote: sobre el conjunto de 159 clips de `qdat_bench` con `pronunciation: false`, obtiene 159/159 bloqueos correctos y 1/159 falsa alarma global (0/120 en mujeres y 0/11 en niños ≤12 años).
- Integración en aplicaciones Flutter multiplataforma: el paquete INT8 de 41,1 MB cabe en el bundle de una app y ofrece arranque frío de 53,2 ms en el modelo acústico y 24,0 ms en el verificador, adecuado para arranque en frío en dispositivos móviles.
- Validación de pipelines de conversión de modelos: los scripts incluidos permiten reproducir la ruta PyTorch → TensorFlow 2 → LiteRT y auditar la paridad de precisión, útil para equipos que convierten modelos de audio a LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K. Los datos disponibles son de latencia, throughput y paridad de precisión sobre hardware móvil, web y frente a PyTorch FP32.

Móvil (OnePlus Pad 3, Snapdragon 8 Elite, Android, XNNPACK, 40 ejecuciones tras 10 de calentamiento):

| Modelo | Hilos | Inicio en frio | Latencia mediana | Velocidad |
|---|---|---|---|---|
| `stream_int8.tflite` (chunk 320 ms) | 1T (Prime) | 53,2 ms | 3,27 ms | 97,8x tiempo real |
| `stream_int8.tflite` (chunk 320 ms) | 2T (Prime) | 53,1 ms | 3,38 ms | 94,6x tiempo real |
| `verifier_multi_int8.tflite` (`verify_100`, 1,0 s) | 1T / 2T | 25,2 ms | 6,23 / 3,54 ms | 160x / 282x tiempo real |
| `verifier_multi_int8.tflite` (`verify_200`, 2,0 s) | 1T / 2T | 24,0 ms | 12,70 / 7,12 ms | 157x / 281x tiempo real |

Referencia: una conversión ingenua con `onnx2tf` del mismo checkpoint de streaming quedó dividida en 331 particiones XNNPACK y corrió a 6,88 ms (1T) y 17,38 ms (4T) en el mismo dispositivo.

Web (Google Chrome, WASM SIMD, contexto nuevo por número de hilos), frente a `onnxruntime-web@1.31.1` con los modelos ONNX INT8 de Tilawa:

| Modelo | Hilos | ONNX (inicio / mediana) | LiteRT.js (inicio / mediana) | Mejora (inicio / inferencia) |
|---|---|---|---|---|
| Stream (chunk 320 ms) | 1T | 1.724,6 ms / 26,42 ms | 123,8 ms / 14,61 ms | 13,9x / 1,81x |
| Stream (chunk 320 ms) | 4T | 1.639,4 ms / 14,56 ms | 157,1 ms / 9,21 ms | 10,4x / 1,58x |
| Verifier (2,0 s) | 1T | 173,1 ms / 102,48 ms | 32,7 ms / 79,45 ms | 5,3x / 1,29x |
| Verifier (2,0 s) | 4T | 215,6 ms / 30,32 ms | 33,6 ms / 23,98 ms | 6,4x / 1,26x |

Paridad de precisión: máximo error absoluto de 5,1e-4 en `stream` y 4,6e-5 en los verificadores antes de cuantizar (convertidos a FP32). Sobre 20 clips reales de `qdat_bench`, `stream_int8.tflite` obtiene 0,54% PER frente a PyTorch FP32 (4/747 ediciones), 99,44% de argmax por frame y 99,97% de coincidencia de VAD; `verifier_200_int8.tflite` obtiene 1,29% PER (3/233 ediciones), 99,75% de argmax y coseno de 0,999980.

## Requisitos de hardware

- Inferencia móvil: los dos modelos juntos ocupan 41,1 MB en disco y se ejecutan razonablemente con CPU ARM, sin npu ni gpu dedicada en los datos publicados.
- CPU de referencia: Snapdragon 8 Elite (OnePlus Pad 3); se desconoce el rendimiento en gamas medias y bajas.
- Escritorio y servidor: no se han publicado mediciones; por tamaños de grafo y operaciones, la inferencia en rt cpu con XNNPACK es plausible, pero no hay cifras.
- Navegador: Chrome con WASM SIMD; 4 hilos requiere cabeceras COOP/COEP y SharedArrayBuffer, mientras que 1 hilo funciona sin ellas.
- Opciones de despliegue: LiteRT 2.1 con XNNPACK en Android, LiteRT en iOS y Flutter, `@litertjs/core@2.6.0` en web; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: los valores de las tablas de benchmarks anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tilawa v6 LiteRT (esta ficha) | no disponible (41,1 MB en INT8) | 320 ms por chunk; 1,0 a 6,0 s en verificador | 3,27 ms por chunk en Snapdragon 8 Elite; 14,61 ms en Chrome WASM 1T | MIT | Hugging Face, `.tflite` |
| Tilawa v6 ONNX INT8 (`yazinsai/tilawa`) | no disponible (41,7 MB en INT8) | Igual que la version LiteRT | 26,42 ms en Chrome WASM 1T con `onnxruntime-web`; 0,86% PER en verificador | MIT | GitHub y ONNX Runtime |
| Modelos Zipformer ASR genericos de k2-fsa/icefall | no disponible | Depende del recetario | No comparable para recitacion coranica | Apache-2.0 | icefall y Hugging Face |
| Modelos ASR arabes generales (Whisper, MMS) | no disponible | 30 s / variable | No disponible para este dominio | MIT (Whisper) | Hugging Face |

No se dispone de cifras de parametros ni de rendimiento específico para recitación coránica de las alternativas generales.

## Limitaciones y advertencias

- Dominio cerrado: entrenado solo para recitación coránica en árabe; no debe emplearse en transcripción de árabe general ni en otros idiomas.
- La model card no describe sesgos demográficos; la única señal disponible es que en `qdat_bench` no se observaron falsas alarmas en el subconjunto de 120 clips de mujeres y 11 de niños ≤12 años, sin más desglose.
- Riesgo de alucinación inherente a la salida de fonemas de un modelo acústico; el verificador humano sigue siendo necesario en aplicaciones de evaluación religiosa.
- La cuantización INT8 introduce diferencias pequeñas pero no nulas frente a FP32 (0,54% a 1,29% PER según el componente), que deben asumirse en producción.
- La licencia MIT cubre la publicación, pero la arquitectura Zipformer2 de k2-fsa/icefall está bajo Apache-2.0, con la obligación correspondiente de atribución si se combinan los componentes.
- El README se corta en la descripción de cambios del grafo; la documentación de la conversión completa solo puede obtenerse de los scripts incluidos.
- No hay soporte publicado para gpu móviles, npu ni aceleradores dedicados; el rendimiento depende de CPU con XNNPACK.

## Enlaces

- Hugging Face: https://huggingface.co/Abdelkareem/tilawa-v6-litert
- Repositorio upstream Tilawa: https://github.com/yazinsai/tilawa
- Backbone Zipformer2 (k2-fsa/icefall): https://github.com/k2-fsa/icefall
- LiteRT (`.tflite` y LiteRT 2.1): no disponible en la información proporcionada
