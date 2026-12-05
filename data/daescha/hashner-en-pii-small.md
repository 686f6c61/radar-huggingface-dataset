# daescha/hashner-en-pii-small

## Resumen

hashner-en-pii-small es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto en ingles. Lo desarrolla daescha y se distribuye en el formato de exportacion de hashner, una libreria de inferencia escrita en Rust. El modelo detecta tres tipos de entidad: PERSON, LOCATION y ORGANIZATION, y esta pensado para tareas de anonimizacion y filtrado de datos sensibles en pipelines de produccion.

La propuesta diferencial es el tamano: 6 MB de pesos, sin vectores estaticos, lo que lo hace apto para despliegues con restricciones severas de memoria o latencia. Se entrena desde cero con la configuracion `configs/novec.cfg` sobre texto de Gretel y Enron etiquetado con GLiNER, mas los spans gold del dataset OpenPII. El tokenizador es el de spaCy `en_core_web_lg`, lo que vincula parte del preprocesado a esa libreria.

Es relevante en el contexto actual de cumplimiento normativo (RGPD, redaccion de documentos, preprocesado de datasets) porque ofrece una alternativa de muy bajo coste computacional frente a modelos NER Transformer de cientos de megabytes, con una perdida de recall y precision acotada y documentada en la propia model card. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo NER en formato hashner (libreria Rust), sin vectores estaticos; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible (pesos de 6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye ya en un formato compacto propio) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | formato de exportacion hashner (carpeta de modelo cargada con `hashner::Model::load`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que es un modelo NER sin vectores estaticos, entrenado desde cero con la configuracion `configs/novec.cfg` de la libreria hashner. La inferencia se realiza con esa libreria, escrita en Rust, y los pesos se cargan desde un directorio local. El tokenizador es el de spaCy `en_core_web_lg` (licencia MIT), por lo que el texto debe tokenizarse de forma compatible con ese modelo.

El entrenamiento combina texto de Gretel y Enron etiquetado automaticamente con GLiNER, junto con los spans gold del dataset ai4privacy/pii-masking-openpii-1.5m (OpenPII 1.5M, de Ai4Privacy / Ai Suisse SA, CC-BY-4.0). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de ajuste con RLHF o DPO. La evaluacion sobre OpenPII usa el split de validacion, que segun el autor no solapa con los textos de entrenamiento.

## Capacidades

- Reconocimiento de entidades nombradas en ingles para tres categorias: PERSON, LOCATION y ORGANIZATION.
- Deteccion de PII orientada a anonimizacion y redaccion de documentos.
- Inferencia de muy bajo coste: pesos de 6 MB y carga mediante la libreria Rust hashner.
- Ejecucion local sin dependencia de servicios externos ni GPU dedicada.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Redaccion de documentos legales y expedientes: pasar el texto por el modelo antes de archivarlo y sustituir las entidades PERSON, LOCATION y ORGANIZATION detectadas por marcadores, reduciendo la exposicion de datos personales en repositorios internos.
- Preprocesado de datasets para entrenamiento: filtrar o enmascarar PII en corpus en ingles antes de publicarlos o de usarlos en el entrenamiento de otros modelos, con un coste de 6 MB por instancia.
- Cumplimiento del RGPD en logs de aplicaciones: integrar el modelo en el pipeline de logging para anonimizar nombres y organizaciones antes de enviar los registros a un sistema de observabilidad externo.
- Enmascarado en atencion al cliente: procesar transcripciones o correos entrantes en ingles para eliminar datos identificativos antes de que lleguen a herramientas de analitica o a modelos de lenguaje de terceros.
- Filtrado en entornos con recursos limitados: desplegar el modelo en dispositivos edge, contenedores pequenos o funciones serverless donde un NER Transformer de cientos de megabytes no cabe en memoria.
- Anonimizacion de correo corporativo (dominio Enron): el modelo se evalua especificamente sobre texto de Enron, por lo que encaja en la limpieza de buzones y archivos de correo historicos antes de su publicacion o analisis.
- Componente de un pipeline Rust: al cargarse con `hashner::Model::load`, se integra de forma nativa en servicios escritos en Rust sin necesidad de un runtime de Python.

## Benchmarks y rendimiento

Resultados de recall/precision reportados por el autor. Las puntuaciones de Enron miden la concordancia con las etiquetas de GLiNER.

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC | Enron PER | Enron ORG |
|---|---|---|---|---|---|---|---|
| en_core_web_lg | .769/.498 | .521/.435 | .747/.243 | .760/.788 | .473/.876 | .569/.684 | .323/.385 |
| hashner-en-pii (407 MB) | .802/.410 | .912/.645 | .767/.411 | .934/.928 | .776/.959 | .709/.787 | .445/.618 |
| hashner-en-pii-small (6 MB) | .837/.383 | .912/.613 | .762/.304 | .905/.873 | .716/.941 | .663/.752 | .483/.574 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible, ya que el modelo no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; con 6 MB de pesos, la huella en memoria es minima y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) seria mas que suficiente si se desea acelerar.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: libreria hashner (Rust); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Entidades | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hashner-en-pii-small | 6 MB | PERSON, LOCATION, ORGANIZATION | CC-BY-4.0 | hashner | Objeto de esta ficha |
| hashner-en-pii | 407 MB | PERSON, LOCATION, ORGANIZATION | no disponible en la informacion | hashner | Mayor recall y precision en la mayoria de categorias, a costa de ~68x mas peso |
| spaCy en_core_web_lg | no disponible | NER general (incluye PER, LOC, ORG) | MIT | spaCy | Peor rendimiento en PII segun los datos del autor; mayor ecosistema y soporte |

No se dispone de datos comparativos con otros modelos NER especializados en PII en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Cubre unicamente tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras categorias de PII como correos, telefonos, direcciones, numeros de tarjeta o identificadores fiscales.
- Parte del etiquetado de entrenamiento es automatico (GLiNER sobre Gretel y Enron), por lo que puede heredar sesgos y errores de ese etiquetador; las puntuaciones de Enron miden concordancia con GLiNER, no verdad absoluta.
- Precision moderada en ORGANIZATION (por ejemplo, .304 en Gretel ORG y .574 en Enron ORG), lo que puede generar falsos positivos en textos con muchas mayusculas o nombres propios ambiguos.
- El modelo se distribuye como repositorio de 0.0 GB segun Hugging Face y con 0 descargas; no hay evidencia de uso en produccion ni de mantenimiento posterior a la creacion (diciembre de 2026).
- La licencia CC-BY-4.0 permite uso comercial pero exige atribucion al autor y al dataset OpenPII; conviene revisar los terminos de las fuentes de entrenamiento (Gretel, Enron, spaCy) antes de un despliegue comercial.
- La tokenizacion depende de spaCy `en_core_web_lg`, lo que anade una dependencia externa al pipeline.
- No es un modelo generativo: no puede redactar, resumir ni razonar; solo etiqueta spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-en-pii-small
- Modelo mayor de la misma familia: https://huggingface.co/daescha/hashner-en-pii
- Repositorio de la libreria hashner: https://github.com/daescha/hashner
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
