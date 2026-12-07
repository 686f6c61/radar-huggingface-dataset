# daescha/hashner-de-pii-small

## Resumen

hashner-de-pii-small es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en aleman. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion de hashner, una libreria propia escrita en Rust. El modelo parte del pipeline NER de spaCy `de_core_news_lg` y lo afina para las categorias PERSON, LOCATION y ORGANIZATION, con el objetivo de mejorar la deteccion de datos personales en textos en aleman frente al modelo base.

La relevancia practica del modelo reside en su caso de uso: el enmascarado y la anonimizacion de PII en flujos de datos, un requisito habitual en cumplimiento normativo (RGPD) y en la preparacion de corpus para entrenamiento. Frente a `de_core_news_lg`, el modelo mejora de forma notable el recall en las tres categorias, lo que reduce el numero de entidades personales que se escapan al filtro.

Se trata de un modelo pequeno (repo de 0.0 GB, sin vectores estaticos) orientado a inferencia ligera mediante la libreria hashner. La model card no detalla arquitectura interna, numero de parametros ni longitud de contexto; esa informacion no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline NER derivado de spaCy `de_core_news_lg`, sin vectores estaticos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato de exportacion hashner (libreria `hashner`, Rust); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un afinado del componente NER del pipeline `de_core_news_lg` de spaCy, que se exporta al formato propio de la libreria hashner. Segun la model card, el afinado se realiza sin vectores estaticos, es decir, se prescinde de las representaciones de palabra preentrenadas del modelo original para reducir el tamano del artefacto. La arquitectura subyacente concreta (tipo de red, dimensiones, numero de capas) no se detalla en la informacion disponible.

El entrenamiento combina tres fuentes: spans etiquetados con GLiNER sobre texto de Gretel, el dataset OpenPII (`ai4privacy/pii-masking-openpii-1.5m`) y los spans gold de GermEval 2014. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo NER de este tipo). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio formato de exportacion hashner.

## Capacidades

- Reconocimiento de entidades nombradas en aleman para las categorias PERSON, LOCATION y ORGANIZATION.
- Deteccion de informacion personal identificable (PII) en textos, orientada a enmascarado y anonimizacion.
- Exportacion e inferencia mediante la libreria hashner (Rust), con carga del modelo desde un directorio local.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el modelo esta entrenado y evaluado solo en aleman.
- No se documenta vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Anonimizacion de PII en corpus alemanes: el modelo etiqueta nombres de personas, lugares y organizaciones para sustituirlos por marcadores antes de compartir o publicar datos, con un recall alto en PERSON (0.826 en Gretel, 0.869 en OpenPII) que reduce fugas de datos personales.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al envio de textos a terceros, permite detectar y redactar datos personales en documentos en aleman de forma automatizada.
- Preparacion de datasets para entrenamiento: al filtrar PII de textos alemanes antes de usarlos como corpus, se evita que el modelo entrenado memorice datos personales.
- Procesamiento de registros y formularios: extraccion de nombres de personas y organizaciones en textos administrativos o de atencion al cliente en aleman para su clasificacion o redaccion.
- Enmascarado en logs y trazas de aplicaciones: deteccion de entidades en mensajes de registro en aleman antes de su envio a sistemas de observabilidad.
- Analisis de documentos legales o periodisticos: identificacion de organizaciones y localizaciones citadas en textos alemanes para indexacion o extraccion de relaciones.
- Filtrado previo en moderacion de contenido: localizacion de nombres propios en textos generados por usuarios para su tratamiento diferenciado.

## Benchmarks y rendimiento

Resultados de recall/precision publicados en la model card (formato recall/precision), comparando con el modelo base `de_core_news_lg`:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| de_core_news_lg | .709/.427 | .601/.312 | .535/.209 | .836/.837 | .672/.791 |
| hashner-de-pii-small | .826/.457 | .888/.486 | .828/.294 | .869/.923 | .899/.898 |

La evaluacion de OpenPII procede del split de validacion, por lo que no solapa con los textos de entrenamiento. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.0 GB y el modelo se describe como pequeno y sin vectores estaticos, lo que sugiere un consumo de memoria reducido.
- GPU recomendadas: no disponible; por el tamano del artefacto, es probable que funcione en CPU, pero no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el tamano del repo apunta a que cabria en cualquier GPU de consumo, pero no se documenta.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hashner-de-pii-small | NER / PII | de | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| spaCy `de_core_news_lg` | NER (pipeline) | de | no disponible | no disponible | MIT | spaCy / Hugging Face |
| OpenPII (dataset) | dataset de PII | multilingue | no aplica | no aplica | CC-BY-4.0 | Hugging Face |

Frente a `de_core_news_lg`, el modelo mejora el recall en todas las categorias evaluadas (por ejemplo, LOC en Gretel pasa de .601 a .888 y ORG de .535 a .828), a costa de una precision solo ligeramente superior en la mayoria de casos. No se dispone de datos de otros modelos NER alemanes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman; no se ha evaluado en otros idiomas.
- La precision es baja en varias categorias (por ejemplo, ORG en Gretel con .294 y PER en Gretel con .457), lo que implica un volumen relevante de falsos positivos en el enmascarado.
- El modelo se evalua con la propia libreria hashner; los resultados pueden no ser directamente comparables con metricas obtenidas con otras herramientas.
- Riesgo de alucinacion y de entidades no detectadas: al ser un modelo NER, los errores se manifiestan como entidades omitidas o mal clasificadas, no como texto generado.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y respetar las atribuciones de OpenPII, GermEval 2014 y spaCy indicadas en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.
- No se documentan sesgos especificos; al entrenarse sobre datos de PII y GermEval, puede heredar los sesgos de esos corpus.
- El formato de pesos es propietario de la libreria hashner, lo que limita su uso fuera de ese ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-de-pii-small
- Repositorio hashner: https://github.com/daescha/hashner
- Dataset OpenPII: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- GermEval 2014 NER: https://sites.google.com/site/germeval2014ner/
- Modelo base spaCy `de_core_news_lg`: no disponible como enlace directo en la informacion proporcionada
