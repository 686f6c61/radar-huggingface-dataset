# braindecode/eeg2rep-replicated-bci2a

## Resumen

EEG2Rep (Replicated on BCI Competition IV-2a) es un checkpoint supervisado de replicación del modelo EEG2Rep, publicado por el proyecto braindecode en Hugging Face. Se trata de un modelo de electroencefalografía (EEG) orientado a decodificación de imaginación motora sobre el conjunto de datos BCI Competition IV-2a, entrenado con el framework NeuralBench.

El modelo es extremadamente pequeno: cuenta con 13 644 parametros totales y un unico archivo de pesos de 0,08 MB. Su relevancia no reside en el rendimiento absoluto, sino en que documenta de forma reproducible un protocolo de evaluacion estandarizado (division cruzada por sujeto, ventana de 3,0 s a 128 Hz) y sirve como referencia de replicacion para la linea de trabajo `braindecode/braindecode#2137`.

No es un modelo de lenguaje ni un modelo fundacional generativo: es un clasificador de senales EEG. Los datos disponibles no incluyen informacion sobre arquitectura detallada, longitud de contexto, idiomas ni formatos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de aprendizaje profundo para EEG; no se detalla en la informacion proporcionada) |
| Parametros totales | 13 644 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de EEG2Rep. Se sabe que es un modelo supervisado entrenado desde cero (inicializacion aleatoria, sin cargar pesos preentrenados de versiones anteriores) sobre tareas de imaginacion motora. El protocolo de entrenamiento contempla hasta 30 epocas con parada temprana de paciencia 10 sobre la metrica `val/bal_acc`.

Los datos de entrada se preprocesan con una frecuencia de muestreo de 128,0 Hz, una ventana que comienza en 2,5 s y una duracion de 3,0 s. La division se realiza de forma cruzada por sujeto (`SklearnSplit` por `subject`), con 20 % para validacion y 20 % para test. El checkpoint publicado corresponde a la semilla 34, elegida como mejor resultado de una ejecucion de tres semillas (33, 34 y 35) en el experimento `wave2-hpu-fastback/eeg2rep_bci2a`. No se especifican en la informacion disponible datos como numero de tokens, composicion del dataset o uso de RLHF/DPO, por lo que no disponibles.

## Capacidades

- Clasificacion de senales EEG de imaginacion motora sobre el conjunto BCI Competition IV-2a.
- Decodificacion de patrones motores a partir de ventanas de 3,0 s muestreadas a 128 Hz.
- Evaluacion estandarizada mediante metricas de clasificacion: exactitud, exactitud balanceada, F1 macro, F1 micro, AUROC, AUPRC y perdida.
- Protocolo reproducible con division cruzada por sujeto, adecuado para comparacion entre metodos.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No hay informacion sobre soporte multilingue (no aplicable a clasificacion de senales).

## Casos de uso

- Investigacion reproducible en interfaces cerebro-computador: el checkpoint permite comparar resultados bajo un protocolo estandarizado de division cruzada por sujeto, con metricas y semilla documentadas.
- Desarrollo de sistemas de neuro-rehabilitacion: clasificacion de intenciones motoras para controlar dispositivos asistenciales, siempre que el rendimiento se valide en el dominio objetivo.
- Validacion de pipelines de preprocesamiento EEG: como referencia base, el modelo permite comprobar que la cadena de filtrado, remuestreo y segmentacion produce resultados esperados.
- Educacion y formacion en decodificacion de EEG: al ser un modelo de pequeno tamano y licencia MIT, resulta adecuado para demostraciones en aulas y laboratorios con recursos limitados.
- Integracion en entornos de bajo consumo: con 13 644 parametros y un unico archivo de 0,08 MB, se puede desplegar en dispositivos edge o incluso CPU para pruebas de concepto.
- Evaluacion de frameworks: se puede utilizar para comparar el comportamiento de NeuralBench y braindecode frente a otras implementaciones de clasificadores EEG.
- Base para replicacion y auditoria: el repositorio incluye configuracion completa y commits exactos, lo que facilita auditorias y reproduccion de resultados.

## Benchmarks y rendimiento

| Metrica | Semilla 34 publicada | Media de 3 semillas (media ± desviacion) |
|---|---:|---:|
| `test/acc` | 0,4392 | 0,4036 ± 0,0442 |
| `test/bal_acc` | 0,4392 | 0,4036 ± 0,0442 |
| `test/f1_score_macro` | 0,4343 | 0,3940 ± 0,0475 |
| `test/f1_score_micro` | 0,4392 | 0,4036 ± 0,0442 |
| `test/auroc` | 0,7203 | 0,6835 ± 0,0322 |
| `test/auprc` | 0,4489 | 0,4122 ± 0,0346 |
| `test/loss` | 1,2802 | 1,3160 ± 0,0505 |
| `val/bal_acc` | 0,3924 | 0,3903 ± 0,0274 |

La model card advierte que NeuralBench evalua con preprocesamiento estandarizado y divisiones cruzadas por sujeto o predefinidas por el estudio, por lo que estos resultados no son directamente comparables con configuraciones within-subject o dependientes del sujeto del articulo original. Tambien senala que los modelos entrenados desde cero sin pesos preentrenados publicados suelen rendir cerca de la probabilidad aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: minimos (el modelo tiene 13 644 parametros y el checkpoint pesa 0,08 MB). Cabe en CPU y en practicamente cualquier GPU.
- GPU recomendadas: innecesarias para inferencia; cualquier GPU consumer sirve, aunque el modelo puede ejecutarse directamente en CPU.
- Cabe en GPU consumer: si, en cualquiera (RTX 4090, RTX 3060, etc.) y tambien en CPU.
- Opciones de despliegue: PyTorch con PyTorch Lightning (formato nativo del checkpoint `best.ckpt`); uso via braindecode y NeuralBench. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se proporcionan datos sobre modelos comparables en la informacion disponible. La model card referencia el articulo original de EEG2Rep (KDD 2024) y benchmarks sobre DREAMER, Crowdsourced y STEW, pero los resultados tabulados no aparecen en el material proporcionado. Tampoco se incluyen comparaciones con otros clasificadores EEG bajo el mismo protocolo NeuralBench.

## Limitaciones y advertencias

- El rendimiento es bajo en terminos absolutos (exactitud balanceada media de 0,4036 en tres semillas), proximo al azar en una tarea de clasificacion de cuatro clases, por lo que no es adecuado para aplicaciones clinicas o de produccion.
- La model card advierte que los modelos entrenados desde cero sin pesos preentrenados publicados suelen rendir cerca de la probabilidad aleatoria.
- Los resultados no son comparables con configuraciones within-subject o dependientes del sujeto del articulo original.
- La evaluacion emplea division cruzada por sujeto con preprocesamiento estandarizado, lo que puede limitar la generalizacion a otros conjuntos de datos, montajes de electrodos o frecuencias de muestreo.
- Los datos disponibles no especifican sesgos conocidos ni riesgos de alucinacion (conceptos no aplicables a clasificacion de senales), pero si la limitacion importante de que el modelo solo se ha evaluado en un unico conjunto de datos (BCI Competition IV-2a).
- No se ha documentado el comportamiento bajo cuantizacion ni el despliegue en entornos de produccion.
- La licencia MIT permite uso comercial y modificacion sin restricciones relevantes, siempre que se conserve el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/eeg2rep-replicated-bci2a
- Repositorio braindecode: https://github.com/braindecode/braindecode
- PR / issue de referencia: `braindecode/braindecode#2137`
- Articulo EEG2Rep: https://doi.org/10.1145/3637528.3671600
- NeuralBench / neuraltrain (referencia de framework): no disponible URL directa en la informacion proporcionada
- Conjunto de datos BCI Competition IV-2a (Tangermann2012Review): no disponible URL directa en la informacion proporcionada
