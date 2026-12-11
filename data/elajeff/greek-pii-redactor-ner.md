# elajeff/greek-pii-redactor-ner

## Resumen

`elajeff/greek-pii-redactor-ner` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de nombres de persona en texto griego. Lo desarrolla el autor independiente elajeff como componente del proyecto [greek-pii-redactor](https://github.com/elajeff/greek-pii-redactor), una herramienta que sustituye nombres e identificadores por marcadores de posicion antes de enviar un texto a un LLM y los restaura en la respuesta. El modelo resuelve un problema concreto de privacidad: evitar que datos personales salgan hacia servicios de terceros cuando se procesan documentos en griego.

Tecnicamente es un fine-tuning de `FacebookAI/xlm-roberta-large` (558.843.907 parametros, arquitectura transformer encoder-only) para token-classification con tres etiquetas: `O`, `B-PERSON` e `I-PERSON`. El repositorio ocupa 5,6 GB y los pesos estan en safetensors. La longitud de contexto no se especifica en la informacion disponible, aunque al derivar de XLM-RoBERTa-large el limite habitual del modelo base es de 512 tokens.

Su relevancia actual radica en que cubre un hueco poco atendido: el griego es un idioma con pocos recursos para NER de PII, y las alternativas genericas (Presidio con spaCy) obtienen resultados notablemente peores segun las metricas publicadas por el autor. La licencia MIT facilita su integracion en productos comerciales, si bien el propio autor advierte de la incertidumbre sobre las licencias de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa-large fine-tuned para token classification) |
| Parametros totales | 558.843.907 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base XLM-RoBERTa-large: 512 tokens) |
| Tipos de cuantizacion | ONNX int8 disponible en repo separado; cuantizaciones GGUF no disponibles |
| Idiomas soportados | Griego (el); pruebas en ingles solo sinteticas |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); ONNX int8 en `elajeff/greek-pii-redactor-ner-onnx` |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-large, un transformer encoder-only multilingue, y se ajusta para etiquetado BIO de nombres de persona. La cabeza de clasificacion emite tres etiquetas (`O`, `B-PERSON`, `I-PERSON`), de modo que el modelo detecta unicamente nombres propios de persona y no otras categorias de datos personales.

El entrenamiento combina tres fuentes: el split de entrenamiento `el` de WikiANN (20.000 frases), el split de entrenamiento elNER4 de [nmpartzio/elNER](https://github.com/nmpartzio/elNER) (17.132 frases de noticias griegas) y 2.000 frases sinteticas en griego e ingles generadas con `eval/make_synthetic.py` (semilla 11). En cada epoca se pasa a minusculas una cuarta parte aleatoria de las frases (manteniendo etiquetas) y otra cuarta parte se escribe en mayusculas sin acentos, para que el modelo vea nombres sin mayusculas iniciales y nombres completamente en mayusculas. Se conservo la epoca con mejor F1 medio en los splits de validacion de WikiANN y elNER (epoca 13 de 15). El autor entreno tres semillas por configuracion y selecciono la version final por validacion, no por los conjuntos de test. No se menciona RLHF ni DPO; es un fine-tuning supervisado clasico.

## Capacidades

- Deteccion de nombres de persona en texto griego con etiquetado BIO exacto.
- Robustez parcial ante variaciones de formato: nombres en minusculas, en mayusculas sin acentos, con una errata o con un caracter latino visualmente similar.
- Integracion con la libreria `greek-pii-redactor` para redaccion y restauracion de PII en pipelines con LLM.
- Carga estandar con `transformers` como `AutoModelForTokenClassification`.
- Version ONNX int8 para inferencia en CPU sin PyTorch.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo puramente extractivo de NER.
- Capacidad multilingue limitada: solo se ha validado en griego; en ingles solo hay pruebas sinteticas.

## Casos de uso

- Redaccion de PII antes de enviar texto a un LLM: el modelo detecta nombres en documentos griegos, la libreria los sustituye por marcadores y los restaura en la respuesta, evitando que datos personales salgan del perimetro controlado.
- Cumplimiento de RGPD en flujos documentales: integrado en pipelines de procesamiento de contratos, expedientes o correos en griego para anonimizar nombres antes de almacenamiento o analisis por terceros.
- Preprocesamiento de corpus para investigacion: anonimizacion de datasets en griego antes de su publicacion o comparticion con otros equipos.
- Atencion al cliente automatizada en griego: redaccion de transcripciones y tickets antes de pasarlos a un modelo generativo, reduciendo la exposicion de datos de clientes.
- Analisis de noticias y redes sociales: deteccion y sustitucion de nombres en corpus periodisticos griegos para estudios agregados sin identificar individuos.
- Despliegue en entornos sin GPU: la version ONNX int8 (561 MB) permite ejecutar la deteccion en CPU con una velocidad aproximadamente 5,9-6,0 veces superior a PyTorch en el hardware del autor.
- Enmascarado previo en sistemas de logging: filtrar nombres de persona en trazas y registros de aplicaciones que procesan texto griego.

## Benchmarks y rendimiento

Precision y recall de span exacto, evaluados con `greek-pii-redactor` en el commit 84bed84, que expande un nombre parcialmente marcado a la palabra completa:

| Conjunto de test | Este modelo (P / R) | Presidio + spaCy el (P / R) |
|---|---|---|
| WikiANN `el` test, 2.000 frases, 894 nombres | 0,913 / 0,931 | 0,639 / 0,649 |
| elNER4 test, 2.000 frases, 1.012 nombres | 0,955 / 0,964 | 0,875 / 0,846 |
| Universal NER griego, 2.521 frases, 509 nombres | 0,919 / 0,917 | 0,738 / 0,731 |
| Universal NER en minusculas | 0,897 / 0,912 | 0,548 / 0,291 |

En los 530 nombres del test de WikiANN cuyo texto no aparece en el entrenamiento, el recall es de 0,917. La version anterior basada en xlm-roberta-base obtiene un recall de 0,733 en Universal NER frente a 0,917 de esta version. La version ONNX int8 encuentra 458 nombres frente a 467 del modelo PyTorch en Universal NER (457 frente a 464 con texto en minusculas).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB para los pesos mas activaciones; en fp16 aproximadamente 1,1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve; A100, H100 o RTX 4090 ofrecen margen sobrado y alto throughput en lote.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- Despliegue: `transformers` con `AutoModelForTokenClassification`, `greek-pii-redactor` (`load_tagger`), ONNX Runtime para la version int8; vLLM y llama.cpp no aplican a este tipo de modelo.
- Latencia de referencia: en CPU del autor, 187 s para 2.000 frases de test de WikiANN con PyTorch y aproximadamente 6 veces menos con ONNX int8 (unos 31 s). En GPU la latencia por frase es del orden de milisegundos, aunque no se publican cifras exactas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall Universal NER griego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| greek-pii-redactor-ner (este) | 558,8 M | no disponible | 0,917 | MIT | Hugging Face |
| greek-pii-redactor-ner (xlm-roberta-base, revision cb9d773) | no disponible | no disponible | 0,733 | MIT | Hugging Face |
| Presidio + spaCy el | no disponible | no disponible | 0,731 | no disponible | open source |

La comparativa se limita a las alternativas reportadas por el autor. No se dispone de datos de otros modelos NER griegos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta nombres de persona; direcciones, telefonos, correos y otros datos personales no se identifican.
- Los nombres en mayusculas siguen filtrandose mas que los escritos de forma normal: en una copia de Universal NER en mayusculas sin acentos, 54 de 509 nombres se filtran parcial o totalmente, frente a 32 en el texto original.
- Las variaciones (minusculas, sin acentos, una errata, un caracter latino similar) aumentan las filtraciones medias respecto al texto tal cual: 178 frente a 150, 211 frente a 182, 215 frente a 183 y 158 frente a 135.
- Solo se ha validado en griego; el rendimiento en ingles se apoya unicamente en pruebas sinteticas.
- Riesgo de alucinacion bajo por ser un modelo extractivo, pero puede marcar falsos positivos como nombres en contextos ambiguos.
- La licencia del modelo es MIT, pero el autor advierte que WikiANN declara licencia desconocida y el repositorio elNER no especifica licencia, por lo que el alcance legal de los datos de entrenamiento no esta claro.
- La seleccion final del modelo se guio por validacion, aunque resultados de test previos influyeron en decisiones de entrenamiento, de modo que las cifras de test no son completamente ciegas.
- El entrenamiento en GPU no es exactamente reproducible: reentrenar produce un modelo ligeramente distinto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner
- Version ONNX int8: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/elajeff/greek-pii-redactor
- Repositorio del proyecto: https://github.com/elajeff/greek-pii-redactor
- Repositorio elNER: https://github.com/nmpartzio/elNER
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
