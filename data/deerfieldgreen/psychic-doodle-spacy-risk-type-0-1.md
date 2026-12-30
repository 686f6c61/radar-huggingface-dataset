# deerfieldgreen/psychic-doodle-spacy-risk-type-0.1

## Resumen

`psychic-doodle-spacy-risk-type-0.1` es un modelo de clasificacion de texto en ingles publicado por el usuario `deerfieldgreen` sobre la libreria spaCy. Su tarea concreta es leer un parrafo de la seccion de factores de riesgo (Item 1A) de un informe anual 10-K y asignarle una de diez categorias de riesgo: cadena de suministro, regulatorio, competencia, ciberseguridad, macroeconomia y divisas, legal, personas clave, finanzas, acciones y desastres o salud.

El modelo parte de `spacy/en_core_web_lg` y se ha afinado por completo con 13.862 parrafos extraidos del corpus EDGAR-CORPUS, con particion por empresa para evitar fuga de vocabulario entre entrenamiento y prueba. El autor lo publica de forma deliberada como ejemplo de trabajo de ajuste fino, no como la mejor herramienta para la tarea: en su propia evaluacion, un clasificador logistico sobre recuentos de palabras obtiene mejor macro-F1 (0.746 frente a 0.719).

Su relevancia es metodologica: documenta de forma transparente un fallo de validacion (el modelo no supera la linea base de bolsa de palabras) junto con el desglose de rendimiento por clase, el umbral de confianza recomendado y los tiempos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spaCy Transformer-less pipeline sobre `spacy/en_core_web_lg` (componente textcat con capa de clasificacion nueva sobre las capas de lectura afinadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (la licencia MIT de `en_core_web_lg` se incluye en el repositorio) |
| Formato de pesos | Formato nativo de spaCy (paquete de pipeline descargable con `snapshot_download`), 0.4 GB de repositorio |

## Arquitectura y entrenamiento

El modelo se construye afinando integramente las capas de lectura de `spacy/en_core_web_lg` y anadiendo encima una nueva capa de clasificacion de texto que produce una distribucion de probabilidad sobre diez etiquetas de riesgo. El pipeline se carga con spaCy (version `>=3.8.14, <3.9`) y la prediccion se lee del diccionario `doc.cats`.

El conjunto de entrenamiento consta de 13.862 parrafos procedentes de EDGAR-CORPUS (`eloukas/edgar-corpus`), correspondientes a informes 10-K presentados entre 2012 y 2020. La particion se realizo por empresa para impedir que la reutilizacion de formulaciones entre documentos de la misma compania contamine el conjunto de prueba. La etiqueta de referencia es el tipo del encabezado que la propia empresa coloco sobre cada parrafo. El autor entrenó ademas dos variantes de comparacion no publicadas (pesos congelados y inicializacion en blanco) para cuantificar el efecto del ajuste fino.

## Capacidades

- Clasificacion de texto en ingles en una de diez categorias de riesgo financiero: `supply_chain`, `regulatory`, `competition`, `cyber`, `macro_fx`, `legal`, `key_people`, `finance`, `stock` y `disaster_health`.
- Salida probabilistica por clase (`doc.cats`), con umbral de confianza recomendado de 0.40 para aceptar una prediccion.
- Procesamiento documento a documento dentro del pipeline estandar de spaCy, por lo que se combina con componentes de tokenizacion, POS y reconocimiento de entidades del modelo base si se mantienen en el pipeline.
- Inferencia en CPU a alta velocidad: 0,0039 segundos por parrafo en un Apple M3 Pro.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio segun la informacion disponible.
- Etiquetado de una sola clase por parrafo; el autor indica que para multiples tipos simultaneos debe usarse otro modelo de su coleccion ("Risk Tags").

## Casos de uso

- Triaje de factores de riesgo en informes 10-K: extraer Item 1A, dividir en parrafos y clasificarlos para construir un indice tematico automatizado de los riesgos declarados por una compania a lo largo de varios ejercicios.
- Analisis longitudinal de riesgo de una empresa cotizada: procesar los 10-K de 2012 a 2020 de una misma compania y comparar la distribucion de categorias de riesgo anualmente para detectar cambios en el discurso.
- Filtrado previo a revision humana: descartar o priorizar parrafos con confianza mayor o igual a 0.40 (el autor reporta 75% de acierto sobre el 94% de parrafos retenidos) antes de que un analista lea los restantes.
- Construccion de conjuntos etiquetados de forma debil para entrenar otros modelos: usar las predicciones sobre grandes volumenes de EDGAR como etiquetas preliminares en tareas de mas categorias.
- Investigacion academica sobre validacion en clasificacion financiera: el modelo sirve como ejemplo reproducible de comparacion frente a lineas base simples (bolsa de palabras, reglas por palabras clave, red sin preentrenamiento).
- Prototipado de busqueda de documentos por tipo de riesgo: indexar parrafos con su etiqueta y permitir consultas del tipo "parrafos de riesgo legal con confianza alta" dentro de un archivo documental.
- Analisis de series temporales sectoriales: agregar predicciones por sector para observar la proporcion de parrafos dedicados a ciberseguridad, macroeconomia o cadena de suministro en un ano concreto.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 parrafos de 499 empresas no vistas en entrenamiento; la referencia es el tipo del encabezado colocado por la propia compania.

| Modelo | Macro-F1 | Accuracy |
|---|---|---|
| Recuentos de palabras y regresion logistica | 0.746 | 0.747 |
| Misma red, inicializacion en blanco | 0.729 | 0.732 |
| spaCy large afinado (este modelo) | 0.719 | 0.721 |
| Laya afinado | 0.616 | 0.615 |
| Laya sin entrenar | 0.578 | 0.578 |
| Reglas por palabras clave | 0.536 | 0.469 |
| spaCy large congelado | 0.443 | 0.447 |

Resultados frente a la puerta de validacion definida por el autor:

| Puerta: superar a... | Ganancia (intervalo 95%) | Resultado |
|---|---|---|
| Reglas por palabras clave | +0.183 (+0.149 a +0.217) | superada |
| spaCy large congelado | +0.276 (+0.242 a +0.308) | superada |
| Recuentos de palabras y regresion logistica | -0.027 (-0.049 a -0.006) | no superada |

F1 por tipo de riesgo:

| Tipo de riesgo | Etiqueta | F1 |
|---|---|---|
| Proveedores y socios | `supply_chain` | 0.712 |
| Regulacion | `regulatory` | 0.699 |
| Competencia | `competition` | 0.563 |
| Ciberseguridad y datos | `cyber` | 0.774 |
| Economia y exterior | `macro_fx` | 0.635 |
| Patentes y pleitos | `legal` | 0.827 |
| Personas | `key_people` | 0.681 |
| Deuda y caja | `finance` | 0.765 |
| Titulos de la empresa | `stock` | 0.808 |
| Desastres y enfermedad | `disaster_health` | 0.726 |

Calibracion: con umbral de confianza de 0.40 se retienen el 94% de los parrafos de la prueba, con un 75% de acierto entre los retenidos.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el repositorio ocupa 0.4 GB, por lo que la inferencia cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor midio 0,0039 segundos por parrafo en la CPU de un Apple M3 Pro.
- Cabe en GPU consumer: si, en cualquier modelo con al menos el espacio del paquete en memoria (GPU con 2 GB o mas resulta suficiente de forma holgada).
- Opciones de despliegue: unicamente el runtime de spaCy (`spacy>=3.8.14,<3.9`) con `huggingface_hub.snapshot_download`. No hay pesos en GGUF, safetensors ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,0039 segundos por parrafo en Apple M3 Pro (unos 256 parrafos por segundo en ese entorno). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Macro-F1 | Accuracy | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spaCy large afinado (este modelo) | 0.719 | 0.721 | Pipeline spaCy | Apache 2.0 | Publicado |
| Recuentos de palabras + regresion logistica | 0.746 | 0.747 | Linea base clasica | no aplica | Implementacion propia |
| Laya afinado | 0.616 | 0.615 | Red neuronal pequena | no disponible | no disponible |
| spaCy large congelado | 0.443 | 0.447 | Pipeline spaCy | Apache 2.0 | No publicado |
| Reglas por palabras clave | 0.536 | 0.469 | Sistema experto | no aplica | Implementacion propia |

No se dispone de comparaciones con modelos generalistas de clasificacion financiera (LLM, clasificadores supervisados de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que un simple recuento de palabras con regresion logistica supera a este modelo (diferencia de -0.027 en macro-F1), por lo que no es la mejor opcion para produccion.
- Asigna una unica etiqueta por parrafo, mientras que los riesgos reales suelen solaparse y un mismo parrafo puede tratar varios tipos.
- Las etiquetas de referencia proceden de los encabezados de las empresas y son ruidosas: el autor cita el ejemplo de un parrafo sobre contrataciones bajo el encabezado "Regulation".
- Solo cubre ingles y documentos de 2012 a 2020; el conjunto incluye abundante contenido sobre COVID-19 en 2020, lo que puede sesgar hacia `disaster_health`.
- Clase con peor rendimiento: `competition` (F1 0.563), por debajo del umbral de confianza recomendado en muchos casos.
- Licencia Apache 2.0 con atribucion de la licencia MIT de `en_core_web_lg` incluida en el repositorio.
- El autor declara explicitamente que no es asesoramiento de inversion y que es un proyecto de aprendizaje.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un clasificador), pero si hay error de etiquetado y sobreconfianza: se recomienda filtrar por `doc.cats` con umbral 0.40.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni versionado declarado mas alla de 0.1.
- Uso de etiquetas think: no aplica, el modelo no es generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deerfieldgreen/psychic-doodle-spacy-risk-type-0.1
- Modelo base: https://huggingface.co/spacy/en_core_web_lg
- Dataset de entrenamiento: https://huggingface.co/datasets/eloukas/edgar-corpus
- Coleccion del autor (Risk Paragraphs by Heading y Risk Tags): referenciada en la model card, sin URL directa en la informacion disponible
- Documentacion de spaCy: https://spacy.io
