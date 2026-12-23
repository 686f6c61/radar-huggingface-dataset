# maximksn/ruaccent-gguf

## Resumen

RUAccent en formato GGUF es una conversión a ggml de la suite de modelos y diccionarios del proyecto RUAccent (`ruaccent/accentuator`), orientada a la colocación de marcas de acentuación (stress), la resolución de la letra ё y la desambiguación de homógrafos en ruso. No es un modelo generativo de lenguaje, sino un conjunto de clasificadores especializados: un DeBERTa para homógrafos (`ruaccent-om.gguf`), un BERT para predecir qué palabras llevan marca de acento (`ruaccent-su.gguf`), un DistilBERT para resolver е/ё (`ruaccent-yo.gguf`) y un RoFormer en int8 para acentuar palabras desconocidas (`ruaccent-acc.gguf`), acompañados de sus tokenizadores y de un fichero de diccionarios mapeable en memoria.

La relevancia de esta conversión es de despliegue: permite ejecutar el pipeline de acentuación en programas basados en ggml sin depender de PyTorch, algo útil en sistemas de texto a voz (TTS) en ruso, donde la posición del acento determina la pronunciación correcta. La conversión se hizo a partir de la revisión `b78ae5ea1e62beaf138bed1865cd8c3b0b5ca855` del modelo base, sin reentrenar ni recuantizar.

Conviene señalar una limitación crítica de esta publicación: los nombres de tensores y las claves `ra.*` son propios de esta conversión, por lo que programas GGUF genéricos como llama.cpp no pueden ejecutar estos ficheros. El tamaño del repositorio es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de clasificadores transformer: DeBERTa (homógrafos), BERT (predictor de uso de acento), DistilBERT (resolución е/ё), RoFormer en int8 (acento de palabras desconocidas) |
| Parametros totales | no disponible (el recuento no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Conversión a GGUF; el submodelo `ruaccent-acc.gguf` conserva int8 como en el original. No se indica cuantización adicional |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml), más tokenizadores `ruaccent-*.tokenizer.json` y diccionario `ruaccent-dict-v1.bin` |

## Arquitectura y entrenamiento

El paquete agrupa cuatro redes independientes, cada una con una función concreta en el pipeline de acentuación del ruso: `ruaccent-om.gguf` (DeBERTa) elige la lectura correcta de un homógrafo; `ruaccent-su.gguf` (BERT) decide qué palabras reciben marca de acento; `ruaccent-yo.gguf` (DistilBERT) resuelve si una palabra lleva е o ё; y `ruaccent-acc.gguf` (RoFormer, en int8 como el original) predice el acento de palabras desconocidas. Los cuatro tokenizadores se incluyen sin modificar y los cuatro diccionarios originales (`dictionary/*.json.gz`) se consolidan en un único fichero `ruaccent-dict-v1.bin` preparado para mapeo en memoria.

No se ha realizado ningún entrenamiento ni cuantización adicional en esta conversión: los pesos provienen directamente de `ruaccent/accentuator` en la revisión indicada. Los nombres de tensores (`emb.tok`, `l.0.q.w`, `cls.w`, etc.) y las claves `ra.*` son propios de esta conversión, lo que impide su uso con runtimes GGUF generalistas. En el diccionario se han fijado acentos para "такая" y "какая", y se ha añadido "коса" como homógrafo. Cada fichero incluye su SHA-256 junto a él.

## Capacidades

- Colocación de marcas de acentuación (stress) en texto ruso.
- Resolución de homógrafos: selección de la lectura correcta según el contexto.
- Desambiguación entre е y ё.
- Predicción de acento en palabras desconocidas o fuera de diccionario.
- Uso de diccionarios combinados con los modelos neuronales para palabras conocidas.
- Integración en pipelines de texto a voz (TTS) para mejorar la pronunciación.
- No es un modelo generativo: no produce texto libre, no razona, no programa y no soporta tool calling ni agentes.
- Capacidades multilingües: solo ruso.

## Casos de uso

- Síntesis de voz (TTS) en ruso: el pipeline completo (diccionario + `su` + `om` + `yo` + `acc`) determina la posición del acento antes de enviar el texto al motor TTS, evitando pronunciaciones incorrectas en palabras ambiguas.
- Procesamiento de texto para lectura asistida: inserción de marcas de acento en textos largos para aplicaciones de aprendizaje de ruso o accesibilidad, usando `ruaccent-su.gguf` para decidir qué palabras acentuar.
- Normalización de е/ё en corpus y bases de datos: `ruaccent-yo.gguf` permite restaurar la ё en textos donde se ha escrito como е, algo relevante para búsqueda y recuperación de información en ruso.
- Desambiguación de homógrafos en motores de lectura: `ruaccent-om.gguf` resuelve casos como "коса" (trenza, guadaña, banco de arena) según el contexto antes de la síntesis o la narración.
- Acentuación de neologismos y nombres propios: `ruaccent-acc.gguf` (RoFormer int8) cubre palabras ausentes del diccionario, útil en dominios técnicos con terminología nueva.
- Despliegue embebido sin PyTorch: al estar en GGUF y con diccionario mapeable en memoria, el paquete puede integrarse en aplicaciones nativas basadas en ggml con requisitos de dependencias reducidos.
- Preprocesado en pipelines de ASR/TTS: normalización de acentos y ё como paso previo en sistemas de reconocimiento y síntesis de voz en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,5 GB, pero no se detalla el desglose por fichero ni el recuento de parámetros; no debe inferirse VRAM a partir del tamaño del repo.
- GPU recomendadas: no disponible. Al tratarse de clasificadores pequeños (DeBERTa, BERT, DistilBERT, RoFormer) es previsible que funcionen en GPU de gama consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible (sin datos de parámetros ni de memoria).
- Opciones de despliegue: programas basados en ggml que soporten los nombres de tensores y claves `ra.*` propios de esta conversión. llama.cpp y otros runtimes GGUF generalistas no pueden ejecutar estos ficheros.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| maximksn/ruaccent-gguf | Suite de clasificadores de acento (DeBERTa, BERT, DistilBERT, RoFormer) | Ruso | MIT | GGUF (ggml) | Conversión de `ruaccent/accentuator`, sin reentrenar; claves propias no compatibles con llama.cpp |
| ruaccent/accentuator | Suite original de modelos y diccionarios | Ruso | MIT | Pesos originales (PyTorch) | Modelo base del que deriva esta conversión |
| Otros acentuadores de ruso | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no sirve para generación de texto, razonamiento, código ni diálogo.
- Compatibilidad restringida: los nombres de tensores y las claves `ra.*` son propios de esta conversión, por lo que llama.cpp y otros programas GGUF generalistas no pueden cargar los ficheros.
- Solo ruso: no hay soporte multilingüe.
- Longitud de contexto no disponible: no se especifica la ventana máxima de los clasificadores.
- Recuento de parámetros no verificado: no debe estimarse el tamaño a partir del tamaño del repositorio (0,5 GB).
- Riesgo de error en homógrafos y palabras desconocidas: la desambiguación depende del contexto y del diccionario; los casos fuera de diccionario recaen en el modelo RoFormer, con precisión no documentada.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución a los autores originales de RUAccent, tal como indica la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Los ficheros incluyen SHA-256 junto a cada uno; conviene verificarlos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maximksn/ruaccent-gguf
- Modelo base: https://huggingface.co/ruaccent/accentuator
