# malinali-app/whisper-small-fr-onnx

## Resumen

Whisper-small-fr-onnx es un paquete de inferencia en formato ONNX del modelo de reconocimiento automatico del habla (ASR) bofenghuang/whisper-small-cv11-french, un ajuste fino de Whisper Small sobre el corpus Common Voice 11 en frances. Lo publica el proyecto malinali-app como parte de su infraestructura de reconocimiento de voz en dispositivo ("on-device"), y esta pensado para ejecutarse con el runtime sherpa-onnx sin necesidad de Python ni de frameworks de deep learning pesados.

El modelo resuelve la transcripcion de audio a texto en frances con un tamano contenido (Whisper Small, aproximadamente 244 millones de parametros) y una ventana de contexto de audio de 30 segundos por segmento, caracteristica de la familia Whisper. La relevancia practica esta en el formato: los grafos ONNX con cuantizacion int8 en las operaciones MatMul permiten desplegar ASR en CPU, moviles y dispositivos embebidos con un consumo de memoria reducido, algo que el checkpoint original en PyTorch no facilita.

El repositorio ocupa 0,4 GB e incluye tres ficheros: encoder.int8.onnx, decoder.int8.onnx y tokens.txt. No se proporcionan datos de evaluacion, composicion del dataset de ajuste ni metricas de error en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), exportado a grafos ONNX |
| Parametros totales | aproximadamente 244 millones (heredados de Whisper Small; cifra no confirmada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper) |
| Tipos de cuantizacion | int8 en operaciones MatMul (encoder y decoder) |
| Idiomas soportados | frances (modelo ajustado sobre Common Voice 11 frances); resto de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de OpenAI Whisper Small sobre Common Voice 11 en frances, realizado por bofenghuang. Whisper Small es un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI con supervision debil sobre cientos de miles de horas de audio multilingue y posteriormente ajustado para la tarea concreta de transcripcion en frances. La model card de este repositorio no detalla el numero de pasos de ajuste, la composicion exacta del corpus ni si se aplicaron tecnicas de regularizacion o aumento de datos.

La contribucion de malinali-app es la conversion a ONNX mediante los grafos de sherpa-onnx para Whisper, con cuantizacion int8 de las matrices de las capas encoder y decoder. Esta transformacion reduce el peso del modelo y acelera la inferencia en CPU, a costa de una perdida de precision que el autor no cuantifica. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Transcripcion de voz a texto en frances a partir de audio de hasta 30 segundos por segmento.
- Reconocimiento de habla en tiempo real o por lotes sobre CPU, sin GPU, gracias al runtime sherpa-onnx.
- Integracion en aplicaciones moviles y de escritorio mediante las APIs de sherpa-onnx (C++, C, Python, Kotlin, Swift, entre otras).
- Generacion de marcas de tiempo a nivel de token o segmento, segun la configuracion del grafo sherpa-onnx.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- Capacidades multilingues limitadas: el ajuste esta orientado al frances; el comportamiento en otros idiomas no esta documentado.

## Casos de uso

- Transcripcion de reuniones y notas de voz en frances: el modelo procesa segmentos de 30 segundos y puede encadenarse para audio largo mediante el pipeline de sherpa-onnx, adecuado para actas automaticas en entornos ofimaticos.
- Subtitulado de video en frances: la generacion de marcas de tiempo permite alinear el texto transcrito con la pista de audio en herramientas de edicion o plataformas de streaming.
- Asistentes de voz en aplicaciones moviles: al ejecutarse en CPU con pesos int8, cabe en telefonos de gama media sin depender de la nube, lo que reduce latencia y preserva la privacidad del audio.
- Dictado por voz en editores de texto y entornos de accesibilidad: la ventana de 30 segundos y el bajo consumo de memoria permiten transcripcion incremental mientras el usuario habla.
- Transcripcion de llamadas de atencion al cliente en frances: el modelo puede desplegarse en servidores modestos para procesar grabaciones por lotes y alimentar sistemas de analitica de conversaciones.
- Investigacion en ASR de bajo recurso: sirve como punto de partida cuantizado para comparar tecnicas de compresion o para experimentar con fine-tuning adicional sobre sherpa-onnx.
- Procesamiento de audio en dispositivos embebidos (Raspberry Pi, cajas industriales): el formato ONNX y la cuantizacion int8 permiten ejecutar la transcripcion sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de error de palabra (WER), comparaciones con el checkpoint original ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; en GPU, el modelo int8 ocupa aproximadamente 0,3-0,4 GB, por lo que cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: no son necesarias; el modelo esta disenado para CPU. En caso de usar GPU, cualquier tarjeta moderna (RTX 3060, RTX 4090, A100) sirve, aunque el runtime sherpa-onnx esta optimizado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, e incluso en CPU de gama baja y dispositivos moviles.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime directamente, y potencialmente otros motores compatibles con grafos ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| malinali-app/whisper-small-fr-onnx | aprox. 244 M | 30 s | ONNX int8 | Apache 2.0 | Paquete optimizado para sherpa-onnx |
| bofenghuang/whisper-small-cv11-french | aprox. 244 M | 30 s | PyTorch (safetensors/bin) | Apache 2.0 | Modelo base, requiere framework de deep learning |
| openai/whisper-small | aprox. 244 M | 30 s | PyTorch | Apache 2.0 | Multilingue generico, sin ajuste especifico al frances |
| openai/whisper-base | aprox. 74 M | 30 s | PyTorch | Apache 2.0 | Menor precision, menor coste computacional |

La comparativa se limita a datos estructurales; no hay metricas de WER disponibles para contrastar el rendimiento real de este paquete frente a las alternativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de WER ni de precision tras la cuantizacion int8, por lo que se desconoce la degradacion respecto al modelo base.
- El ajuste esta orientado al frances; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- Sesgos: el corpus Common Voice 11 puede infrarrepresentar determinados acentos, edades o variantes regionales del frances.
- Limitacion de contexto: la ventana de 30 segundos por segmento exige segmentar audio largo, lo que puede introducir errores en las fronteras entre segmentos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base bofenghuang/whisper-small-cv11-french y de Common Voice.
- El repositorio tiene pocas descargas y una unica valoracion, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documenta la version de sherpa-onnx ni la configuracion exacta de cuantizacion, lo que dificulta reproducir el proceso de exportacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malinali-app/whisper-small-fr-onnx
- Modelo base: https://huggingface.co/bofenghuang/whisper-small-cv11-french
- Proyecto Malinali: https://github.com/malinali-app/malinali-app
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Whisper Small de OpenAI: https://huggingface.co/openai/whisper-small
- Dataset Common Voice 11: https://commonvoice.mozilla.org/datasets
