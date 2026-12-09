# BrNcO/wwt-multilingual-e5-small-int8

## Resumen

`BrNcO/wwt-multilingual-e5-small-int8` es una versión cuantizada a int8 del modelo de embeddings de frases `intfloat/multilingual-e5-small`, empaquetada en formato LiteRT (TFLite) para inferencia totalmente en dispositivo (on-device). El autor, BrNcO, la ha generado como componente de búsqueda semántica offline para la aplicación Android "What was that?", que permite buscar grabaciones por significado sin conexión a la red. No es un modelo nuevo entrenado desde cero, sino una conversión y cuantización del modelo original de Microsoft (intfloat).

El modelo resuelve el problema de generar embeddings de frases multilingües de 384 dimensiones en entornos móviles con recursos limitados. La cuantización dinámica int8 reduce el tamaño de los pesos de 449 MiB a 117 MiB con una similitud coseno de aproximadamente 0,999 respecto al modelo en coma flotante, lo que lo hace viable para su inclusión en un APK de Android y para ejecución en CPU sin aceleradores dedicados.

Su relevancia radica en que demuestra un flujo completo de despliegue de un modelo de embeddings multilingüe en producción móvil: conversión a LiteRT, cuantización con `ai-edge-quantizer`, empaquetado con vocabulario XLM-R y preservación de los prefijos `query:` y `passage:` del modelo e5 original. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso concreto más que a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: multilingual-e5-small, derivado de XLM-R small); exportado a LiteRT/TFLite |
| Parametros totales | no disponible (el modelo base e5-small tiene ~118 M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (forma de entrada `[1,512]` en `model.tflite`) |
| Tipos de cuantizacion | int8 dinamico (receta `dynamic_wi8_afp32` de `ai-edge-quantizer`) |
| Idiomas soportados | no disponible en la ficha (el modelo base e5 es multilingue, pero no se detalla la lista) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`) dentro de `e5-small-int8.tar.bz2`; vocabulario en `vocab.tsv` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `intfloat/multilingual-e5-small`, un transformer encoder de tipo BERT/XLM-R small entrenado con aprendizaje contrastivo para producir embeddings de frases. El autor no ha reentrenado el modelo: ha partido de la conversión a LiteRT publicada por Bombek1 (`Bombek1/multilingual-e5-small-litert`) y ha aplicado cuantización dinámica int8 con la receta `dynamic_wi8_afp32` de `ai-edge-quantizer`. El resultado es un grafo TFLite con dos entradas (`args_0` = input_ids int64 `[1,512]`, `args_1` = attention_mask int64 `[1,512]`) y una salida de embedding `[1,384]`.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO; esos detalles corresponden al modelo base y no se recogen en esta ficha. La innovación técnica destacable es la preservación de la semántica del modelo float tras la cuantización (coseno ≈ 0,999) y el empaquetado del vocabulario XLM-R unigram en `vocab.tsv` (una pieza y su score por línea, id = número de línea), lo que permite tokenizar sin depender de la librería `transformers` en el dispositivo. Se mantiene la convención de prefijos `query: ` y `passage: ` del e5 original.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para búsqueda semántica y similitud coseno.
- Extracción de características (`feature-extraction`) sobre texto tokenizado con vocabulario XLM-R unigram.
- Soporte multilingüe heredado del modelo base e5 (lista exacta de idiomas no disponible en esta ficha).
- Inferencia totalmente offline en dispositivo (Android vía LiteRT), sin llamadas a servidor.
- Procesamiento de secuencias de hasta 512 tokens con máscara de atención.
- Distinción query/passage mediante los prefijos `query: ` y `passage: `, adecuada para recuperación asimétrica.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica offline en aplicaciones móviles: la app "What was that?" indexa grabaciones y recupera las relevantes por significado; el modelo cabe en el APK (117 MiB) y se ejecuta en CPU del teléfono sin red.
- Clasificación y deduplicación de textos en el borde: calcular embeddings de notas, mensajes o registros y agrupar por similitud coseno sin enviar datos a la nube, útil por privacidad.
- Filtrado previo en pipelines RAG: usar el modelo en el cliente para preseleccionar candidatos y reducir el tráfico hacia un servidor de recuperación.
- Detección de duplicados y near-duplicates en corpus multilingües: comparar embeddings con umbral de coseno; la fidelidad int8 (≈0,999) mantiene la calidad del modelo float.
- Enrutamiento y etiquetado ligero: asignar categorías a consultas comparando su embedding con embeddings de prototipos por clase.
- Sistemas de recomendación de contenido textual en dispositivos de gama baja: similitud entre ítems y consultas con latencia de milisegundos en CPU.
- Procesamiento por lotes en servidores sin GPU: al ser TFLite int8, puede ejecutarse en CPU para indexar grandes volúmenes a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la similitud coseno de aproximadamente 0,999 entre los embeddings del modelo int8 y los del modelo en coma flotante, junto con la reducción de tamaño de 449 MiB a 117 MiB.

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el modelo está pensado para CPU. El archivo empaquetado ocupa 115.572.654 bytes (~110 MiB) y los pesos int8 ~117 MiB según el autor.
- GPU recomendadas: no disponibles; el formato LiteRT/TFLite está orientado a CPU y aceleradores móviles (NNAPI/GPU delegate), no a A100/H100.
- Cabe en cualquier dispositivo móvil o consumer con al menos ~150-200 MiB de RAM libre para el modelo y el vocabulario; no requiere GPU dedicada.
- Opciones de despliegue: LiteRT / TensorFlow Lite (intérprete TFLite o `ai-edge-litert`), con delegados opcionales (NNAPI, GPU). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF/safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la cuantización int8 se espera latencia de milisegundos en CPU móvil, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BrNcO/wwt-multilingual-e5-small-int8 | no disponible (~118 M base) | 512 | TFLite int8 | MIT | Cuantizado, on-device, coseno ≈0,999 vs float |
| intfloat/multilingual-e5-small | ~118 M | 512 | safetensors (float) | MIT | Modelo base; mayor tamaño (449 MiB en la conversion citada) |
| Bombek1/multilingual-e5-small-litert | no disponible | 512 | LiteRT (float) | MIT | Conversion intermedia sin cuantizar |
| Otros e5-small en GGUF/Ollama | ~118 M | 512 | GGUF | MIT | Requieren llama.cpp/Ollama, no TFLite |

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Ventana de contexto fija de 512 tokens; textos más largos deben truncarse o dividirse, con pérdida de información.
- La lista exacta de idiomas soportados no está documentada en esta ficha; aunque el base e5 es multilingüe, conviene validar el rendimiento en el idioma objetivo.
- La cuantización int8 introduce una pequeña degradación (coseno ≈0,999), aceptable para recuperación pero no idéntica al modelo float en casos límite.
- Sesgos y riesgo de alucinación: no hay información específica en la model card; al ser un encoder, el riesgo de alucinación es bajo, pero los sesgos del corpus de entrenamiento del base e5 pueden trasladarse a los embeddings.
- Licencia MIT permite uso comercial, pero conviene conservar los avisos de copyright del modelo base y de la conversión intermedia.
- Artefacto de nicho con cero descargas y cero likes: no hay comunidad ni soporte; el autor no garantiza mantenimiento.
- El empaquetado en `.tar.bz2` con vocabulario en TSV exige implementar la tokenización XLM-R unigram manualmente en el cliente; no se distribuye como modelo listo para `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/BrNcO/wwt-multilingual-e5-small-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Conversión LiteRT intermedia: https://huggingface.co/Bombek1/multilingual-e5-small-litert
