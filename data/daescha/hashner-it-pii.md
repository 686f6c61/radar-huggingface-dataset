# daescha/hashner-it-pii

## Resumen

hashner-it-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en italiano. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion de hashner, una libreria propia escrita en Rust. El modelo deriva de `spacy/xx_ent_wiki_sm`, un modelo multilingue de spaCy, mediante un proceso de ajuste fino orientado a tres tipos de entidad: PERSON, LOCATION y ORGANIZATION.

El problema que aborda es la anonimizacion y el filtrado de datos personales en textos italianos, un paso previo habitual en pipelines de cumplimiento normativo (RGPD) y de preparacion de datos para entrenamiento. Frente al modelo base, la model card reporta mejoras sustanciales tanto en recall como en precision sobre los conjuntos de evaluacion Gretel y OpenPII.

Se trata de un modelo de dimensiones reducidas (hereda la arquitectura ligera de `xx_ent_wiki_sm`, un modelo de tipo pipeline estadistico de spaCy y no un transformer generativo), por lo que su interes no reside en la generacion de texto sino en la extraccion de entidades a bajo coste computacional. El repositorio tiene un tamano declarado de 0.0 GB y, en el momento de la consulta, no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo NER de spaCy (`xx_ent_wiki_sm` ajustado), exportado al formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano (it) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportacion hashner (libreria `hashner`, Rust) |

## Arquitectura y entrenamiento

El modelo parte de `spacy/xx_ent_wiki_sm`, el modelo estadistico multilingue de spaCy entrenado sobre Wikipedia. Sobre esa base se realiza un ajuste fino de NER para italiano, segun la model card, utilizando texto etiquetado con GLiNER sobre datos de Gretel y Wikipedia en italiano, ademas de spans dorados de OpenPII. El resultado se exporta al formato propio de la libreria hashner, consumible desde Rust.

Los datos de entrenamiento declarados son el dataset `ai4privacy/pii-masking-openpii-1.5m` (Ai4Privacy / Ai Suisse SA, CC-BY-4.0) y texto de Wikipedia en italiano (CC-BY-SA-4.0). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable dado que no es un modelo generativo. La innovacion principal es el propio pipeline de destilacion y etiquetado (repositorio `pii-distill`) que combina etiquetado automatico con GLiNER y spans gold de OpenPII.

## Capacidades

- Reconocimiento de entidades nombradas de tipo PERSON, LOCATION y ORGANIZATION en texto italiano.
- Deteccion de PII orientada a anonimizacion y enmascarado de datos personales.
- Exportacion e inferencia mediante la libreria hashner en Rust.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni matematicas.
- No dispone de soporte documentado de tool calling, function calling ni comportamiento agentico.
- Capacidad multilingue limitada al italiano (idioma declarado `it`), aunque hereda el caracter multilingue del modelo base spaCy.

## Casos de uso

- Anonimizacion de documentos en italiano: el modelo detecta nombres de personas, lugares y organizaciones para sustituirlos o enmascararlos antes de almacenar o compartir el texto, apoyandose en su recall alto en PERSON y LOCATION.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso de preprocesado para localizar PII en corpus italianos antes de su tratamiento o publicacion.
- Preparacion de datasets de entrenamiento: filtrar o redactar informacion personal en textos italianos recopilados de la web antes de usarlos para entrenar otros modelos.
- Procesamiento de registros y formularios: extraer entidades (nombres, localidades, empresas) de texto libre en italiano para su normalizacion en bases de datos.
- Enmascarado previo a la traduccion o al analisis: eliminar PII antes de enviar texto italiano a servicios externos o a modelos de mayor tamano.
- Moderacion y revision de contenido: marcar automaticamente menciones a personas u organizaciones en flujos de revision editorial en italiano.

## Benchmarks y rendimiento

Resultados de recall/precision reportados en la model card (formato recall/precision):

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| xx_ent_wiki_sm | .701/.242 | .667/.206 | .307/.152 | .581/.595 | .454/.534 |
| hashner-it-pii | .808/.464 | .922/.714 | .711/.433 | .849/.815 | .740/.949 |

La evaluacion de OpenPII procede del split de validacion, sin solapamiento con los textos de entrenamiento segun el autor. No se reportan resultados en benchmarks estandar de PLN (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible; al derivar de un modelo estadistico ligero de spaCy, la huella de memoria es reducida y probablemente apta para CPU.
- GPU recomendadas: no disponible; no requiere GPU para inferencia en la mayoria de escenarios.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna e incluso en CPU, aunque no se aportan cifras concretas.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load`; descarga con `hf download daescha/hashner-it-pii`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-it-pii | NER spaCy ajustado, formato hashner | Italiano | PER, LOC, ORG | CC-BY-SA-4.0 | Hugging Face |
| spacy/xx_ent_wiki_sm | NER spaCy multilingue (base) | Multilingue | PER, LOC, ORG, MISC | MIT | Hugging Face / spaCy |
| Modelos NER italianos de spaCy | NER estadistico | Italiano | Diversas | MIT (tipicamente) | spaCy |

La comparativa se limita al modelo base y a alternativas de la familia spaCy; no se dispone de datos de otros modelos NER especificos de PII en italiano en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras categorias de PII como numeros de documento, telefonos o correos.
- Idioma limitado al italiano; el rendimiento en otros idiomas no esta garantizado pese al origen multilingue del modelo base.
- Riesgo de falsos positivos y negativos inherente a la deteccion de entidades; la precision en Gretel PER es de .464, lo que implica una tasa de falsos positivos considerable.
- Licencia CC-BY-SA-4.0: impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su uso comercial y la redistribucion.
- Los resultados de OpenPII proceden del split de validacion; no se aportan evaluaciones independientes.
- Repositorio sin descargas ni validacion externa en el momento de la consulta; tratar con cautela en produccion.
- Depende de la libreria hashner y de su formato de exportacion, lo que limita la interoperabilidad con ecosistemas estandar como transformers o spaCy directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-it-pii
- Repositorio hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy: https://huggingface.co/spacy/xx_ent_wiki_sm
