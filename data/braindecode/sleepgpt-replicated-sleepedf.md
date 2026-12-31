# braindecode/sleepgpt-replicated-sleepedf

## Resumen

SleepGPT es un modelo de aprendizaje profundo para la clasificacion automatica de fases del sueno a partir de senales EEG. El checkpoint publicado, `braindecode/sleepgpt-replicated-sleepedf`, es una replicacion supervisada del modelo SleepGPT original (PR `braindecode/braindecode#2172`) entrenada con el framework NeuralBench sobre el conjunto de datos Sleep-EDF (variante Kemp2000Analysis) para la tarea `sleep_stage`. Lo desarrolla la organizacion braindecode, referente en el ecosistema de decodificacion de senales neuronales en Python.

El modelo cuenta con 134.807.045 parametros totales y procesa ventanas de 30 segundos a una frecuencia de muestreo de 100 Hz, lo que corresponde a la segmentacion estandar de la polisomnografia clinica. Se inicializa mediante fine-tuning desde un checkpoint preentrenado permisivo del proyecto (conversor `sleepgpt`, licencia CC BY 4.0) y se evalua con una particion cruzada por sujeto (cross-subject), un protocolo mas exigente que la evaluacion convencional dentro del mismo sujeto.

Su relevancia radica en que proporciona un punto de referencia reproducible y de pesos abiertos para la clasificacion de fases del sueno, con metricas verificables bajo un protocolo estandarizado. El checkpoint subido corresponde a la semilla 33 de una ejecucion de tres semillas, y alcanza una precision de test de 0,7805 y un AUROC de 0,9607.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de SleepGPT, modelo de decodificacion de senales EEG; detalles arquitectonicos no especificados en la informacion) |
| Parametros totales | 134.807.045 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (procesa ventanas de 30,0 s a 100 Hz; no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo de senales, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 539,31 MB) |
| Frecuencia de muestreo | 100,0 Hz |
| Ventana de entrada | 30,0 s (start 0,0 s) |
| Tarea | Clasificacion de fases del sueno (`sleep_stage`) |
| Dataset | Sleep-EDF (Kemp2000Analysis) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de SleepGPT, un modelo de decodificacion de senales EEG para clasificacion de fases del sueno asociado a la publicacion "A unified time-frequency foundation model for sleep decoding" (Nature Communications 2026). El modelo tiene 134.807.045 parametros totales y opera sobre ventanas de 30 segundos muestreadas a 100 Hz, que es la unidad estandar de analisis en polisomnografia.

El entrenamiento sigue el protocolo de NeuralBench: particion cruzada por sujeto (`SklearnSplit` por `subject`, con val=0,2 y test=0,2), filtro de subconjunto `timeline_index < 20`, inicializacion mediante fine-tuning desde el checkpoint preentrenado `ModelCheckpoint-epoch=79-val_acc=0.0000-val_score=4.2305.ckpt` (conversor `sleepgpt`, licencia CC BY 4.0), hasta 6 epocas con parada temprana (paciencia 3 sobre `val/bal_acc`). El checkpoint subido es la mejor semilla (33) de una ejecucion de tres semillas (33, 34, 35) en `wave2-hpu-fastback2/sleepgpt_sleepedf_fast`. No se especifica en la informacion el numero de tokens, la composicion del dataset de preentrenamiento ni si se empleo RLHF o DPO (no aplicables a este tipo de modelo de senales).

## Capacidades

- Clasificacion de fases del sueno a partir de senales EEG en ventanas de 30 segundos a 100 Hz.
- Salida de predicciones por segmento (`sleep_stage`) orientada a la evaluacion bajo protocolo NeuralBench.
- Inferencia con pesos abiertos y reproducibles en formato PyTorch Lightning.
- Evaluacion cross-subject, lo que permite estimar el rendimiento en sujetos no vistos durante el entrenamiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue, thinking mode, vision ni audio; no aplican a un modelo de senales.

## Casos de uso

- Clasificacion automatica de fases del sueno en estudios de polisomnografia: el modelo procesa ventanas de 30 s a 100 Hz y asigna una fase del sueno por segmento, adecuado para tareas de scoring de sueno en investigacion clinica.
- Analisis de cohortes en investigacion del sueno: con evaluacion cross-subject, el modelo ofrece un rendimiento estimado en sujetos no vistos (precision de test de 0,7805 en la semilla 33), util para pipelines de analisis de grandes cohortes como Sleep-EDF.
- Punto de referencia reproducible para investigacion en decodificacion de senales neuronales: al publicarse el checkpoint, configuracion y commits exactos de NeuralBench y braindecode, permite replicar y comparar metodologias de scoring de sueno.
- Integracion en pipelines de NeuralBench: el modelo se carga como checkpoint de PyTorch Lightning y se evalua con las metricas estandar del framework (`acc`, `bal_acc`, `f1_score_macro`, `f1_score_micro`, `auroc`, `auprc`).
- Deteccion de alteraciones del sueno en estudios de salud: el AUROC de test de 0,9607 (semilla 33) indica buena capacidad de discriminacion para tareas de clasificacion de fases del sueno, aunque requiere validacion adicional en dominios clinicos especificos.
- Desarrollo de modelos derivados mediante fine-tuning: al estar liberado bajo CC-BY-4.0 y con la configuracion completa, sirve como base para adaptar el modelo a otros conjuntos de datos de EEG de sueno o a tareas relacionadas.

## Benchmarks y rendimiento

Resultados de NeuralBench sobre Sleep-EDF (Kemp2000Analysis), tarea `sleep_stage`, protocolo cross-subject:

| Metrica | Semilla subida (33) | Media de 3 semillas ± std |
|---|---:|---:|
| `test/acc` | 0,7805 | 0,7922 ± 0,0109 (n=3) |
| `test/bal_acc` | 0,7725 | 0,7559 ± 0,0177 (n=3) |
| `test/f1_score_macro` | 0,7460 | 0,7401 ± 0,0096 (n=3) |
| `test/f1_score_micro` | 0,7805 | 0,7922 ± 0,0109 (n=3) |
| `test/auroc` | 0,9607 | 0,9477 ± 0,0144 (n=3) |
| `test/auprc` | 0,8199 | 0,7945 ± 0,0242 (n=3) |
| `test/loss` | 1,0377 | 1,1604 ± 0,1403 (n=3) |
| `val/bal_acc` | 0,7695 | 0,7591 ± 0,0097 (n=3) |

No se han publicado en la informacion proporcionada resultados numericos de los benchmarks del articulo (SHHS-1, MASS-SS1 a MASS-SS5, UMindSleep); el README los referencia pero no incluye las cifras. Segun la nota de protocolo, NeuralBench evalua con preprocesamiento estandarizado y particiones cross-subject o predefinidas por el estudio, por lo que los resultados no son directamente comparables con configuraciones dentro del mismo sujeto o dependientes del sujeto del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El checkpoint completo pesa 539,31 MB en formato PyTorch Lightning (float32/PyTorch), lo que da una estimacion orientativa de menos de 1 GB de memoria solo para los pesos, pero no se proporcionan medidas de VRAM de inferencia.
- GPU recomendadas: no disponibles en la informacion. El entrenamiento se ejecuto en HPUs (segun el identificador `wave2-hpu-fastback2`), aunque no se detalla el hardware concreto.
- Cabe en GPU consumer: no confirmado en la informacion; con 134,8 M de parametros y un checkpoint de ~539 MB es plausible, pero no se especifica.
- Opciones de despliegue: carga como checkpoint de PyTorch Lightning; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de senales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Metricas de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepGPT (replicated-sleepedf, este) | 134.807.045 | 30,0 s a 100 Hz | `test/acc` 0,7805; `test/auroc` 0,9607 (semilla 33) | CC-BY-4.0 | Pesos abiertos en Hugging Face |
| SleepGPT pretrained (base) | No disponible | No disponible | No disponible | CC BY 4.0 (segun la informacion) | Pesos abiertos en `braindecode/sleepgpt-pretrained` |
| Otros modelos de decodificacion de sueno | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de modelos comparables adicionales de la misma categoria; por tanto, solo puede compararse con el checkpoint preentrenado base del propio proyecto.

## Limitaciones y advertencias

- La informacion no documenta sesgos especificos del modelo; al tratarse de un modelo entrenado sobre Sleep-EDF, su rendimiento puede degradarse en otras cohortes o dispositivos de adquisicion.
- Riesgo de alucinacion no aplica de la misma forma que en modelos de lenguaje, pero si existe riesgo de clasificaciones erroneas en segmentos ambiguos o con artefactos; las metricas de `bal_acc` (0,7725) indican margen de mejora.
- El protocolo cross-subject de NeuralBench no es directamente comparable con resultados dentro del mismo sujeto del articulo, segun la nota del propio README.
- Los resultados del articulo para SHHS-1, MASS-SS1 a MASS-SS5 y UMindSleep no se detallan numericamente en la informacion disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- El checkpoint corresponde a una sola semilla (33); existe variabilidad entre semillas (por ejemplo, `test/auroc` de 0,9607 frente a una media de 0,9477 ± 0,0144).
- El modelo depende de los commits concretos de `neuralbench`/`neuraltrain` (`a70d83f5...`) y `braindecode` (`7b062b84...`); cambios posteriores en esas librerias pueden afectar la reproducibilidad.
- La informacion no especifica la arquitectura interna ni los datos de preentrenamiento mas alla de lo indicado, lo que limita la evaluacion tecnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/sleepgpt-replicated-sleepedf
- Checkpoint preentrenado base: https://huggingface.co/braindecode/sleepgpt-pretrained
- Pull request del modelo: `braindecode/braindecode#2172`
- Paper de referencia: A unified time-frequency foundation model for sleep decoding (Nature Communications 2026), DOI 10.1038/s41467-025-67970-4
- Commit de braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de neuralbench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
