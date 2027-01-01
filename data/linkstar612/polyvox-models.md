# linkstar612/polyvox-models

## Resumen

`linkstar612/polyvox-models` es un repositorio espejo de los pesos que la aplicación de escritorio Polyvox descarga en tiempo de ejecución. No contiene un modelo entrenado desde cero, sino un conjunto de grafos ONNX cuantizados a INT8 producidos internamente a partir de checkpoints de terceros con licencias que permiten su redistribución. La función del repositorio es servir los pesos a usuarios de China continental, donde el asset original alojado en GitHub Releases resultaba poco fiable.

El paquete cubre cuatro tareas de voz y texto: detección de actividad de voz (VAD), identificación de idioma (LID), reconocimiento automático de habla (ASR) y traducción automática. Los componentes proceden de FireRedTeam (FireRedVAD, FireRedLID y FireRedASR2-AED, Apache-2.0) y de Meta AI (M2M-100 1.2B para traducción, MIT). Los idiomas declarados son chino, inglés y japonés.

El repositorio pesa 19,2 GB y se publica bajo Apache-2.0. Su valor práctico es que ofrece grafos ONNX listos para usar con los ficheros auxiliares (vocabulario y estadísticas CMVN) que los originales no proporcionan en formato consumible por un runtime ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: encoder-decoder transformer (M2M-100 1.2B, FireRedASR2-AED, FireRedLID) y detector de voz (FireRedVAD); exportados a ONNX |
| Parametros totales | No disponible de forma agregada; el componente mayor es M2M-100 1.2B (1.200 millones en el checkpoint original) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámica sobre las matrices de multiplicación (MatMul) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache-2.0 (repo); componentes upstream MIT (M2M-100) y Apache-2.0 (FireRed) |
| Formato de pesos | ONNX, con sidecars JSON para vocabulario y estadísticas CMVN |

Tamaños de los ficheros principales:

| Ruta | Tamano | Upstream |
|---|---|---|
| `m2m100/encoder_model_int8.onnx` | 612 MB | facebook/m2m100_1.2B |
| `m2m100/decoder_model_int8.onnx` | 835 MB | facebook/m2m100_1.2B |
| `m2m100/tokenizer.json` | 7,7 MB | facebook/m2m100_1.2B |
| `fireredlid/fireredlid_encoder/fireredlid_encoder.onnx` | 1,2 GB | FireRedLID |
| `fireredlid/fireredlid_decoder/fireredlid_decoder.onnx` | 177 MB | FireRedLID |
| `fireredasr/fireredasr_encoder/fireredasr_encoder.onnx` | 1,2 GB | FireRedASR2-AED |
| `fireredasr/fireredasr_decoder/fireredasr_decoder.onnx` | 481 MB | FireRedASR2-AED |
| `fireredasr/fireredasr_ctc_head.onnx` | 11 MB | Capa CTC de k2-fsa/sherpa-onnx |
| `fireredvad_aed.onnx` | 2,3 MB | FireRedVAD |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: exporta a ONNX checkpoints ya entrenados y aplica cuantización dinámica INT8 a las operaciones MatMul. En el caso de los módulos FireRed, cada repositorio upstream publica únicamente `model.pth.tar`, un `cmvn.ark` de Kaldi y un `dict.txt`; aquí se exportan los grafos, se dividen en la frontera encoder/decoder con formas de entrada fijas y se cuantizan. El detector VAD es una reexportación en opset 17 con las estadísticas CMVN compiladas dentro del grafo.

La cabeza CTC de FireRedASR2-AED se obtiene recortando la capa de salida CTC de la exportación INT8 `sherpa-onnx-fire-red-asr2-ctc-zh_en-int8-2026-02-25` de k2-fsa, con los pesos sin modificar y añadiendo un ArgMax a la salida. Para M2M-100 1.2B se exporta a ONNX, se divide en encoder y decoder y se cuantiza igual.

Un detalle técnico relevante es la necesidad de los dos ficheros JSON auxiliares: transportan el vocabulario y las estadísticas CMVN, sin las cuales los grafos no son utilizables, porque el upstream los distribuye como `cmvn.ark` y `dict.txt` de formato Kaldi, que ningún runtime ONNX lee. No se dispone de información sobre conjuntos de datos de entrenamiento, número de tokens ni procesos de RLHF o DPO.

## Capacidades

- Detección de actividad de voz (VAD) mediante FireRedVAD, con CMVN integrado en el grafo.
- Identificación de idioma entre chino, inglés y japonés (FireRedLID).
- Reconocimiento automático de habla con salida AED (attention encoder-decoder) y ruta CTC alternativa para FireRedASR2-AED.
- Traducción automática con M2M-100 1.2B en las tres direcciones entre zh, en y ja permitidas por el modelo multilingüe.
- Ejecución en runtime ONNX sin dependencias de Kaldi para vocabulario o normalización.
- Ingesta mediante una única URL base, ya que las rutas del repositorio replican las relativas que usa la aplicación.
- No se documentan capacidades de tool calling, agentes, visión ni audio de síntesis.

## Casos de uso

- Subtitulado y transcripción de reuniones multilingües: encadenar VAD, LID y ASR para segmentar audio, detectar el idioma de cada tramo y transcribir en chino, inglés o japonés con grafos ONNX de tamaño moderado.
- Traducción de conversaciones técnicas: usar M2M-100 INT8 para traducir las transcripciones entre zh, en y ja sin salir de un pipeline local.
- Atención al cliente en centros de llamadas: FireRedVAD filtra silencio antes de invocar ASR, lo que reduce el cómputo por minuto de audio y facilita el batching.
- Investigación reproducible en ASR: los sidecars JSON y los grafos con formas fijas permiten reproducir exactamente la exportación y comparar INT8 frente a FP32 del checkpoint original.
- Despliegue en entornos con acceso restringido a GitHub Releases: el espejo en Hugging Face evita fallos de descarga en China continental mediante un cambio de URL base.
- Evaluación de modelos de voz en aplicaciones de escritorio: la aplicación Polyvox puede descargar selectivamente el componente necesario (por ejemplo, solo VAD y LID) sin bajar los 19,2 GB completos.
- Pipelines de datos para entrenamiento: transcribir y traducir grandes corpus de audio en chino o japonés con los grafos INT8 y los vocabularios incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, BLEU ni latencias, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: los componentes ONNX INT8 suman del orden de 4,5 GB en el caso de encoder/decoder de ASR y algo más de 1,4 GB para M2M-100; la ejecución secuencial por etapas permite no cargar todo a la vez.
- GPU recomendadas: cualquier GPU con soporte de ejecución ONNX Runtime (CUDA o DirectML) y al menos 6 GB de VRAM para correr ASR y traducción en la misma máquina; GPUs de clase H100 o A100 no aportan beneficios específicos documentados más allá del throughput.
- Cabe en GPUs de consumo: modelos de 8 GB o más pueden alojar los grafos INT8; los componentes individuales (VAD, LID) caben en equipos con 2 a 4 GB.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML); no se documentan integraciones con vLLM, llama.cpp ni Ollama, que no son aplicables a grafos de voz.
- Latencia y throughput: no disponibles en la información proporcionada; los grafos tienen formas de entrada fijas, lo que simplifica el batching pero obliga a respetar esas formas.
- La cuantización dinámica INT8 se aplica solo a MatMul, por lo que cabe esperar un ahorro de memoria cercano a la mitad en pesos frente a FP32, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| `linkstar612/polyvox-models` | Suite VAD + LID + ASR + traducción exportada a ONNX INT8 | zh, en, ja | Apache-2.0 (repo), MIT y Apache-2.0 (upstream) | ONNX + JSON |
| `Xenova/nllb-200-distilled-600M` | Traducción | multilingüe amplio | CC-BY-NC-4.0 | ONNX |
| FireRedTeam (repo original) | ASR, LID y VAD en PyTorch | zh, en | Apache-2.0 | `.pth.tar` + Kaldi |
| k2-fsa/sherpa-onnx FireRedASR2 CTC INT8 | ASR | zh, en | Apache-2.0 | ONNX |

La diferencia clave frente a NLLB-200 es la licencia: NLLB-200 es CC-BY-NC-4.0 y el autor del repositorio indica explícitamente que no lo puede alojar ni espejar. Frente a los repositorios originales de FireRed y de k2-fsa, este espejo añade los sidecars JSON y la división encoder/decoder con formas fijas, aunque no aporta mejoras de precisión ni benchmarks propios. Los datos de calidad comparada no están disponibles.

## Limitaciones y advertencias

- No es un modelo único: es un paquete de grafos de procedencia distinta (Meta AI y FireRedTeam) empaquetados bajo una licencia común de repositorio; el uso comercial exige conservar los avisos MIT y Apache-2.0 de los upstream.
- Los grafos tienen formas de entrada fijas impuestas en la exportación; no admiten longitudes variables sin reprocesar.
- Los sidecars JSON son imprescindibles: sin `fireredlid.json` y `fireredasr.json` los grafos no funcionan por falta de vocabulario y estadísticas CMVN.
- Los idiomas cubiertos son únicamente zh, en y ja; no hay soporte documentado para otras lenguas.
- La cuantización INT8 dinámica sobre MatMul no viene acompañada de evaluación publicada de la degradación de WER o BLEU, por lo que el error inducido es desconocido.
- No se publican resultados de benchmarks, sesgos ni tasas de alucinación; para aplicaciones en producción habría que evaluar con corpus propios.
- El componente Sortformer INT8 queda fuera del repositorio por cuestiones de atribución de la conversión, y NLLB-200 se descarga desde su repo original bajo licencia no comercial; no se debe asumir una cobertura de tareas más amplia que la listada.
- El repositorio no registra descargas ni interacciones y está creado en agosto de 2026, por lo que su mantenimiento continuado no está acreditado.
- El texto de la model card remite a un arXiv 2603.10420 para FireRed; dicha referencia debe verificarse antes de citarla en publicaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/linkstar612/polyvox-models
- Aplicación Polyvox: https://getpolyvox.com
- FireRedTeam en Hugging Face: https://huggingface.co/FireRedTeam
- facebook/m2m100_1.2B: https://huggingface.co/facebook/m2m100_1.2B
- k2-fsa/sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Paper citado en la model card (FireRed): arXiv 2603.10420
