# logicmango/live-moonshine-small-onnx

## Resumen
`logicmango/live-moonshine-small-onnx` es una conversión a ONNX en precisión int8 de `moonshine-ai/moonshine-streaming-small`, un modelo de reconocimiento automático del habla en inglés desarrollado por Useful Sensors, Inc. (Moonshine AI). La conversión la mantiene el usuario `logicmango` y no constituye una release oficial del autor original. El modelo está pensado para transcripción de audio de 16 kHz en mono y se distribuye con licencia MIT.

El interés de esta ficha radica en que ofrece el modelo en un formato ligero (repositorio de 0,2 GB) ejecutable con `onnxruntime`, lo que facilita la integración en pipelines locales, dispositivos embebidos o entornos sin GPU. El export se ha dividido en dos grafos, encoder y decoder, ambos con pesos de 8 bits.

No hay datos publicados sobre el número de parámetros, tokens de entrenamiento ni resultados de benchmarks en la información disponible, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de tipo transformer con atención de 10 cabezas y dimensión de cabeza 64 (deducido de las formas de los tensores `k`/`v`: [10, 8, rows, 64]) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos de 8 bits; `encoder.int8.onnx` y `decoder.int8.onnx`) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder y decoder separados, con pesos int8) |

## Arquitectura y entrenamiento
El modelo sigue un esquema encoder-decoder: el encoder recibe la forma de onda (`sound`, tensor float de forma `[1, 'samples']`) y un tensor `first` de tipo int64, y produce las claves y valores `k` y `v` con forma `[10, 8, 'rows', 64]`. El decoder consume los tokens (`ids`, int64 de forma `[1, 'tokens']`), el estado de auto-atención (`past_k`, `past_v`) y el estado de atención cruzada (`cross_k`, `cross_v`) procedente del encoder, y emite logits de forma `['tokens', 32768]`. Esa dimensión de salida de 32768 indica un vocabulario de 32 768 tokens.

La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicó RLHF o DPO. El export no incluye entrenamiento: se ha convertido el checkpoint de `moonshine-ai/moonshine-streaming-small` (revisión `2c036506f23a09c18df5a50057599ba6d9280999`) a ONNX con pesos de 8 bits, y el autor advierte de que los resultados pueden diferir ligeramente del modelo original. Se proporcionan hashes SHA-256 de `config.json`, `tokenizer.json`, `encoder.int8.onnx` y `decoder.int8.onnx` para verificar la integridad.

## Capacidades
- Reconocimiento automático del habla en inglés sobre audio de 16 kHz en mono.
- Transcripción incremental o en streaming, gracias a la interfaz de estado de atención (`past_k`/`past_v`) del decoder y al tag `moonshine_streaming`.
- Ejecución con `onnxruntime`, sin dependencias de frameworks de deep learning pesados.
- Vocabulario de 32 768 tokens (según la dimensión de los logits de salida).
- No se documentan capacidades de traducción, visión, audio con otras frecuencias de muestreo, tool calling ni agentes.

## Casos de uso
- Transcripción en tiempo real en aplicaciones de escritorio: el modelo procesa audio de 16 kHz en mono y mantiene estado de atención entre pasos, lo que permite alimentar fragmentos sucesivos y obtener texto incremental sin reprocesar toda la señal.
- Subtitulado de vídeo en inglés: la salida de logits por token y el tokenizador incluido permiten generar subtítulos con marcas temporales si el pipeline de captura segmenta el audio.
- Asistentes de voz locales: al ejecutarse con `onnxruntime` y ocupar 0,2 GB en disco, puede integrarse en aplicaciones de escritorio o móviles que necesiten dictado sin enviar audio a la nube.
- Anotación de grandes volúmenes de audio: la cuantización int8 reduce el coste de cómputo y memoria, lo que resulta adecuado para procesar horas de grabaciones en servidores sin GPU dedicada.
- Integración en dispositivos embebidos: el formato ONNX con pesos de 8 bits facilita el despliegue en placas con aceleradores de inferencia o CPU de bajo consumo.
- Pipelines de accesibilidad: generación de transcripciones para reuniones o clases grabadas en inglés, con verificación de integridad mediante los hashes SHA-256 publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la inferencia en int8 debería caber holgadamente en menos de 1 GB de memoria en CPU o GPU.
- GPU recomendadas: no disponible; al ser un modelo pequeño en ONNX, cualquier GPU con soporte de `onnxruntime-gpu` (por ejemplo, RTX 4090, A100, H100) sería sobredimensionada.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay datos publicados de latencia ni consumo.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), integración manual en aplicaciones Python u otras plataformas con runtime ONNX. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `logicmango/live-moonshine-small-onnx` | no disponible | no disponible | en | MIT | ONNX int8 | Conversión no oficial de Moonshine Streaming Small |
| `moonshine-ai/moonshine-streaming-small` | no disponible | no disponible | en | MIT (según la model card) | no disponible en esta ficha | Modelo original de Useful Sensors, Inc.; referencia del export |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias
- Solo soporta inglés; no se documenta cobertura multilingüe.
- Requiere audio de 16 kHz en mono; otras frecuencias o canales deben remuestrearse antes.
- La cuantización int8 puede introducir diferencias de precisión respecto al modelo original, según advierte el autor.
- No es una release oficial de Useful Sensors, Inc. (Moonshine AI); conviene validar la calidad antes de usarlo en producción.
- Riesgo de alucinación en transcripciones con ruido o audio fuera de dominio, habitual en modelos ASR; no hay evaluación publicada.
- No se documentan sesgos conocidos ni métricas de error (WER) en la información disponible.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y la licencia; además, el modelo base tiene su propia licencia que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso ni mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/logicmango/live-moonshine-small-onnx
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-small
