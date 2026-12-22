# BricksDisplay/zipformer-bilingual-zh-en-ONNX

## Resumen

Zipformer bilingüe chino-inglés en ONNX es una exportación del modelo de reconocimiento automático del habla (ASR) `pfluo/k2fsa-zipformer-chinese-english-mixed`, entrenado con la receta `pruned_transducer_stateless7_streaming` de icefall (k2-fsa). El modelo emplea una arquitectura transducer Zipformer en modo streaming, con un vocabulario de 6254 tokens que cubre mandarín e inglés, incluyendo cambios de idioma dentro de una misma frase (code-switching). Esta ficha se centra en la variante ONNX publicada por BricksDisplay, pensada para ejecutarse en el navegador o en Node.js mediante `@fugood/bricks-transformers` (compatible con la API de transformers.js).

La relevancia de esta versión radica en que permite desplegar ASR bilingüe en streaming sin GPU y sin dependencias de PyTorch: los grafos ONNX dividen el modelo en encoder, decoder y joiner con formas estáticas (64 frames de características más 7 de contexto derecho por ejecución del encoder, batch 1), lo que facilita la integración en aplicaciones web y móviles. Se ofrecen pesos en fp32, fp16 y q8 (solo el encoder cuantizado a int8), con una huella total de aproximadamente 0,5 GB en el repositorio. La licencia Apache-2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder-decoder-joiner), streaming, receta `pruned_transducer_stateless7_streaming` de icefall |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de streaming de 64 frames de características (+7 de contexto derecho) por paso del encoder, 40 ms por frame |
| Tipos de cuantizacion | fp32, fp16 y q8 (int8 dinámico solo en el encoder; decoder y joiner permanecen en fp32) |
| Idiomas soportados | chino mandarín (zh) e inglés (en), con code-switching |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos separados: encoder, decoder, joint) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, una variante eficiente del transducer (RNN-T) implementada en icefall (k2-fsa). El checkpoint original `pfluo/k2fsa-zipformer-chinese-english-mixed` fue entrenado con la receta `pruned_transducer_stateless7_streaming`, orientada a reconocimiento en streaming con un vocabulario de 6254 tokens que mezcla caracteres chinos y tokens en inglés. El modelo base es el mismo que utiliza sherpa-onnx bajo el nombre `streaming-zipformer-bilingual-zh-en-2023-02-20`.

La exportación a ONNX parte de los grafos de Qualcomm AI Hub (qai-hub-models v0.70.0), que separan el modelo en tres subgrafos con formas estáticas: `encoder_model` (entrada `[1, 71, 80]` más 35 estados de caché, salida `[1, 16, 512]`), `decoder_model` (entrada `[1, 2]` con los dos últimos tokens, salida `[1, 512]`) y `joint_model` (dos entradas `[1, 512]`, salida de logits `[1, 6254]`). La decodificación es greedy search en streaming: se alimentan las características en bloques de 64 frames (con zero-padding en el último bloque), se arrastran los estados entre bloques y se emite como máximo un token por frame del encoder (id de blank 0, 40 ms por frame). Las características de entrada son Kaldi fbank de 80 bins con ventana povey de 25/10 ms, `snip_edges=false`, `high_freq=-400`, sin dither y muestras en `[-1, 1]`.

## Capacidades

- Reconocimiento automático del habla en streaming para mandarín e inglés, incluyendo code-switching dentro de la misma frase.
- Decodificación greedy en streaming con estados persistentes entre bloques de 64 frames.
- Salida con timestamps por fragmento (`return_timestamps`): cada palabra en inglés y cada carácter chino se devuelve como un chunk.
- Ejecución en entornos JavaScript/TypeScript mediante `@fugood/bricks-transformers` (compatible con transformers.js), tanto en navegador como en Node.js.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- No dispone de modo de razonamiento ni de capacidades multimodales.

## Casos de uso

- Transcripción en tiempo real en aplicaciones web: el modelo procesa audio en bloques de 64 frames (2,56 s de audio por bloque a 40 ms/frame) y puede integrarse en un Web Worker con ONNX Runtime Web para dictado en vivo sin servidor.
- Subtitulado bilingüe de vídeo o reuniones: la salida con timestamps por palabra y por carácter permite generar subtítulos sincronizados en contenido donde se mezcla chino e inglés.
- Asistentes de voz en el navegador: al ejecutarse con transformers.js y pesos q8 (106 MB el encoder), es viable en dispositivos sin GPU para comandos de voz en aplicaciones web.
- Transcripción de notas de voz en apps móviles híbridas: los grafos ONNX con formas estáticas y batch 1 encajan en pipelines de inferencia en dispositivos con poca memoria.
- Procesamiento por lotes de audio en Node.js: el mismo paquete puede ejecutarse en servidor para transcribir grabaciones cortas con un consumo de memoria moderado (alrededor de 133 MB en q8).
- Sistemas de accesibilidad: dictado y transcripción para usuarios que alternan entre chino e inglés, con la ventaja de que el modelo reconoce el cambio de idioma sin configuración adicional.
- Integración en pipelines de búsqueda de contenido: transcripción indexable de audio bilingüe para motores de búsqueda internos o archivado documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comparaciones de fidelidad entre precisiones: fp32, fp16 y q8 producen los mismos tokens en los 6 clips de prueba del checkpoint y en el discurso de JFK; en una concatenación de 172 s, fp32 es idéntico al modelo PyTorch y q8 difiere en 4 de 517 tokens. La cuantización a 4 bits del encoder produjo un 3,9 % de errores de token frente a fp32 en los clips de prueba, motivo por el que no se publica conjunto q4.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 281 MB en fp32 (254 + 14 + 13 MB), 141 MB en fp16 (128 + 7 + 6 MB) y 133 MB en q8 (106 + 14 + 13 MB), más el estado de los 35 tensores de caché del encoder.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier GPU con soporte ONNX Runtime (incluidas RTX 4090, A100 o H100) acelera la inferencia, aunque el modelo está dimensionado para dispositivos de borde.
- Cabe en cualquier GPU consumer e incluso en CPU de portátil o móvil; el tamaño de los grafos es compatible con navegadores.
- Opciones de despliegue: `@fugood/bricks-transformers` (transformers.js) en navegador/Node.js, ONNX Runtime (Web, CPU, CUDA), y los grafos equivalentes de Qualcomm AI Hub para QNN en dispositivos Snapdragon (repositorios `zipformer-bilingual-zh-en-qnn` y `zipformer-bilingual-zh-en-qnn-mixed`).
- Latencia y throughput: no disponibles de forma explícita; el diseño streaming procesa bloques de 64 frames con 40 ms por frame de salida, con batch 1 y formas estáticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BricksDisplay/zipformer-bilingual-zh-en-ONNX | no disponible | streaming, bloques de 64 frames | zh, en | Apache-2.0 | Hugging Face (ONNX) |
| pfluo/k2fsa-zipformer-chinese-english-mixed | no disponible | streaming (checkpoint original icefall) | zh, en | Apache-2.0 | Hugging Face (PyTorch) |
| qualcomm/Zipformer | no disponible | grafos estáticos para AI Hub | zh, en | Apache-2.0 | Hugging Face (QNN/TFLite) |
| sherpa-onnx streaming-zipformer-bilingual-zh-en-2023-02-20 | no disponible | streaming | zh, en | Apache-2.0 | sherpa-onnx |

Los cuatro modelos comparten el mismo checkpoint subyacente; las diferencias están en el formato de exportación y el runtime objetivo (ONNX para transformers.js, PyTorch para icefall, QNN para dispositivos Qualcomm y sherpa-onnx para aplicaciones nativas).

## Limitaciones y advertencias

- El modelo solo cubre chino mandarín e inglés; no soporta otros idiomas ni acentos fuera de la distribución de entrenamiento.
- El inglés se devuelve en mayúsculas, lo que puede requerir post-procesado si se necesita formato natural.
- La cuantización q8 solo se aplica al encoder: cuantizar decoder y joiner alteró las transcripciones según el autor. No hay conjunto q4 por la pérdida de precisión observada (3,9 % de errores de token).
- La decodificación es greedy search en streaming, sin rescoring ni modelos de lenguaje externos; la precisión puede ser inferior a la de sistemas con LM.
- El modelo está pensado para audio de 16 kHz con características Kaldi fbank específicas; usar otras características o frecuencias de muestreo degradará los resultados.
- Los grafos tienen formas estáticas (batch 1, 64 frames por bloque), lo que limita el procesamiento en paralelo de varios audios.
- Riesgo de alucinación en segmentos con ruido o silencio, común en modelos transducer sin mecanismo de detección de voz integrado.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución de los modelos base (pfluo y Qualcomm AI Hub) y de icefall.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-ONNX
- Checkpoint base: https://huggingface.co/pfluo/k2fsa-zipformer-chinese-english-mixed
- Grafos de Qualcomm AI Hub: https://huggingface.co/qualcomm/Zipformer
- Variante QNN (float): https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-qnn
- Variante QNN (mixed): https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed
- Runtime JavaScript: https://github.com/mybigday
- Código de entrenamiento icefall: https://github.com/k2-fsa/icefall
