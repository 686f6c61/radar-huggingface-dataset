# efwfe/TinyASR-ONNX

## Resumen

TinyASR-ONNX es un repositorio de conversiones a ONNX de los 38 modelos de reconocimiento automático del habla (ASR) publicados por TelegramMessenger en el proyecto TinyASR: 26 paquetes Zapformer y 12 paquetes Zipformer. El autor, efwfe, empaqueta cada modelo en tres precisiones (FP32, INT8 dinamico y INT8 estatico QDQ) junto con su tokenizador y metadatos, pensados para inferencia offline con contexto completo.

El problema que resuelve es la ausencia de artefactos ONNX listos para produccion de los modelos TinyASR originales, que se distribuyen en formato nativo de entrenamiento. Con esta conversion se pueden ejecutar en `onnxruntime` (CPU o GPU) sin depender de frameworks de Python pesados, lo que facilita el despliegue en servidores, contenedores y dispositivos con recursos limitados: la variante INT8 estatica reduce el encoder de 223 MB a 64 MB en el paquete `en-ru-uk`.

Es relevante ahora porque la cuantizacion estatica QDQ, calibrada sobre 32 clips de LibriSpeech a 16 kHz, mantiene velocidades de 186-199x en GPU T4 con un cuarto del tamano del modelo FP32, mientras que la cuantizacion dinamica degrada gravemente el rendimiento en GPU (21-25x). El repositorio ocupa 15,8 GB en total al contener las 38 variantes en tres precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (encoder-decoder-joiner, familia transducer) |
| Parametros totales | no disponible (el encoder FP32 mide 223-245 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (inferencia offline con contexto completo) |
| Tipos de cuantizacion | FP32, INT8 dinamico, INT8 estatico QDQ |
| Idiomas soportados | no disponibles (existe un paquete multimedia `en-ru-uk` y otro mono-idioma `bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx` y sus variantes `.int8.onnx` y `.static_int8.onnx`) |

## Arquitectura y entrenamiento

Cada paquete sigue la estructura transducer de tres componentes: `encoder.onnx`, `decoder.onnx` y `joiner.onnx`. Los encoders Zapformer y Zipformer son modelos de atencion con convoluciones eficientes orientados a ASR multilingue de corta y larga duracion; el paquete `en-ru-uk` cubre tres idiomas y el `bn` uno solo. El repositorio no documenta los datos de entrenamiento originales, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion reside en el repositorio de origen TelegramMessenger/TinyASR.

La innovacion tecnica del repositorio es el pipeline de cuantizacion: para cada uno de los 38 paquetes se generan tres variantes, y la variante estatica QDQ se calibra sobre 32 clips de LibriSpeech de 16 kHz. Los scripts de exportacion, cuantizacion, inferencia y benchmarking estan incluidos en el directorio `scripts/` del repositorio. No se documentan innovaciones arquitectonicas propias del autor de la conversion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion del audio a texto) con inferencia offline de ventana completa.
- Soporte multidimensional: 26 paquetes Zapformer y 12 paquetes Zipformer, con modelos multilingues (por ejemplo `en-ru-uk`) y monolingues (`bn`).
- Ejecucion en CPU y GPU mediante ONNX Runtime (`onnxruntime-gpu`), con tres niveles de cuantizacion seleccionables por precision.
- Incluye tokenizador (`tokens.json`) y metadatos (`meta.json`) para cada paquete.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modos de razonamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo procesa audio completo en una pasada con contexto completo, y la variante `static_int8` reduce el encoder a 64 MB para desplegarlo en servidores modestos.
- Subtitulado de video en batch: sobre 30 segundos de audio el paquete FP32 alcanza 333,9x en T4, lo que permite transcribir horas de material en minutos.
- Atencion al cliente con transcripcion en tiempo casi real: con 21-25x en CPU y 186-199x en GPU T4 para INT8, puede integrarse en plataformas de call center sin depender de servicios externos.
- Aplicaciones multilingues europeas y del sur de Asia: el paquete `en-ru-uk` cubre ingles, ruso y ucraniano, y el paquete `bn` bengali, util para transcripcion en productos multilingues.
- Inferencia en el borde o en contenedores sin framework de deep learning: al usar ONNX Runtime ligero, se puede ejecutar en entornos donde instalar PyTorch no es viable.
- Pipeline de investigacion en ASR: los 38 paquetes permiten comparar Zapformer frente a Zipformer en el mismo runtime y bajo las mismas precisiones, con los scripts de benchmarking incluidos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de latencia sobre audio de 30 segundos, comparando GPU Tesla T4 y CPU:

| Modelo | Precision | Tamano encoder | GPU total (ms) | GPU (x tiempo real) | CPU total (ms) | CPU (x tiempo real) |
|---|---|---:|---:|---:|---:|---:|
| `en-ru-uk` | FP32 | 223 MB | 89,85 | 333,9x | 676,58 | 44,3x |
| `en-ru-uk` | Static QDQ INT8 | 64 MB | 150,57 | 199,2x | 1175,96 | 25,5x |
| `en-ru-uk` | Dynamic INT8 | 64 MB | 1408,02 | 21,3x | 1320,03 | 22,7x |
| `bn` | FP32 | 245 MB | 108,83 | 275,7x | 893,90 | 33,6x |
| `bn` | Static QDQ INT8 | 68 MB | 160,81 | 186,6x | 1195,75 | 25,1x |
| `bn` | Dynamic INT8 | 68 MB | 1194,02 | 25,1x | 1445,14 | 20,8x |

No se publican resultados de benchmarks de calidad de transcripcion (WER, CER u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el encoder FP32 ocupa 223-245 MB; INT8 64-68 MB. El pico de VRAM total incluye decoder y joiner, no cuantificados en la informacion disponible.
- GPU recomendadas: el benchmark usa una Tesla T4; no se documentan otras.
- GPU consumer: probablemente cabe en cualquier RTX con 4 GB de VRAM o más; no hay confirmacion en la informacion proporcionada.
- Despliegue: `onnxruntime-gpu` o `onnxruntime` CPU, con el script `scripts/infer_onnx.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: sobre 30 s de audio, 89,85 ms en T4 con FP32 (333,9x) y 676,58 ms en CPU con FP32 (44,3x). En INT8 estatico, 150,57 ms en GPU y 1175,96 ms en CPU.
- Consumo de disco: el repositorio completo ocupa 15,8 GB.

## Comparativa con modelos similares

| Modelo | Origen | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyASR-ONNX | efwfe (conversion) | Zapformer/Zipformer transducer | no disponible (paquetes `en-ru-uk`, `bn`) | Apache 2.0 | ONNX FP32/INT8 | 38 paquetes en este repo |
| TinyASR original | TelegramMessenger | Zapformer/Zipformer | no disponible | no especificado en esta ficha | peso nativo | Hugging Face (TelegramMessenger/TinyASR) |
| Whisper (referencia) | OpenAI | encoder-decoder transformer | multiples | MIT | safetensors/GGUF | amplia |

No se dispone de datos comparativos de calidad de transcripcion entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican metricas de calidad de transcripcion (WER/CER), por lo que la precision real de los 38 paquetes es desconocida.
- La cuantizacion dinamica INT8 penaliza gravemente el rendimiento en GPU (de 333,9x a 21,3x en `en-ru-uk`); se recomienda la variante estatica QDQ si se requiere GPU.
- La calibracion de la cuantizacion estatica se realizo solo con 32 clips de LibriSpeech (ingles), lo que puede sesgar el comportamiento de los paquetes multilingues como `bn` o `en-ru-uk`.
- El repositorio no incluye una lista completa de idiomas por paquete; solo se mencionan `en-ru-uk` y `bn` de forma explicita.
- La inferencia esta pensada para contexto completo/offline; no se documenta modo streaming.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar que la licencia de los modelos TinyASR originales sea compatible.
- El autor del repositorio no publica informacion sobre sesgos linguisticos ni riesgo de alucinacion en la transcripcion.
- Repositorio recien creado (descargas y likes en 0), sin validacion comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efwfe/TinyASR-ONNX
- Repositorio original TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
