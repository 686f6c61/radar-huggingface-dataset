# alphaedge-ai/whisper-tiny-ces-16384

## Resumen

whisper-tiny-ces-16384 es una version podada del modelo de reconocimiento automatico del habla openai/whisper-tiny, desarrollada por alphaedge-ai y especializada en checo. La poda se ha realizado mediante la tecnica de trimming de vocabulario: se reduce el vocabulario original de 51.865 tokens a 16.384 tokens, conservando unicamente los tokens relevantes para el checo. El resultado es un modelo un 36,08% mas pequeno en numero de parametros (de 37.760.640 a 24.135.936) manteniendo la arquitectura transformer encoder-decoder original de Whisper.

El modelo resuelve el problema del sobredimensionamiento de los modelos ASR multilingues cuando se despliegan en un unico idioma: Whisper fue entrenado con un vocabulario multilingue amplio que resulta innecesario si solo se transcribe checo. Al eliminar los tokens no utilizados, se reduce la huella de memoria y se acelera la decodificacion sin reentrenar los pesos del encoder ni del decoder.

Es relevante ahora porque permite desplegar ASR en checo en entornos con recursos limitados (CPU, dispositivos edge, microcontroladores con suficiente memoria) manteniendo el comportamiento del modelo original. La licencia Apache 2.0 y la compatibilidad con la libreria transformers y con endpoints de inferencia facilitan su integracion en produccion. No obstante, el modelo pierde capacidades multilingues: solo transcribe checo correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 24.135.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana fija de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper tiny: un transformer encoder-decoder con 4 capas en encoder y 4 en decoder, atencion multi-cabeza y una ventana de entrada fija de 30 segundos de audio muestreado a 16 kHz convertido a espectrograma mel. El modelo original fue entrenado por OpenAI con 680.000 horas de audio debilmente supervisado y posteriormente afinado; whisper-tiny es la variante mas pequena de la familia.

Esta version no reentrena los pesos: aplica trimming de vocabulario. Se seleccionan los 16.384 tokens mas relevantes para el checo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming, se recorta la matriz de embeddings del decoder y la proyeccion de salida, y se conserva el resto de pesos. El resultado reduce el vocabulario un 68,41% y los parametros totales un 36,08%. No se documenta RLHF, DPO ni ajuste fino adicional en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en checo con la pipeline automatic-speech-recognition de transformers.
- Reconocimiento de audio de hasta 30 segundos por ventana (con posibilidad de chunking para audios mas largos).
- Compatible con generate_kwargs para fijar idioma (czech) y tarea (transcribe).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No soporta otros idiomas de forma fiable: los tokens de otros idiomas fueron eliminados del vocabulario.
- No soporta traduccion a ingles de forma fiable (los tokens de traduccion pueden haberse eliminado).
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de vision ni audio generation.

## Casos de uso

- Transcripcion de reuniones y actas en checo: el modelo procesa audio de 30 segundos por ventana y, con chunking, permite transcribir reuniones completas en local sin enviar datos a la nube, lo que es adecuado por su licencia Apache 2.0 y su baja huella de memoria.
- Subtitulado automatico de videos en checo: se puede integrar en pipelines de ffmpeg + transformers para generar subtitulos SRT a partir de la pista de audio, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Asistentes de voz para atencion al cliente en checo: el modelo transcribe la consulta del usuario en tiempo real y la pasa a un LLM para generar la respuesta; su tamano reducido permite desplegarlo en el mismo nodo que el resto del pipeline.
- Dictado por voz en aplicaciones de escritorio o moviles: al tener solo 24 millones de parametros, puede ejecutarse en dispositivos con poca memoria, permitiendo dictado offline en checo sin depender de servicios externos.
- Indexacion y busqueda de archivos de audio en checo: transcripcion masiva de grabaciones (podcasts, llamadas, archivos historicos) para construir indices de texto searchables, aprovechando el bajo coste por hora de audio del modelo tiny.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en vivo de clases, conferencias o eventos en checo, con latencia baja gracias al reducido numero de parametros y de tokens de vocabulario.
- Preprocesamiento de datasets de voz en checo: uso como etiquetador automatico de audio para crear corpus de texto alineado, apropiado por su licencia permisiva y su compatibilidad con la libreria transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparaciones cuantitativas con el modelo original; solo indica que "deberia rendir de forma similar al modelo original" en checo.

## Requisitos de hardware

- VRAM estimada: el modelo en fp32 ocupa aproximadamente 96 MB (24,1 M parametros x 4 bytes); en fp16 unos 48 MB; en int8 unos 24 MB. La memoria adicional para activaciones y espectrogramas es minima.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; se puede usar desde una GTX 1050 hasta A100/H100 sin problema. El modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 10xx, RTX 20xx/30xx/40xx) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de inferencia de Hugging Face, y potencialmente llama.cpp/whisper.cpp si se convierten los pesos (no documentado en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y practicamente despreciable en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-ces-16384 | 24,1 M | 30 s | checo | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |

La ventaja principal frente a whisper-tiny es el menor tamano (36% menos parametros) y la mayor velocidad de decodificacion por el vocabulario reducido. La desventaja es la perdida de capacidades multilingues y de traduccion. Frente a whisper-base y whisper-small, este modelo es mucho mas pequeno y rapido, pero con menor precision esperada (aunque no hay datos de WER publicados para confirmarlo).

## Limitaciones y advertencias

- Solo funciona correctamente en checo: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que transcribir otros idiomas producira resultados erroneos o degenerados.
- No es fiable para traduccion a ingles: la tarea translate puede no funcionar al haberse eliminado tokens relevantes.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto que no corresponde al audio en segmentos con silencio, ruido o habla no inteligible.
- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento original de Whisper (mayoritariamente audio de dominio publico y debilmente supervisado), no documentados especificamente para checo.
- Limitacion de contexto: ventana fija de 30 segundos; audios mas largos requieren chunking manual, lo que puede introducir errores en las fronteras.
- Sin datos de calidad: no se ha publicado WER ni comparacion cuantitativa con el modelo original, por lo que la afirmacion de "rendimiento similar" no esta verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y del dataset de minado (lbourdois/fineweb-2-trimming) para cumplimiento.
- Caveat de produccion: el ejemplo de codigo de la model card referencia el modelo whisper-tiny-ces-32768 en lugar de este 16384; conviene corregir la ruta al desplegar.
- Region: el tag region:eu sugiere que el modelo esta pensado para despliegue en la Union Europea, sin que se detallen implicaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-ces-16384
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Imagen de referencia de la model card: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-tiny-16384.png
