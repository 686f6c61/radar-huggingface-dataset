# kantesti/insight-decision-12b-lora

## Resumen

Kantesti Insight Decision 12B (LoRA adapter) es un adaptador PEFT de bajo rango (LoRA) entrenado sobre el modelo base `google/gemma-4-12B-it` para resolver una tarea muy concreta: dado un informe de analisis de sangre y una pregunta de si/no, devolver una probabilidad calibrada de que la respuesta sea "si" en un unico pase forward. Lo desarrolla Kantesti y se publica bajo licencia Apache 2.0 en formato safetensors compatible con PEFT.

Tecnicamente no es un modelo generativo al uso, sino un clasificador binario calibrado que se sirve del espacio de logits del modelo base: la probabilidad final se obtiene como `sigmoid(a * (logit_Yes - logit_No) + b)`, con los parametros `a` y `b` ajustados mediante escalado de Platt sobre el split de validacion. El adaptador se entrena con entropia cruzada binaria sobre la diferencia de logits de los tokens "Yes" y "No" en la posicion de respuesta.

Su relevancia practica radica en el caso de uso: extraer decisiones clinicas estructuradas (valores urgentes, anemia, diabetes, funcion tiroidea, hepatica, renal, etc.) de informes de laboratorio en 20 idiomas declarados y con hebreo como idioma destacado, con metricas de calibracion muy buenas sobre un conjunto de test sintetico. El repo del adaptador ocupa 0,3 GB y se publico el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre capas de atencion y MLP del modelo de lenguaje de `google/gemma-4-12B-it` |
| Parametros totales | No disponible (el adaptador LoRA se describe por rango y alpha; el modelo base tiene 12B segun su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | 20 declarados en metadatos: en, he, de, fr, es, it, tr, pt, nl, ar, ru, uk, pl, cs, hu, ja, zh, ko, hi; el dataset de entrenamiento cubre 50 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe modelo fusionado en `kantesti/insight-decision-12b` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alpha 32 sobre las capas de atencion y MLP del modelo de lenguaje de Gemma 4 12B instruct. El entrenamiento se realizo durante 1 epoca con tasa de aprendizaje 0,0001 y tamano de batch efectivo 16, sobre el dataset `kantesti/insight-decision-50k` (45.675 preguntas de entrenamiento en 50 idiomas, con hebreo como idioma destacado). La funcion de perdida es entropia cruzada binaria calculada sobre la diferencia entre los logits de los tokens "Yes" y "No" en la posicion de respuesta.

Tras el entrenamiento se aplica escalado de Platt sobre el split de validacion para obtener una probabilidad calibrada, cuyos coeficientes `a` y `b` se almacenan en `calibration.json`. El entrenamiento completo se ejecuto en una unica instancia de Google Colab G4 (NVIDIA RTX PRO 6000 Blackwell Server Edition) en aproximadamente 135 minutos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion binaria calibrada de preguntas de si/no sobre informes de analisis de sangre, devolviendo una probabilidad de "si" en un unico pase forward.
- Respuesta a preguntas de distintos tipos: valores altos (`high`), valores medidos (`measured`), valores bajos (`low`), cualquier valor anormal (`any_abnormal`), todos normales (`all_normal`), valores urgentes del dia (`urgent_today`), anemia, diabetes, plaquetas bajas, tiroides, higado, rinon, inflamacion, LDL alto, potasio peligroso, deficit de vitamina D e hierro bajo.
- Capacidad multilingue: el modelo responde preguntas formuladas en el idioma del informe, con evaluacion en mas de 50 idiomas en el conjunto de test.
- No se documentan capacidades de generacion de texto libre, razonamiento multi-paso, tool calling, function calling, agentes, vision, audio ni modo de pensamiento. El pipeline declarado es `text-classification`.

## Casos de uso

- Triaje de valores urgentes en informes de laboratorio: el modelo puede responder a la pregunta "contiene este informe algun valor que requiera atencion medica hoy?" y devolver una probabilidad calibrada que permite priorizar la revision por parte de un profesional, gracias a la combinacion de alta sensibilidad (recall 0,960 en valores urgentes) y ausencia de falsas alarmas en el conjunto de test (0,000).
- Deteccion de anemia y diabetes a partir de hemogramas y perfiles metabolicos: el modelo responde preguntas especificas (`anemia`, `diabetes`) con precision declarada de 1,000 y AUROC de 1,000 en el test sintetico, lo que lo hace adecuado como primer filtro en pipelines de cribado.
- Clasificacion de paneles hepaticos, renales y tiroideos: con preguntas del tipo `liver`, `kidney`, `thyroid`, el modelo permite etiquetar informes en lote para enrutarlos a revisiones especializadas.
- Normalizacion multilingue de informes: al soportar mas de 50 idiomas en el conjunto de test y formular la pregunta en el idioma del informe, el adaptador puede emplearse en plataformas que reciben informes de laboratorio en distintos paises sin necesidad de traducir previamente.
- Integracion en sistemas de historia clinica electronica: dado que devuelve una probabilidad calibrada y no texto libre, es facil de integrar como componente de decision en un pipeline existente, con umbral ajustable segun el coste relativo de falsos positivos y falsos negativos.
- Auditoria y control de calidad de informes: el modelo puede utilizarse para verificar de forma automatica si un informe cumple criterios predefinidos (por ejemplo, si todos los valores estan en rango) antes de su publicacion o envio al paciente.
- Investigacion sobre calibracion en modelos medicos: el adaptador y su `calibration.json` sirven como referencia reproducible para estudiar escalado de Platt y calibracion de clasificadores binarios basados en LLM.

## Benchmarks y rendimiento

Resultados en el conjunto de test de `kantesti/insight-decision-50k` (2.155 preguntas sobre informes no vistos en entrenamiento):

| Metrica | Modelo base sin entrenar | Este modelo |
|---|---|---|
| AUROC | 0,962 | 1,000 |
| Accuracy (umbral 0,5) | 0,931 | 0,998 |
| Brier score (menor es mejor) | 0,068 | 0,002 |
| ECE, error de calibracion (menor es mejor) | 0,068 | 0,003 |
| Recall de valores urgentes del dia | 0,973 | 0,960 |
| Falsas alarmas urgentes | 0,568 | 0,000 |

En hebreo (270 preguntas de test): accuracy 0,941 en el base frente a 0,996 en este modelo; AUROC 0,977 frente a 1,000.

Resultados por tipo de pregunta (test):

| Tipo de pregunta | n | Accuracy | AUROC |
|---|---|---|---|
| `high` | 362 | 1,000 | 1,000 |
| `measured` | 328 | 1,000 | 1,000 |
| `urgent_today` | 302 | 0,990 | 1,000 |
| `low` | 231 | 1,000 | 1,000 |
| `any_abnormal` | 211 | 1,000 | 1,000 |
| `all_normal` | 153 | 1,000 | 1,000 |
| `anemia` | 94 | 1,000 | 1,000 |
| `diabetes` | 84 | 1,000 | 1,000 |
| `plt_low` | 61 | 1,000 | 1,000 |
| `thyroid` | 56 | 0,982 | 1,000 |
| `liver` | 50 | 1,000 | 1,000 |
| `kidney` | 45 | 1,000 | 1,000 |
| `inflam` | 40 | 1,000 | 1,000 |
| `ldl_high` | 39 | 1,000 | 1,000 |
| `k_danger` | 35 | 1,000 | 1,000 |
| `vitd_def` | 33 | 1,000 | 1,000 |
| `iron_low` | 31 | 1,000 | 1,000 |

Resultados destacados por idioma (test, seleccion):

| Idioma | n | Accuracy | AUROC |
|---|---|---|---|
| `he` | 270 | 0,996 | 1,000 |
| `en` | 155 | 1,000 | 1,000 |
| `es` | 110 | 1,000 | 1,000 |
| `nl` | 90 | 1,000 | 1,000 |
| `tr` | 90 | 1,000 | 1,000 |
| `de` | 80 | 1,000 | 1,000 |
| `it` | 70 | 0,986 | 1,000 |
| `pt` | 70 | 1,000 | 1,000 |
| `fr` | 65 | 1,000 | 1,000 |
| `pl` | 40 | 0,975 | 1,000 |
| `hu` | 35 | 0,971 | 1,000 |

El autor advierte que algunos idiomas tienen pocas preguntas de test y que sus cifras deben interpretarse como aproximadas. La model card menciona tambien una evaluacion en LabReportBench v1 (track Decision, 2026-12-21) con 500 informes en 6 idiomas y dos preguntas de si/no por informe, pero la tabla de resultados aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el adaptador sobre `google/gemma-4-12B-it` se requiere memoria suficiente para el modelo base de 12B (el adaptador en si ocupa 0,3 GB). La cuantizacion del modelo base determinara el consumo final.
- GPU recomendadas: el adaptador se entreno en una NVIDIA RTX PRO 6000 Blackwell Server Edition (runtime Google Colab G4), lo que indica que el entrenamiento cabe en una GPU de gama alta de un solo nodo. Para inferencia se espera un requisito similar al del modelo base de 12B.
- Cabe en GPU de consumo: no disponible de forma explicita; depende de la cuantizacion aplicada al modelo base.
- Opciones de despliegue: PEFT (carga directa del adaptador), modelo fusionado `kantesti/insight-decision-12b`, y el helper `kantesti_decision.py` incluido en el repositorio (`load`, `p_yes`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo realiza un unico pase forward por pregunta, lo que reduce el coste frente a esquemas generativos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de la misma categoria. La model card unicamente compara este adaptador con el modelo base `google/gemma-4-12B-it` sin entrenar (ver tabla de benchmarks). No hay datos sobre alternativas como clasificadores medicos especializados u otros adaptadores LoRA para informes de laboratorio.

## Limitaciones y advertencias

- Los datos de entrenamiento y test son sinteticos y las etiquetas se generan mediante reglas, por lo que las metricas miden la capacidad del modelo de leer informes con esa distribucion, no su precision clinica real.
- El propio autor advierte que los resultados no deben interpretarse como exactitud clinica.
- El recall de valores urgentes del dia baja ligeramente respecto al modelo base (0,960 frente a 0,973), aunque las falsas alarmas se reducen a 0,000.
- Algunos idiomas del conjunto de test tienen muy pocas preguntas (por ejemplo, 10 en `hi`, `mk` y `ka`), por lo que sus cifras son poco fiables.
- El modelo esta disenado exclusivamente para preguntas de si/no sobre informes de laboratorio; no se documentan capacidades generativas, de razonamiento multi-paso ni de tool calling.
- No se documentan sesgos conocidos ni restricciones de uso comercial mas alla de la licencia Apache 2.0.
- La calibracion depende de los coeficientes de `calibration.json`; si se usa el adaptador sin aplicar el escalado de Platt, las probabilidades no estaran calibradas.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones soportadas ni requisitos de hardware detallados.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/kantesti/insight-decision-12b-lora
- Modelo fusionado: https://huggingface.co/kantesti/insight-decision-12b
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-decision-50k
- Dataset de benchmark: https://huggingface.co/datasets/kantesti/LabReportBench
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25507108
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
