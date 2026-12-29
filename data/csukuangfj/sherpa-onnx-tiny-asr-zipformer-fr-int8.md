# csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8` es un paquete de modelos ONNX para reconocimiento automatico del habla (ASR) en idioma frances, derivado del punto de control de cuantizacion de TinyASR de Telegram Messenger (`TelegramMessenger/TinyASR`, checkpoint `fr-de` des-cuantizado). El paquete ha sido exportado y cuantizado por el usuario `csukuangfj` mediante `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, produciendo ficheros `encoder.int8.onnx`, `joiner.int8.onnx` y `decoder.onnx` (este ultimo mantenido en FP32).

El modelo resuelve el despliegue de ASR frances de baja latencia en entornos con recursos limitados (CPU, movil, edge), ya que ofrece una arquitectura Zipformer de tipo transductor y un tamano de repositorio de apenas 0,1 GB en precision mixta INT8/FP32. Es relevante ahora porque permite integrar ASR offline en aplicaciones sin dependencia de servicios en la nube, con soporte nativo en las builds recientes de sherpa-onnx (PR 4641) y con la licencia GPL-3.0 heredada del modelo base.

La informacion publicada no detalla el numero exacto de parametros, la longitud de contexto ni los datos de entrenamiento del checkpoint original; estos datos quedan marcados como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transductor ASR con encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de audio de entrada en sherpa-onnx) |
| Tipos de cuantizacion | INT8 dinamico (ONNX Runtime) para encoder y joiner; decoder en FP32 |
| Idiomas soportados | Frances (fr) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`, `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer de tipo transductor (*transducer* o RNNT), compuesta por tres subgrafos —encoder, decoder y joiner— que han sido exportados a ONNX desde el checkpoint FP32 `fr-de/model.dequantized.safetensors` de `TelegramMessenger/TinyASR` (SHA-256 `19893e6e4377780f2636779680c6eedee512498f2fb7038c7a78d9e093e5c70b`). La cuantizacion se ha aplicado con cuantizacion dinamica de ONNX Runtime, produciendo `*.int8.onnx` a partir de los grafos FP32. Segun la model card, el decoder recurrente se mantiene en FP32 para preservar precision y el paquete debe usarse combinando `decoder.onnx` con `encoder.int8.onnx` y `joiner.int8.onnx`.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del checkpoint base `TelegramMessenger/TinyASR`. El exporter convierte el `tokens.json` upstream a `tokens.txt` para su uso con sherpa-onnx.

## Capacidades

- Reconocimiento automatico del habla en frances (transcripcion de audio a texto).
- Inferencia de tipo transductor (encoder-decoder-joiner) compatible con el runtime sherpa-onnx.
- Ejecucion nativa sin GPU mediante cuantizacion INT8 del encoder y el joiner.
- Soporte para audio de 16 bits PCM a 16 kHz (segun el ejemplo de FLEURS de la model card).
- Soporte en builds de sherpa-onnx con TinyASR Zipformer (PR 4641).
- No se documentan capacidades multilingues (solo fr), ni tool calling, ni vision, ni agentes, ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo de videos y streaming en frances: el modelo transcribe audio PCM 16 kHz con baja huella de memoria (0,1 GB), lo que permite ejecutarlo en CPU o en dispositivos edge durante la reproduccion.
- Transcripcion offline en aplicaciones moviles: al ser ONNX INT8 sin dependencias externas de inferencia, puede empaquetarse dentro de apps Android o iOS mediante sherpa-onnx para dictado por voz en frances.
- Atencion al cliente con enrutamiento por voz: el modelo puede pretranscribir llamadas o mensajes de voz en frances para alimentar un clasificador de intenciones o un buscador, reduciendo costes frente a APIs en la nube.
- Generacion de subtitulos para archivos corporativos (reuniones, formacion, podcasts): permite procesar lotes de audio en un servidor CPU sin necesidad de GPU dedicada.
- Investigacion en ASR de bajo recurso: al ser derivado de TinyASR y acompanar a un checkpoint `fr-de`, es adecuado como punto de partida para experimentos de destilacion, cuantizacion o adaptacion de dominio en frances.
- Pipeline de accesibilidad en tiempo real: transcripcion de audio en dispositivos tipo Raspberry Pi o mini-PC para aplicaciones asistivas con latencia controlada por el propio tamano del modelo.
- Benchmarking de sherpa-onnx: el paquete incluye `tokens.txt` y ficheros ONNX estandar, por lo que sirve como ejemplo reproducible para validar builds de sherpa-onnx y comprobar el comportamiento de la cuantizacion INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser modelos ONNX de 0,1 GB en precision mixta INT8/FP32, la huella de memoria en RAM es muy reducida (tipicamente por debajo de 1 GB incluyendo el runtime de sherpa-onnx, aunque el dato exacto no se publica).
- GPU recomendadas: no se requieren; cualquier GPU NVIDIA con CUDA es opcional y no aparece recomendada en la model card.
- Cabe en GPU consumer: si, pero el caso natural de uso es CPU por la naturaleza INT8 y el tamano reducido.
- Opciones de despliegue: sherpa-onnx (build con soporte TinyASR Zipformer, PR 4641); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8` | Zipformer transductor ONNX INT8 | fr | no disponible | GPL-3.0 | Hugging Face |
| `TelegramMessenger/TinyASR` (base) | Zipformer transductor (checkpoint FP32/dequantized) | fr, de | no disponible | no disponible | Hugging Face |
| Otros modelos ASR franceses de sherpa-onnx | Zipformer/transductor ONNX | fr | no disponible | segun autor | Hugging Face |

El modelo se diferencia de sus alternativas principalmente por el tamano reducido (0,1 GB), el uso de cuantizacion dinamica INT8 y la participacion del checkpoint `fr-de` de TinyASR. No se han publicado datos comparativos de WER ni de rendimiento frente a otros modelos ASR en la informacion disponible.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial puede quedar sujeto a las obligaciones de copyleft de la GPL; conviene revisar el LICENSE del repositorio y del modelo base `TelegramMessenger/TinyASR` antes de integrarlo en productos propietarios.
- Solo soporta frances (`fr`); no incorpora otros idiomas aunque el checkpoint base sea `fr-de` (la model card indica que el paquete es frances).
- El decoder debe mantenerse en FP32: no se debe sustituir `decoder.onnx` por una version cuantizada sin validar, segun las instrucciones del autor.
- Requiere una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones anteriores pueden no cargar el modelo.
- No se han publicado métricas de WER, sesgos ni tasas de alucinacion en la informacion disponible.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no representados en el entrenamiento, como ocurre en cualquier modelo ASR pequeno.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-fr-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint `fr-de` de TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset FLEURS (audio de prueba, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/fr_fr/audio/test.tar.gz
