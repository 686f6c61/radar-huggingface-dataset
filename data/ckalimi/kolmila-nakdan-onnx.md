# ckalimi/kolmila-nakdan-onnx

## Resumen

Kolmila-nakdan-onnx es una exportación al formato ONNX del modelo DictaBERT-large-char-menaked, desarrollado originalmente por Dicta (Israel Center for Text Analysis) y convertido por el usuario ckalimi. Se trata de un modelo BERT de tipo encoder, de tamaño large y tokenización a nivel de carácter, especializado en la tarea de diacritización del hebreo (niqqud): la asignación de marcas vocálicas y del punto del shin a texto hebreo sin vocalizar. El modelo no genera texto libre; es un modelo discriminativo que, para cada posición de carácter de la secuencia de entrada, produce una distribución de probabilidad sobre 29 clases de niqqud y 2 clases de shin.

La relevancia de esta ficha radica en el formato de distribución: el autor ha generado tres variantes ONNX (fp32, int8 y 4 bits) pensadas para ejecución en navegador mediante onnxruntime-web y en dispositivos móviles con WebGPU, lo que permite diacritizar hebreo en el cliente sin depender de un servidor. Las variantes cuantizadas conservan, según la model card, alrededor del 97,5 % y 97,4 % de coincidencia con la versión fp32 sobre una muestra de 3.600 palabras.

El repositorio ocupa 1,7 GB y no registra descargas ni likes en el momento de la consulta. La licencia es CC BY 4.0, idéntica a la del modelo original, y el único idioma declarado es el hebreo (código `he`). No se dispone de información sobre el pipeline de Hugging Face ni sobre benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de tokenización a nivel de carácter (base: dictabert-large-char-menaked) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (model.onnx), int8 dinámica por canal (model-int8.onnx), 4 bits MatMulNBits con block size 32 simétrico (model-q4.onnx) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17) |
| Entradas | `input_ids`, `attention_mask` (int64, `[batch, seq]`) |
| Salidas | `nikud_logits` `[batch, seq, 29]`, `shin_logits` `[batch, seq, 2]` |
| Tamano de los ficheros | fp32 1,2 GB; int8 ~300 MB; q4 ~190 MB |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo encoder (familia BERT) con tokenización a nivel de carácter, heredada íntegramente de dicta-il/dictabert-large-char-menaked. La exportación a ONNX no modifica los pesos: el autor indica explícitamente que `model.onnx` contiene los pesos originales sin cambios y que solo se ha convertido el formato de fichero. El grafo exportado usa opset 17.

La innovación de esta distribución no está en el entrenamiento, sino en la compresión para despliegue en cliente. La variante int8 aplica cuantización dinámica de onnxruntime sobre los pesos de las operaciones MatMul, por canal. La variante de 4 bits aplica MatMulNBits con block size 32 y esquema simétrico, manteniendo las dos cabezas de clasificación en fp32. Según la model card, sobre una muestra de 3.600 palabras la variante int8 reproduce el niqqud del modelo fp32 en aproximadamente el 97,5 % de las palabras, y la variante de 4 bits en aproximadamente el 97,4 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Diacritización de hebreo (niqqud): asigna marcas vocálicas a cada carácter de una secuencia de texto hebreo sin vocalizar.
- Predicción del punto del shin: salida separada `shin_logits` de 2 clases, además de la salida principal de 29 clases de niqqud.
- Procesamiento a nivel de carácter: la tokenización carácter a carácter permite alinear la predicción con cada letra de la entrada.
- Ejecución en navegador: compatible con onnxruntime-web para inferencia en el cliente.
- Ejecución en dispositivos móviles: las variantes int8 y 4 bits están pensadas para teléfonos y dispositivos con poca memoria, esta última con WebGPU.
- Procesamiento por lotes: las entradas y salidas son tensores con dimensión de batch.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso, agentes, visión ni audio; es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Diacritización en el navegador: integración de `model-q4.onnx` o `model-int8.onnx` con onnxruntime-web para vocalizar texto hebreo directamente en una página web, sin enviar el texto a un servidor y sin coste de infraestructura de inferencia.
- Aplicaciones móviles de aprendizaje de hebreo: uso de la variante de 4 bits con WebGPU para mostrar texto vocalizado a estudiantes en el dispositivo, con un peso de unos 190 MB y una fidelidad del 97,4 % respecto a fp32 en la muestra reportada.
- Preprocesado de corpus hebreos: diacritización por lotes de textos sin vocalizar antes de tareas posteriores de TTS, análisis morfológico o búsqueda, aprovechando el procesamiento por batch del grafo ONNX.
- Servicios de texto a voz en hebreo: la salida de niqqud y del punto del shin proporciona la información vocálica necesaria para una síntesis de voz correcta en hebreo.
- Edición y publicación de textos litúrgicos o educativos: asistencia a correctores para añadir niqqud de forma consistente en materiales que lo requieren, con revisión humana posterior.
- Despliegue en entornos con recursos limitados: la variante int8 (~300 MB) permite servir el modelo en dispositivos edge o contenedores con poca memoria, manteniendo una fidelidad del 97,5 % según la model card.
- Investigación en procesamiento del hebreo: uso del grafo ONNX como componente reproducible en pipelines de evaluación de diacritización, comparando las salidas de las tres variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la coincidencia de las variantes cuantizadas con la versión fp32 sobre una muestra de 3.600 palabras:

| Variante | Tamano | Coincidencia con fp32 (muestra de 3.600 palabras) |
|---|---|---|
| model.onnx (fp32) | 1,2 GB | referencia |
| model-int8.onnx | ~300 MB | ~97,5 % |
| model-q4.onnx | ~190 MB | ~97,4 % |

No se dispone de métricas absolutas de precisión de diacritización (por ejemplo, exactitud por carácter o por palabra) ni de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, la variante fp32 ocupa 1,2 GB en disco y la int8 unos 300 MB; el consumo en memoria durante la inferencia será del orden del tamaño de los pesos más el de las activaciones, que dependen de la longitud de secuencia y del batch.
- GPU recomendadas: no disponibles en la información proporcionada. La model card menciona WebGPU para la variante de 4 bits, lo que implica compatibilidad con GPUs accesibles desde navegador.
- GPU de consumo: la variante de 4 bits (~190 MB) está diseñada explícitamente para teléfonos y dispositivos con poca memoria; la int8 (~300 MB) para dispositivos con memoria limitada. Ambas son compatibles con hardware de consumo por tamaño, aunque no se detallan modelos concretos.
- Opciones de despliegue: onnxruntime-web (navegador), onnxruntime con WebGPU (móvil), y en general cualquier runtime compatible con ONNX (por ejemplo, onnxruntime en servidor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo encoder.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ckalimi/kolmila-nakdan-onnx | no disponible | no disponible | Diacritización hebrea | CC BY 4.0 | ONNX (fp32, int8, 4 bits) |
| dicta-il/dictabert-large-char-menaked | no disponible | no disponible | Diacritización hebrea | CC BY 4.0 | safetensors/PyTorch (no confirmado en la información) |
| Otros modelos de diacritización hebrea | no disponible | no disponible | Diacritización hebrea | no disponible | no disponible |

La única comparación documentada es con el modelo base del que deriva, del que esta exportación conserva los pesos sin cambios en la variante fp32. No se dispone de información sobre modelos alternativos de diacritización hebrea en la documentación consultada.

## Limitaciones y advertencias

- Modelo especializado y de un solo idioma: solo procesa hebreo; no es un modelo de propósito general ni genera texto.
- Fidelidad de las variantes cuantizadas: la coincidencia del 97,5 % (int8) y del 97,4 % (q4) con fp32 se midió sobre una muestra de 3.600 palabras; el comportamiento en otros dominios o longitudes de secuencia no está documentado.
- Las variantes int8 y q4 están marcadas como modificadas en la model card; la fp32 conserva los pesos originales sin cambios.
- Riesgo de error en la diacritización: al ser un modelo discriminativo por carácter, los errores se producen a nivel de letra y pueden afectar a palabras completas; se recomienda revisión humana en usos editoriales o litúrgicos.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al derivar de un corpus de entrenamiento concreto, puede reflejar las convenciones y sesgos de dicho corpus.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a Dicta como autor original del modelo y respetar los términos de la licencia.
- Atribución: la model card indica que todo el crédito del modelo corresponde a Dicta; la exportación es un trabajo derivado de conversión de formato.
- Sin benchmarks absolutos publicados: no hay datos de precisión frente a un conjunto de referencia independiente en la información disponible.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Longitud de contexto no documentada: debe consultarse la model card del modelo base para conocer el límite de secuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ckalimi/kolmila-nakdan-onnx
- Modelo base: https://huggingface.co/dicta-il/dictabert-large-char-menaked
- Dicta – Israel Center for Text Analysis: https://dicta.org.il
- onnxruntime-web: https://onnxruntime.ai
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
