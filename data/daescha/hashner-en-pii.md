# daescha/hashner-en-pii

## Resumen

hashner-en-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto en ingles. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion de la libreria hashner, un runtime propio escrito en Rust. No se trata de un modelo generativo ni de un transformer de gran tamano: parte de spaCy `en_core_web_lg` (un pipeline clasico de NLP con vectores estaticos) y afina su componente NER sobre texto etiquetado con GLiNER y anotaciones gold del corpus OpenPII.

El modelo cubre tres tipos de entidad: PERSON, LOCATION y ORGANIZATION, orientadas a la deteccion de datos personales en flujos de texto como correos corporativos (Enron) o registros sinteticos (Gretel). Su relevancia practica esta en el filtrado y anonimizacion de PII antes de almacenar o procesar texto, un paso cada vez mas exigido por normativas de privacidad como el RGPD.

El repositorio es pequeno (0,4 GB) y tiene un uso muy bajo (0 descargas, 0 likes en el momento de la consulta), por lo que debe considerarse un artefacto de nicho, sin validacion externa de la comunidad. La model card no declara pipeline en Hugging Face ni ofrece datos de arquitectura mas alla del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy `en_core_web_lg` con componente NER afinado (no es un transformer generativo); exportado en formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del pipeline spaCy subyacente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | formato de exportacion hashner (runtime Rust); modelo base en spaCy |
| Tamano del repositorio | 0,4 GB |
| Modelo base | spacy/en_core_web_lg |
| Dataset de entrenamiento | ai4privacy/pii-masking-openpii-1.5m (mas texto Gretel y Enron etiquetado con GLiNER) |
| Etiquetas de entidad | PERSON, LOCATION, ORGANIZATION |

## Arquitectura y entrenamiento

El modelo no es un transformer de gran escala. Se construye sobre spaCy `en_core_web_lg`, un pipeline de NLP en ingles que combina tokenizacion, tagger, parser y un componente de reconocimiento de entidades con vectores de palabra estaticos. Sobre ese componente NER se realiza un ajuste fino (fine-tuning) para la tarea de deteccion de PII, y el resultado se exporta al formato propio de hashner, que se carga desde Rust mediante `hashner::Model::load`.

El entrenamiento combina tres fuentes: texto de Gretel y de los correos de Enron etiquetados automaticamente con GLiNER, mas los spans gold del dataset OpenPII 1.5M de Ai4Privacy / Ai Suisse SA (CC-BY-4.0). Segun la model card, la evaluacion sobre OpenPII procede del split de validacion y no solapa con los textos de entrenamiento. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo NER de este tipo). Tampoco se describe ninguna innovacion arquitectonica mas alla del ajuste del componente NER de spaCy.

## Capacidades

- Reconocimiento de entidades nombradas de tipo PERSON, LOCATION y ORGANIZATION en texto en ingles.
- Deteccion de informacion personal identificable (PII) orientada a tareas de anonimizacion y filtrado.
- Inferencia mediante el runtime hashner (Rust), cargando el modelo desde un directorio local.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo de etiquetado de secuencias.
- No dispone de tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No incluye vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Anonimizacion de PII en correos corporativos: el modelo etiqueta PERSON, LOCATION y ORGANIZATION en cadenas de correo (dominio Enron, presente en el entrenamiento) para enmascarar nombres y entidades antes de archivarlas o analizarlas.
- Cumplimiento del RGPD en pipelines de datos: como paso previo al almacenamiento de texto de clientes, se ejecuta el modelo para localizar y redactar datos personales y reducir el riesgo de tratamiento no autorizado.
- Preprocesado para entrenamiento de modelos: filtrar PII en corpus en ingles antes de usarlos en el entrenamiento de otros modelos, evitando memorizacion de datos personales.
- Redaccion de documentos legales o sanitarios: deteccion de nombres de personas y organizaciones en textos que deben compartirse con terceros tras una revision de privacidad.
- Enriquecimiento de registros sinteticos: al estar entrenado con datos Gretel, puede usarse para validar que los registros sinteticos generados contienen las entidades esperadas y no filtran datos reales.
- Integracion en servicios backend en Rust: al cargarse con el runtime hashner, encaja en servicios de alto rendimiento escritos en Rust que necesiten un paso ligero de deteccion de entidades sin depender de Python.
- Moderacion y auditoria de logs: etiquetar entidades en registros de aplicacion para detectar fugas accidentales de nombres u organizaciones.

## Benchmarks y rendimiento

La model card publica resultados de recall/precision (formato `recall/precision`) sobre distintos conjuntos. Enron es un holdout y sus puntuaciones miden la concordancia con las etiquetas de GLiNER; OpenPII corresponde al split de validacion.

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC | Enron PER | Enron ORG |
|---|---|---|---|---|---|---|---|
| en_core_web_lg | .769/.498 | .521/.435 | .747/.243 | .760/.788 | .473/.876 | .569/.684 | .323/.385 |
| hashner-en-pii | .802/.410 | .912/.645 | .767/.411 | .934/.928 | .776/.959 | .709/.787 | .445/.618 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un modelo NER de este tipo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que el modelo es muy ligero y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente si se desea aceleracion.
- Cabe en cualquier GPU consumer y en la mayoria de entornos sin GPU.
- Opciones de despliegue: runtime hashner (Rust) mediante `hashner::Model::load`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo spaCy exportado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entidades | Idiomas | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| hashner-en-pii | NER spaCy afinado (hashner) | PERSON, LOCATION, ORGANIZATION | en | cc-by-4.0 | no disponible | Ver tabla de benchmarks |
| spaCy en_core_web_lg | NER spaCy generico | Amplio conjunto de entidades | en | MIT | no disponible | Inferior en LOC y ORG segun la model card |
| GLiNER | NER zero-shot basado en transformer | Configurable por prompt | multilingue | no disponible | no disponible | Usado como etiquetador de referencia en el entrenamiento |

La comparativa se limita a los datos de la model card; no se dispone de resultados de otros modelos de PII comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras categorias de PII como correos, telefonos, numeros de tarjeta o identificadores.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Las puntuaciones de Enron miden concordancia con etiquetas de GLiNER, no con anotacion humana gold, por lo que pueden sobreestimar la calidad real.
- La precision en Gretel PER es baja (.410), lo que implica una tasa notable de falsos positivos en nombres de persona.
- Riesgo de alucinacion no aplica (modelo discriminativo), pero si de falsos positivos y negativos en la etiquetacion.
- Licencia cc-by-4.0: permite uso comercial con atribucion; el modelo base spaCy es MIT y el dataset OpenPII es CC-BY-4.0, cuyas condiciones de atribucion deben respetarse.
- Proyecto con cero descargas y cero likes: sin validacion externa, mantenimiento incierto y documentacion minima; no recomendable como dependencia critica en produccion sin evaluacion propia.
- Depende del runtime hashner (Rust) para su carga; no hay soporte documentado en ecosistemas Python estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-en-pii
- Repositorio hashner: https://github.com/daescha/hashner
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Modelo base spaCy en_core_web_lg: https://huggingface.co/spacy/en_core_web_lg
