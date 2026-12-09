# davidmelash/wechsel_base_v7_2026-10-09_r5

## Resumen

wechsel_base_v7_2026-10-09_r5 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de datos personales (PII) en resoluciones judiciales ucranianas. Lo desarrolla el autor independiente davidmelash y parte de benjamin/roberta-base-wechsel-ukrainian, un RoBERTa-base adaptado al ucraniano mediante la tecnica WECHSEL. Con 124 millones de parametros, su funcion es etiquetar nombres de personas, direcciones, identificadores y otra informacion identificativa para permitir la anonimizacion o seudonimizacion de documentos legales antes de su publicacion.

El modelo resuelve un problema concreto del dominio legal ucraniano: el registro judicial publica resoluciones que deben des-identificarse siguiendo cuatro categorias propias del sistema judicial (ОСОБА, АДРЕСА, НОМЕР, ІНФОРМАЦІЯ). Frente a aproximaciones genericas multilingues, este modelo se ha ajustado sobre 16.067 resoluciones publicadas cuyos marcadores de posicion se rellenaron con valores sinteticos, de modo que no se emplearon datos personales reales durante el entrenamiento.

Es relevante por su coste de despliegue muy bajo (inferencia en CPU, unos 100 segundos para 240 resoluciones de 1,4 millones de caracteres), su licencia MIT y su rendimiento declarado de Macro F1 0,955 en regimen relajado. La ventana de contexto es de 512 tokens, por lo que los documentos largos requieren troceado con solapamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 124.061.961 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (aproximadamente 1.500-2.000 caracteres en ucraniano) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Esquema de etiquetas | BIO (B-ОСОБА, I-ОСОБА, ..., O) |
| Modelo base | benjamin/roberta-base-wechsel-ukrainian |
| Dataset de entrenamiento | lang-uk/court-decisions-uk (16.067 resoluciones con placeholders rellenados sinteticamente) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

Se trata de un encoder RoBERTa-base de 124 millones de parametros, ajustado fino para etiquetado de tokens. El modelo base, benjamin/roberta-base-wechsel-ukrainian, aplica la tecnica WECHSEL para transferir los embeddings de un modelo ingles al ucraniano, lo que permite partir de un checkpoint con conocimiento linguistico previo pese a la escasez de corpus ucranianos de gran tamano.

El ajuste se realizo sobre 16.067 resoluciones judiciales publicadas del corpus lang-uk/court-decisions-uk. Para evitar el uso de datos personales reales, los marcadores de posicion de los documentos originales se rellenaron con valores sinteticos, de modo que el modelo aprende a localizar entidades sobre texto generado artificialmente pero con la estructura y el estilo propios de una resolucion judicial. El modelo emplea el esquema BIO y sigue las convenciones del registro judicial ucraniano: numeros de caso, numeros catastrales, numeros de contrato, cuentas de instituciones estatales y nombres de tribunales no se consideran datos personales, mientras que toda persona fisica (incluidos jueces, abogados y secretarios judiciales) se etiqueta como ОСОБА. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras fases de alineacion.

## Capacidades

- Deteccion de PII en texto legal ucraniano con cuatro categorias: ОСОБА (persona), АДРЕСА (direccion), НОМЕР (identificador) e ІНФОРМАЦІЯ (otra informacion identificativa).
- Reconocimiento de nombres de persona en multiples formas y casos gramaticales, incluidas abreviaturas («Мельничука А. В.», «А. Мельничук»).
- Deteccion de direcciones de residencia, estancia o propiedad.
- Deteccion de identificadores: numero de contribuyente (РНОКПП / ІПН), pasaporte o documento de identidad, telefono, IBAN, tarjeta bancaria, matricula de vehiculo, VIN, numero de unidad militar y numero de procedimiento de ejecucion.
- Deteccion de fechas de nacimiento o fallecimiento, correo electronico, URL, alias en redes sociales y nombres de unidades o cuerpos militares que son parte del caso.
- Etiquetado a nivel de token con esquema BIO, apto para su uso directo con la pipeline de token-classification de transformers.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un modelo discriminativo de etiquetado.
- Capacidad multilingue limitada al ucraniano; no se declaran otros idiomas.

## Casos de uso

- Anonimizacion de resoluciones judiciales antes de su publicacion: el modelo detecta nombres, direcciones e identificadores en el texto y permite sustituirlos por marcadores de posicion, cumpliendo las cuatro categorias que emplea el registro judicial ucraniano.
- Seudonimizacion con sustitucion coherente: al identificar cada mencion de una misma persona (incluidas variantes abreviadas), se puede asignar un identificador sintetico estable que preserve la legibilidad del documento sin exponer datos reales.
- Cumplimiento de proteccion de datos en despachos juridicos: procesamiento por lotes de expedientes para localizar PII antes de compartirlos con terceros, auditores o sistemas externos, con inferencia en CPU que evita enviar documentos a servicios en la nube.
- Construccion de pipelines de redaccion (redaction) en plataformas de publicacion legal: integracion del modelo como paso previo a la revision humana, reduciendo el volumen de texto que el revisor debe inspeccionar manualmente.
- Investigacion en NLP legal ucraniano: el modelo y su generador de datos sinteticos sirven como base para experimentos de des-identificacion, evaluacion de NER y comparacion de estrategias de anonimizacion en un idioma con pocos recursos.
- Preprocesamiento de corpus para entrenamiento: eliminacion de PII de conjuntos de resoluciones antes de liberarlos o reutilizarlos en el desarrollo de otros modelos, mitigando riesgos de memorizacion de datos personales.
- Verificacion de calidad en flujos de des-identificacion existentes: uso como segundo detector para contrastar con reglas o expresiones regulares y detectar entidades que hayan pasado desapercibidas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el conjunto de test de seudonimizacion de resoluciones judiciales ucranianas, compuesto por 240 resoluciones:

| Metrica | Valor |
|---|---|
| Macro F1 (relajado, IoU >= 0,5) | 0,9545 |
| Macro precision (relajado) | 0,9727 |
| Macro recall (relajado) | 0,9381 |
| Macro F1 (estricto, fronteras exactas) | 0,9038 |
| F1 ОСОБА (relajado) | 0,9974 |
| F1 АДРЕСА (relajado) | 0,9676 |
| F1 НОМЕР (relajado) | 0,9797 |
| F1 ІНФОРМАЦІЯ (relajado) | 0,8734 |

El autor indica ademas que solo 12 de las 864 personas presentes en las resoluciones de test conservan alguna mencion de su nombre sin enmascarar. No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- Inferencia en CPU viable: el autor reporta unos 100 segundos para procesar 240 resoluciones (1,4 millones de caracteres) con PyTorch en la CPU de un portatil.
- VRAM estimada para GPU: el checkpoint pesa aproximadamente 0,5 GB en safetensors; en FP32 ocupa alrededor de 0,5 GB y en FP16 unos 0,25 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, series RTX 30/40) acelera el procesado por lotes. Para volumen alto, A100 o H100 aportan mayor throughput en batching.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: pipeline de transformers (token-classification), PyTorch en CPU, y servidores de inferencia compatibles con transformers (por ejemplo, TGI o endpoints de Hugging Face). No se han publicado variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no se dispone de cifras de latencia por documento ni de throughput en GPU en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wechsel_base_v7_2026-10-09_r5 | 124 M | 512 tokens | NER de PII en ucraniano, ajustado sobre datos sinteticos | MIT | Hugging Face |
| wechsel_base_v7_2026-10-09_r5_s43 | 124 M | 512 tokens | Misma receta con otra semilla; el autor indica diferencias dentro de 0,011 de Macro F1 | MIT | Hugging Face |
| ukrainian-pii-ner-roberta-base | no disponible | no disponible | Modelo recomendado por el autor dentro de la misma familia | no disponible | Hugging Face |
| benjamin/roberta-base-wechsel-ukrainian | 124 M (RoBERTa-base) | 512 tokens | Modelo base sin ajuste para NER | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de NER multilingues genericos ni con otros detectores de PII en ucraniano.

## Limitaciones y advertencias

- Ventana de contexto de 512 tokens: las resoluciones judiciales suelen superarlas, por lo que es necesario trocear el texto en ventanas solapadas y fusionar resultados; la opcion stride de la pipeline no cubria textos largos en transformers 5.19 segun el autor.
- Entrenamiento exclusivamente con datos sinteticos: aunque evita exponer PII real, puede no reflejar toda la variabilidad de nombres, direcciones e identificadores reales, con riesgo de falsos negativos en formatos poco frecuentes.
- Rendimiento mas bajo en la categoria ІНФОРМАЦІЯ (F1 0,8734) frente a ОСОБА (0,9974), lo que sugiere mayor dificultad para detectar fechas, correos y nombres de unidades militares.
- Las metricas son declaradas por el autor y no estan verificadas de forma independiente; el conjunto de test tiene solo 240 resoluciones, por lo que la variabilidad estadistica es apreciable.
- Modelo limitado al ucraniano: no debe esperarse un rendimiento correcto en ruso, ingles u otros idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la deteccion; en produccion conviene mantener una revision humana, especialmente en documentos con formatos atipicos.
- Sesgos potenciales derivados del corpus de origen: resoluciones de determinados tribunales, epocas o jurisdicciones pueden estar sobrerrepresentadas, lo que afectaria a la cobertura de entidades.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el uso para anonimizacion no exime de cumplir la normativa de proteccion de datos aplicable ni garantiza por si solo la des-identificacion completa.
- No se han publicado variantes cuantizadas ni formatos alternativos de pesos; el despliegue fuera de transformers requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/wechsel_base_v7_2026-10-09_r5
- Modelo con otra semilla: https://huggingface.co/davidmelash/wechsel_base_v7_2026-10-09_r5_s43
- Modelo recomendado por el autor: https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Modelo base: https://huggingface.co/benjamin/roberta-base-wechsel-ukrainian
- Repositorio de codigo, generador de datos y evaluacion: https://github.com/EnderLancer/anonimimizer
- Dataset de resoluciones judiciales: https://huggingface.co/datasets/lang-uk/court-decisions-uk
