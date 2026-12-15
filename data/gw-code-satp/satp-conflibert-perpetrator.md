# gw-code-satp/satp-conflibert-perpetrator

## Resumen

`satp-conflibert-perpetrator` es un clasificador de texto basado en BERT, afinado por el proyecto gw-code-satp a partir de ConfliBERT-scr-cased (snowood1), un modelo preentrenado especificamente sobre corpus de conflicto politico. La tarea es de clasificacion de etiqueta unica: identificar al perpetrador de un incidente violento en el marco de la insurgencia maoista en India, con tres clases posibles (Security, Maoist, Unknown).

El modelo se entrena con resumenes de incidentes codificados manualmente procedentes del South Asia Terrorism Portal (SATP), con 7.930 ejemplos de entrenamiento, 991 de validacion y 992 de test. Es el modelo de produccion del proyecto Maoist Conflict Monitor y se ha reentrenado con los hiperparametros del articulo asociado (2 epocas, semilla 42, longitud maxima 128 tokens).

Su relevancia es acotada pero clara: demuestra el uso de modelos de lenguaje pequenos y especializados para codificacion automatizada de eventos de conflicto, con una precision en test de 0,949 (accuracy) y F1 macro de 0,904, practicamente identicas a las reportadas en el articulo. Es una herramienta de asistencia a codificadores humanos, no un sustituto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base model ConfliBERT-scr-cased) |
| Parametros totales | 109.083.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun repo) |
| Idiomas soportados | en (ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto, etiqueta unica (3 clases) |
| Etiquetas | Security, Maoist, Unknown |
| Tamano del repo | 0,4 GB |
| Modelo base | snowood1/ConfliBERT-scr-cased |

## Arquitectura y entrenamiento

El modelo es un BERT base afinado para clasificacion de secuencias. Hereda el preentrenamiento de ConfliBERT-scr-cased, un BERT entrenado sobre un corpus especifico de conflicto politico y violencia politica en ingles, lo que le da una ventaja de dominio frente a un BERT generico en vocabulario y patrones propios de noticias de conflicto.

El ajuste fino se realizo sobre 7.930 resumenes de incidentes del SATP relativos a la insurgencia maoista en India, con 991 ejemplos de validacion y 992 de test (el mismo conjunto de test que el articulo de referencia). Los hiperparametros son 2 epocas, semilla 42 y longitud maxima 128 tokens. La mejor epoca se selecciono por F1 ponderado en validacion. No se reporta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un ajuste fino supervisado clasico de clasificacion.

## Capacidades

- Clasificacion de texto en etiqueta unica: asigna uno de tres valores (Security, Maoist, Unknown) a un resumen de incidente.
- Regla de decision: se toma la etiqueta con mayor probabilidad softmax.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- Especializacion en vocabulario y patrones de incidentes de violencia politica en India (insurgencia maoista).
- Funciona sobre textos en ingles de longitud moderada (hasta 128 tokens).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- No es un modelo generativo: no produce texto libre, solo etiquetas y probabilidades.

## Casos de uso

- Codificacion asistida de eventos de conflicto: integrado en el flujo del Maoist Conflict Monitor para preetiquetar resumenes del SATP y reducir el trabajo manual de codificadores humanos, que revisan y corrigen las predicciones.
- Monitorizacion de fuentes periodisticas: aplicar el clasificador a titulares y resumenes nuevos para detectar rapidamente incidentes atribuibles a maoistas frente a fuerzas de seguridad.
- Construccion de series temporales de violencia: etiquetar grandes volumenes de resumenes historicos del SATP para generar conteos por perpetrador y analizar tendencias por region y periodo.
- Filtrado previo en pipelines de analisis: descartar o priorizar documentos en un corpus de noticias antes de un analisis mas costoso, usando la probabilidad softmax como medida de confianza.
- Investigacion academica en ciencia politica: replicar o ampliar estudios de codificacion automatizada de eventos de conflicto con un modelo reproducible (semilla y hiperparametros publicados).
- Sistemas de alerta temprana: combinar las predicciones del clasificador con reglas de negocio para marcar incrementos anomales de incidentes atribuidos a Maoist en distritos concretos.
- Evaluacion comparativa de modelos de dominio: servir como linea base especializada frente a BERT generico o modelos multilingues en tareas de codificacion de eventos.

## Benchmarks y rendimiento

| Modelo | Accuracy | F1 macro | F1 weighted |
|---|---|---|---|
| Este modelo (test) | 0,949 | 0,904 | 0,948 |
| Articulo de referencia (test) | 0,952 | 0,907 | 0,951 |

Los resultados se miden sobre el mismo conjunto de test de 992 incidentes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a tareas generativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 para 109 M de parametros; en fp16 ronda los 0,22 GB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: `transformers` (pipeline de text-classification), TorchServe, FastAPI + transformers, ONNX Runtime, y en general cualquier runtime de BERT. No se menciona soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por ejemplo en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satp-conflibert-perpetrator | 109 M | 128 tokens | Clasificacion de perpetrador (3 clases) | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased (base) | ~110 M | 512 tokens (BERT estandar) | Modelo preentrenado de dominio | no disponible en la informacion | Hugging Face |
| BERT base generico (p. ej. bert-base-cased) | ~110 M | 512 tokens | Clasificacion generica | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a un BERT generico; no se dispone de otros clasificadores especializados en perpetrador de conflictos con los que comparar directamente. La ventaja del modelo es su especializacion de dominio y su reproducibilidad; la desventaja, su contexto corto (128 tokens) y su dependencia de una unica fuente (SATP) y un unico conflicto.

## Limitaciones y advertencias

- Entrenado solo con resumenes en ingles del SATP sobre la insurgencia maoista en India; el rendimiento cae previsiblemente en otras fuentes, regiones o conflictos.
- Las categorias raras son las menos fiables; el F1 macro (0,904) es inferior al weighted (0,948), lo que indica peor desempeno en clases minoritarias.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y negativos en la atribucion del perpetrador.
- Disenado para asistir a codificadores humanos, no para sustituirlos; no debe usarse como unica fuente en decisiones operativas.
- Licencia GPL-3.0 heredada del modelo base: impone obligaciones de copyleft en obras derivadas y puede ser incompatible con despliegues comerciales cerrados.
- Longitud maxima de 128 tokens: resumenes mas largos se truncan, con perdida de informacion potencialmente relevante.
- Sesgo de fuente: el SATP tiene su propia linea editorial y de categorizacion, que el modelo aprende e interioriza.
- Solo ingles; no hay soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/gw-code-satp/satp-conflibert-perpetrator
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Proyecto Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Codigo de entrenamiento: https://github.com/gw-code-satp/satp-classification/blob/main/models/classification-models/train_production.py
- Repositorio del articulo y datos: https://github.com/gw-code-satp/satp-classification
- Articulo de referencia: Teitelbaum, Shaik y Sharma (2026), "The Limits and Promise of Automated Event Coding: Evidence from the South Asia Terrorism Portal", working paper, George Washington University.
