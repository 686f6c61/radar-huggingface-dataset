# batmanLab/Mammo-FM

## Resumen

Mammo-FM es un modelo fundacional especifico de mama desarrollado por batmanLab para diagnostico, pronostico y generacion de informes mamograficos integrados. Se distribuye como un repositorio de Hugging Face de 16,4 GB que contiene un encoder imagen-texto junto con checkpoints especificos por tarea, y se conecta mediante el paquete de Python `mammofm` (instalable via PyPI) que expone una interfaz comun para preprocesado, extraccion de caracteristicas, diagnostico, pronostico y reportes fundamentados.

El modelo aborda la falta de modelos fundacionales especializados en mamografia: en lugar de adaptar encoders genericos de vision, se entrena sobre imagenes de mamografia y texto clinico asociado, permitiendo clasificacion zero-shot, linear probing y fine-tuning completo, ademas de estimacion de riesgo a 1-5 anos y generacion de informes con un LLM base (Llama-3.1-8B-Instruct). Su relevancia actual radica en que la evaluacion reportada por el autor cubre nueve conjuntos de datos fuera de la cohorte de preentrenamiento (OOD) con tareas de clasificacion, deteccion por cajas y segmentacion a nivel de pixel.

La licencia es una licencia academica personalizada para los pesos, y el propio autor declara explicitamente que el modelo es solo para investigacion y no esta aprobado para uso clinico ni para toma de decisiones medicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder imagen-texto (vision-language) con checkpoints especificos por tarea; el modelo base de generacion de informes es Llama-3.1-8B-Instruct |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `en` en la model card) |
| Licencia | custom-academic-license-for-model-weights (licencia academica personalizada, solo investigacion) |
| Formato de pesos | safetensors (tambien se menciona formato `custom` en los tags) |

## Arquitectura y entrenamiento

La informacion disponible describe Mammo-FM como un modelo fundacional de vision-lenguaje especifico de mama que integra tres capacidades: diagnostico, pronostico y reporte. El repositorio proporciona el encoder imagen-texto y checkpoints especificos por tarea, mientras que el paquete `mammofm` los conecta mediante una interfaz comun. Las tareas de diagnostico y extraccion de caracteristicas operan sobre una sola imagen; el pronostico y la generacion de informes requieren cuatro vistas etiquetadas explicitamente de la misma exploracion (LMLO, LCC, RMLO y RCC).

El modelo se apoya en el trabajo previo Mammo-CLIP (MICCAI 2024), que el autor exige citar junto con Mammo-FM. La generacion de informes fundamentados utiliza `meta-llama/Llama-3.1-8B-Instruct` como modelo base, con acceso aprobado y sesion autenticada de Hugging Face o un directorio local del modelo base. No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion zero-shot de imagenes de mamografia (pipeline `zero-shot-classification`).
- Evaluacion con linear probing y fine-tuning completo mediante la interfaz `mf.diagnosis`.
- Extraccion de representaciones de imagen antes y despues del pooling (`mf.features`).
- Preprocesado de ficheros DICOM (`mf.preprocess`).
- Pronostico: estimacion de probabilidades de riesgo no calibradas a horizontes de 1 a 5 anos a partir de cuatro vistas (`mf.prognosis`).
- Generacion de informes fundamentados con hallazgos de clasificador (`mf.report_gen`), apoyada en Llama-3.1-8B-Instruct.
- Tareas de deteccion por cajas delimitadoras y segmentacion a nivel de pixel, segun los conjuntos OOD evaluados (INbreast, CBIS-DDSM, VinDr-Mammo).
- Clasificacion de multiples etiquetas clinicas: cancer, cancer invasivo frente a no invasivo, densidad mamaria (A-D), masa, calcificacion sospechosa, distorsion arquitectonica, asimetria, asimetria focal, asimetria global, ganglio linfatico sospechoso, retraccion del pezon, retraccion cutanea y engrosamiento cutaneo.
- Soporte multilingue: no disponible; la model card solo declara ingles.

## Casos de uso

- Investigacion en diagnostico asistido por ordenador: el modelo permite evaluar clasificacion zero-shot, linear probing y fine-tuning completo sobre cohortes externas, lo que facilita estudios de generalizacion sin entrenar un encoder desde cero.
- Evaluacion de generalizacion fuera de distribucion: con nueve conjuntos OOD (RSNA, VinDr-Mammo, CMMD, NL-Breast, LUMINA, BreastMammo, DenseMammo, INbreast, CBIS-DDSM) el modelo sirve para medir el comportamiento frente a dominios y poblaciones distintas de la cohorte de preentrenamiento.
- Clasificacion de densidad mamaria (A-D): util en pipelines de investigacion sobre estratificacion de riesgo y seleccion de pacientes para tecnicas de imagen complementarias.
- Deteccion y segmentacion de masa y calcificacion sospechosa: los conjuntos INbreast, CBIS-DDSM y VinDr-Mammo incluyen tareas de deteccion y segmentacion, adecuadas para prototipos de localizacion de lesiones en investigacion.
- Pronostico de riesgo a 1-5 anos: a partir de las cuatro vistas de una exploracion (LMLO, LCC, RMLO, RCC), el modelo produce probabilidades de riesgo no calibradas que pueden usarse en estudios longitudinales.
- Generacion de informes fundamentados: el modulo `report_gen` combina el encoder con Llama-3.1-8B-Instruct para producir informes con hallazgos de clasificador, util en investigacion sobre documentacion clinica automatizada.
- Extraccion de caracteristicas para modelos aguas abajo: `mf.features` devuelve embeddings antes y despues del pooling, que pueden alimentar clasificadores ligeros o analisis de similitud entre estudios.
- Preprocesado estandarizado de DICOM: `mf.preprocess` convierte ficheros DICOM en mamografias preprocesadas, simplificando la ingestion en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el conjunto de tareas OOD evaluadas (nueve conjuntos de datos, con clasificacion en siete, deteccion en tres y segmentacion en dos), pero no incluye cifras de rendimiento (AUC, F1, Dice, etc.) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 16,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos, pero no se detalla el reparto por checkpoint ni la VRAM de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor distribuye el paquete de Python `mammofm` (instalacion con `pip install "mammofm[report,dicom]"`, Python 3.10 o superior) como via principal de uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La generacion de informes requiere ademas acceso aprobado a `meta-llama/Llama-3.1-8B-Instruct` y sesion autenticada de Hugging Face, o un directorio local del modelo base, lo que anade los requisitos de hardware de un modelo de 8B parametros.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El unico modelo relacionado mencionado es Mammo-CLIP (MICCAI 2024), trabajo previo del mismo grupo que el autor exige citar junto con Mammo-FM, pero no se ofrecen cifras comparativas de parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mammo-FM | no disponible | no disponible | no disponible (sin cifras en la informacion) | academica personalizada | Hugging Face (batmanLab/Mammo-FM) |
| Mammo-CLIP (MICCAI 2024) | no disponible | no disponible | no disponible | no disponible | referenciado en arXiv:2405.12255 |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor declara explicitamente que los modelos no estan aprobados para uso clinico ni para toma de decisiones medicas.
- Licencia academica personalizada para los pesos: restringe el uso comercial; debe revisarse el fichero LICENSE antes de cualquier despliegue.
- Probabilidades de pronostico no calibradas: la salida de `mf.prognosis` son probabilidades de riesgo a 1-5 anos sin calibrar, por lo que no deben interpretarse como probabilidades clinicas absolutas.
- Idioma: la model card solo declara ingles; no hay informacion sobre soporte de otros idiomas.
- Dependencia externa para generacion de informes: requiere acceso aprobado a Llama-3.1-8B-Instruct y sesion autenticada de Hugging Face o un directorio local, lo que condiciona el despliegue y anade las limitaciones propias de ese modelo base.
- Requisitos de entrada estrictos: pronostico y generacion de informes exigen cuatro vistas etiquetadas explicitamente (LMLO, LCC, RMLO, RCC) de la misma exploracion; el diagnostico y la extraccion de caracteristicas operan sobre una sola imagen.
- Riesgo de alucinacion en los informes generados: al apoyarse en un LLM base, los informes fundamentados pueden contener texto no respaldado por los hallazgos del clasificador y requieren revision humana en cualquier contexto de investigacion.
- Sesgos conocidos: no disponible. No se documentan sesgos demograficos ni de dominio, aunque la evaluacion OOD en nueve conjuntos de paises distintos sugiere variabilidad entre poblaciones.
- Cifras de rendimiento ausentes en la informacion disponible: no es posible verificar el rendimiento cuantitativo del modelo con los datos proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/batmanLab/Mammo-FM
- Paper Mammo-FM (arXiv): https://arxiv.org/abs/2512.00198
- Paper Mammo-CLIP (MICCAI 2024, arXiv): https://arxiv.org/abs/2405.12255
- Repositorio GitHub: https://github.com/batmanlab/Mammo-FM
- Documentacion del paquete Python: https://github.com/batmanlab/Mammo-FM/blob/main/docs/python-package.md
- Paquete PyPI: https://pypi.org/project/mammofm/
- Licencia de pesos: https://huggingface.co/batmanLab/Mammo-FM/blob/main/LICENSE
- Modelo base para generacion de informes: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
