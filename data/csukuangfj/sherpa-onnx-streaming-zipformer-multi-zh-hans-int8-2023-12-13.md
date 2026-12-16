# csukuangfj/sherpa-onnx-streaming-zipformer-multi-zh-hans-int8-2023-12-13

## Resumen

El modelo `csukuangfj/sherpa-onnx-streaming-zipformer-multi-zh-hans-int8-2023-12-13` es un modelo de reconocimiento automático del habla (ASR) en streaming, exportado al formato ONNX y cuantizado a int8, pensado para su uso con el runtime sherpa-onnx. Lo publica el usuario `csukuangfj`, mantenedor habitual del ecosistema sherpa-onnx, y su nombre indica que se trata de un Zipformer multilingüe con foco en chino mandarín simplificado (`multi-zh-hans`), con fecha de versión 2023-12-13.

El modelo resuelve el problema de transcripción de voz en tiempo real con baja latencia y requisitos de cómputo reducidos, al estar cuantizado a int8 y empaquetado en ONNX. Su relevancia práctica está en que permite desplegar ASR en streaming en dispositivos con recursos limitados (CPU, móviles, edge), sin depender de frameworks pesados ni de GPU. El tamaño del repositorio es de 0,2 GB, lo que confirma que se distribuye como artefacto compacto listo para inferencia.

La información pública disponible en la ficha de Hugging Face es muy escasa: no se declaran pipeline, licencia ni idiomas, y no hay resultados de benchmarks. Esta ficha se limita a lo que puede inferirse del identificador y de las etiquetas (`onnx`, `region:us`) y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer eficiente para ASR en streaming); detalles concretos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de ASR en streaming; ventana de audio no especificada) |
| Tipos de cuantizacion | int8 (según el identificador del modelo) |
| Idiomas soportados | no disponible (el identificador sugiere chino mandarín simplificado y posible multilingüismo) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La familia Zipformer es una arquitectura de reconocimiento de voz basada en transformer con codificador de múltiples escalas temporales, diseñada para reducir el coste computacional frente a transformers estándar y para funcionar en modo streaming (transcripción incremental con chunks de audio). El sufijo `streaming` del identificador confirma que esta variante está pensada para decodificación en línea, no para transcripción offline por lotes.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino o destilación. Tampoco consta información sobre técnicas de decodificación (por ejemplo, decodificación con haz o greedy), sobre el tokenizador o sobre el vocabulario. La cuantización a int8 es una optimización de despliegue aplicada tras el entrenamiento, orientada a reducir memoria y acelerar la inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla en streaming: transcripción incremental de audio conforme llegan los chunks.
- Cuantización int8: inferencia con menor huella de memoria y mayor velocidad en CPU.
- Formato ONNX: ejecutable con el runtime sherpa-onnx y con otros motores compatibles con ONNX Runtime.
- Foco en chino mandarín simplificado según el identificador (`zh-hans`), con posible soporte multilingüe (`multi`), aunque no confirmado.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR, no un LLM).
- No consta capacidad de visión, audio generativo ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles de forma confirmada.

## Casos de uso

- Subtitulado en tiempo real: el modelo puede transcribir audio de reuniones o vídeos conforme se recibe, gracias a su modo streaming y a la baja latencia de la cuantización int8.
- Asistentes de voz en dispositivos edge: al ser ONNX int8 y de tamaño reducido (repo de 0,2 GB), puede ejecutarse en CPU de móviles, Raspberry Pi o equipos embebidos sin GPU.
- Transcripción de llamadas de atención al cliente: integrado en un pipeline de telefonía, permite generar transcripciones parciales y finales para análisis posterior o búsqueda.
- Dictado por voz en aplicaciones de escritorio: con sherpa-onnx como runtime, se puede incrustar en aplicaciones nativas para dictado en chino mandarín simplificado.
- Indexación y búsqueda de contenido audiovisual: transcripción de archivos de audio para alimentar motores de búsqueda o sistemas de recuperación de información.
- Accesibilidad: generación de subtítulos automáticos para contenidos en chino, con despliegue local que evita enviar audio a servicios en la nube.
- Prototipado de pipelines ASR: al estar en ONNX, sirve como componente base para experimentar con decodificación, chunking y postprocesado sin necesidad de entrenar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues, ya que el modelo está pensado para CPU; el repositorio ocupa 0,2 GB, por lo que la memoria en RAM será del orden de cientos de MB en int8.
- GPU recomendadas: no disponibles; el formato ONNX permite ejecución en GPU con ONNX Runtime, pero no consta optimización específica para A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no consta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-streaming-zipformer-multi-zh-hans-int8-2023-12-13 | ASR streaming Zipformer ONNX int8 | no disponible | no disponible | no disponible | Hugging Face (repo 0,2 GB) |
| Otros modelos Zipformer de sherpa-onnx (misma familia) | ASR streaming Zipformer ONNX | no disponible | no disponible | no disponible | Hugging Face |
| Whisper (OpenAI) | ASR offline/streaming aproximado | 39M a 1,5B según variante | ventana de 30 s de audio | MIT (según variante) | Hugging Face, múltiples runtimes |

La comparación con Whisper es orientativa: Whisper es un modelo encoder-decoder más pesado y orientado a transcripción por ventanas, mientras que este Zipformer está optimizado para streaming de baja latencia en CPU. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en la ficha de Hugging Face; antes de un uso comercial es imprescindible verificar los términos en el repositorio o contactar con el autor.
- No hay información sobre sesgos, dominios de entrenamiento ni cobertura de acentos o variedades dialectales del chino.
- Al ser un modelo ASR, no debe esperarse razonamiento, generación de texto libre ni capacidades de agente.
- La cuantización int8 puede introducir una ligera pérdida de precisión frente a la versión en punto flotante; no consta comparativa de WER.
- El modo streaming implica que la transcripción es incremental y puede requerir postprocesado para puntuación y mayúsculas.
- No consta soporte multilingüe confirmado más allá de lo que sugiere el identificador; conviene validar el comportamiento en idiomas distintos del chino.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-multi-zh-hans-int8-2023-12-13
- Repositorio sherpa-onnx (runtime asociado, referencia general): https://github.com/k2-fsa/sherpa-onnx
- Documentación de sherpa-onnx (referencia general): https://k2-fsa.github.io/sherpa/onnx/
