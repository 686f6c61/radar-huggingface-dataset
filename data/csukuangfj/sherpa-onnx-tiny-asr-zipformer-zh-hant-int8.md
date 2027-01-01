# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant-int8

## Resumen

`sherpa-onnx-tiny-asr-zipformer-zh-hant-int8` es un paquete de modelos ONNX para reconocimiento automatico del habla (ASR) en chino, exportado por `csukuangfj` dentro del ecosistema sherpa-onnx. Deriva del checkpoint chino de `TelegramMessenger/TinyASR`, una arquitectura Zipformer de tipo transducer (encoder, decoder y joiner) pensada para ser ligera y desplegable en entornos con recursos limitados. El paquete se publica en formato int8 para el encoder y el joiner, manteniendo el decoder recurrente en FP32.

El modelo resuelve la transcripcion de audio en chino con un consumo de recursos bajo y una integracion directa en aplicaciones locales o en servidor mediante ONNX Runtime. Esta orientado a variante tradicional de chino (`zh-Hant`) segun la nomenclatura del identificador, aunque la model card solo declara `zh` como idioma. Su relevancia actual radica en que permite ASR embebido y en tiempo real en dispositivos modestos, sin depender de APIs en la nube.

El repositorio ocupa aproximadamente 0,2 GB y contiene los grafos ONNX exportados, el fichero de tokens y la licencia Apache 2.0. La exportacion la realiza sherpa-onnx con su script `scripts/tiny_asr/export_onnx.py` y cuantizacion dinamica de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer ASR: encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por frames de audio, no de contexto textual) |
| Tipos de cuantizacion | INT8 dinamica en encoder y joiner; decoder en FP32 |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`) mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Zipformer en configuracion transducer (encoder-decoder con joiner), el esquema habitual en los modelos de la familia k2-fsa. El encoder consume las caracteristicas acusticas, el decoder recurrente modela el historial de tokens y el joiner combina ambos para producir la prediccion. El paquete no entrena nada por si mismo: se obtiene a partir del checkpoint des-cuantizado en float32 del modelo chino de `TelegramMessenger/TinyASR`, cuyo SHA-256 se documenta en la model card (`f875fb6aae8cde09a5df1f503e88560db878f52d5c324ba59590c3938f0bdb15`).

La exportacion a ONNX la lleva a cabo sherpa-onnx mediante `scripts/tiny_asr/export_onnx.py`, aplicando cuantizacion dinamica de ONNX Runtime para generar los ficheros `*.int8.onnx` a partir de los grafos FP32. El decoder recurrente se mantiene en FP32 por estabilidad numerica, por lo que la inferencia debe emparejar `decoder.onnx` con `encoder.int8.onnx` y `joiner.int8.onnx`. La conversion de `tokens.json` a `tokens.txt` tambien forma parte del proceso. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo poco habitual en modelos ASR.

## Capacidades

- Reconocimiento automatico del habla en chino (etiqueta `zh`), con nomenclatura de variante tradicional en el nombre del repositorio.
- Transcripcion de audio mediante pipeline transducer con encoder, decoder y joiner.
- Inferencia local con ONNX Runtime, sin dependencia de servicios en la nube.
- Ejecucion con cuantizacion INT8 en encoder y joiner para reducir huella de memoria y coste computacional.
- Compatibilidad con sherpa-onnx en builds que incluyan soporte de TinyASR Zipformer (PR 4641 del repositorio sherpa-onnx).
- No se documentan capacidades de tool calling, agentes, vision, audio comprensivo, traduccion ni modo de razonamiento; es un modelo puramente de transcripcion.

## Casos de uso

- Subtitulado en tiempo real en aplicaciones de videoconferencia o streaming en chino: el modelo transducer procesa frames de audio de forma incremental y el paquete INT8 reduce el coste en CPU, lo que permite generar subtitulos con latencia baja en equipos sin GPU dedicada.
- Transcripcion de notas de voz en aplicaciones moviles o de escritorio: al ocupar alrededor de 0,2 GB y ejecutarse sobre ONNX Runtime, puede integrarse en clientes nativos para convertir grabaciones de voz en texto sin enviar audio a terceros.
- Asistentes de voz locales para mandos o interfaces de usuario: integrado en un pipeline de captura de audio y activacion por palabra clave, el modelo transcribe comandos en chino en el propio dispositivo.
- Indexacion y busqueda de archivos de audio en archivos historicos: un proceso por lotes con sherpa-onnx puede transcribir grandes colecciones de grabaciones para generar metadatos y habilitar busqueda textual sobre el contenido hablado.
- Accesibilidad para personas con discapacidad auditiva: la transcripcion local permite mostrar texto en pantalla en aulas, reuniones o servicios de atencion presencial sin depender de conectividad.
- Procesamiento previo en pipelines de analitica de llamadas: la transcripcion sirve como entrada a etapas posteriores de clasificacion, resumen o extraccion de entidades, ejecutandose en el mismo servidor o en el borde para reducir costes de transferencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,2 GB, por lo que la huella de memoria es muy reducida; no se dispone de cifras exactas de VRAM ni de RAM por componente.
- GPU recomendadas: no se especifican; al tratarse de ONNX Runtime con grafos INT8, el modelo esta pensado para ejecutarse en CPU, aunque puede acelerarse en GPU mediante los proveedores de ejecucion de ONNX Runtime si estan disponibles.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con soporte de ONNX Runtime, dado el tamano reducido del paquete; tambien es viable en CPU de portatiles y dispositivos embebidos.
- Opciones de despliegue: sherpa-onnx (requiere una build con soporte de TinyASR Zipformer, PR 4641), ONNX Runtime directamente y cualquier runtime compatible con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zipformer-zh-hant-int8 | no disponible | no aplica (ASR) | no disponible | Apache 2.0 | Hugging Face, ONNX + sherpa-onnx |
| TelegramMessenger/TinyASR (checkpoint original) | no disponible | no aplica (ASR) | no disponible | no disponible en la informacion | Hugging Face, safetensors float32 dequantized |
| Otras variantes sherpa-onnx Zipformer en chino | no disponible | no aplica (ASR) | no disponible | Apache 2.0 en la mayoria de las variantes publicadas | Hugging Face, ONNX |

La comparativa se limita al modelo base y a otras variantes del mismo ecosistema porque la informacion proporcionada no incluye datos de rendimiento ni de parametros de alternativas externas.

## Limitaciones y advertencias

- Solo cubre chino (`zh`); no se documenta soporte multilingue ni de otros idiomas.
- La variante tradicional se refleja en el nombre del repositorio (`zh-hant`), pero la model card solo declara `zh`; conviene validar el rendimiento real en textos tradicionales y simplificados antes de produccion.
- Como todo modelo ASR, existe riesgo de errores de transcripcion en audio con ruido, acentos marcados, habla solapada o vocabulario tecnico no visto en entrenamiento.
- No se dispone de datos de entrenamiento, sesgos conocidos ni evaluaciones publicadas; no hay evidencia cuantitativa de calidad para decidir su uso en produccion.
- La cuantizacion INT8 es dinamica y puede introducir perdida de precision frente al checkpoint FP32 original.
- El decoder debe mantenerse en FP32 y emparejarse con `encoder.int8.onnx` y `joiner.int8.onnx`; mezclar ficheros de distintas configuraciones puede romper la inferencia.
- Se requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641); builds antiguas no cargaran el modelo.
- La licencia Apache 2.0 permite uso comercial con atribucion y aviso de cambios, pero conviene verificar la licencia del modelo base `TelegramMessenger/TinyASR`, ya que la model card remite a la licencia upstream.
- El numero de descargas registrado es 0 y el modelo se publico en diciembre de 2026; su madurez y soporte comunitario son practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint float32 de chino: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/cmn_hans_cn/audio/test.tar.gz
- Licencia Creative Commons BY 4.0: https://creativecommons.org/licenses/by/4.0/
