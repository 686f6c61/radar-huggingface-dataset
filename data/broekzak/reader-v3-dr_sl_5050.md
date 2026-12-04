# broekzak/reader-v3-DR_SL_5050

## Resumen

reader-v3-DR_SL_5050 es un ajuste fino (finetune) de prueba de concepto sobre reader-v3, el modelo de deteccion de tinta del Vesuvius Challenge, cuyo objetivo es leer texto en los rollos de papiro carbonizados de Herculano sin desenrollarlos fisicamente. El autor, broekzak, introduce una innovacion concreta: el *depth-reversed finetuning* (afinado con profundidad invertida), que aprovecha el reverso de cada lamina de papiro como ejemplo negativo gratuito durante el entrenamiento.

La idea parte de una observacion fisica: la tinta se deposita en una sola cara de la hoja. Si se toma un volumen de superficie con las capas en orden inverso y girado 90 grados, se obtiene la misma hoja vista desde el otro lado, donde no hay nada que leer. Cada pixel de ese reverso esta etiquetado como "sin tinta". El modelo entrena con lotes de 8 parches: 4 parches normales y los reversos de esos mismos 4 parches, de modo que aprende a no alucinar tinta donde no la hay.

Se trata de un modelo de vision 3D aplicado a tomografia computarizada (CT) de papiros, no de un modelo de lenguaje. El repositorio ocupa 0,1 GB y contiene un checkpoint en formato `.pth` compatible con el pipeline de inferencia de reader-v3. Es relevante porque aborda uno de los problemas practicos mas serios de la lectura virtual: los falsos positivos, es decir, la tinta fantasma que aparece en las lecturas invertidas y que degrada la fiabilidad de las reconstrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de reader-v3; modelo de vision 3D sobre volumenes CT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 17 capas a ~9 um, parches de 384 px |
| Tipos de cuantizacion | no disponible (checkpoint fp16 en entrenamiento) |
| Idiomas soportados | no disponible (no procesa texto como tal; detecta tinta en papiros griegos/latinos) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint con claves `model`, `config`, `step`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de reader-v3, el detector de tinta del Vesuvius Challenge desarrollado por Domenico Russo, y no se documenta en esta ficha su estructura interna (capas, atencion, etc.) porque la informacion proporcionada no la detalla. La entrada es un volumen de 17 capas de tomografia a una resolucion de aproximadamente 9 micrometros, en parches de 384 pixeles. El checkpoint conserva el formato de reader-v3 (claves `model`, `config`, `step`), por lo que es intercambiable con el modelo base en cualquier pipeline que lo acepte.

El entrenamiento parte de reader-v3 en la revision `39f626e595304c35c6ef574ffc0b6cc1e0ed44cb`, sobre su propio conjunto de datos y configuracion. Se realizan 1000 pasos con tamano de lote 8 (un parche por rollo), tasa de aprendizaje 0,0015 (la mitad de la de reader-v3), semilla 2023 y precision fp16. Se usa el entrenador `vesuvius.ink_detection` de villa, con la unica adicion de las muestras de reverso. La innovacion tecnica es precisamente esa: el *depth-reversed finetuning*, que duplica efectivamente el conjunto de negativos sin coste de etiquetado y penaliza la deteccion de tinta en caras que fisicamente no pueden tenerla.

## Capacidades

- Deteccion de tinta en volumenes de tomografia computarizada de papiros carbonizados (segmentacion voxel a voxel).
- Lectura de capas de superficie de papiro con orden de profundidad normal (lectura directa).
- Supresion de falsos positivos en lecturas invertidas: el reverso de una hoja se clasifica casi como vacio.
- Reduccion de ruido tipo "speckle" en la lectura directa, a costa de perder trazos tenues.
- Integracion directa con el pipeline de inferencia de reader-v3 (`vesuvius.ink_detection.inference.infer`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente visual/volumetrico.
- Capacidades multilingues: no aplica en el sentido habitual; el texto detectado pertenece a los papiros de Herculano (griego y latin).

## Casos de uso

- Lectura virtual de papiros de Herculano: el modelo segmenta la tinta sobre las capas de superficie reconstruidas a partir de CT, permitiendo recuperar texto sin desenrollar el rollo, que se destruiria fisicamente.
- Validacion cruzada de lecturas: al comparar la lectura directa con la invertida, un reverso casi vacio (0,00-0,42 % de pixeles con probabilidad >= 0,5 en los segmentos evaluados) confirma que la tinta detectada en la cara frontal es real y no un artefacto.
- Filtrado de falsos positivos en pipelines de investigacion: equipos que ya usan reader-v3 pueden sustituir el checkpoint por este para reducir la tinta fantasma en las reconstrucciones finales.
- Curaduria de segmentos del Vesuvius Challenge: util para revisar los segmentos de los ganadores del First Letters Prize y descartar lecturas espurias antes de publicar transcripciones.
- Experimentacion academica sobre regularizacion con negativos fisicos: sirve como referencia reproducible (semilla, pasos y configuracion documentados) para estudiar el efecto del *depth-reversed finetuning* en modelos de vision 3D.
- Preprocesado para pipelines de OCR de papiros: una mascara de tinta mas conservadora y con menos ruido facilita las etapas posteriores de binarizacion y reconocimiento de caracteres.

## Benchmarks y rendimiento

Los unicos datos publicados son la proporcion de papiro con probabilidad de tinta >= 0,5 en los segmentos de los ganadores del First Letters Prize de 2026, con lectura hacia delante / hacia atras. La lectura inversa deberia ser vacia.

| Segmento | reader-v3 (%) | reader-v3-DR_SL_5050 (%) |
|---|---|---|
| PHerc0211, lineas 1-3 | 11,53 / 7,25 | 9,62 / 0,38 |
| PHerc0211, linea 2 | 12,13 / 7,62 | 10,61 / 0,42 |
| PHerc0306B | 4,13 / 2,16 | 2,32 / 0,13 |
| PHerc0343 | 11,56 / 1,51 | 6,90 / 0,01 |
| PHerc0846A | 8,68 / 3,05 | 0,59 / 0,00 |
| PHerc0846B | 9,60 / 1,34 | 2,91 / 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni una evaluacion cuantitativa contra etiquetas de tinta. El autor advierte que se trata de una sola semilla y 1000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint pesa 0,1 GB, pero el consumo real depende de la arquitectura de reader-v3 y del tamano de los volumenes de entrada (17 capas, parches de 384 px).
- GPU recomendadas: no disponible. Al ser un modelo de vision 3D sobre volumenes, se espera que requiera GPU con memoria suficiente para el volumen de entrada; no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento se hizo en fp16, lo que sugiere que la inferencia cabe en GPUs con soporte fp16, pero no se especifica cual.
- Opciones de despliegue: el propio pipeline de reader-v3, concretamente `vesuvius.ink_detection.inference.infer` del proyecto villa. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-v3-DR_SL_5050 | no disponible | 17 capas, parches 384 px | Reverso casi vacio (0,00-0,42 %); lectura directa mas conservadora | MIT | Hugging Face |
| reader-v3 (base) | no disponible | 17 capas, parches 384 px | Reverso con 1,34-7,62 % de tinta fantasma | no disponible en la informacion | Hugging Face |
| Otros modelos del Vesuvius Challenge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros detectores de tinta comparables con datos verificables.

## Limitaciones y advertencias

- Es un proof-of-concept: una sola semilla, 1000 pasos y sin evaluacion cuantitativa contra etiquetas de tinta.
- La lectura directa se vuelve mas conservadora: desaparece el speckle, pero tambien pueden perderse trazos tenues, lo que reduce la sensibilidad.
- El entrenamiento se hizo sobre el conjunto y la configuracion de reader-v3; no se ha validado su generalizacion a otros rollos o condiciones de escaneo distintas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en esos contextos es inadecuado.
- Riesgo de alucinacion en el sentido de tinta fantasma: aunque se reduce drasticamente, no se elimina por completo (hasta 0,42 % en el peor segmento evaluado).
- Sesgos: no documentados; al entrenar con los segmentos del First Letters Prize, puede estar sesgado hacia las caracteristicas de esos papiros concretos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene citar los creditos de reader-v3, Domenico Russo y el Vesuvius Challenge.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/broekzak/reader-v3-DR_SL_5050
- Modelo base reader-v3: https://huggingface.co/domenicor046/reader-v3
- Vesuvius Challenge: https://scrollprize.org
