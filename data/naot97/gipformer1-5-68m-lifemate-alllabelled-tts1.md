# naot97/gipformer1.5-68M-lifemate-alllabelled-tts1

## Resumen

Gipformer 1.5 68M RNN-T (LifeMate, all-labelled) es un modelo de reconocimiento automatico del habla (ASR) en vietnamita desarrollado por el usuario naot97. Se trata de un ajuste fino completo del modelo base g-group-ai-lab/gipformer1.5-68M-rnnt, un transducer Zipformer de 68 millones de parametros implementado con el toolkit icefall. El modelo esta especializado en peticiones de asistente de voz: transcribe tanto la ultima solicitud del usuario como los turnos previos de historial conversacional.

El ajuste se realizo sobre todas las muestras etiquetadas del conjunto de entrenamiento de la Zalo AI Challenge 2026 (ultima peticion e historial de turnos de usuario) mas 1.146 clips sinteticos generados mediante TTS, sumando un total de 6.181 clips. La receta de entrenamiento replica la del modelo naot97/gipformer1.5-68M-lifemate-tts1, que si reservo subconjuntos de validacion y obtuvo un WER de 11,1 % en val_unseen.

El modelo se distribuye en formato ONNX para sherpa-onnx y en un state dict de icefall, con licencia MIT. Su relevancia radica en que es un ASR ligero (68M), desplegable en entornos con recursos limitados, orientado a comandos de voz en vietnamita y a la extraccion de nombres y negaciones en llamadas a herramientas (tool calls).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer Zipformer (RNN-T) |
| Parametros totales | 68M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por utterance) |
| Tipos de cuantizacion | no disponible (export float ONNX; cuantizacion int8 no documentada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder, decoder, joiner), state dict PyTorch de icefall |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transducer Zipformer implementada en icefall, con encoder, decoder y joiner exportados a ONNX mediante el script zipformer/export-onnx.py. El decoder emplea objetivos BPE en mayusculas y los numeros se escriben con letras. El modelo base es g-group-ai-lab/gipformer1.5-68M-rnnt (revision dd9227d), sobre el que se aplico un ajuste fino completo.

El entrenamiento uso batch 1 con acumulacion de gradiente 4, learning rate constante de 2e-5 y 3 epocas (4.635 pasos). Se aplicaron aumentacion de velocidad, ganancia, ruido y padding, junto con SpecAugment (2 mascaras de frecuencia de hasta 15 bins, hasta 4 mascaras de tiempo, p = 0,8). El conjunto de datos comprende todos los clips etiquetados del split de entrenamiento de la competicion mas 1.146 clips sinteticos TTS (tts-v1), totalizando 6.181 clips. No se reservo conjunto de validacion, por lo que el modelo liberado no dispone de WER propio honesto.

El repositorio incluye una media de pesos de los tres ultimos checkpoints (pasos 3.000, 4.000 y 4.635) en el directorio avg-last3, que el autor recomienda frente al export del ultimo paso. La evidencia sobre la receta se extrae del modelo hermano tts1: la media de checkpoints reduce el WER de 10,98 % (ultimo paso) a 10,41 % (media de los ultimos 6) en val_unseen con beam 4 y sin hotwords.

## Capacidades

- Reconocimiento automatico del habla en vietnamita para peticiones de asistente de voz.
- Transcripcion de la ultima solicitud del usuario y de los turnos previos del historial conversacional.
- Decodificacion con modified beam search (max_active_paths configurable, por ejemplo 4).
- Salida en mayusculas sin puntuacion, con numeros escritos con letras.
- Extraccion de entidades relevantes para tool calls, como nombres propios.
- Manejo de negaciones en vietnamita (por ejemplo, "khong" y "hong").
- Export ONNX compatible con sherpa-onnx para inferencia offline.
- No soporta tool calling nativo ni razonamiento multi-paso: es exclusivamente un componente ASR.

## Casos de uso

- Asistentes de voz en vietnamita: el modelo transcribe la peticion del usuario en un unico paso con beam search, adecuado para integrarse en un pipeline de comandos de voz de baja latencia.
- Extraccion de nombres para tool calls: con un WER de nombres en torno al 35 % en val_unseen (modelo hermano), sirve como primer filtro de entidades nombradas antes de un modulo de correccion o confirmacion.
- Transcripcion de historial conversacional: al entrenarse con turnos previos de usuario, permite reconstruir el contexto de una conversacion multi-turno para alimentar un LLM posterior.
- Despliegue en dispositivos con recursos limitados: sus 68M de parametros y el export ONNX permiten ejecucion en CPU o GPUs de gama baja mediante sherpa-onnx.
- Prototipado rapido de ASR en vietnamita: la licencia MIT y el formato ONNX facilitan la integracion en demos y pruebas de concepto sin coste de licencia.
- Procesamiento por lotes offline: el reconocedor offline de sherpa-onnx permite transcribir ficheros de audio de forma desatendida en pipelines de datos.
- Evaluacion de negaciones en comandos: el modelo permite medir errores de negacion (por ejemplo, "chua", "khoi") en sistemas de voz que deben distinguir afirmaciones de negaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios para este modelo, ya que no se reservo conjunto de validacion. Los unicos datos disponibles corresponden al modelo hermano naot97/gipformer1.5-68M-lifemate-tts1 sobre val_unseen (374 peticiones, beam 4, sin hotwords):

| Checkpoint (modelo tts1) | WER | Errores de nombre | Errores de negacion | Nombres erroneos en tool calls |
|---|---|---|---|---|
| Mejor en val_seen (paso 2.600) | 11,08 | 35,8 % | 2,7 % | 22 / 89 |
| Ultimo paso | 10,98 | 36,9 % | 4,8 % | 28 / 89 |
| Media de los ultimos 6 (cada 200 pasos) | 10,41 | 34,5 % | 4,8 % | 22 / 89 |
| Media de 3 checkpoints dispersos | 10,43 | 35,8 % | 5,4 % | 24 / 89 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 68M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: sherpa-onnx (recomendado, con OfflineRecognizer.from_transducer), export ONNX de icefall; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR transducer).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de otros modelos ASR en vietnamita comparables, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No existe un WER honesto para este modelo: se entreno con todos los datos etiquetados y no se reservo conjunto de validacion.
- El modelo esta especializado en peticiones de asistente de voz; su rendimiento en otros dominios del vietnamita no esta documentado.
- Solo soporta vietnamita; no es multilingue.
- La salida es en mayusculas y sin puntuacion; requiere postprocesado para presentacion.
- Tasa de error en nombres propios elevada (en torno al 35 % en el modelo hermano), con impacto directo en tool calls.
- Errores de negacion: los checkpoints posteriores pierden aproximadamente 3 negaciones cortas ("chua", "khoi") respecto al paso 2.600.
- Riesgo de alucinacion en transcripciones ambiguas o con ruido, inherente a los modelos ASR.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base g-group-ai-lab/gipformer1.5-68M-rnnt.
- El repositorio ocupa 1,7 GB e incluye export float ONNX; no se documenta una version cuantizada int8.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: naot97/gipformer1.5-68M-lifemate-alllabelled-tts1](https://huggingface.co/naot97/gipformer1.5-68M-lifemate-alllabelled-tts1)
- [Modelo base: g-group-ai-lab/gipformer1.5-68M-rnnt](https://huggingface.co/g-group-ai-lab/gipformer1.5-68M-rnnt)
- [Modelo hermano con validacion: naot97/gipformer1.5-68M-lifemate-tts1](https://huggingface.co/naot97/gipformer1.5-68M-lifemate-tts1)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
