# braindecode/simpleb2t-replicated-ern

## Resumen

SimpleB2T (Replicated on ERP-CORE ERN) es un checkpoint supervisado de replicacion del modelo `SimpleB2T` de Braindecode, entrenado con el framework NeuralBench sobre el conjunto de datos EEG ERP-CORE ERN (Kappenman2021ErpErn) para la tarea `ern`. Lo desarrolla el equipo de Braindecode y se publica como material reproducible de investigacion, no como un modelo de proposito general: su objetivo es fijar una linea base (baseline) estandarizada para tareas de decodificacion de senales cerebrales (EEG) dentro del benchmark NeuralBench.

El modelo se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados) con una ventana de 1,0 segundo a 50 Hz y una division cross-subject (val=0,2, test=0,2). Cuenta con 35.136.003 parametros totales y se distribuye como un checkpoint de PyTorch Lightning (`best.ckpt`, 140,58 MB) junto con la configuracion completa de NeuralBench/exca. Su relevancia radica en que documenta explicitamente las metricas obtenidas, el protocolo de preprocesado y las limitaciones del setup, ademas de servir de referencia para comparar modelos de brain-to-text y clasificacion EEG bajo condiciones controladas.

Conviene senalar que el modelo no es un modelo de lenguaje ni un asistente conversacional: no genera texto libre ni procesa instrucciones. Es un clasificador de senales EEG que produce predicciones sobre la tarea ERN (event-related negativity) y se evalua con metricas de clasificacion (exactitud, F1, AUROC, AUPRC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimpleB2T (modelo de decodificacion EEG supervisado; detalles internos no disponibles en la model card) |
| Parametros totales | 35.136.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 1,0 s a 50 Hz |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 140,58 MB) |

## Arquitectura y entrenamiento

SimpleB2T es un modelo supervisado de decodificacion EEG implementado en Braindecode (PR `braindecode/braindecode#2157`). La model card no detalla la arquitectura interna (capas, atencion, convoluciones o mecanismo de fusion), por lo que no se puede describir con precision mas alla de que es un modelo de 35.136.003 parametros entrenado desde cero para una tarea de clasificacion sobre senales EEG.

El entrenamiento se realizo con NeuralBench sobre el dataset ERP-CORE ERN (Kappenman2021ErpErn), tarea `ern`, con una ventana de 1,0 s a 50 Hz y division cross-subject por sujeto (`SklearnSplit`, val=0,2, test=0,2). La optimizacion se ejecuto hasta 50 epocas con early stopping con paciencia 15 sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 34, la mejor de una ejecucion de tres semillas (33, 34, 35) en `wave2b-fix4/simpleb2t_ern`. No se cargaron pesos preentrenados de ningun modelo upstream.

## Capacidades

- Clasificacion de senales EEG para la tarea ERN (event-related negativity) sobre ventanas de 1,0 s a 50 Hz.
- Prediccion binaria/multiclase con metricas de exactitud, exactitud balanceada, F1 macro/micro, AUROC y AUPRC.
- Evaluacion cross-subject estandarizada dentro del benchmark NeuralBench.
- Reproducibilidad completa: se incluyen configuracion (`config.yaml`) y commits exactos de NeuralBench/NeuralTrain y Braindecode.
- No soporta generacion de texto, tool calling, function calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingues: no aplica (no es un modelo de lenguaje).

## Casos de uso

- Linea base reproducible en investigacion EEG: usar este checkpoint como referencia fija para comparar nuevos modelos de decodificacion EEG bajo el mismo protocolo NeuralBench (ventana 1,0 s, 50 Hz, split cross-subject).
- Validacion de pipelines de preprocesado: servir como punto de control para verificar que un pipeline de preprocesado de EEG reproduce las metricas publicadas (por ejemplo, `test/bal_acc` de 0,5464 en la semilla 34).
- Estudio de variabilidad entre semillas: la model card reporta media y desviacion tipica de tres semillas (por ejemplo, `test/acc` 0,7008 ± 0,3002), lo que permite analizar la estabilidad del entrenamiento de modelos EEG desde cero.
- Docencia y formacion: ejemplo practico de entrenamiento supervisado de modelos EEG con PyTorch Lightning y Braindecode, con configuracion y commits trazables.
- Auditoria de protocolos de evaluacion: util para discutir por que los modelos entrenados desde cero sin pesos liberados rinden cerca del azar en algunos setups y como el split cross-subject afecta a las metricas.
- Integracion en benchmarks internos: incluir el checkpoint en un banco de pruebas de modelos NeuralBench para tareas ERN junto a otros checkpoints del mismo repositorio.

## Benchmarks y rendimiento

| Metrica | Semilla subida (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3543 | 0,7008 ± 0,3002 (n=3) |
| `test/bal_acc` | 0,5464 | 0,5230 ± 0,0213 (n=3) |
| `test/f1_score_macro` | 0,3350 | 0,4451 ± 0,0958 (n=3) |
| `test/f1_score_micro` | 0,3543 | 0,7008 ± 0,3002 (n=3) |
| `test/auroc` | 0,5881 | 0,5894 ± 0,0160 (n=3) |
| `test/auprc` | 0,5267 | 0,5346 ± 0,0075 (n=3) |
| `test/loss` | 0,8075 | 0,9064 ± 0,0858 (n=3) |
| `val/bal_acc` | 0,5860 | 0,5340 ± 0,0458 (n=3) |

La model card menciona resultados del paper "Removing Timing Shortcuts in Brain-to-Text Decoding" (arXiv 2609.40359) para LibriBrain100 con rescorado LM Qwen3-8B-Base (k=1 y k=5), pero los valores no aparecen en la informacion proporcionada, por lo que no se reproducen aqui. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,1 M de parametros, el checkpoint ocupa unos 140,58 MB en disco y la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: carga directa del checkpoint de PyTorch Lightning con Braindecode/NeuralBench; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo EEG).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimpleB2T (Replicated on ERP-CORE ERN) | 35.136.003 | 1,0 s a 50 Hz | MIT | Hugging Face (`braindecode/simpleb2t-replicated-ern`) |
| Otros checkpoints NeuralBench de Braindecode | no disponible | no disponible | MIT (segun repositorio) | Hugging Face (organizacion `braindecode`) |
| SimpleB2T original (`braindecode/braindecode#2157`) | no disponible | no disponible | MIT | Repositorio Braindecode |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la model card solo referencia el propio SimpleB2T y el protocolo NeuralBench.

## Limitaciones y advertencias

- Rendimiento bajo en la semilla subida: `test/acc` de 0,3543 y `test/auroc` de 0,5881, con una media de exactitud de 0,7008 ± 0,3002 en tres semillas; la varianza es muy alta y el modelo puede quedar cerca del azar en algunos casos.
- Entrenado desde cero sin pesos preentrenados: la propia model card advierte de que los modelos de fundacion entrenados desde cero sin pesos liberados suelen rendir cerca del azar.
- No comparable con configuraciones within-subject o subject-dependent: los resultados de NeuralBench usan preprocesado estandarizado y splits cross-subject, por lo que no deben compararse directamente con resultados de papers con otros protocolos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen riesgos de falsos positivos/negativos en la clasificacion EEG.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no obstante, el modelo es un artefacto de investigacion sin garantias.
- Caveat para produccion: es un checkpoint de replicacion, no un modelo validado para uso clinico ni para despliegue en produccion sanitaria.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/simpleb2t-replicated-ern
- Paper: Removing Timing Shortcuts in Brain-to-Text Decoding (arXiv 2609.40359), DOI 10.48550/arXiv.2609.40359
- PR de Braindecode: `braindecode/braindecode#2157` (SimpleB2T)
- Commit de Braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de NeuralBench/NeuralTrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Repositorio Braindecode: https://github.com/braindecode/braindecode
