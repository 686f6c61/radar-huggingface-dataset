# antoniodoa9/mbert-es-clinical-ner-alk

## Resumen

mBERT-es-clinical-ner-alk es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de la expresion del biomarcador ALK en informes clinicos de cancer de pulmon en espanol. Lo desarrolla antoniodoa9 en el marco de un proyecto de NLP clinico del Grado en Ingenieria de la Salud (itinerario de Bioinformatica) de la Universidad de Malaga. El modelo parte de `google-bert/bert-base-multilingual-cased` y se afina para una tarea de clasificacion de tokens con cinco etiquetas BIO que distinguen menciones positivas (`ALK-POS`), negativas (`ALK-NEG`) y no diagnosticas (`O`) del token ALK.

El problema que resuelve es la desambiguacion contextual de ALK en texto oncologico: en un mismo informe, ALK puede aparecer como alteracion positiva (candidata a terapia dirigida), como resultado negativo o como referencia general a la via de senalizacion. Un NER generico no captura esa distincion, y el modelo la modela explicitamente mediante etiquetas BIO especificas.

Es relevante por su caracter de dominio muy concreto (NSCLC en espanol), por su licencia Apache 2.0 y por publicar una evaluacion con cinco semillas y ensemble por votacion mayoritaria. Con 177,3 M de parametros y contexto de 512 tokens, es un modelo pequeno y desplegable en infraestructura modesta, aunque entrenado sobre un corpus academico muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingual, `bert-base-multilingual-cased`) |
| Parametros totales | 177.266.693 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | es (espanol; el modelo base es multilingue, pero el afinamiento es solo en espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un encoder BERT base multilingue (12 capas, 768 dimensiones ocultas, 177,3 M de parametros) con una cabeza de clasificacion de tokens sobre cinco etiquetas BIO: `O`, `B-ALK-POS`, `I-ALK-POS`, `B-ALK-NEG`, `I-ALK-NEG`. El afinamiento se realizo durante 30 epocas con learning rate 3e-5, batch size 8, warmup lineal del 10 %, weight decay 0,01 y longitud maxima de secuencia 512. Se entrenaron cinco checkpoints con semillas independientes (1 a 5) para permitir un ensemble por votacion mayoritaria 3 de 5.

El corpus de entrenamiento son 65 informes clinicos de cancer de pulmon en espanol, deidentificados, con 138 menciones anotadas; el conjunto de test retenido son 19 informes con 38 menciones (21 `ALK-POS` y 17 `ALK-NEG`). Antes del entrenamiento se eliminaron identificadores directos residuales y fechas exactas de la copia de entrenamiento. La evaluacion usa coincidencia estricta de span y etiqueta segun el criterio SemEval-2013. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el interes tecnico esta en el esquema de etiquetas dependiente de contexto y en el ensemble multi-semilla.

## Capacidades

- Reconocimiento de entidades nombradas (NER) de tipo token-classification sobre texto clinico en espanol.
- Clasificacion contextual de menciones de ALK en tres categorias: positiva (`ALK-POS`), negativa (`ALK-NEG`) y no diagnostica (`O`).
- Manejo de menciones mixtas en un mismo documento (por ejemplo, una determinacion positiva seguida de una prueba adicional negativa), segun el ejemplo incluido en la model card.
- Procesamiento de informes oncologicos de cancer de pulmon no microcitico (NSCLC) con vocabulario biomolecular (EGFR, ROS1, PD-L1, inmunohistoquimica).
- Integracion directa con `pipeline("token-classification")` de transformers y con el widget de inferencia de Hugging Face.
- Soporte de ensemble por votacion mayoritaria mediante los cinco checkpoints en `seeds/seed_1` a `seeds/seed_5`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion estructurada de biomarcadores en informes de anatomia patologica: el modelo etiqueta las menciones de ALK y su polaridad, lo que permite poblar bases de datos de cohorts con el estado ALK sin revision manual completa.
- Preseleccion de pacientes candidatos a terapia dirigida: al identificar `ALK-POS` con contexto, un pipeline posterior puede marcar informes para revision por el comite de tumores.
- Control de calidad de informes oncologicos: detectar informes donde la mencion de ALK aparece sin polaridad clara (`O`) y derivarlos a revision.
- Normalizacion de variables para registros de cancer hospitalarios: convertir texto libre en campos booleanos `ALK-POS`/`ALK-NEG` para estudios retrospectivos.
- Anonimizacion asistida y trazabilidad documental: localizar menciones biomoleculares junto con un pipeline de deidentificacion para auditar que no se filtran datos sensibles en conjuntos de investigacion.
- Docencia e investigacion en NLP clinico en espanol: servir de base y referencia reproducible (cinco semillas, metricas por semilla) para experimentos de NER biomedico con corpus pequenos.
- Prototipado rapido en entornos con GPU de consumo: su tamano (177 M de parametros) permite iterar en local con `transformers` y `aggregation_strategy="simple"`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre el split de test retenido de 19 informes y 38 menciones, con coincidencia estricta de span y etiqueta (SemEval-2013):

| Configuracion | Precision | Recall | Strict F1 | Recall ALK-POS |
|---|---:|---:|---:|---:|
| Mejor checkpoint individual (`seed_1`) | 0.8378 | 0.8158 | 0.8267 | 15/21 (0.7143) |
| Media de 5 semillas +/- SD | no disponible | no disponible | 0.7429 +/- 0.0688 | no disponible |
| Votacion mayoritaria 5 semillas (3/5) | 0.7568 | 0.7368 | 0.7467 | 15/21 (0.7143) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en el mismo conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,7-1 GB para los pesos (177,3 M de parametros) mas overhead de activaciones y tokenizer; el repositorio completo ocupa 3,5 GB por incluir los cinco checkpoints.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion: T4, L4 o A10 para throughput alto; A100/H100 no son necesarias por el tamano del modelo.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, Hugging Face Inference Endpoints (tag `endpoints_compatible`), y exportacion a ONNX o cuantizacion dinamica para reducir latencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 512 tokens maximos y un encoder base, la inferencia por informe es del orden de milisegundos en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mBERT-es-clinical-ner-alk | 177,3 M | 512 | NER ALK en espanol | apache-2.0 | Hugging Face |
| antoniodoa9/distilbeto-es-clinical-ner-alk | ~66,7 M | no disponible | NER ALK en espanol | no disponible en la informacion | Hugging Face |
| google-bert/bert-base-multilingual-cased | 177,3 M | 512 | modelo base multilingue (sin afinamiento NER) | apache-2.0 | Hugging Face |

El modelo companion `distilbeto-es-clinical-ner-alk` se presenta como alternativa mas ligera y rapida (unos 66,7 M de parametros frente a 177,3 M), aunque no se aportan sus metricas en la informacion disponible. No se conocen en la informacion proporcionada otros modelos publicos especificos de NER de ALK en espanol para una comparacion directa.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion y educativo: no es un producto sanitario y no debe emplearse para decisiones clinicas ni atencion al paciente.
- Corpus de entrenamiento muy pequeno (65 informes, 138 menciones) y de test aun menor (19 informes, 38 menciones), lo que limita la robustez estadistica de las metricas.
- Entrenado solo con informes de cancer de pulmon en espanol de un unico entorno academico; el rendimiento en otros hospitales, estilos de redaccion o biomarcadores no esta evaluado.
- Recall de ALK-POS de 0,7143 (15 de 21) en el mejor checkpoint: aproximadamente un tercio de las menciones positivas se pierden, lo que es critico en cualquier uso asistencial.
- El ensemble 3/5 obtiene un F1 estricto inferior al mejor checkpoint individual (0,7467 frente a 0,8267), por lo que el ensemble no mejora al mejor modelo en este conjunto.
- Riesgo de alucinacion de spans: al ser un modelo discriminativo de etiquetado, puede asignar etiquetas a menciones ambiguas o fragmentadas, especialmente en textos con negaciones complejas o menciones multiples.
- Sesgos potenciales derivados del corpus reducido y de un unico centro; no se documenta analisis de sesgos por subgrupos.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza de datos clinicos de entrenamiento y el aviso del autor desaconsejan cualquier aplicacion en produccion sanitaria sin validacion externa.
- No se redistribuyen las notas clinicas originales en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniodoa9/mbert-es-clinical-ner-alk
- Modelo companion ligero: https://huggingface.co/antoniodoa9/distilbeto-es-clinical-ner-alk
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
