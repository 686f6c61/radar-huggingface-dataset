# daescha/hashner-zh-pii

## Resumen

hashner-zh-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto chino. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion de hashner, una herramienta propia del mismo autor. El modelo identifica tres tipos de entidad: PERSON (persona), LOCATION (ubicacion) y ORGANIZATION (organizacion), y esta pensado para tareas de anonimizacion y filtrado de datos sensibles en pipelines de procesamiento de texto en chino.

El modelo se construye sobre una pipeline en blanco de spaCy, con el segmentador jieba para la tokenizacion del chino y sin vectores estaticos. Se entrena a partir de texto de Wikipedia en chino etiquetado con GLiNER y de spans dorados del dataset OpenPII 1.5M de Ai4Privacy. El resultado es un modelo ligero, orientado a la deteccion de PII, con una mejora muy marcada frente al modelo generico multilingue xx_ent_wiki_sm en las metricas reportadas por el autor.

La relevancia del modelo es practica: cubre la deteccion de PII en chino, un idioma con menos cobertura en herramientas de anonimizacion, y lo hace con un formato de exportacion propio que incluye el diccionario de jieba. No obstante, el repositorio no incluye informacion sobre arquitectura interna, numero de parametros ni contexto, y el modelo registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy desde cero con segmentador jieba; sin vectores estaticos (detalles de la red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportacion hashner (incluye `jieba.txt` con el diccionario) |

## Arquitectura y entrenamiento

El modelo se entrena desde una pipeline en blanco de spaCy, con el segmentador jieba para la tokenizacion del chino y sin vectores estaticos. La arquitectura concreta de la red (tipo de capas, dimensiones, numero de parametros) no se detalla en la model card. El modelo se exporta en el formato propio de hashner, que empaqueta el diccionario de jieba como `jieba.txt` para que la libreria lo cargue junto con el modelo.

Los datos de entrenamiento combinan texto de Wikipedia en chino etiquetado con GLiNER y spans dorados del dataset OpenPII 1.5M de Ai4Privacy. La evaluacion reportada se realiza sobre el split de validacion de OpenPII, por lo que no solapa con los textos de entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas en chino para las categorias PERSON, LOCATION y ORGANIZATION.
- Deteccion de informacion personal identificable (PII) en texto chino, orientada a tareas de anonimizacion y filtrado.
- Segmentacion de texto chino mediante jieba, incluida en el paquete de exportacion.
- Carga e inferencia mediante la libreria hashner en Rust.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Anonimizacion de textos en chino: el modelo detecta nombres de persona, ubicaciones y organizaciones para sustituirlos o enmascararlos antes de publicar o compartir documentos.
- Filtrado de PII en pipelines de datos: integrado en un proceso de ingesta, permite marcar o eliminar spans sensibles en corpus de texto chino antes de almacenarlos o entrenar otros modelos.
- Cumplimiento normativo en tratamiento de datos: ayuda a localizar datos personales en registros y documentos en chino para tareas de revision y cumplimiento de proteccion de datos.
- Preprocesamiento de corpus para investigacion: permite limpiar conjuntos de datos en chino de entidades personales antes de su publicacion o analisis.
- Deteccion de entidades en contenido web o de Wikipedia: adecuado para extraer y etiquetar personas, lugares y organizaciones en texto enciclopedico, dominio representado en el entrenamiento.
- Moderacion y revision de contenido: permite localizar menciones de personas y organizaciones en texto generado por usuarios para su revision manual o automatica.

## Benchmarks y rendimiento

Resultados reportados por el autor con hashner (recall/precision) sobre el split de validacion de OpenPII:

| Modelo | OpenPII PER | OpenPII LOC |
|---|---|---|
| xx_ent_wiki_sm | .090/.400 | .024/.106 |
| este modelo | .857/.962 | .949/.935 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se reportan metricas para la categoria ORGANIZATION.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del modelo ni el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio es de 0.0 GB, lo que sugiere un modelo muy ligero, pero no se confirma.
- Opciones de despliegue: la model card solo documenta la carga mediante la libreria hashner en Rust (`hashner::Model::load`), previa descarga con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-zh-pii | NER con spaCy y jieba, formato hashner | chino | PERSON, LOCATION, ORGANIZATION | CC-BY-SA-4.0 | Hugging Face (0 descargas) |
| xx_ent_wiki_sm | NER multilingue de spaCy | multilingue | PERSON, LOCATION, ORGANIZATION y otras | MIT (spaCy) | spaCy / Hugging Face |
| Modelos NER de spaCy para chino | NER de spaCy | chino | segun pipeline | MIT (spaCy) | spaCy |

La comparativa se limita a los datos disponibles; no se dispone de informacion sobre parametros ni contexto de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no se documenta cobertura multilingue.
- Cubre unicamente tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras categorias de PII como correos, telefonos, direcciones o identificadores.
- No se reportan metricas para ORGANIZATION, por lo que su rendimiento en esa categoria es desconocido.
- No se detalla la arquitectura ni el tamano del modelo, lo que dificulta estimar requisitos y latencia en produccion.
- El modelo se evalua sobre el split de validacion de OpenPII, un dataset que tambien forma parte del entrenamiento; aunque el autor indica que no hay solapamiento de textos, la evaluacion no es completamente externa.
- Riesgo de sesgo y de alucinacion no documentado; al ser un modelo NER, el riesgo principal es la clasificacion erronea de spans, no la generacion de texto.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El modelo registra cero descargas y cero likes, y no hay evidencia de uso en produccion.
- La carga requiere la libreria hashner en Rust; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-zh-pii
- Repositorio hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia en chino: https://huggingface.co/datasets/wikimedia/wikipedia
