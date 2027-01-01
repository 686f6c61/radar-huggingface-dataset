# csukuangfj/sherpa-onnx-tiny-asr-zipformer-en

## Resumen

sherpa-onnx-tiny-asr-zipformer-en es una exportación a ONNX del modelo TinyASR de TelegramMessenger (checkpoint multilingüe en-es-it-pt), preparada por csukuangfj para su uso con sherpa-onnx en tareas de reconocimiento automático del habla (ASR). El modelo emplea una arquitectura Zipformer, un transformer variante con codificador de resolución multi-escala típico de la familia k2-fsa/sherpa-onnx, y se distribuye en grafos ONNX (encoder, decoder y joiner) con versiones cuantizadas a int8.

El propósito del artefacto es ofrecer un reconocedor de voz en inglés ligero y desplegable en entornos de producción o dispositivos con recursos limitados mediante el runtime sherpa-onnx. Aunque el checkpoint original cubre cuatro idiomas (inglés, español, italiano y portugués), esta exportación está etiquetada y orientada al inglés. Su relevancia reciente radica en la disponibilidad de soporte nativo para TinyASR Zipformer en sherpa-onnx (PR 4641), lo que permite inferencia local sin depender de frameworks pesados.

No se proporcionan en la información disponible el número exacto de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer multi-escala, familia k2-fsa/sherpa-onnx); encoder, decoder y joiner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y quantizacion dinamica int8 (ONNX Runtime) |
| Idiomas soportados | Ingles (etiquetado); checkpoint base entrenado en en-es-it-pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos encoder, decoder y joiner; ficheros *.int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, empleada por sherpa-onnx para ASR y caracterizada por un encoder con bloques a distintas resoluciones temporales que reducen el coste computacional frente a transformers estándar. La exportación divide el modelo en tres grafos ONNX: encoder, decoder y joiner, siguiendo el esquema típico de modelos transducer (RNN-T). El script de exportación (`scripts/tiny_asr/export_onnx.py`) genera los grafos FP32 y aplica cuantización dinámica de ONNX Runtime para producir los ficheros int8; además convierte `tokens.json` a `tokens.txt`.

El checkpoint de origen es el multilingüe en-es-it-pt de TelegramMessenger/TinyASR (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura Zipformer y la cuantización int8.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio convertido a PCM de 16 bits.
- Inferencia transducer (encoder-decoder-joiner) apta para streaming o reconocimiento por lotes según la configuración de sherpa-onnx.
- Ejecución mediante ONNX Runtime, con variantes FP32 e int8 para equilibrar precisión y recursos.
- Integración nativa con sherpa-onnx (build con soporte TinyASR Zipformer, PR 4641).
- No se documentan capacidades de visión, audio más allá de ASR, tool calling, agentes ni modo de razonamiento.
- Capacidad multilingüe potencial limitada al checkpoint base (en-es-it-pt), si bien la exportación se etiqueta para inglés.

## Casos de uso

- Transcripción local en dispositivos con recursos limitados: los grafos ONNX int8 permiten ejecutar ASR en CPU o GPU modestas sin depender de la nube, usando sherpa-onnx como runtime.
- Subtitulado y transcripción de reuniones en inglés: el modelo transducer puede alimentar pipelines de audio PCM de 16 bits para generar transcripciones en tiempo casi real.
- Integración en aplicaciones de escritorio o móviles: al distribuirse como ONNX, puede embeberse en aplicaciones nativas mediante los bindings de sherpa-onnx (C++, Python, etc.).
- Preprocesado de voz para asistentes de voz: sirve como primer eslabón (voz a texto) antes de un modelo de lenguaje o un sistema de comandos.
- Evaluación comparativa de ASR ligero: útil como referencia para medir latencia y precisión de modelos Zipformer cuantizados frente a alternativas.
- Servicios de transcripción por lotes en servidores sin GPU: la cuantización int8 reduce el consumo de memoria y permite procesar ficheros de audio en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB, lo que da una cota superior del tamaño de los artefactos, pero no de la memoria en ejecución.
- GPU recomendadas: no disponibles en la información proporcionada; al ser ONNX con cuantización int8, es apto para ejecución en CPU y en GPU consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del repositorio (0,5 GB), pero no se confirma con datos oficiales.
- Opciones de despliegue: sherpa-onnx (runtime previsto, con soporte TinyASR Zipformer vía PR 4641) y ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX, 0,5 GB) |
| TelegramMessenger/TinyASR (checkpoint base) | no disponible | no disponible | no disponible | Apache 2.0 (según exportación) | Hugging Face |
| Otras exportaciones sherpa-onnx Zipformer | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo entrenado en en-es-it-pt, puede presentar sesgos propios del dataset de origen, no especificado.
- Riesgo de alucinación: en ASR, existe riesgo de transcripciones erróneas o inventadas ante audio ruidoso o fuera de dominio; no se aportan tasas de error.
- Limitaciones de contexto o idioma: la exportación está etiquetada para inglés, aunque el checkpoint base cubre más idiomas; la longitud de contexto de audio no está documentada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero se remite a la LICENSE del modelo upstream.
- Caveats para producción: requiere una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); el audio debe convertirse a PCM de 16 bits; no se han publicado métricas de precisión ni latencia, por lo que conviene validar en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-en
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint base (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/en_us/audio/test.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
