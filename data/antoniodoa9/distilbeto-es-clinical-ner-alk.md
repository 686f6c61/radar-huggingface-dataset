# antoniodoa9/distilbeto-es-clinical-ner-alk

## Resumen

DistilBETO-es-clinical-ner-alk es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de la expresion del biomarcador ALK (positivo o negativo) en informes clinicos de cancer de pulmon en castellano. Lo desarrolla el autor independiente antoniodoa9 y se construye mediante fine-tuning del encoder `dccuchile/distilbert-base-spanish-uncased` (DistilBERT en castellano, ~66,7 millones de parametros), lo que lo convierte en una alternativa ligera a su hermano mayor basado en mBERT.

El modelo resuelve un problema muy concreto: la clasificacion dependiente del contexto de menciones de ALK en notas clinicas de NSCLC (cancer de pulmon no microcitico), distinguiendo entre `ALK-POS` y `ALK-NEG`. Esta distincion es critica porque un mismo informe puede contener menciones contradictorias (por ejemplo, una prueba inicial positiva y una confirmacion negativa), y el modelo esta entrenado para tratarlas de forma individual segun su contexto.

Es relevante por su caracter ligero (unas 2,6 veces menos parametros que la version mBERT) y su bajo coste de inferencia en CPU y GPU, lo que facilita su despliegue en entornos con recursos limitados. El modelo se distribuye bajo licencia CC-BY-4.0 y esta pensado exclusivamente para investigacion y uso educativo, no para decision clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.735.365 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (castellano) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo DistilBERT, una version destilada de BERT con 6 capas y 66,7 millones de parametros, inicializado desde `dccuchile/distilbert-base-spanish-uncased`. Sobre esa base se anade una cabeza de clasificacion de tokens (`token-classification`) para etiquetar menciones de ALK como positivas o negativas segun el contexto.

El fine-tuning se realizo sobre 65 informes clinicos desidentificados de cancer de pulmon en castellano (138 menciones anotadas), con 30 epocas, learning rate de 3e-5, batch size de 8, warmup lineal del 10 %, weight decay de 0,01 y longitud maxima de secuencia de 512. Se evaluaron cinco semillas (1 a 5) para medir la varianza. Antes del entrenamiento se eliminaron identificadores directos residuales y fechas exactas de la copia de entrenamiento. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un fine-tuning supervisado clasico de NER.

## Capacidades

- Reconocimiento de entidades nombradas (NER) de tipo biomarcador en texto clinico en castellano.
- Clasificacion dependiente del contexto de menciones de ALK como `ALK-POS` o `ALK-NEG`.
- Manejo de menciones mixtas o contradictorias dentro de un mismo informe, etiquetando cada mencion segun su contexto local.
- Procesamiento de secuencias de hasta 512 tokens, suficiente para parrafos o secciones de informes clinicos.
- Inferencia ligera y rapida en CPU y GPU gracias a su tamano reducido.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode); es un modelo puramente de clasificacion de tokens.

## Casos de uso

- Extraccion estructurada de biomarcadores en informes de anatomia patologica: el modelo identifica y clasifica menciones de ALK en textos de NSCLC, permitiendo poblar bases de datos de investigacion con variables `ALK-POS`/`ALK-NEG` de forma automatizada.
- Preprocesamiento para estudios retrospectivos: dado su bajo coste, se puede ejecutar sobre grandes volumenes de informes desidentificados para cribar cohortes de pacientes con ALK positivo antes de una revision manual.
- Sistemas de alerta en pipelines de investigacion clinica: integrado como paso de NER, puede marcar informes con menciones contradictorias de ALK para revision por parte de un especialista.
- Anonimizacion y curaduria de corpus: al etiquetar menciones biomarcadoras, ayuda a construir datasets clinicos etiquetados de forma consistente para entrenar modelos mayores.
- Despliegue en entornos con recursos limitados: su tamano de ~66,7 M de parametros permite ejecutarlo en CPU o en GPUs de consumo, lo que lo hace adecuado para prototipos academicos o entornos sin infraestructura dedicada.
- Investigacion en NLP clinico en castellano: sirve como baseline ligero y reproducible (5 semillas evaluadas) para comparar con modelos mayores como la version mBERT del mismo autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test retenido de 19 informes, 38 menciones: 21 `ALK-POS` y 17 `ALK-NEG`, con coincidencia estricta de span y etiqueta segun SemEval-2013):

| Configuracion | Precision | Recall | Strict F1 | Recall ALK-POS |
|---|---:|---:|---:|---:|
| Checkpoint publicado (`seed_1`) | 0,7297 | 0,7105 | 0,7200 | 13/21 (0,6190) |
| Media de 5 semillas +/- SD | no disponible | no disponible | 0,6919 +/- 0,0240 | no disponible |
| Votacion mayoritaria 5 semillas (3/5) | 0,7222 | 0,6842 | 0,7027 | 12/21 (0,5714) |

Estos resultados no estan verificados de forma independiente (`verified: false`) y proceden de un corpus academico privado, por lo que no son directamente comparables con benchmarks publicos como MMLU o HumanEval, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para los ~66,7 M de parametros; en la practica cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para el modelo.
- Cabe en GPU de consumo y tambien en CPU: el autor destaca inferencia rapida en CPU y GPU.
- Opciones de despliegue: pipeline de `transformers` (token-classification), y por su formato safetensors es compatible con librerias estandar del ecosistema Hugging Face; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict F1 (ALK NER) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| distilbeto-es-clinical-ner-alk | 66,7 M | 512 | 0,7200 (mejor checkpoint) | cc-by-4.0 | Hugging Face |
| antoniodoa9/mbert-es-clinical-ner-alk | ~2,6x mas parametros (no disponible exacto) | no disponible | no disponible | no disponible | Hugging Face |
| dccuchile/distilbert-base-spanish-uncased (base) | 66,7 M | 512 | no aplica (sin fine-tuning NER) | no disponible | Hugging Face |

La comparativa directa con el modelo mBERT del mismo autor es la mas relevante: la version DistilBETO ofrece aproximadamente 2,6 veces menos parametros y menor varianza entre semillas, a costa de un rendimiento que el autor presenta como companion ligero. No se dispone de datos de benchmarks de la version mBERT en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion y educativo: el modelo no es un dispositivo medico y no debe emplearse para decision clinica ni atencion al paciente.
- Corpus de entrenamiento muy pequeno (65 informes de entrenamiento y 19 de test), por lo que la generalizacion a otras instituciones o especialidades no esta probada.
- Riesgo de alucinacion y de clasificacion erronea en menciones ambiguas o con negaciones complejas; el recall de `ALK-POS` es limitado (0,6190 en el mejor checkpoint), lo que implica falsos negativos.
- Alta varianza entre semillas (SD de 0,0240 en F1), lo que aconseja evaluar varias semillas o usar votacion mayoritaria en produccion de investigacion.
- Limitado al idioma castellano y a la entidad ALK; no es un modelo de proposito general.
- Hereda los terminos de licencia y el descargo de responsabilidad sobre datos de preentrenamiento de `dccuchile/distilbert-base-spanish-uncased`; las notas clinicas originales no se redistribuyen.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el aviso etico del autor restringe el uso a investigacion y educacion, lo que genera una tension que conviene revisar antes de cualquier despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniodoa9/distilbeto-es-clinical-ner-alk
- Version mBERT del mismo autor: https://huggingface.co/antoniodoa9/mbert-es-clinical-ner-alk
- Modelo base: https://huggingface.co/dccuchile/distilbert-base-spanish-uncased
