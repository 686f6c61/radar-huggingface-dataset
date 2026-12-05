# LukasKunhardt/german-clinical-deid

## Resumen

German Clinical De-identification es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y datos de salud protegidos (PHI) en textos clínicos en alemán. Lo desarrolla LukasKunhardt y se construye sobre el encoder Electra alemán `deepset/gelectra-large`, con 334.705.683 parámetros totales. Su función es localizar nombres de pacientes, fechas, direcciones, teléfonos, identificadores y otras categorías personales (18 tipos según el esquema GraSCCo) para que puedan redactarse antes de compartir o procesar el documento.

El modelo resuelve un problema concreto de cumplimiento y privacidad: la desidentificación de historiales clínicos en alemán, un idioma con menos recursos que el inglés en este dominio. Se entrenó exclusivamente con cartas clínicas sintéticas del dataset `LukasKunhardt/synthetic-german-clinical-letters`, lo que evita depender de datos reales de pacientes durante el entrenamiento. Aunque su idioma principal es el alemán, la model card reporta evaluaciones en siete idiomas (de, en, es, fr, it, nl, pt) sobre el conjunto MDeID.

Es relevante ahora porque ofrece una alternativa abierta (licencia MIT) con resultados competitivos frente a modelos mayores en la tarea de detección de fugas de identificadores, y porque incluye pesos en formato ONNX que permiten ejecución en navegador mediante transformers.js. El autor recomienda, no obstante, probar primero el modelo base más pequeño (`german-clinical-deid-base`, 109M) para alemán, ya que su tasa de fugas es comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo Electra (base: deepset/gelectra-large) |
| Parametros totales | 334.705.683 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32, ONNX fp16, ONNX int8 (tabla de embeddings en int8) |
| Idiomas soportados | Alemán (principal); evaluado en de, en, es, fr, it, nl, pt |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens construido sobre `deepset/gelectra-large`, un encoder Electra en alemán. Electra emplea un esquema de preentrenamiento discriminativo (detección de tokens reemplazados) en lugar de generación enmascarada, lo que suele ofrecer buena eficiencia por parámetro en tareas de comprensión. Sobre ese encoder se añade una cabeza de token classification que asigna a cada token una de las 18 categorías de PII/PHI del esquema GraSCCo.

El entrenamiento se realizó únicamente con cartas clínicas sintéticas del dataset `LukasKunhardt/synthetic-german-clinical-letters`, sin datos reales de pacientes. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo fases de ajuste adicionales más allá del fine-tuning supervisado. Una innovación operativa destacable es el umbral de decisión calibrado a 0,01 (almacenado en `config.json`): en lugar de asignar a cada token su etiqueta más probable, se redacta todo token cuya probabilidad de ser personal sea al menos 0,01. Según la model card, esto reduce las notas con fuga del 21,9 % (pipeline estándar) al 11,7 % en el test alemán de MDeID.

## Capacidades

- Detección de entidades personales en texto clínico alemán en 18 tipos (nombres de pacientes, fechas, direcciones, teléfonos, fax, correo electrónico, identificadores, localizaciones hospitalarias, etc.).
- Clasificación de tokens con etiquetas tipadas (start, end y tipo), lo que permite redacción selectiva.
- Ejecución en navegador y Node mediante transformers.js con los pesos ONNX.
- Uso con umbral de probabilidad configurable para priorizar la minimización de fugas.
- Capacidad multilingüe evaluada en siete idiomas (de, en, es, fr, it, nl, pt) sobre MDeID.
- Integración con paquetes auxiliares: `german-clinical-deid` (helper de redacción), Presidio y spaCy.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador de tokens.

## Casos de uso

- Desidentificación de historiales clínicos antes de compartirlos con investigadores: el modelo localiza nombres, fechas e identificadores para que el pipeline los sustituya o elimine, reduciendo el riesgo de reidentificación en datasets de estudio.
- Preprocesado de datos para entrenamiento de modelos médicos: se aplica sobre corpus de cartas clínicas para eliminar PII/PHI antes de construir datasets anonimizados.
- Cumplimiento normativo en entornos sanitarios: integrado en un pipeline de exportación de documentos, permite auditar y redactar campos personales antes de almacenar o transferir información sujeta a RGPD.
- Anonimización en el navegador: gracias a los pesos ONNX y transformers.js, puede ejecutarse en el cliente para redactar textos clínicos sin enviar datos a un servidor.
- Enriquecimiento de sistemas de gestión documental hospitalaria: clasifica y marca entidades personales en documentos entrantes para su revisión manual o redacción automática.
- Investigación en procesamiento de lenguaje clínico alemán: sirve como componente base para tareas de anonimización y como referencia reproducible (licencia MIT, pesos abiertos) en estudios de privacidad.
- Integración con Presidio o spaCy: se incorpora como reconocedor de entidades personalizado en pipelines existentes de seudonimización.

## Benchmarks y rendimiento

Resultados reportados en la model card. Fuga = una nota tiene un nombre, ID, teléfono, fax, correo o calle legible. F1 tipado estricto exige coincidencia de inicio, fin y tipo.

| Modelo y lectura | Tamano | GraSCCo char F1 | GraSCCo notas con fuga | MDeID aleman notas con fuga | MDeID aleman F1 tipado estricto |
|---|---|---|---|---|---|
| este modelo, umbral 0,01 (model.onnx) | 335M | 0,960 | 2 / 41 | 11,7 % | 0,475 |
| este modelo, pipeline estandar | 335M | 0,980 | 3 / 41 | 21,9 % | no medido |
| german-clinical-deid-base, umbral 0,01 | 109M | 0,948 | 1 / 41 | 11,2 % | 0,439 |
| Ibrahimbaroud/personal-information-detection-german | 109M | 0,973 | 5 / 41 | 78,6 % | 0,300 |
| Horizon-Labs/pii-redactor-base | 308M | 0,832 | 8 / 41 | 23,4 % | 0,363 |

Evaluación en los siete idiomas de MDeID:

| Modelo y lectura | Char F1 | Notas con fuga |
|---|---|---|
| este modelo, umbral 0,01 (model.onnx) | 0,927 | 15,2 % |
| este modelo, pipeline estandar | 0,898 | 35,8 % |
| Horizon-Labs/pii-redactor-base | 0,900 | 47,8 % |
| obi/deid_roberta_i2b2 | 0,778 | 68,3 % |
| StanfordAIMI/stanford-deidentifier-base | 0,641 | 75,4 % |
| openai/privacy-filter (opf, Viterbi) | 0,761 | 90,3 % |

Notas con fuga por idioma (umbral 0,01): de 11,7 %, en 24,3 %, es 15,7 %, fr 8,8 %, it 9,7 %, nl 24,0 %, pt 12,2 %.

El autor advierte que los números pueden ser algo optimistas porque comparó versiones de datos de entrenamiento por sus puntuaciones de test, y el umbral y la semilla se eligieron con datos de desarrollo.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo tiene 335M parámetros; en fp32 ocupa aproximadamente 1,3 GB de pesos, y en ONNX fp16 unos 669 MB.
- VRAM estimada en GPU: alrededor de 1,5-2 GB en fp32 y menos de 1 GB en fp16 para inferencia por lotes pequeños.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Despliegue con transformers (PyTorch), ONNX Runtime, transformers.js (navegador y Node) y el paquete auxiliar `german-clinical-deid`; también integrable con Presidio y spaCy.
- Latencia reportada en CPU con transformers.js: 1.850 ms por texto con el fichero int8 frente a 1.266 ms con fp32; el int8 solo es un 7 % más pequeño y más lento en CPU.
- No se han publicado cifras de throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 tipado aleman MDeID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LukasKunhardt/german-clinical-deid | 335M | no disponible | 0,475 (umbral 0,01) | MIT | Hugging Face, ONNX |
| LukasKunhardt/german-clinical-deid-base | 109M | no disponible | 0,439 | no disponible | Hugging Face |
| Horizon-Labs/pii-redactor-base | 308M | no disponible | 0,363 | no disponible | Hugging Face |
| Ibrahimbaroud/personal-information-detection-german | 109M | no disponible | 0,300 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos: el rendimiento sobre cartas clínicas reales puede diferir del reportado; el autor lo reconoce al señalar posibles sesgos optimistas en las métricas.
- El pipeline estándar (etiqueta más probable) deja fugas en el 21,9 % de las notas alemanas de MDeID; para producción debe usarse el umbral 0,01 o el helper de redacción.
- Riesgo de falsos negativos: ninguna configuración garantiza fuga cero; en GraSCCo quedan 2 de 41 notas con fuga incluso con el umbral calibrado.
- Rendimiento desigual por idioma: en inglés y neerlandés la tasa de notas con fuga sube al 24,3 % y 24,0 %, respectivamente.
- Es un clasificador, no un generador: no razona, no responde preguntas ni soporta tool calling; su uso está acotado a etiquetado y redacción.
- No se detalla la longitud máxima de contexto soportada; los textos largos requieren troceado con stride (el ejemplo usa stride=128).
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las obligaciones de la licencia del modelo base gelectra-large y de los datos de evaluación (GraSCCo, MDeID, MultiGraSCCo con CC BY 4.0).
- En transformers.js la salida es por token, por lo que la agregación de entidades debe implementarse manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LukasKunhardt/german-clinical-deid
- Modelo base pequeño: https://huggingface.co/LukasKunhardt/german-clinical-deid-base
- Modelo base gelectra-large: https://huggingface.co/deepset/gelectra-large
- Dataset sintético: https://huggingface.co/datasets/LukasKunhardt/synthetic-german-clinical-letters
- Código del helper de redacción: https://github.com/lukaskunhardt/german-clinical-deid
- GraSCCo (Zenodo): https://zenodo.org/records/11502329
- MultiGraSCCo (paper, arXiv): https://arxiv.org/abs/2603.08879
- MultiGraSCCo (datos, Zenodo): https://zenodo.org/records/19489040
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
