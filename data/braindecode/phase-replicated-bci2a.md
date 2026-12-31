# braindecode/phase-replicated-bci2a

## Resumen

PHASE (Phase-Replicated on BCI2a) es un checkpoint supervisado del modelo PHASE, desarrollado en el marco del proyecto Braindecode y evaluado con el pipeline NeuralBench. Se trata de un modelo de aprendizaje profundo aplicado a senales EEG para la tarea de imaginería motora del conjunto BCI Competition IV-2a. El objetivo es clasificar patrones de actividad cerebral registrados mediante electroencefalografia en cuatro clases motoras.

El checkpoint se ha entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre una particion cross-subject, con ventanas de 3,0 s a 200 Hz y un total de 109,7 millones de parametros. Su relevancia radica en que sirve como referencia reproducible de un experimento controlado dentro de NeuralBench, con configuracion, semillas y metricas publicadas de forma transparente.

Los resultados obtenidos estan proximos al azar (exactitud de 0,2839 frente a 0,25 esperado en cuatro clases), lo que el propio autor documenta como consecuencia esperable al entrenar una arquitectura de tipo foundation model desde cero en un conjunto de datos pequeno. Es un artefacto util para validar pipelines y comparar protocolos, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHASE (modelo de senales EEG, detalle exacto no disponible) |
| Parametros totales | 109.708.420 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de entrada de 3,0 s a 200 Hz, inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico, senal EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 438,90 MB) |

## Arquitectura y entrenamiento

El modelo se corresponde con la implementacion PHASE del repositorio Braindecode (issue/PR numerado como #2117). La informacion disponible no detalla la arquitectura interna mas alla de su denominacion y su naturaleza de modelo fundacional de senales fisiológicas; la contribucion asociada es un paper sobre un modelo fundacional jerarquico guiado por fisiologia para iEEG (arXiv 2609.36087). El checkpoint aqui publicado tiene 109.708.420 parametros totales.

El entrenamiento se realizo desde cero, sin cargar pesos preentrenados, durante un maximo de 12 epocas con early stopping de paciencia 4 sobre la metrica de validacion `val/bal_acc`. La particion es cross-subject mediante SklearnSplit agrupada por sujeto, con 0,2 de validacion y 0,2 de test. El proceso senala que no se aplico RLHF ni tecnicas de alineacion, al no tratarse de un modelo generativo de lenguaje. La optimizacion se ejecuto en un entorno NeuralBench/neuraltrain con un commit concreto (`a70d83f5...`) y Braindecode en el commit `7b062b84...`. Se publica el mejor checkpoint de una ejecucion de 3 semillas (33, 34, 35), concretamente la semilla 34.

## Capacidades

- Clasificacion de imaginería motora en cuatro clases a partir de senales EEG multicanal (tarea BCI Competition IV-2a).
- Procesamiento de ventanas de senal de 3,0 s muestreadas a 200 Hz, con inicio en 2,5 s.
- Evaluacion reproducible bajo el protocolo NeuralBench con particiones cross-subject.
- Inferencia con metricas de clasificacion: accuracy, balanced accuracy, F1 macro y micro, AUROC, AUPRC y loss.
- No dispone de capacidades generativas de texto, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue por naturaleza: opera sobre senales numericas, no sobre lenguaje.

## Casos de uso

- Validacion de pipelines de decodificacion BCI: sirve para comprobar que un flujo de preprocesado EEG (filtrado, segmentacion en ventanas de 3,0 s a 200 Hz) y entrenamiento en Braindecode genera resultados consistentes con las metricas publicadas.
- Reproduccion de experimentos de investigacion: el checkpoint incluye configuracion completa (`config.yaml`) y commits de referencia, lo que permite auditar y replicar el experimento semilla a semilla.
- Linea base en estudios comparativos de modelos EEG: al estar entrenado desde cero y con resultados proximos al azar, actua como referencia contra la que medir mejoras de modelos preentrenados o tecnicas de adaptacion.
- Prueba de infraestructura de entrenamiento en hardware especializado: el experimento se ejecuto en un entorno `wave2-hpu-fastback6`, lo que permite emplearlo para validar entornos con aceleradores HPU.
- Docencia y formacion en decodificacion neuronal: su tamano moderado (438,9 MB) y su licencia MIT facilitan su uso en practicas universitarias de BCI.
- Desarrollo de evaluaciones estandarizadas: sirve para probar nuevas metricas o protocolos de particion dentro de NeuralBench antes de aplicarlos a modelos de mayor escala.

## Benchmarks y rendimiento

| Metrica | Semilla publicada (34) | Media ± desv. (3 semillas) |
|---|---:|---:|
| test/acc | 0,2839 | 0,2784 ± 0,0049 |
| test/bal_acc | 0,2839 | 0,2784 ± 0,0049 |
| test/f1_score_macro | 0,2806 | 0,2776 ± 0,0034 |
| test/f1_score_micro | 0,2839 | 0,2784 ± 0,0049 |
| test/auroc | 0,5500 | 0,5497 ± 0,0025 |
| test/auprc | 0,2913 | 0,2838 ± 0,0066 |
| test/loss | 2,4987 | 1,7962 ± 0,6084 |
| val/bal_acc | 0,2986 | 0,2972 ± 0,0033 |

Las metricas del paper PHASE (Omni-iEEG HFO, Ictal y Sleep en Table 1, con sonda lineal congelada frente a fine-tuning) aparecen sin valores numericos en la model card, por lo que no se pueden reproducir aquí. Los resultados de este checkpoint no son directamente comparables con los del paper porque NeuralBench usa un preprocesado estandarizado y particiones cross-subject distintas de las particiones dependientes del sujeto del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,7 millones de parametros en FP32 el peso ronda 438,9 MB, mas el estado de activaciones de la ventana de entrada.
- GPU recomendadas: no disponible; un checkpoint de este tamano cabe con holgura en cualquier GPU consumer con 4 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090), asi como en A100, H100 o aceleradores HPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM libre.
- Opciones de despliegue: inferencia directa con PyTorch Lightning/Braindecode; no se documentan conversiones a GGUF, ONNX ni despliegue con vLLM, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PHASE (este checkpoint) | 109,7 M | Imaginería motora (EEG BCI2a) | Ventana 3,0 s @ 200 Hz | MIT | Hugging Face |
| Otros checkpoints Braindecode EEG | no disponible | Clasificacion EEG | no disponible | usualmente MIT | Repositorio Braindecode |
| PHASE-T del paper original | no disponible | iEEG (HFO, Ictal, Sleep) | no disponible | no disponible | paper arXiv 2609.36087 |

No se dispone en la informacion proporcionada de valores numericos de modelos alternativos de la misma categoria para una comparacion cuantitativa, por lo que no se indican cifras.

## Limitaciones y advertencias

- Rendimiento proximo al azar en la tarea de cuatro clases (acc 0,2839 frente a 0,25 por azar; AUROC 0,55). No debe usarse como clasificador en produccion.
- Entrenado desde cero sin pesos preentrenados, lo que, segun el propio autor, degrada sensiblemente el rendimiento en comparacion con modelos fundacionales preentrenados.
- Particion cross-subject y preprocesado estandarizado de NeuralBench: los resultados no son comparables con experimentos within-subject ni con los resultados del paper.
- Tamano de datos reducido (BCI Competition IV-2a) para una arquitectura de 109,7 millones de parametros, lo que favorece el sobreajuste y la alta varianza entre semillas (std de la loss de 0,61 entre las 3 semillas).
- Limitacion de dominio: solo valido para EEG de imaginería motora en las condiciones de muestreo y ventana especificadas; no es un modelo de proposito general ni linguistico.
- Riesgo de sesgo: al ser datos de un conjunto limitado de sujetos, cualquier conclusion sobre poblaciones distintas no esta respaldada.
- Licencia MIT: permite uso comercial y modificacion, pero el checkpoint se distribuye sin garantias y con rendimiento muy limitado.
- Advertencia de trazabilidad: los archivos dependen de commits concretos de Braindecode y neuraltrain; versiones distintas de esas librerias pueden requerir ajustes para cargar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/phase-replicated-bci2a
- Paper PHASE (arXiv 2609.36087): https://arxiv.org/abs/2609.36087
- Repositorio Braindecode (referencia a PHASE, #2117): https://github.com/braindecode/braindecode
- Referencia del dataset BCI Competition IV-2a (Tangermann2012Review): no disponible como enlace en la informacion proporcionada
- Demo o espacio interactivo: no disponible
