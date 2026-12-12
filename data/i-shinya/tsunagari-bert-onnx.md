# i-shinya/tsunagari-bert-onnx

## Resumen

tsunagari-bert-onnx es un modelo de clasificacion binaria de frases en japones, desarrollado por el usuario i-shinya, que determina si una oracion continua de forma coherente respecto a un contexto previo. Se construye sobre el encoder tohoku-nlp/bert-large-japanese-v2 (Apache-2.0) del laboratorio de la Universidad de Tohoku, afinado para la tarea de "tsunagari" (conexion o continuidad textual) y exportado a formato ONNX para su despliegue en entornos sin dependencia de PyTorch.

El modelo recibe un par formado por el contexto anterior y la oracion candidata, y devuelve dos logits; la probabilidad de que la oracion "continue" el contexto se obtiene aplicando softmax sobre la segunda dimension. Esta pensado para tareas de filtrado, validacion de coherencia y generacion asistida de texto en japones, con una ventana de 256 tokens que cubre contextos y candidatas de longitud moderada.

Su relevancia practica reside en el empaquetado: se distribuye en dos variantes ONNX (fp16 con entradas y salidas en fp32, y q8 con cuantizacion MatMulNBits de 8 bits), incluye el vocabulario y la configuracion del tokenizador, y anade un diccionario UniDic para segmentacion en navegador mediante lindera. El repositorio ocupa 1,2 GB y esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT large), exportado a ONNX |
| Parametros totales | no disponible (modelo base BERT large japones v2; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de truncado indicado en la model card) |
| Tipos de cuantizacion | fp16 (entradas y salidas en fp32, keep_io_types) y q8 (MatMulNBits 8 bits, block 32, solo pesos) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`fp16/model.onnx`, `q8/model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de tohoku-nlp/bert-large-japanese-v2, un encoder BERT de tipo large entrenado sobre corpus japones, y se afina como clasificador de dos clases. La entrada son `input_ids`, `attention_mask` y `token_type_ids` en int64 con forma [batch, seq]; el autor indica que `token_type_ids` debe pasarse todo a cero, ya que introducir segment ids altera la prediccion. La salida es `logits` con forma [batch, 2].

Los datos de entrenamiento se generaron a partir de pares de oraciones consecutivas de la Wikipedia japonesa (CC BY-SA 4.0) como ejemplos positivos. Los negativos se obtuvieron reescribiendo oraciones con DeepSeek V4.1 Flash mediante la API oficial (`deepseek-flash`) y conservando unicamente aquellas que el propio modelo clasificaba como "no continuacion". El autor selecciono el checkpoint `dgen3-30k-large-s2` entre seis variantes entrenadas con dos conjuntos sinteticos y semillas distintas, eligiendo la de mejor rendimiento en tres de los cuatro conjuntos de desarrollo; advierte que las cifras de ese bench pueden estar sesgadas al alza por el propio proceso de seleccion. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion principal es el empaquetado para inferencia: exportacion ONNX con dos precisiones, tokenizador WordPiece con `vocab.txt` y `tokenizer_config.json`, y un diccionario UniDic (unidic-mecab 2.1.2, licencia BSD 3-Clause) extraido de lindera v5.3.0 para segmentar palabras en el navegador. En linea de comandos se emplea MeCab con unidic-lite.

## Capacidades

- Clasificacion binaria de continuidad textual en japones: dado un contexto y una oracion candidata, devuelve la probabilidad de que la oracion continue el contexto.
- Deteccion de incoherencias o saltos logicos en texto generado o editado.
- Segmentacion morfologica japonesa integrada mediante diccionario UniDic para uso en navegador (lindera) y MeCab/unidic-lite en CLI.
- Inferencia en entornos ONNX Runtime, sin necesidad de PyTorch.
- Ejecucion en navegador gracias al diccionario incluido y a los pesos ONNX.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Filtrado de datos sinteticos: antes de incorporar oraciones generadas por un LLM a un corpus japones, el modelo evalua si cada oracion encaja con la anterior y descarta las incoherentes, reduciendo el ruido del dataset.
- Control de calidad en generacion aumentada: en un pipeline RAG en japones, se comprueba que cada fragmento recuperado o redactado mantenga continuidad con el contexto previo antes de mostrarlo al usuario.
- Deteccion de alucinaciones locales: al comparar la respuesta generada con el contexto de la conversacion, una probabilidad baja de continuidad senala posibles saltos tematicos que conviene revisar.
- Correccion de orden en documentos: en tareas de reordenacion de parrafos o reconstruccion de articulos, el modelo puntua cada posible sucesion y ayuda a elegir el orden mas coherente.
- Moderacion de contenido generado: en foros o chats con generacion automatica en japones, se descartan respuestas que rompen el hilo de la conversacion.
- Despliegue en navegador o edge: gracias a la variante q8 y al diccionario lindera incluido, se puede ejecutar la comprobacion de coherencia en el cliente sin enviar texto a un servidor.
- Evaluacion de modelos de generacion: se emplea como metrica auxiliar de coherencia entre pasos en la evaluacion de asistentes conversacionales en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que selecciono el checkpoint `dgen3-30k-large-s2` por su rendimiento en tres de los cuatro conjuntos de desarrollo, pero no proporciona cifras numericas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de un BERT large, la variante fp16 requiere del orden de varios GB en GPU, mientras que la variante q8 reduce el peso de los pesos y permite ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte de ONNX Runtime o CUDA puede ejecutar el modelo.
- Cabe en GPU de consumo: si, en principio, con la variante q8 y en GPUs de gama media; el autor no publica requisitos minimos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), ejecucion en navegador mediante lindera y los pesos ONNX, integracion en servicios Python o JavaScript con el tokenizador incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsunagari-bert-onnx | no disponible (BERT large) | 256 tokens | Clasificacion de continuidad textual en japones | Apache-2.0 | ONNX en Hugging Face |
| tohoku-nlp/bert-large-japanese-v2 | BERT large | 512 tokens (tipico de BERT) | Modelo base de lenguaje japones | Apache-2.0 | Hugging Face |
| Modelos de coherencia textual genericos | no disponible | no disponible | Clasificacion de coherencia | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo maneja japones; no se ha validado para otros idiomas.
- La ventana de 256 tokens trunca contextos largos, lo que puede degradar la precision en documentos extensos.
- El autor advierte que las cifras del bench de seleccion pueden estar sesgadas al alza porque el checkpoint se eligio precisamente por su rendimiento en esos conjuntos.
- Los negativos de entrenamiento se generaron con un modelo de DeepSeek y se filtraron con el propio modelo, lo que puede introducir sesgos en la definicion de "no continuacion".
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos o negativos en la clasificacion.
- El uso de `token_type_ids` distinto de cero altera la prediccion; es obligatorio pasar todo a cero.
- La licencia Apache-2.0 permite uso comercial, pero el diccionario UniDic incluido tiene licencia BSD 3-Clause, cuyos terminos deben respetarse por separado.
- El repositorio tiene pocas descargas y likes, por lo que no hay evidencia de validacion externa ni de uso en produccion.
- No se documentan sesgos demograficos o culturales especificos del corpus de Wikipedia japonesa utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-shinya/tsunagari-bert-onnx
- Modelo base: https://huggingface.co/tohoku-nlp/bert-large-japanese-v2
- Wikipedia japonesa (fuente de datos): https://ja.wikipedia.org/
- lindera (segmentador y diccionario UniDic): https://github.com/lindera-morphology/lindera
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
