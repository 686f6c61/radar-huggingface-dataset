# multimolecule/esm2-35m

## Resumen

ESM-2-35M es un modelo de lenguaje de proteinas de tipo encoder-only, entrenado con un objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoacidos. La implementacion original corresponde a Meta AI (repositorio facebookresearch/esm) y este checkpoint concreto lo distribuye el equipo de MultiMolecule como implementacion no oficial en su libreria `multimolecule`, verificada para producir las mismas representaciones intermedias que la implementacion original.

El modelo forma parte de la familia ESM-2, publicada junto al articulo "Evolutionary-scale prediction of atomic-level protein structure with a language model" (Science, 2022). Con unos 33,5 millones de parametros, esta es la variante de menor longitud de secuencia de la familia que se ofrece aqui; aprende representaciones de proteinas prediciendo tokens de aminoacido enmascarados (`<mask>`) a partir del contexto de la secuencia.

Su relevancia actual reside en que permite obtener embeddings de proteinas e inferencia de residuos enmascarados en hardware muy modesto, algo util para pipelines de bioinformatica que necesitan caracterizar secuencias sin acceso a GPU de gran memoria ni a los modelos de 650M, 3B o 15B de la misma familia. Es un modelo puramente de secuencia: no genera texto, no razona ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM-2) |
| Parametros totales | 33.503.330 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el model card se trunca antes de la fila de esta variante; el resto de la tabla de variantes no aparece) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre secuencias de proteinas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch), tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

ESM-2 es un transformer de tipo encoder-only entrenado de forma autosupervisada sobre millones de secuencias de proteinas mediante modelado de lenguaje enmascarado: el modelo predice el aminoacido oculto bajo el token `<mask>` a partir del contexto de la secuencia. El token especial de enmascarado declarado en el model card es `<mask>`. El vocabulario incluye aminoacidos estandar y simbolos de aminoacidos ambiguos que aparecen en las salidas del widget (por ejemplo `J`, `L`, `V`, `A`, `I`).

La tabla de especificaciones del model card original recoge, para cada variante de la familia (15B, 3B, 650M, 150M, 35M, 8M), el numero de capas, el tamano oculto, el numero de cabezas de atencion, el tamano intermedio, el numero de parametros, FLOPs, MACs y numero maximo de tokens. En la informacion disponible esa tabla aparece truncada, por lo que solo se dispone del recuento de parametros de esta variante (33.503.330 segun los metadatos del Hub). No se documentan en la informacion disponible detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO; el dataset declarado en los metadatos es `multimolecule/uniref`.

MultiMolecule indica que ha confirmado que el modelo y sus checkpoints producen las mismas representaciones intermedias que la implementacion original de Meta AI, lo que constituye la garantia tecnica principal de esta redistribucion.

## Capacidades

- Prediccion de aminoacidos enmascarados (pipeline `fill-mask`): dado un contexto de secuencia con un token `<mask>`, devuelve una distribucion sobre aminoacidos candidatos.
- Generacion de representaciones (embeddings) por residuo y por secuencia, apropiadas para tareas downstream como clasificacion de proteinas, prediccion de estructura local o busqueda por similitud.
- Extraccion de representaciones intermedias equivalentes a las de la implementacion oficial de ESM-2.
- Manejo de aminoacidos ambiguos en el vocabulario (p. ej. `J`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No es multilingue en el sentido habitual: su dominio es bioquimica (secuencias de proteinas en codigo de una letra).

## Casos de uso

- Anotacion de residuos en pipelines de bioinformatica: para una secuencia con posiciones desconocidas, enmascararlas y obtener los aminoacidos mas probables en cada posicion, util como filtro rapido antes de validaciones experimentales.
- Caracterizacion de proteinas por embeddings: extraer vectores de la ultima capa para alimentar clasificadores de familia, localizacion subcelular o toxicidad; al ser un modelo de 33M, se puede ejecutar por lotes en CPU.
- Deteccion de variantes de un solo residuo: comparar la probabilidad del aminoacido observado en una posicion con la distribucion predicha por el modelo para priorizar variantes potencialmente patogenicas.
- Busqueda y agrupamiento de secuencias similares: indexar embeddings de una base de proteinas y hacer busqueda por similitud vectorial, sin depender de alineamientos multiples.
- Verificacion de secuencias sintetizadas: comprobar que una secuencia disenada o traducida desde ADN tiene puntuaciones MLM razonables en las posiciones criticas.
- Prototipado docente y de investigacion: entrenar cabezas de clasificacion o regresion sobre embeddings en entornos con recursos limitados (una unica GPU consumer o incluso CPU).
- Extraccion de caracteristicas para modelos mayores: usar las representaciones del modelo como entrada de arquitecturas downstream cuando los modelos de 3B o 15B no caben en el presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo disponible son los ejemplos cualitativos del widget del model card (predicciones de aminoacido enmascarado con sus puntuaciones), que no constituyen un benchmark. Por ejemplo, para la secuencia de insulina con el residuo enmascarado en la posicion 12, el modelo asigna 0,6315 a `L`, frente a 0,1042 a `A` y 0,0472 a `J`; para el prion protein (Kanno blood group) en la posicion 14, la prediccion es `L` con 0,2937, seguida de `V` con 0,1907 y `J` con 0,1562.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,13 GB solo para pesos (33,5M parametros a 4 bytes), mas buffers de activacion.
- VRAM estimada en fp16/bf16: aproximadamente 0,07 GB para pesos; el modelo cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060 de 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares, y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1-2 GB libres es suficiente. Para inferencia por lotes, una RTX 4090 o A100 acelera el throughput pero no es necesaria.
- Despliegue: al ser un modelo de la libreria `multimolecule`, se carga con `AutoModel`/`AutoTokenizer` de esa libreria; la arquitectura ESM-2 tambien es compatible con librerias basadas en Hugging Face Transformers. No se documentan conversiones a GGUF, ONNX ni despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esm2-35m | 33,5M | no disponible | AGPL-3.0 | Hub de Hugging Face (MultiMolecule) |
| multimolecule/esm2-8m | ~8M | no disponible | AGPL-3.0 | Hub de Hugging Face (MultiMolecule) |
| multimolecule/esm2-150m | ~150M | no disponible | AGPL-3.0 | Hub de Hugging Face (MultiMolecule) |
| multimolecule/esm2-3b | ~3B | no disponible | AGPL-3.0 | Hub de Hugging Face (MultiMolecule) |
| multimolecule/esm2-15b | ~15B | no disponible | AGPL-3.0 | Hub de Hugging Face (MultiMolecule) |

Las variantes de la misma familia difieren en tamano y, segun la documentacion disponible, en el numero maximo de tokens admitido, dato que no se ha podido recuperar porque la tabla de especificaciones del model card esta truncada. No hay datos de rendimiento comparativo entre variantes en la informacion disponible.

## Limitaciones y advertencias

- Implementacion no oficial: el model card advierte explicitamente de que se trata de una implementacion no oficial de ESM-2 y de que la model card ha sido escrita por MultiMolecule, no por el equipo que publico el modelo original.
- Licencia AGPL-3.0: es una licencia copyleft fuerte. Cualquier uso en produccion, especialmente si se ofrece como servicio en red, obliga a considerar las obligaciones de liberacion de codigo derivado; conviene revisarla antes de integrarla en productos comerciales.
- Ausencia de datos de entrenamiento: la informacion disponible no detalla el corpus, el numero de tokens ni el procedimiento de entrenamiento, lo que dificulta evaluar sesgos derivados de la composicion del dataset.
- Sesgos biologicos: el modelo se entrena sobre bases de datos publicas de proteinas (UniRef segun los metadatos), que estan sesgadas hacia organismos modelo y proteinas bien estudiadas; las predicciones sobre secuencias poco representadas pueden ser menos fiables.
- Riesgo de predicciones plausibles pero incorrectas: las puntuaciones del widget muestran distribuciones bastante planas en varios ejemplos (por ejemplo, 0,0734 frente a 0,0657 en el caso de Zaire ebolavirus), lo que indica que en algunas posiciones el modelo no discrimina con claridad; no debe usarse como sustituto de validacion experimental.
- Limitacion de contexto: el numero maximo de tokens de esta variante no esta disponible en la informacion proporcionada; las secuencias largas pueden requerir truncado o ventanas.
- Dominio restringido: no es un modelo de lenguaje natural; no procesa texto, codigo ni instrucciones, y no dispone de capacidades de razonamiento, tool calling ni agentes.
- Uso en produccion: al ser una redistribucion no oficial, conviene validar la equivalencia de representaciones frente a la implementacion original en el caso concreto de uso antes de desplegarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esm2-35m
- Articulo original: https://doi.org/10.1126/science.ade2574
- Repositorio oficial de ESM-2 (Meta AI): https://github.com/facebookresearch/esm
- Variante 15B: https://huggingface.co/multimolecule/esm2-15b
- Variante 3B: https://huggingface.co/multimolecule/esm2-3b
- Variante 650M: https://huggingface.co/multimolecule/esm2-650m
- Variante 150M: https://huggingface.co/multimolecule/esm2-150m
- Variante 8M: https://huggingface.co/multimolecule/esm2-8m
- Dataset declarado: multimolecule/uniref (referenciado en los metadatos del model card)
