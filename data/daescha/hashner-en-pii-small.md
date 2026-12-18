# daescha/hashner-en-pii-small

## Resumen

hashner-en-pii-small es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto en ingles, desarrollado por el usuario daescha. Detecta tres tipos de entidad: PERSON, LOCATION y ORGANIZATION. Se distribuye en el formato de exportacion de la libreria hashner, una herramienta de inferencia escrita en Rust.

El modelo destaca por su tamano reducido: 6 MB, sin vectores estaticos, lo que lo hace adecuado para despliegues con recursos muy limitados. Se entreno desde cero sobre texto de Gretel y Enron etiquetado con GLiNER, junto con spans gold del dataset OpenPII 1.5M de Ai4Privacy. A pesar de su tamano, sus resultados en recall/precision son comparables e incluso superiores en algunos casos a spaCy `en_core_web_lg` y cercanos a la variante grande hashner-en-pii de 407 MB.

Su relevancia actual radica en la necesidad creciente de anonimizar o enmascarar datos personales en pipelines de procesamiento de texto, con un coste computacional minimo y una licencia permisiva (CC-BY-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NER sin vectores estaticos (modelo hashner, entrenado desde cero con `configs/novec.cfg`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato de exportacion hashner (carpeta de modelo local) |

## Arquitectura y entrenamiento

El modelo es un NER ligero de 6 MB sin vectores estaticos, entrenado desde cero mediante la configuracion `configs/novec.cfg` del proyecto hashner. Utiliza el tokenizador de spaCy `en_core_web_lg` (licencia MIT). La arquitectura concreta de la red (capas, dimensiones, mecanismo de atencion) no se detalla en la informacion disponible.

El entrenamiento combino texto de Gretel y Enron etiquetado con GLiNER, junto con spans gold del dataset OpenPII 1.5M de Ai4Privacy / Ai Suisse SA. La evaluacion sobre OpenPII procede del split de validacion, por lo que no solapa con los textos de entrenamiento. El codigo de entrenamiento y la preparacion de datos estan en el repositorio `daescha/pii-distill`. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo NER).

## Capacidades

- Deteccion de entidades nombradas en ingles: PERSON, LOCATION y ORGANIZATION.
- Enfoque especifico en PII (informacion personal identificable) para tareas de anonimizacion y enmascarado.
- Inferencia mediante la libreria hashner (Rust), con carga del modelo desde directorio local.
- Modelo extremadamente ligero (6 MB) sin vectores estaticos, apto para entornos con memoria reducida.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking (es un modelo NER, no un LLM generativo).
- Capacidad multilingue: limitada a ingles.

## Casos de uso

- Anonimizacion de datos antes de entrenar modelos: el modelo permite enmascarar nombres, ubicaciones y organizaciones en corpus de texto en ingles antes de usarlos en pipelines de entrenamiento o analisis, reduciendo el riesgo de filtrar PII.
- Cumplimiento de RGPD/GDPR en procesamiento de documentos: integrado en un pipeline previo al almacenamiento o envio a terceros, detecta y sustituye entidades personales en textos como correos o tickets.
- Procesamiento de correos corporativos (dominio Enron): el modelo se evaluo especificamente sobre texto de Enron, por lo que es adecuado para detectar entidades en correos empresariales con vocabulario y estructura similares.
- Despliegue en entornos con recursos minimos: con 6 MB y la libreria hashner en Rust, puede ejecutarse en dispositivos edge, contenedores ligeros o servicios con poca RAM donde spaCy `en_core_web_lg` (cientos de MB) no es viable.
- Preprocesado para sistemas de atencion al cliente: enmascarar nombres y organizaciones en conversaciones o transcripciones antes de almacenarlas o analizarlas.
- Filtrado de datos en pipelines de ingesta: detectar entidades sensibles en flujos de texto entrantes para decidir si un documento requiere revision o redaccion adicional.
- Etiquetado asistido de datasets: generar spans preliminares de PERSON/LOCATION/ORGANIZATION que luego se revisan manualmente, acelerando la creacion de datos anotados.

## Benchmarks y rendimiento

Resultados de recall/precision con hashner. Las puntuaciones de Enron holdout miden la concordancia con etiquetas de GLiNER.

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC | Enron PER | Enron ORG |
|---|---|---|---|---|---|---|---|
| en_core_web_lg | .769/.498 | .521/.435 | .747/.243 | .760/.788 | .473/.876 | .569/.684 | .323/.385 |
| hashner-en-pii (407 MB) | .802/.410 | .912/.645 | .767/.411 | .934/.928 | .776/.959 | .709/.787 | .445/.618 |
| this model (6 MB) | .837/.383 | .912/.613 | .762/.304 | .905/.873 | .716/.941 | .663/.752 | .483/.574 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo ocupa 6 MB en disco, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; por su tamano puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer (e incluso en CPU y dispositivos edge) dado su tamano de 6 MB.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load("models/en")`; descarga con `hf download daescha/hashner-en-pii-small --local-dir models/en`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-en-pii-small (este modelo) | 6 MB | en | NER PII (hashner) | CC-BY-4.0 | Hugging Face |
| hashner-en-pii | 407 MB | en | NER PII (hashner) | no disponible en la informacion | Hugging Face |
| spaCy en_core_web_lg | cientos de MB (no especificado) | en | NER general (spaCy) | MIT (tokenizador; licencia del modelo no detallada) | spaCy / Hugging Face |

El modelo pequeno mantiene un recall alto (superior a spaCy en casi todas las categorias y cercano a la variante de 407 MB) con una precision algo menor, a cambio de un tamano 68 veces inferior al de hashner-en-pii.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Precision relativamente baja en algunas categorias (por ejemplo, Gretel ORG .304 y Gretel PER .383), lo que puede generar falsos positivos en produccion.
- Solo detecta tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no cubre otras categorias de PII como emails, telefonos, direcciones o identificadores.
- Las puntuaciones de Enron holdout miden concordancia con etiquetas de GLiNER, no con anotacion humana gold, por lo que deben interpretarse con cautela.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a Ai4Privacy / Ai Suisse SA por el dataset OpenPII y a spaCy por el tokenizador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados (libreria hashner en Rust, poco extendida).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a NER) ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-en-pii-small
- Variante grande: https://huggingface.co/daescha/hashner-en-pii
- Repositorio hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
