# Elafnawaf/gliner2-arabic-saudi-r10-v-contstage3-s42

## Resumen

GLiNER2 Arabic · Saudi es un checkpoint de la familia GLiNER2 especializado en extraccion de informacion para arabe saudita y del Golfo. Lo desarrolla el usuario Elafnawaf sobre el modelo base `fastino/gliner2.5-multi-v1` de Fastino, y resuelve un problema concreto: el modelo base tenia un encoder multilingue (mDeBERTa-v3) que ya habia visto arabe, pero sus cabezas de extraccion solo se habian entrenado con supervision en ingles y otras lenguas europeas. Este checkpoint entrena las cuatro cabezas (entidades, clasificacion, extraccion estructurada y relaciones) con supervision en arabe estandar, SMS reales saudies, tuits del Golfo y documentos oficiales.

La arquitectura es de tipo "boundary" (pares de posiciones inicio-fin), con 287.355.159 parametros y un encoder mDeBERTa-v3. Frente a la arquitectura "span" clasica de GLiNER, que limita los spans a `max_width: 8` tokens, la boundary permite cualquier longitud de span que quepa en la ventana codificada. El esquema de la tarea forma parte de la entrada: los nombres de tareas y etiquetas se leen como texto, de modo que el modelo puede responder tanto a esquemas en arabe como en ingles.

Es relevante porque cubre un hueco practico: NER zero-shot, clasificacion, extraccion de registros JSON y relaciones en una sola pasada de inferencia y sin codigo especifico de tarea, con foco en dialecto saudita, PII y deteccion de fraude en SMS. La licencia es CC BY-SA 4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 boundary (encoder mDeBERTa-v3 con cuatro cabezas: entidades, clasificacion, extraccion estructurada, relaciones) |
| Parametros totales | 287.355.159 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 1,2 GB) |
| Idiomas soportados | ar, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `fastino/gliner2.5-multi-v1` y conserva su encoder mDeBERTa-v3, pero reentrena las cuatro cabezas de extraccion con supervision en arabe. La arquitectura boundary empareja directamente posiciones de inicio y fin, de modo que cualquier longitud de span que quepa en la ventana codificada es alcanzable, a diferencia de la arquitectura span, limitada a `max_width: 8` tokens. El metadata de registros (`occurrence_policy`, cardinalidad de campos, registros ancorados) esta activo en este checkpoint.

Los datos de entrenamiento combinan arabe estandar (noticias y Wikipedia via `unimelb-nlp/wikiann`), NER arabe (`iahlt/arabic_ner_mafat`), sarcasmo y sentimiento en tuits (`iabufarha/ar_sarcasm`, `arbml/ArSarcasm_v2`, `Qanadil/ArSAS`, `arbml/SANAD`), dialecto y datos de dominio (`evageon/IADD`) y relaciones (`Babelscape/SREDFM`, `Babelscape/REDFM`). Los ejemplos de entrenamiento incluian el esquema en arabe (por ejemplo `المشاعر` con etiquetas `إيجابي / سلبي / محايد`) o su equivalente en ingles con la misma respuesta gold, de forma que el modelo responde a esquemas en ambos idiomas. El autor indica que las metricas se midieron sobre datos held-out con decodificacion identica para el modelo base y este checkpoint, y que 23 de 33 conjuntos de extraccion mejoran significativamente respecto al base, sin ninguno peor.

## Capacidades

- Extraccion de entidades nombradas (NER) zero-shot a partir de una lista de tipos de entidad, con offsets de caracteres y confianza opcionales.
- Clasificacion de texto con una o varias tareas, cada una con su conjunto de etiquetas, en modo single-label o multi-label.
- Extraccion estructurada: dado un esquema de registro (nombres de campo), devuelve un JSON cuyos valores son subcadenas del texto.
- Extraccion de relaciones: dada una lista de tipos de relacion, devuelve pares (cabeza, cola).
- Soporte de esquemas bilingues: las etiquetas pueden escribirse en arabe o en ingles y el modelo responde en ambos casos.
- Manejo de dialecto saudita y del Golfo, incluidas palabras con prefijos adheridos («و», «بـ», «لـ»).
- Capacidad de deteccion de PII (numeros de movil, importes, nombres) y de patrones asociados a fraude en SMS.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Redaccion y anonimizacion de PII: el modelo extrae numeros de movil, nombres e importes con offsets de caracteres y confianza, lo que permite sustituir o enmascarar esos spans en textos arabes antes de almacenarlos o enviarlos a terceros.
- Deteccion de fraude en SMS: entrenado con SMS reales saudies, puede marcar entidades como importes, entidades bancarias y fechas en mensajes sospechosos para alimentar un clasificador de riesgo o un sistema de alertas.
- Analisis de sentimiento y actitud en redes sociales: con la cabeza de clasificacion y los conjuntos de sarcasmo y sentimiento del Golfo, permite etiquetar tuits en dialecto con categorias como positivo, negativo o neutro.
- Extraccion estructurada de documentos oficiales: dado un esquema de campos (por ejemplo, nombre, fecha, importe, referencia), devuelve un JSON con valores literales del texto, util para digitalizar formularios y correspondencia administrativa saudies.
- Construccion de grafos de conocimiento: con la cabeza de relaciones y los datos de SREDFM/REDFM, extrae pares (cabeza, cola) para poblar grafos de entidades en noticias y documentos.
- Enriquecimiento de pipelines de busqueda y analitica: la extraccion de entidades y la clasificacion en una sola pasada permiten indexar contenido arabe por tipo de entidad, tema y sentimiento sin desplegar varios modelos especializados.
- Procesamiento de conversaciones y mensajeria: con la ventana de contexto del encoder (longitud no publicada) puede procesar mensajes multi-turno y extraer personas, lugares, fechas y horas relativas como «أمس» o «بكرة».

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que 23 de 33 conjuntos de extraccion mejoran significativamente respecto al modelo base y que ninguno empeora, pero no se incluyen tablas con valores de F1, accuracy ni comparaciones cifradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 287 millones de parametros, en fp32 los pesos ocupan aproximadamente 1,15 GB y en fp16 unos 0,57 GB, a lo que hay que sumar el overhead del runtime y las activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar los pesos en fp16; para lotes grandes o contextos largos conviene 8 GB o mas.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: la libreria oficial es `gliner2` (instalacion con `pip install "gliner2[local]"`), cargando el modelo mediante `AutoExtractor.from_pretrained`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Idiomas | Licencia |
|---|---|---|---|---|---|
| gliner2-arabic-saudi-r10-v-contstage3-s42 | 287 M | no disponible | NER, clasificacion, extraccion estructurada, relaciones | ar, en | cc-by-sa-4.0 |
| fastino/gliner2.5-multi-v1 (base) | no disponible | no disponible | NER, clasificacion, extraccion estructurada, relaciones | multilingue | no disponible |
| GLiNER2 estandar (arquitectura span) | no disponible | no disponible | NER y extraccion con spans de hasta 8 tokens | multilingue | no disponible |

La comparativa se limita al modelo base y a la arquitectura GLiNER2 generica porque no se dispone de datos publicados de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La normalizacion del texto es obligatoria antes de la inferencia: el separador de palabras de GLiNER es `\w+(?:[-_]\w+)*|\S` y `\w` de Python no cubre las marcas diacriticas arabes, por lo que una palabra con harakat se fragmenta en un token por caracter y los offsets dejan de ser validos. Hay que eliminar diacriticos, tatweel e invisibles (ZWJ, RLM, BOM) antes de llamar al modelo.
- El modelo base tenia las cabezas entrenadas solo en ingles y lenguas europeas; este checkpoint corrige eso para arabe, pero el rendimiento fuera de arabe y del ingles no esta medido en la informacion disponible.
- Aunque la extraccion es zero-shot en principio, el autor advierte que los tipos de entidad y relaciones no vistos durante el entrenamiento pueden degradar la calidad; las tablas de la model card solo cubren lo efectivamente ajustado.
- Riesgo de alucinacion: los valores de la extraccion estructurada son subcadenas del texto, lo que limita la invencion de contenido, pero la clasificacion y las relaciones pueden producir etiquetas incorrectas en textos ambiguos o muy alejados del dominio.
- Sesgos conocidos: no documentados en la informacion disponible. Los datos de entrenamiento incluyen tuits y SMS, con el sesgo de dominio y de registro que ello implica.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Longitud de contexto no publicada: conviene validar el comportamiento con documentos largos antes de usarlo en produccion.
- El modelo tiene 19 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elafnawaf/gliner2-arabic-saudi-r10-v-contstage3-s42
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Repositorio GLiNER2: https://github.com/fastino-ai/GLiNER2
