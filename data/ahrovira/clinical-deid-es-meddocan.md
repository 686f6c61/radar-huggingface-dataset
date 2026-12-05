# ahrovira/clinical-deid-es-meddocan

## Resumen

clinical-deid-es-meddocan es un modelo de clasificación de tokens (token-classification) especializado en la detección de datos personales en textos clínicos en español. Lo desarrolla ahrovira como parte de su proyecto de fin de máster (BIG school) y constituye la etapa NER de una herramienta académica de desidentificación en cascada: las entidades detectadas por debajo de un umbral de confianza se revisan después, frase a frase, mediante un LLM.

El modelo parte de BSC-LT/roberta-base-biomedical-clinical-es (RoBERTa entrenado sobre corpus biomédicos y clínicos en español) y se afina sobre el corpus MEDDOCAN, un conjunto de informes de caso clínico anotados con ocho categorías de datos personales (AGE, CONTACT, DATE, ID, LOCATION, NAME, OTHER y PROFESSION). Con 125,4 millones de parámetros y un tamaño de repositorio de 0,5 GB, es un modelo ligero pensado para ejecutarse en CPU o GPU de gama baja.

Su relevancia práctica radica en que ofrece una primera capa de detección rápida y barata antes de recurrir a modelos generativos más costosos, y en que publica métricas tanto a nivel de token BIO como a nivel de carácter (que es lo que realmente enmascara el producto). La licencia Apache-2.0 facilita su reutilización, aunque el autor restringe explícitamente el uso sobre datos reales de pacientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa) |
| Parámetros totales | 125.422.125 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors sin cuantización publicada) |
| Idiomas soportados | es (español) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER, etiquetas BIO) |
| Modelo base | BSC-LT/roberta-base-biomedical-clinical-es (revisión af1b189bbc1303f23f64661a4a913c4da302d821) |
| Categorías de entidad | AGE, CONTACT, DATE, ID, LOCATION, NAME, OTHER, PROFESSION |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

Se trata de un encoder RoBERTa base (12 capas, dimensión oculta 768, 125,4 millones de parámetros) heredado de BSC-LT/roberta-base-biomedical-clinical-es, un modelo preentrenado sobre corpus biomédicos y clínicos en español. Sobre esa base se añade una cabeza de clasificación de tokens para etiquetado BIO con las ocho categorías originales de MEDDOCAN.

El ajuste fino se realizó con transformers.Trainer durante 4 épocas con una tasa de aprendizaje de 5e-05. El corpus de entrenamiento y evaluación es MEDDOCAN (Barcelona Supercomputing Center, CNIO y Hospital 12 de Octubre; Plan TL), publicado bajo licencia CC BY 4.0 y compuesto por informes de caso clínico con datos personales sintéticos. No se documentan en la información disponible fases de RLHF, DPO ni innovaciones de decodificación; es un ajuste supervisado estándar de NER. El modelo forma parte de una cascada en la que un LLM revisa, frase a frase, las entidades cuya confianza queda por debajo de un umbral.

## Capacidades

- Detección de entidades nombradas de datos personales en texto clínico en español: nombres, fechas, localizaciones, identificadores, contactos, edades, profesiones y categoría OTHER.
- Etiquetado BIO a nivel de token y localización de spans a nivel de carácter (lo que el producto enmascara).
- Integración directa con la pipeline token-classification de transformers, con aggregation_strategy="simple".
- Salida apta para alimentar una segunda etapa de revisión (LLM) en una arquitectura de desidentificación en cascada.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo discriminativo de NER, no generativo.
- Capacidad multilingüe limitada al español; no se contemplan otros idiomas.

## Casos de uso

- Preanotación de corpus clínicos para investigación: el modelo etiqueta automáticamente entidades personales en informes de caso y un anotador humano revisa solo los casos dudosos, reduciendo el coste de anotación gracias a su F1 de 0,969 a nivel de token.
- Primera etapa de una cascada de desidentificación: se aplica el NER a todo el documento y se envían al LLM únicamente las entidades con confianza baja, con lo que se abarata el coste computacional frente a procesar el texto completo con un modelo generativo.
- Enmascaramiento de datos en entornos de docencia y demostración: permite construir conjuntos de notas clínicas sintéticas o anonimizadas para prácticas y pruebas de sistemas, respetando la restricción de no usar datos reales de pacientes.
- Evaluación comparativa de sistemas de NER clínico: sirve como baseline reproducible sobre MEDDOCAN con métricas publicadas a nivel de token y de carácter.
- Filtrado de identificadores en pipelines de datos de investigación: detección de IDs, contactos y fechas antes de compartir extractos de historiales dentro de un equipo, con revisión humana posterior obligatoria.
- Extracción de metadatos estructurados: las etiquetas AGE, DATE y LOCATION pueden alimentar índices o sistemas de búsqueda sobre corpus clínicos de investigación.
- Componente educativo: ejemplo completo de ajuste fino de RoBERTa para NER con datos de dominio sanitario y evaluación estricta a nivel de carácter.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de MEDDOCAN, micro-promediada con seqeval, coincidencia estricta de span y tipo.

Nivel de token BIO:

| Ámbito | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| Global | 0,965 | 0,974 | 0,969 | 5661 |
| AGE | 0,987 | 0,994 | 0,990 | 518 |
| CONTACT | 0,968 | 0,979 | 0,974 | 282 |
| DATE | 0,984 | 0,993 | 0,989 | 611 |
| ID | 0,978 | 0,993 | 0,986 | 754 |
| LOCATION | 0,941 | 0,948 | 0,945 | 1935 |
| NAME | 0,970 | 0,986 | 0,978 | 1084 |
| OTHER | 0,989 | 0,976 | 0,983 | 468 |
| PROFESSION | 0,533 | 0,889 | 0,667 | 9 |

Nivel de carácter (span estricto y categoría, 8 categorías del producto):

| Ámbito | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| Global | 0,881 | 0,896 | 0,888 | 5661 |
| AGE | 0,966 | 0,977 | 0,971 | 518 |
| CONTACT | 0,942 | 0,975 | 0,958 | 282 |
| DATE | 0,972 | 0,956 | 0,964 | 611 |
| ID | 0,604 | 0,719 | 0,657 | 754 |
| LOCATION | 0,937 | 0,901 | 0,919 | 1935 |
| NAME | 0,870 | 0,908 | 0,888 | 1084 |
| OTHER | 0,979 | 0,917 | 0,947 | 468 |
| PROFESSION | 0,467 | 0,778 | 0,583 | 9 |

Notas sintéticas (cinco notas inventadas de estilos variados, anotadas a mano, nivel de carácter): precisión 0,731, recall 0,679, F1 0,704. El autor advierte que es una ilustración de domain shift, no un benchmark.

## Requisitos de hardware

- Inferencia en CPU viable: con 125,4 millones de parámetros y pesos safetensors de aproximadamente 0,5 GB, el modelo cabe holgadamente en memoria de sistema y en cualquier GPU consumer.
- VRAM estimada: en torno a 0,5-1 GB en fp32 para los pesos; menos de 1 GB adicional para activaciones en lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Las GPU de datacenter solo son necesarias para alto throughput por lotes.
- Cabe en GPU consumer sin problema, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline token-classification), TGI, ONNX Runtime y cualquier servidor compatible con modelos de clasificación de tokens; llama.cpp y Ollama no aplican al no ser un modelo generativo GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia por frase es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento se marca como no disponible. Comparación estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ahrovira/clinical-deid-es-meddocan | 125,4 M | no disponible | NER clínico es (MEDDOCAN) | Apache-2.0 | Hugging Face |
| BSC-LT/roberta-base-biomedical-clinical-es | ~125 M | no disponible | Modelo base biomedical es | Apache-2.0 | Hugging Face |
| Modelos NER clínicos en español sobre MEDDOCAN | no disponible | no disponible | NER clínico es | variable | no disponible |

## Limitaciones y advertencias

- El corpus MEDDOCAN contiene informes de caso con datos personales sintéticos; el rendimiento sobre notas clínicas reales será probablemente inferior.
- Las métricas a nivel de carácter son notablemente más bajas que a nivel de token: los límites de span se desvían a veces unos caracteres, sobre todo en identificadores (ID, F1 0,657 a nivel de carácter).
- PROFESSION solo tiene 9 ejemplos de test; sus puntuaciones son inestables y no deben interpretarse como representativas.
- El modelo omite entidades (el propio autor lo reconoce): no es un sistema de desidentificación certificado y no debe usarse sobre datos reales de pacientes ni en ningún contexto donde un fallo tenga consecuencias legales o clínicas.
- Uso previsto restringido a investigación y docencia, con revisión humana o de un segundo sistema sobre la salida.
- Solo español y solo texto clínico; no está diseñado para otros idiomas ni para texto no clínico.
- En notas sintéticas con estilos de escritura distintos el F1 cae a 0,704 a nivel de carácter, lo que evidencia sensibilidad al domain shift.
- Licencia Apache-2.0 para el modelo, pero el corpus MEDDOCAN subyacente es CC BY 4.0 y debe atribuirse.
- Riesgo de alucinación no aplicable en sentido generativo (es un modelo discriminativo), pero sí de falsos negativos y falsos positivos en la detección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrovira/clinical-deid-es-meddocan
- Modelo base: https://huggingface.co/BSC-LT/roberta-base-biomedical-clinical-es
- Código del proyecto: https://github.com/agustinroviraquezada/clinical-deid-es
- Artículo MEDDOCAN (Marimon et al., IberLEF@SEPLN 2019): https://doi.org/10.5281/zenodo.4279323
