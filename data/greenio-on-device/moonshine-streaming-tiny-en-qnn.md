# GreenIO-On-Device/moonshine-streaming-tiny-en-qnn

## Resumen

Moonshine Streaming Tiny EN QNN es una distribucion optimizada del modelo de reconocimiento automatico del habla (ASR) `moonshine-ai/moonshine-streaming-tiny`, publicada por el usuario GreenIO-On-Device. El modelo base pertenece a la familia Moonshine de Moonshine AI, disenada especificamente para transcripcion de voz en tiempo real con baja latencia, a diferencia de arquitecturas ASR clasicas como Whisper que procesan ventanas de audio fijas de 30 segundos. Esta variante concreta se distribuye en formato ONNX y esta preparada para ejecutarse sobre los aceleradores Hexagon NPU de las plataformas Qualcomm QCS6490, QCS8275 y QCS9075 mediante el runtime QNN.

La relevancia de esta publicacion radica en su orientacion a despliegue en dispositivo (on-device): permite ejecutar ASR en ingles sobre hardware embebido Qualcomm sin depender de la nube, lo que resulta util en escenarios de privacidad, conectividad intermitente o coste por inferencia. El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo licencia MIT, lo que facilita su integracion en productos comerciales.

La informacion disponible en la model card es muy escasa: se limita a metadatos (licencia, modelo base, idioma, pipeline y etiquetas de plataforma). No se detallan arquitectura interna, regimen de entrenamiento, metricas ni procedimiento de conversion a QNN, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine Streaming Tiny, orientado a ASR en streaming) |
| Parametros totales | no disponible (el modelo base se denomina "tiny"; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming, sin ventana de contexto textual publicada) |
| Tipos de cuantizacion | no disponible (distribucion ONNX/QNN; el nivel de cuantizacion no se especifica) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors (tags del repositorio) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni el proceso de entrenamiento. Por el nombre y las etiquetas se deduce que se trata de un modelo ASR orientado a streaming, es decir, capaz de transcribir audio de forma incremental a medida que llega, en lugar de requerir un segmento completo antes de emitir texto. El modelo base es `moonshine-ai/moonshine-streaming-tiny`, de Moonshine AI, pero esta publicacion no aporta detalles sobre numero de capas, dimensiones ocultas, tipo de encoder/decoder ni volumen de datos de entrenamiento.

Tampoco se especifica si hubo ajuste fino, destilacion, RLHF ni que tecnica de conversion se aplico para generar los artefactos ONNX y QNN. Las etiquetas indican compatibilidad con el runtime QNN de Qualcomm y con los SoC QCS6490, QCS8275 y QCS9075, lo que sugiere una compilacion especifica para el acelerador Hexagon NPU, pero el procedimiento de compilacion y los grafos resultantes no se describen.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles.
- Procesamiento de audio en streaming, adecuado para transcripcion incremental.
- Ejecucion en dispositivo sobre NPU Hexagon de Qualcomm mediante QNN.
- Distribucion en ONNX, lo que permite integracion en pipelines de inferencia ONNX Runtime.
- No se documenta soporte de tool calling, agentes, vision, audio-vision ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Transcripcion en tiempo real en dispositivos embebidos: el caracter streaming del modelo permite generar subtitulos o notas de voz conforme se captura el audio, sin esperar a cerrar un segmento completo, lo que encaja en hardware Qualcomm de bajo consumo.
- Asistentes de voz locales en ingles: al ejecutarse sobre la NPU Hexagon, puede alimentar interfaces de voz en dispositivos sin enviar audio a la nube, reduciendo latencia y preservando privacidad.
- Subtitulado de reuniones o clases en equipos con SoC QCS: la integracion via ONNX/QNN permite desplegar transcripcion en dispositivos de videoconferencia o paneles interactivos.
- Automatizacion industrial con interfaz por voz: en entornos donde la conectividad es limitada, el modelo permite dictado de ordenes o registro de incidencias por voz de forma local.
- Prototipado de aplicaciones de accesibilidad: transcripcion de voz a texto en tiempo real para personas con dificultades auditivas, ejecutada en hardware de bajo consumo.
- Evaluacion de pipelines ASR on-device: util como referencia para comparar latencia y precision de despliegues QNN frente a alternativas en CPU o GPU en plataformas Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en NPU/dispositivo, no en GPU de escritorio.
- GPU recomendadas: no aplica; el objetivo son los SoC Qualcomm QCS6490, QCS8275 y QCS9075 con acelerador Hexagon NPU.
- Compatibilidad con GPU de consumo: no documentada; el formato QNN es especifico de Qualcomm.
- Opciones de despliegue: runtime QNN de Qualcomm y ONNX Runtime (formato ONNX); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no son adecuados para un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moonshine Streaming Tiny EN QNN (este) | no disponible ("tiny") | ASR en streaming, ingles | MIT | Hugging Face, formato ONNX/QNN |
| moonshine-ai/moonshine-streaming-tiny (base) | no disponible | ASR en streaming, ingles | no disponible en esta ficha | Hugging Face |
| Whisper tiny (OpenAI) | ~39 M | ASR, ventanas de 30 s, multilingue | MIT | Hugging Face, amplia comunidad |
| Whisper base (OpenAI) | ~74 M | ASR, ventanas de 30 s, multilingue | MIT | Hugging Face, amplia comunidad |

La comparacion con Whisper se ofrece como referencia de categoria ASR de tamano pequeno; los datos de parametros de Whisper son publicos y ampliamente conocidos, mientras que los del modelo base Moonshine no se detallan en la informacion proporcionada. No se dispone de metricas comparativas de error (WER) para este modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion multilingue.
- La model card no documenta sesgos, dominio de entrenamiento ni condiciones acusticas evaluadas, por lo que el rendimiento en ruido, acentos o dominios especializados es desconocido.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR; sin metricas publicadas no puede acotarse.
- La distribucion esta acoplada a plataformas Qualcomm concretas (QCS6490, QCS8275, QCS9075) y al runtime QNN; no es portable a otras NPU o GPU sin reconversion.
- No se especifica el nivel de cuantizacion ni la perdida de precision asociada a la conversion QNN.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Moonshine por si impusieran requisitos adicionales no reflejados en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/moonshine-streaming-tiny-en-qnn
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
