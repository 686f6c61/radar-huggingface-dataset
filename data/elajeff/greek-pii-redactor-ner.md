# elajeff/greek-pii-redactor-ner

## Resumen

greek-pii-redactor-ner es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de nombres de persona en texto griego. Lo desarrolla elajeff como componente del proyecto greek-pii-redactor, una herramienta que sustituye nombres e identificadores por marcadores de posicion antes de enviar un texto a un LLM y los restaura en la respuesta. El modelo resuelve un problema concreto de privacidad: evitar que datos personales lleguen a servicios de terceros sin perder la coherencia del texto original.

Tecnicamente es un fine-tuning de FacebookAI/xlm-roberta-large, un transformer encoder de 558 millones de parametros, adaptado a token-classification con tres etiquetas (`O`, `B-PERSON`, `I-PERSON`). El entrenamiento combina el split de entrenamiento de WikiANN en griego, el corpus elNER4 de noticias griegas y un conjunto de frases sinteticas en griego e ingles, con aumento de datos mediante minusculizacion aleatoria para robustecer la deteccion de nombres sin mayusculas.

Es relevante para equipos que construyen pipelines de anonimizacion o redaccion de PII en griego, un idioma con menos herramientas NER de calidad que el ingles. Frente a alternativas genericas como Presidio con spaCy en griego, el modelo reporta mejoras notables de precision y recall en los conjuntos de evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large), token classification |
| Parametros totales | 558.843.907 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por XLM-RoBERTa, 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Griego (el); pruebas en ingles solo con datos sinteticos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-large, un encoder transformer multilingue preentrenado, y se fine-tunea para etiquetado de tokens con tres clases. La cabeza de clasificacion produce una etiqueta por token con esquema BIO. El entrenamiento se realizo con el script `train/train_tagger.py` del repositorio del autor, con acumulacion de gradiente 4, learning rate 1e-5 y semilla 3.

Los datos de entrenamiento incluyen el split de entrenamiento de WikiANN en griego (20.000 frases), el split de entrenamiento de elNER4 del repositorio nmpartzio/elNER (17.132 frases de noticias griegas) y 2.000 frases sinteticas en griego e ingles generadas con `eval/make_synthetic.py` (semilla 11). Cada epoca se minusculiza aleatoriamente un cuarto de las frases manteniendo las etiquetas, de modo que el modelo aprende a detectar nombres sin mayusculas iniciales. Se conservo la epoca con mejor F1 medio en los splits de validacion de WikiANN y elNER (epoca 13 de 15). El autor entreno tres semillas de xlm-roberta-base y tres de xlm-roberta-large y selecciono esta variante por su puntuacion de validacion, sin usar los conjuntos de test para la seleccion.

## Capacidades

- Deteccion de nombres de persona en texto griego con etiquetas BIO (`O`, `B-PERSON`, `I-PERSON`).
- Reconocimiento de nombres en minusculas o sin mayusculas iniciales gracias al aumento de datos por minusculizacion.
- Integracion con el pipeline greek-pii-redactor para redaccion de PII antes de enviar texto a un LLM y restauracion posterior.
- Carga directa con `AutoModelForTokenClassification` de transformers.
- Uso como componente de un sistema mayor de anonimizacion; no cubre otras categorias de PII (direcciones, telefonos, identificadores) por si mismo.
- Capacidad multilingue limitada: entrenado y evaluado en griego, con pruebas en ingles solo sobre datos sinteticos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de etiquetado, no generativo.

## Casos de uso

- Redaccion de PII antes de consultar un LLM: el modelo identifica nombres de persona en un documento griego y el pipeline los sustituye por marcadores, evitando enviar datos personales al proveedor del modelo generativo. Es adecuado por su alta precision en griego (0.919 en WikiANN) y su integracion directa con greek-pii-redactor.
- Anonimizacion de expedientes y correspondencia: en despachos juridicos o administraciones que gestionan texto griego, se puede preprocesar documentacion para compartirla con terceros sin exponer nombres, restaurandolos despues en la version interna.
- Cumplimiento de RGPD en pipelines de datos: como paso previo a almacenamiento o analitica sobre textos griegos, el modelo permite detectar y enmascarar nombres de forma automatica antes de persistir los datos.
- Procesamiento de noticias y corpus periodisticos: el buen rendimiento en elNER4 (0.957 / 0.970) lo hace util para anonimizar o analizar corpus de noticias griegas con nombres de personas.
- Enmascarado en sistemas de atencion al cliente: en conversaciones multi-turno en griego, se pueden redactar nombres de clientes antes de registrar transcripciones o pasarlas a un modelo de resumen.
- Investigacion en NLP griego: sirve como baseline o componente para experimentos de NER y privacidad en un idioma con pocos recursos, con licencia MIT y pesos abiertos.
- Preprocesado para traduccion automatica: redactar nombres antes de enviar texto griego a un servicio de traduccion externo y restaurarlos en la salida.

## Benchmarks y rendimiento

Precision y recall de span exacto sobre frases de test muestreadas con semilla 7, segun la model card:

| Conjunto de test | Este modelo (P / R) | Version anterior (P / R) | Presidio + spaCy el (P / R) |
|---|---|---|---|
| WikiANN el, 2000 frases, 894 nombres | 0.919 / 0.938 | 0.909 / 0.932 | 0.639 / 0.649 |
| elNER4, 2000 frases, 1012 nombres | 0.957 / 0.970 | 0.885 / 0.736 | 0.875 / 0.846 |

En los 530 nombres de test de WikiANN cuyo texto no aparece en los datos de entrenamiento, el recall es 0.921. Los comandos y el resto de cifras estan en `docs/evaluation.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp32 (558 M de parametros); alrededor de 1,1 GB en fp16 y menos de 1 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es pequeno y no aprovecha aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: transformers (`AutoModelForTokenClassification`), el paquete greek-pii-redactor (`load_tagger`), y servidores de inferencia compatibles con modelos de token-classification de transformers (por ejemplo, TGI o endpoints de Hugging Face). No se documenta soporte nativo de llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: en CPU, 178 s para 2000 frases de test de WikiANN (frente a 74 s de la version anterior basada en xlm-roberta-base); con GPU la latencia es mucho menor, aunque el autor no publica cifras concretas de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| greek-pii-redactor-ner (este) | 558 M | no disponible (512 tokens por XLM-RoBERTa) | NER de nombres en griego | MIT | Hugging Face |
| Version anterior (revision cb9d773, xlm-roberta-base) | no disponible | no disponible | NER de nombres en griego | MIT | Hugging Face |
| Presidio + spaCy el | no disponible | no disponible | Anonimizacion con NER generico | MIT (Presidio) / MIT (spaCy) | Open source |

La version anterior es mas ligera (1,1 GB frente a 2,1 GB) y mas rapida en CPU, pero con peor recall en elNER4 (0.736 frente a 0.970). Presidio con spaCy en griego queda claramente por detras en ambos conjuntos segun los datos del autor.

## Limitaciones y advertencias

- Solo detecta nombres de persona; no identifica direcciones, telefonos, correos ni otros datos personales.
- Los nombres escritos integramente en mayusculas no formaron parte del entrenamiento con aumentacion de casos y no se han probado fuera de las frases sinteticas.
- El modelo se ha evaluado en griego; el rendimiento en ingles solo se ha comprobado con datos sinteticos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en la deteccion de entidades, con impacto directo en la privacidad si se usa como unica barrera.
- La licencia del modelo es MIT, pero los datos de entrenamiento tienen licencias inciertas: WikiANN figura con licencia desconocida y etiquetas generadas automaticamente, y el repositorio elNER no declara licencia. El autor advierte que no puede determinar las implicaciones de esas licencias para el modelo.
- WikiANN comparte muchos nombres entre sus splits, por lo que las cifras de test pueden estar optimistas; el recall en nombres no vistos en entrenamiento es 0.921.
- Entrenar en GPU no es completamente reproducible: reejecutar el entrenamiento produce un modelo ligeramente distinto.
- En CPU la inferencia es lenta (178 s para 2000 frases), lo que limita su uso en produccion sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner
- Repositorio greek-pii-redactor: https://github.com/elajeff/greek-pii-redactor
- Repositorio elNER: https://github.com/nmpartzio/elNER
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
