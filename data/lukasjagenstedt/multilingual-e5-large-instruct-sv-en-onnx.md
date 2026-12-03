# LukasJagenstedt/multilingual-e5-large-instruct-sv-en-onnx

## Resumen

multilingual-e5-large-instruct-sv-en-onnx es una variante optimizada del modelo de embeddings intfloat/multilingual-e5-large-instruct, publicada por LukasJagenstedt. No se trata de un modelo nuevo entrenado desde cero: los pesos son los originales del modelo base (licencia MIT), pero se han aplicado dos transformaciones para reducir el tamano y facilitar la inferencia en navegador mediante transformers.js. La primera es una poda del vocabulario, que pasa de 250.002 a 69.963 tokens conservando los vistos al menos dos veces en una muestra de Wikipedia en sueco e ingles, todos los tokens de un solo caracter y los especiales. La segunda es la cuantizacion a int8 dinamico y a 4 bits.

El modelo base es un transformer de tipo XLM-RoBERTa orientado a la extraccion de caracteristicas (feature-extraction), pensado para generar embeddings de frases y pasajes. Esta variante mantiene la tarea original: producir representaciones vectoriales utiles para busqueda semantica, recuperacion de informacion y similitud textual. Su interes practico radica en que, con 0,6 GB de repositorio y variantes de 377 MB (int8) y 263 MB (4 bits), resulta viable ejecutarlo en el navegador del cliente sin depender de servidores de inferencia.

La limitacion principal es que la poda del vocabulario se ha disenado especificamente para sueco e ingles. Segun la model card, el 99,5 % de los pasajes reservados de Wikipedia sueca tokenizan de forma identica al original, pero el texto en otras lenguas puede tokenizar deficientemente. Por tanto, es una opcion adecuada para aplicaciones sueco-ingles en el navegador, no para el uso multilingue amplio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), feature-extraction |
| Parametros totales | no disponible (modelo base large; el dato exacto no se indica en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (q8) y 4 bits MatMulNBits con block size 32 y embeddings int8 (q4) |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_quantized.onnx, model_q4.onnx); libreria transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, la arquitectura del modelo original intfloat/multilingual-e5-large-instruct. No se ha realizado entrenamiento adicional: los pesos son los del modelo base, salvo la seleccion de filas de la matriz de embeddings de palabras para adaptarse al vocabulario reducido. Esto implica que las capacidades de representacion semantica son las del modelo original, pero restringidas al subconjunto de tokens conservado.

La innovacion tecnica de esta variante es doble. Por un lado, la poda de vocabulario: se conservan 69.963 de los 250.002 tokens originales, seleccionando los que aparecen al menos dos veces en una muestra de Wikipedia en sueco e ingles, mas todos los tokens de un solo caracter y los especiales. Por otro, la cuantizacion: una version int8 dinamica de 377 MB y una version de 4 bits con MatMulNBits (block size 32) y embeddings int8 de 263 MB. El modelo usa mean pooling y normalizacion de los embeddings, y las consultas deben seguir el formato de instruccion del modelo E5: `Instruct: <tarea>\nQuery: <texto>`.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda semantica y recuperacion de informacion.
- Calculo de similitud textual mediante producto escalar o coseno sobre vectores normalizados.
- Soporte de instrucciones en las consultas, siguiendo la convencion del modelo E5 (`Instruct: ...\nQuery: ...`).
- Ejecucion en navegador mediante transformers.js, sin backend de inferencia dedicado.
- Funcionamiento en sueco e ingles; el texto en otras lenguas puede tokenizar deficientemente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en aplicaciones web suecas o inglesas: el modelo genera embeddings de consultas y documentos en el propio navegador, lo que permite filtrar resultados localmente sin enviar el texto a un servidor.
- Recuperacion aumentada (RAG) en el cliente: con la variante int8 de 377 MB se pueden indexar y consultar pasajes de documentacion en sueco o ingles dentro de una extension o aplicacion web.
- Clasificacion y agrupamiento de textos: los embeddings normalizados sirven para agrupar tickets de soporte o articulos por similitud semantica en un pipeline ligero.
- Deduplicacion de contenido: comparar embeddings de pasajes de Wikipedia o de un corpus editorial para detectar duplicados o near-duplicates en sueco e ingles.
- Recomendacion de contenido: calcular la similitud entre el historial de lectura de un usuario y articulos candidatos, ejecutando la inferencia en el dispositivo.
- Prototipado rapido con transformers.js: la variante q4 de 263 MB permite probar un pipeline de embeddings en una demo web sin infraestructura de GPU, con la salvedad de que solo cubre sueco e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el dato de que el 99,5 % de los pasajes reservados de Wikipedia sueca tokenizan de forma identica al modelo original; no hay cifras de MMLU, MTEB ni de recuperacion.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta pensado para ejecucion en CPU y en navegador. La variante int8 ocupa 377 MB en disco y la de 4 bits 263 MB.
- GPU recomendadas: no se especifican; al ser un encoder de embeddings cuantizado, la inferencia en CPU es viable. Una GPU consumer (por ejemplo, RTX 4090) aceleraria el proceso, pero no es un requisito documentado.
- Cabe en GPU consumer: si, aunque el objetivo declarado es la ejecucion en navegador con transformers.js.
- Opciones de despliegue: transformers.js con `dtype: "q8"` o `dtype: "q4"`; al estar en formato ONNX, tambien podria ejecutarse con runtimes ONNX compatibles, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LukasJagenstedt/multilingual-e5-large-instruct-sv-en-onnx | no disponible (base large) | no disponible | sv, en | MIT | ONNX (int8, int4) |
| intfloat/multilingual-e5-large-instruct (base) | no disponible (large) | no disponible | multilingue | MIT | safetensors |
| Otros modelos de embeddings multilingues de tamano similar | no disponible | no disponible | multilingue | variable | variable |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos alternativos. La diferencia clave frente al base es el vocabulario reducido (69.963 frente a 250.002 tokens), la cuantizacion ONNX y el soporte para transformers.js, a cambio de perder cobertura multilingue amplia.

## Limitaciones y advertencias

- La poda de vocabulario esta disenada para sueco e ingles; el texto en otras lenguas puede tokenizar mal y degradar los embeddings.
- No es un modelo generativo: no responde preguntas ni produce texto, solo vectores.
- Al derivar de un modelo con posibles sesgos en los datos de entrenamiento originales, puede heredar sesgos sociales o culturales; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica directamente al no generar texto, pero los embeddings pueden producir similitudes enganosas si se usan sin umbrales adecuados.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan la longitud de contexto ni el rendimiento en benchmarks, lo que dificulta evaluar su calidad frente al modelo original en tareas de recuperacion.
- El repositorio tiene muy pocas descargas (37) y ninguna valoracion, por lo que no hay evidencia de uso en produccion.

## Enlaces

- https://huggingface.co/LukasJagenstedt/multilingual-e5-large-instruct-sv-en-onnx
- https://huggingface.co/intfloat/multilingual-e5-large-instruct
