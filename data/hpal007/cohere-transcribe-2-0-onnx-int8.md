# hpal007/cohere-transcribe-2.0-onnx-int8

## Resumen

Cohere Transcribe 2.0 ONNX int8 es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0 (2.100 millones de parámetros) al formato ONNX, con todos los pesos de las capas MatMul cuantizados dinámicamente a int8. La conversión la firma el usuario hpal007, no Cohere, y sigue la disposición encoder/decoder que espera el reconocedor Cohere de sherpa-onnx. El objetivo es claro: llevar un sistema ASR de tamaño medio a equipos sin GPU, con un consumo de memoria de 3,4 GB y latencias inferiores al segundo en CPU.

El modelo base es un sistema encoder-decoder con atención cruzada y atención propia con caché, pensado para transcripción multilingüe en 14 idiomas (entre ellos el español). Esta versión int8 conserva la licencia Apache-2.0 del original y se distribuye como un paquete de ficheros ONNX más vocabulario, listo para integrarse en pipelines de sherpa-onnx o en cualquier runtime ONNX estándar.

Su relevancia ahora es práctica: permite desplegar ASR multilingüe en local, sin dependencias de servicios en la nube, con un coste de infraestructura mínimo. La contrapartida es que requiere una versión de sherpa-onnx con soporte para la segunda generación de Cohere Transcribe, aún no publicada en el momento de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atención cruzada y caché de autoatención (model_type = cohere-transcribe-2.0) |
| Parametros totales | 2.100 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la longitud de la secuencia mel de entrada) |
| Tipos de cuantizacion | int8 dinámica sobre pesos MatMul; encoder y decoder en ONNX int8 |
| Idiomas soportados | en, ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX int8 (encoder.int8.onnx + encoder.int8.weights, decoder.int8.onnx) y tokens.txt |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder de tipo transformer. El encoder recibe características log-mel de forma (1, 128, T) y produce las claves y valores de atención cruzada para cada capa del decoder, con forma (layers, 1, S, 1024). El decoder consume tokens, cachés de autoatención (layers, 1, 4, 1024, 128, lo que indica atención con múltiples cabezas y group query attention), las claves y valores cruzados y un offset, y devuelve logits de tamaño (1, n, 16384) junto con las cachés actualizadas. El vocabulario tiene 16.384 entradas.

La decodificación es greedy hasta el token de fin (id 3). El prompt inicial tiene seis tokens: el marcador de espacio, startofcontext, startoftranscript, pnc, clean o verbatim, y el código de idioma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica de esta ficha es la exportación: cuantización dinámica int8 de los pesos MatMul y separación del grafo del encoder y sus pesos en dos ficheros porque un único ONNX no puede superar los 2 GB.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas, incluido el español.
- Control de puntuación y mayúsculas mediante el token pnc del prompt.
- Modo de transcripción literal (verbatim) o limpio (clean), seleccionable en el prompt.
- Selección explícita de idioma mediante token de idioma en el prompt.
- Decodificación greedy con caché de autoatención y atención cruzada, adecuada para streaming por segmentos.
- Procesamiento por lotes de clips de audio mediante el encoder ONNX.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de visión, audio generativo ni diálogo.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa el audio en CPU con 3,4 GB de memoria y devuelve texto con 0,52 s de latencia media tras el fin del habla, lo que permite generar actas sin enviar audio a terceros.
- Subtitulado automático de vídeo: la selección de idioma por token y el modo verbatim permiten generar subtítulos fieles en español, inglés, francés o alemán dentro de un pipeline de edición.
- Atención al cliente con grabaciones: transcripción por lotes de llamadas para análisis de calidad y búsqueda sobre el texto, usando el encoder ONNX en servidores sin GPU.
- Aplicaciones de escritorio y móviles: la cuantización int8 y el formato ONNX permiten empaquetar el reconocedor en apps nativas mediante sherpa-onnx, sin conexión a internet.
- Investigación en lingüística computacional: corpus multilingües transcritos de forma reproducible y con licencia Apache-2.0, sin restricciones de uso comercial.
- Sistemas de accesibilidad: dictado por voz en tiempo real en equipos de gama media, con memoria contenida y sin dependencia de la nube.
- Preprocesado de datasets de audio: conversión masiva de archivos a texto para entrenar otros modelos, con control de idioma y puntuación.

## Benchmarks y rendimiento

| Prueba | Condiciones | Resultado |
|---|---|---|
| Tasa de error de palabra (inglés) | 60 clips, 12 frases x 5 voces sintéticas, 665 palabras | 0 errores en 650 palabras (números y deletreos contados como iguales) |
| Latencia tras fin del habla | Apple M3 Pro, 4 hilos de CPU | 0,52 s de media, 0,87 s máximo |
| Memoria | Apple M3 Pro, 4 hilos de CPU | 3,4 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden de una prueba propia del autor con voces sintéticas, que son más fáciles que el habla real, y no se evaluaron otros idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el encoder int8 ocupa 2,7 GB y el decoder es adicional, por lo que se estima un consumo de memoria en torno a 3,5-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para ejecución ONNX con aceleración; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050 en adelante); el autor lo ejecutó en CPU.
- Opciones de despliegue: sherpa-onnx (requiere la versión con soporte para Cohere Transcribe 2.0, aún no publicada; seguimiento en el issue k2-fsa/sherpa-onnx#4418) o ONNX Runtime con un bucle greedy propio.
- Latencia y throughput: 0,52 s de media y 0,87 s máximo tras el fin del habla en un Apple M3 Pro con 4 hilos; no se dispone de datos de throughput por lote.
- Memoria en CPU: 3,4 GB medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ONNX int8 (esta ficha) | 2,1 B | no disponible | 14 | Apache-2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0 | 2,1 B | no disponible | 14 | Apache-2.0 | safetensors (original) |
| Whisper large-v3 | 1,55 B | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |
| Whisper large-v3-turbo | 809 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |

La comparación con Whisper se basa en datos públicos de esos modelos; no se dispone de resultados de benchmarks comparativos directos entre Cohere Transcribe 2.0 y Whisper en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se hizo solo con voces sintéticas en inglés; el rendimiento con habla real y en otros idiomas no está medido.
- sherpa-onnx v2.0.3 no lee estos ficheros: hace falta una versión con soporte para la segunda generación, todavía no publicada, o implementar el bucle de decodificación a mano con ONNX Runtime.
- El modelo no ha sido creado ni avalado por Cohere; es una conversión de terceros y cualquier problema de la cuantización es responsabilidad del autor de la conversión.
- Riesgo de alucinación inherente a los sistemas ASR: posibles sustituciones de palabras, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados (médico, legal, técnico).
- El contexto de audio está limitado por la longitud de la secuencia mel que acepta el encoder; no se documenta el máximo.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y citar la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hpal007/cohere-transcribe-2.0-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Issue de soporte para Cohere Transcribe 2.0: https://github.com/k2-fsa/sherpa-onnx/issues/4418
