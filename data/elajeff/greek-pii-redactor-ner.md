# elajeff/greek-pii-redactor-ner

## Resumen

`elajeff/greek-pii-redactor-ner` es un modelo de reconocimiento de entidades con nombre (NER) especializado en la deteccion de nombres de persona en texto griego. Lo desarrolla el usuario de Hugging Face elajeff como componente del proyecto de codigo abierto `greek-pii-redactor`, cuyo objetivo es sustituir nombres e identificadores por marcadores de posicion antes de enviar texto a un LLM y restaurarlos en la respuesta. Resuelve un problema concreto de privacidad: evitar que datos personales en griego lleguen a servicios de terceros.

Es un fine-tuning de `FacebookAI/xlm-roberta-large` (558,8 millones de parametros) con 47.277 registros de entrenamiento que combinan WikiANN, elNER4, datos sinteticos y documentos de Diavgeia. El modelo etiqueta tres tipos de entidad (PERSON, LOC, ORG), aunque su uso previsto se centra en PERSON. Es relevante porque la mayoria de los modelos NER multilingues rinden mal en griego, especialmente con texto en mayusculas o sin acentos, y porque este modelo publica evaluaciones detalladas frente a alternativas como Presidio + spaCy el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large), fine-tuned para token-classification |
| Parametros totales | 558.848.007 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por XLM-RoBERTa-large) |
| Tipos de cuantizacion | ONNX en int8 disponible como repositorio separado (`elajeff/greek-pii-redactor-ner-onnx`, 574 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Griego (el); pruebas en ingles solo con datos sinteticos |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); variante ONNX en el repositorio dedicado |

## Arquitectura y entrenamiento

Es un fine-tuning directo de `FacebookAI/xlm-roberta-large` sobre la tarea de token classification, con etiquetas BIO para PERSON, LOC y ORG. El entrenamiento (script `train/train_tagger.py`) uso un learning rate de 1e-5, grad acumulation de 4, `caps-share` de 0,25 y seed 3, con 47.277 registros: 20.000 frases del train split de WikiANN `el`, 17.132 frases del train split de elNER4 (noticias griegas), 2.000 frases sinteticas en griego e ingles, 6.500 formularios, tablas, direcciones y firmas sinteticas (con cargos, organismos, bienes y lugares extraidos de Diavgeia y ESCO v1.0.9) y 1.645 pasajes de 187 decisiones de Diavgeia con los nombres reales sustituidos por ficticios.

Las datos incluyen aumento de datos especifico para el problema: cada epoca un cuarto aleatorio de los registros se pasa a minusculas manteniendo las etiquetas y otro cuarto se escribe en mayusculas sin acentos; ademas se normaliza el espaciado alrededor de puntuacion en WikiANN y elNER. Los pesos guardados son una media movil de los pasos de entrenamiento, tomados de la epoca con mejor F1 medio en los splits de validacion de WikiANN y elNER (8 de 10). El entrenamiento no es completamente replicable, segun indica el autor.

## Capacidades

- Deteccion de nombres de persona en griego dentro de texto libre, formularios, tablas, direcciones y firmas.
- Etiquetado auxiliar de lugares (LOC) y organizaciones (ORG) para desambiguar nombres de persona; el autor advierte que estas dos clases no se han evaluado y que `greek-pii-redactor` no las oculta.
- Robustez frente a mayusculas, ausencia de acentos y texto en minusculas gracias al aumento de datos.
- Integracion directa con `greek-pii-redactor` para redactar y restaurar datos personales antes y despues de llamar a un LLM.
- Uso como `AutoModelForTokenClassification` en `transformers`, o como modelo ONNX int8 para CPU.
- No tiene capacidades de generacion, razonamiento, codigo, vision ni audio: es un clasificador de tokens.

## Casos de uso

- Redaccion previa a LLM: sustituir nombres propios griegos por marcadores antes de enviar texto a un modelo externo y restaurarlos en la respuesta, reduciendo la exposicion de datos personales.
- Procesamiento de decisiones gubernamentales de Diavgeia: extraer y anonimizar nombres de personas en documentos publicos masivos donde los formatos y formularios son heterogeneos.
- Atencion al cliente en griego: limpiar transcripciones o mensajes antes de almacenarlos o procesarlos en sistemas de terceros.
- Cumplimiento RGPD en pipelines documentales: marcar automaticamente nombres en formularios, contratos o correspondencia griega como paso previo a la revision humana.
- Prevencion de datos en entornos de evaluacion: anonimizar corpus griegos antes de compartirlos con investigadores o de usarlos en fine-tuning.
- Normalizacion de corpus para NLP: generar versiones pseudonimizadas de noticias y documentos para entrenar otros modelos sin exponer individuos identificables.

## Benchmarks y rendimiento

Resultados sobre 50 decisiones gubernamentales de Diavgeia con 342 nombres reales (un nombre cuenta como detectado si se oculta cada letra):

| Modelo | Nombres ocultos | Otras palabras ocultas como nombres |
|---|---|---|
| Este modelo | 338 | 16 |
| Este modelo con greek-pii-redactor 0.4.0 | 339 | 36 |
| Version anterior (`c55ed74`) | 311 | 34 |
| qwen3:4b-instruct | 216 | 9 |
| Presidio + spaCy el | 163 | 111 |

Precision / recall exactos por conjunto de test:

| Conjunto | Este modelo | Version anterior | Presidio + spaCy el |
|---|---|---|---|
| Universal NER Greek (2521 frases, 509 nombres) | 0,909 / 0,925 | 0,917 / 0,917 | 0,738 / 0,731 |
| Mismas frases en minusculas | 0,896 / 0,902 | 0,897 / 0,912 | 0,548 / 0,291 |
| WikiANN `el` test (2000 frases, 894 nombres) | 0,921 / 0,941 | 0,913 / 0,931 | 0,639 / 0,649 |
| elNER4 test (2000 frases, 1012 nombres) | 0,954 / 0,962 | 0,955 / 0,964 | 0,875 / 0,846 |

El recall sobre los 528 nombres de WikiANN cuyo texto no aparece en entrenamiento es 0,926. El modelo no entrenó con las 50 decisiones ni con Universal NER, aunque el autor senala que resultados de tests anteriores influyeron en las decisiones de entrenamiento, por lo que las evaluaciones no son totalmente ciegas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 2,2 GB para los pesos, mas memoria de activaciones; en fp16/bf16, aproximadamente 1,1-1,3 GB.
- Version ONNX int8: 574 MB en disco, apta para CPU sin PyTorch.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para fp16 (RTX 3060, RTX 4060, T4); para mayor throughput, A10, L4, A100 o H100.
- Cabe con holgura en GPU de consumo; el cuello de botella es la latencia en CPU, no la VRAM.
- Opciones de despliegue: `transformers` (AutoModelForTokenClassification), ONNX Runtime para la variante int8, y el CLI `greek-pii-redactor`. No se documenta soporte especifico en vLLM ni TGI (no son aplicables a un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor indica que es "lento sin GPU".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento griego (UNER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elajeff/greek-pii-redactor-ner` | 558,8 M | no disponible | 0,909 / 0,925 (P/R) | MIT | Hugging Face |
| Version anterior (`c55ed74`) | ~558,8 M (xlm-roberta-large) | no disponible | 0,917 / 0,917 | MIT | Hugging Face (revision) |
| `cb9d773` (xlm-roberta-base) | ~278 M | no disponible | recall 0,733 | MIT | Hugging Face (revision) |
| Presidio + spaCy el | no disponible | no disponible | 0,738 / 0,731 | MIT (Presidio) / licencia spaCy | Paquete spaCy |
| qwen3:4b-instruct | 4 B | no disponible | 216/342 nombres en Diavgeia | Apache 2.0 (Qwen3) | Ollama / Hugging Face |

La comparativa se limita a los sistemas con los que el autor reporta evaluaciones; no hay datos de otros modelos NER griegos en la informacion disponible.

## Limitaciones y advertencias

- Los nombres en mayusculas se fuga mas: en una copia de Universal NER en mayusculas sin acentos, 47 de 509 nombres se filtran total o parcialmente frente a 26 en su forma original.
- En texto en minusculas detecta algo menos que la version anterior (459 frente a 464 de 509).
- A veces etiqueta palabras corrientes como nombres, especialmente en formularios.
- Solo esta pensado para nombres de persona; no detecta direcciones, telefonos, identificadores fiscales u otros datos personales.
- Las clases LOC y ORG no se han evaluado y no las oculta la herramienta que lo integra.
- El modelo solo se ha probado en griego; en ingles solo hay tests sinteticos.
- Riesgo de alucinacion bajo en esta tarea, pero riesgo real de falsos positivos y falsos negativos en nombres poco frecuentes o extranjeros.
- Licencia: MIT, pero el autor advierte que WikiANN tiene licencia desconocida y que el repositorio de elNER no declara ninguna, por lo que la situacion legal de los datos de entrenamiento es incierta para uso comercial.
- Entrenamiento no completamente reproducible: ejecutar de nuevo el script da resultados ligeramente distintos.
- Sesgos conocidos no documentados mas alla de la dependencia de datos gubernamentales y noticias griegas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner
- Repositorio del proyecto: https://github.com/elajeff/greek-pii-redactor
- Demo: https://huggingface.co/spaces/elajeff/greek-pii-redactor
- Variante ONNX int8: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Datos elNER: https://github.com/nmpartzio/elNER
- Datos Abiertos Diavgeia: https://diavgeia.gov.gr/opendata
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
