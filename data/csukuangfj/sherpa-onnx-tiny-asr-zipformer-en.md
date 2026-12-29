# csukuangfj/sherpa-onnx-tiny-asr-zipformer-en

## Resumen

TinyASR Zipformer (en) es un modelo de reconocimiento automático del habla (ASR) exportado a formato ONNX por csukuangfj a partir del checkpoint original de TelegramMessenger/TinyASR, un modelo entrenado para inglés, español, italiano y portugués. Esta ficha corresponde a la variante en inglés, derivada del checkpoint multilingüe `en-es-it-pt` y convertida a grafos ONNX con cuantización dinámica a int8 mediante sherpa-onnx.

El modelo resuelve el problema de transcripción de voz a texto en inglés en entornos con recursos limitados, al estar disponible como grafos ONNX ligeros (el repositorio ocupa 0,2 GB) que pueden ejecutarse con el runtime de sherpa-onnx. Su relevancia radica en que permite integrar ASR en aplicaciones locales, dispositivos embebidos o pipelines de producción sin depender de servicios en la nube, y en que existe soporte nativo en sherpa-onnx para la arquitectura Zipformer de TinyASR.

La arquitectura subyacente es Zipformer, un modelo de tipo transformer con codificador, decodificador y joiner (propio de esquemas transducer o RNN-T), exportado como tres grafos ONNX independientes. No se dispone de datos detallados sobre el número de parámetros, la longitud de contexto ni el volumen de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer con encoder, decoder y joiner; esquema transducer/RNN-T) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos originales) e int8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | Ingles (variante derivada de un checkpoint multilingue en-es-it-pt) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (grafos `*.onnx` y `*.int8.onnx`), tokens en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer de TinyASR, un diseño de tipo transformer orientado a ASR que se exporta en tres componentes: encoder, decoder y joiner. Esta separación es característica de los modelos transducer (RNN-T), donde el encoder procesa la señal de audio, el decoder modela la secuencia de tokens y el joiner combina ambas representaciones para emitir la transcripción. La exportación se realizó con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que además convierte el fichero `tokens.json` original a `tokens.txt`.

Los grafos `*.int8.onnx` se obtuvieron aplicando cuantización dinámica de ONNX Runtime sobre los grafos FP32. El checkpoint de origen es el multilingüe `en-es-it-pt` de TelegramMessenger/TinyASR (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio convertido a PCM de 16 bits.
- Transcripción de voz a texto mediante el pipeline `automatic-speech-recognition`.
- Inferencia nativa con sherpa-onnx (requiere una build con soporte de TinyASR Zipformer, PR 4641).
- Ejecución en formato ONNX, compatible con ONNX Runtime y con variantes cuantizadas a int8 para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la propia transcripción.
- Capacidad multilingüe limitada: esta variante está orientada al inglés, aunque el checkpoint de origen cubre también español, italiano y portugués.

## Casos de uso

- Transcripción local en dispositivos: el modelo puede ejecutarse con sherpa-onnx en equipos sin GPU gracias a los grafos ONNX int8, lo que permite dictado o subtitulado en aplicaciones de escritorio y móviles.
- Subtitulado de vídeo en inglés: integrado en un pipeline que extrae audio, lo convierte a PCM de 16 bits y lo pasa por el modelo para generar subtítulos sin depender de APIs externas.
- Asistentes de voz embebidos: el tamaño reducido del repositorio (0,2 GB) y la cuantización int8 lo hacen adecuado para dispositivos con memoria limitada que necesitan reconocimiento de comandos o dictado en inglés.
- Procesamiento por lotes de grabaciones: en un servidor con ONNX Runtime se pueden transcribir archivos de audio en inglés de forma offline, por ejemplo para indexar reuniones o entrevistas.
- Pipelines de accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva, usando la build nativa de sherpa-onnx con soporte de TinyASR Zipformer.
- Prototipado de sistemas ASR: como base para comparar variantes cuantizadas (FP32 frente a int8) y medir el impacto de la cuantización en la precisión de transcripción antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 0,2 GB, por lo que la huella en memoria es reducida, especialmente con los grafos int8.
- GPU recomendadas: no disponible; al ser un modelo ONNX ligero, puede ejecutarse en CPU y en GPU consumer, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifican modelos de tarjeta.
- Opciones de despliegue: sherpa-onnx (con soporte de TinyASR Zipformer, PR 4641) y ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Zipformer (en) | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden restringir su uso en productos propietarios; conviene revisar el fichero LICENSE del repositorio antes de integrarlo comercialmente.
- Idioma: esta variante está orientada al inglés; el checkpoint de origen es multilingüe (en-es-it-pt), pero no se documenta el rendimiento específico de esta exportación en inglés.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como todo modelo ASR, puede producir transcripciones erróneas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto: no se documenta la longitud máxima de audio procesable.
- Requisito técnico: la inferencia nativa exige una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); sin ella no es posible ejecutar el modelo con ese runtime.
- Uso en producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-en
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte de TinyASR Zipformer en sherpa-onnx (PR 4641): https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/en_us/audio/test.tar.gz
