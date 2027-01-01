# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant

## Resumen

`sherpa-onnx-tiny-asr-zipformer-zh-hant` es una exportación a ONNX del checkpoint chino de TinyASR (modelo base `TelegramMessenger/TinyASR`), preparada por el autor csukuangfj para su uso con el runtime sherpa-onnx en tareas de reconocimiento automático del habla (ASR). El paquete contiene el encoder, el decoder y el joiner en formato ONNX, con variantes cuantizadas a INT8 mediante cuantización dinámica de ONNX Runtime, y un fichero `tokens.txt` derivado del `tokens.json` original.

El modelo está orientado a la transcripción de voz en chino (etiqueta de idioma `zh`, con variante zh-Hant en la distribución), y su valor principal es la portabilidad: al estar exportado a ONNX con cuantización INT8, puede ejecutarse en CPU y en dispositivos con recursos limitados mediante sherpa-onnx, sin necesidad de frameworks de deep learning pesados. El tamaño del repositorio es de 0,5 GB.

Se publicó el 29 de diciembre de 2026 y la última actualización es del 31 de diciembre de 2026. La licencia es Apache 2.0 y el modelo base pertenece a TelegramMessenger. No se publican en la información disponible datos sobre número de parámetros, longitud de contexto de audio ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder, decoder y joiner, topología Transducer de TinyASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos ONNX sin cuantizar) e INT8 (cuantizacion dinamica de ONNX Runtime, ficheros `*.int8.onnx`); el decoder recurrente se mantiene en FP32 |
| Idiomas soportados | chino (`zh`, variante zh-Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx` y variantes `int8.onnx`), más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer aplicada a un sistema ASR de tipo transducer (encoder-decoder-joiner). El paquete exporta por separado el encoder, el decoder y el joiner a grafos ONNX mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La cuantización a INT8 se realiza con cuantización dinámica de ONNX Runtime a partir de los grafos FP32; el decoder recurrente se deja en FP32 para preservar estabilidad numérica, por lo que la combinación recomendada es `encoder.int8.onnx` + `decoder.onnx` + `joiner.int8.onnx`.

El checkpoint de partida es el modelo chino dequantizado de `TelegramMessenger/TinyASR` (SHA-256 `f875fb6aae8cde09a5df1f503e88560db878f52d5c324ba59590c3938f0bdb15`). La model card no detalla datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO ni otras innovaciones técnicas). El vocabulario se distribuye como `tokens.txt`, convertido desde el `tokens.json` del repositorio original.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino, con etiqueta de idioma `zh` y orientación a la variante zh-Hant.
- Transcripción de audio de entrada convertido a PCM de 16 bits (los ejemplos de la model card usan audio WAV de FLEURS transformado a PCM de 16 bits).
- Inferencia nativa mediante sherpa-onnx con soporte de TinyASR Zipformer (requiere una compilación de sherpa-onnx que incluya dicho soporte).
- Ejecución en CPU y en dispositivos con recursos limitados gracias a la exportación ONNX e INT8.
- No se documentan en la model card capacidades de traducción, diarización, puntuación, marcas de tiempo, tool calling ni agentes; considerarlas no disponibles.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción embebida en aplicaciones de escritorio y móviles: el modelo se integra como librería sherpa-onnx y permite dictado por voz en chino sin depender de servicios en la nube, con un paquete de 0,5 GB y ejecución en CPU.
- Subtitulado de contenido en chino: se procesa audio por segmentos y se generan transcripciones locales en un pipeline offline, útil en entornos sin conectividad.
- Procesado por lotes de grabaciones: al ser ONNX con cuantización INT8, se puede desplegar en servidores sin GPU para transcribir grandes volúmenes de audio en chino.
- Sistemas de atención al cliente con reconocimiento de voz local: la transcripción se alimenta a un motor de respuestas o a un chatbot, manteniendo el audio dentro de la infraestructura propia.
- Investigación en ASR de bajo consumo: sirve como base reproducible para experimentos de cuantización y comparativas de rendimiento entre FP32 e INT8 en Zipformer.
- Pruebas de integración continua de software de voz: los grafos ONNX permiten validar pipelines de audio a texto de forma determinista en entornos de CI sin GPU ni descargas de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo ocupa 0,5 GB en disco y la variante INT8 reduce el peso de encoder y joiner, por lo que la inferencia en CPU es el escenario previsto.
- GPU recomendadas: no disponible; la model card no menciona requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del paquete, aunque no hay confirmación en la documentación.
- Opciones de despliegue: sherpa-onnx (con build que incluya soporte TinyASR Zipformer, PR 4641), runtime de ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant | Zipformer Transducer, exportación ONNX (FP32/INT8) | zh (zh-Hant) | ONNX | Apache 2.0 | Derivado de TelegramMessenger/TinyASR; orientado a sherpa-onnx |
| TelegramMessenger/TinyASR | Zipformer (checkpoint original en safetensors) | zh y otros según el repositorio | safetensors | no disponible en la información proporcionada | Modelo base sin exportar a ONNX |
| Otros modelos Zipformer/Transducer de sherpa-onnx para chino | Zipformer | zh | ONNX | Apache 2.0 en la mayoría de exportaciones | Misma categoría de ASR compacto, pero sin datos comparativos disponibles |

No se dispone de datos de parámetros ni de resultados de benchmarks para establecer una comparación cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Cobertura lingüística restringida: la etiqueta de idioma es `zh`, y no se aportan evidencias sobre calidad en variantes regionales del chino más allá de la indicación zh-Hant.
- Sesgos: no se documentan; al proceder de datos de FLEURS y de un modelo base de terceros, pueden heredarse sesgos léxicos y acústicos del dataset de entrenamiento.
- Riesgo de errores de transcripción: el modelo es pequeño y cuantizado a INT8, por lo que pueden aparecer sustituciones en nombres propios, números y terminología técnica.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero la model card remite a la licencia del modelo base para el modelo original; conviene verificar las condiciones de `TelegramMessenger/TinyASR`.
- Dependencia de soporte del runtime: la inferencia nativa requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641).
- Combinación de ficheros: usar `decoder.onnx` en FP32 junto con `encoder.int8.onnx` y `joiner.int8.onnx`; mezclar otras combinaciones no está garantizado.
- No se documentan latencias ni compatibilidad con GPUs, lo que impide dar garantías de rendimiento en producción sin medir en el entorno objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant
- Repositorio del modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint dequantizado del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- Árbol de checkpoints del modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte de TinyASR Zipformer en sherpa-onnx (PR 4641): https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de ejemplo (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/cmn_hans_cn/audio/test.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
