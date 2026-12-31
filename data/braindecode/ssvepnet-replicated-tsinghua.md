# braindecode/ssvepnet-replicated-tsinghua

## Resumen
SSVEPNet es una red neuronal supervisada para reconocimiento de potenciales evocados visualmente en estado estacionario (SSVEP), entrenada sobre el conjunto de datos Tsinghua de 40 clases (Wang2017Benchmark) dentro del marco NeuralBench. Esta ficha corresponde a una réplica concreta del modelo SSVEPNet publicada por el proyecto braindecode, no a un modelo de lenguaje generativo: se trata de un clasificador de senales EEG.

El modelo ha sido entrenado desde cero, sin pesos preentrenados, con hasta 50 epocas y early stopping por paciencia 15 sobre la metrica val/bal_acc. El checkpoint subido corresponde a la semilla 35, la mejor de una ejecucion de tres semillas (33, 34 y 35). Cuenta con aproximadamente 105 millones de parametros y una evaluacion estandarizada en un split cross-subject (validacion y test del 20 % cada uno).

Su relevancia actual radica en que fija una linea base reproducible y auditable para la clasificacion SSVEP multiclase, con configuracion de preprocesado declarada y metricas publicadas junto al repositorio. Es un recurso util para investigacion en interfaces cerebro-ordenador (BCI) y para comparar variantes de arquitectura bajo un protocolo comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSVEPNet: red CNN-LSTM con normalizacion espectral y label smoothing, segun la referencia del articulo Pan et al. (2022) |
| Parametros totales | 105.181.643 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; ventana de entrada de 4,0 s con inicio en 0,5 s, muestreo de 120,0 Hz, 40 clases |
| Tipos de cuantizacion | no disponible (el artefacto publicado es un checkpoint PyTorch Lightning, no se distribuyen pesos cuantizados) |
| Idiomas soportados | no disponibles (el modelo no procesa texto natural) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch Lightning (`best.ckpt`, 420,74 MB, SHA256 d6b782d26846a10c1593b061153ebf8707436aca1b0e76c149989c4f56161a1d) |

## Arquitectura y entrenamiento
La arquitectura sigue la propuesta SSVEPNet descrita en "An efficient CNN-LSTM network with spectral normalization and label smoothing technologies for SSVEP frequency recognition" (Journal of Neural Engineering 19(5), 056016, 2022): un bloque convolucional que extrae caracteristicas espectrales y temporales de las senales EEG, seguido de una etapa recurrente LSTM, con normalizacion espectral en las capas y label smoothing como regularizacion de las etiquetas. El modelo se entrenó desde cero (inicializacion aleatoria) y el MD no indica el numero exacto de tokens o ejemplos de entrenamiento ni la composicion completa del dataset.

El entrenamiento se realizo con NeuralBench sobre Tsinghua 40-class SSVEP (Wang2017Benchmark) empleando un split cross-subject con `SklearnSplit` por `subject` (val=0,2, test=0,2), muestreo de 120 Hz y una ventana de 4,0 s que comienza en 0,5 s. La optimizacion llego hasta 50 epocas con parada temprana de paciencia 15 sobre `val/bal_acc`. El checkpoint publicado corresponde a la semilla 35, seleccionada como mejor entre las semillas 33, 34 y 35. Como innovacion destacable dentro de esta ficha, la normalizacion espectral y el label smoothing son los dos componentes que el articulo original senalaba para mejorar la generalizacion en una tarea de senal ruidosa como SSVEP.

## Capacidades
- Clasificacion de senales EEG SSVEP en 40 clases de frecuencia correspondientes al benchmark Tsinghua (Wang2017Benchmark).
- Extraccion de caracteristicas espectrales y temporales mediante bloques CNN y modelado de dependencias temporales con LSTM.
- Entrenamiento y evaluacion reproducibles mediante configuracion de NeuralBench (`config.yaml`) y commits fijados de `neuralbench`, `neuraltrain` y `braindecode`.
- Evaluacion cross-subject estandarizada con metricas acc, bal_acc, F1 macro y micro, AUROC y AUPRC.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso
- Investigacion en interfaces cerebro-ordenador: usar el checkpoint como linea base reproducible para comparar nuevas arquitecturas SSVEP bajo el mismo protocolo de preprocesado y split cross-subject.
- Validacion de protocolos experimentales: emplear la configuracion publicada (`sfreq=120.0`, ventana de 4 s, split por `subject`) para verificar que un pipeline EEG reproduce las metricas reportadas antes de escalar a nuevos datos.
- Benchmarking interno de modelos BCI: integrar la evaluacion NeuralBench en una bateria de experimentos para medir si una variante mejora la acc balanceada (0,9732 para la semilla 35, 0,9702 ± 0,0052 en 3 semillas).
- Sistemas prototipo de seleccion por frecuencia: clasificar entre 40 comandos o destinos codificados en frecuencia a partir de registros EEG de 4 segundos en entornos de laboratorio.
- Docencia y replicacion cientifica: servir de ejemplo completo y auditable de un pipeline supervisado de deep learning sobre senales biologicas, con artefactos, hashes y commits declarados.
- Auditoria de reproducibilidad: comprobar la trazabilidad de resultados mediante el SHA256 del checkpoint y los commits de las librerias, algo util en proyectos con requisitos de reproducibilidad.

## Benchmarks y rendimiento

| Metrica | Semilla subida (35) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| test/acc | 0,9732 | 0,9702 ± 0,0052 |
| test/bal_acc | 0,9732 | 0,9702 ± 0,0052 |
| test/f1_score_macro | 0,9732 | 0,9702 ± 0,0052 |
| test/f1_score_micro | 0,9732 | 0,9702 ± 0,0052 |
| test/auroc | 0,9990 | 0,9991 ± 0,0001 |
| test/auprc | 0,9931 | 0,9925 ± 0,0007 |
| test/loss | 0,9043 | 0,9041 ± 0,0032 |
| val/bal_acc | 0,8107 | 0,8198 ± 0,0079 |

La model card cita ademas resultados del articulo original para 4-class SSVEP (Wang et al. / Dial), 12JFPM (Nakanishi2015, 12 clases) y Tsinghua Benchmark (40 clases, reproduccion externa en PMC12515880), pero los valores numericos de esas referencias no aparecen incluidos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint ocupa 420,74 MB en disco y el modelo tiene 105.181.643 parametros; tanto el peso en memoria como el pico de activaciones dependeran de la implementacion y del tamano de batch.
- El entrenamiento de referencia se ejecuto en un entorno etiquetado como `wave2-cpu` en el repositorio de origen, lo que sugiere viabilidad en CPU, aunque no se detalla el tiempo por epoca.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Encaje en GPU consumer: no confirmado numericamente; por tamano del checkpoint es plausible en GPUs consumer con suficiente memoria, pero no hay medicion publicada en la informacion disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El formato natural es carga del checkpoint PyTorch Lightning junto con `config.yaml` y el codigo de `braindecode`/`neuralbench`.
- Latencia y throughput: no disponibles. La evaluacion usa ventanas de 4,0 s a 120 Hz, por lo que la latencia de adquisicion es inherente a la tarea; no se reporta tiempo de inferencia por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SSVEPNet (esta replica, Tsinghua 40-class) | 105.181.643 | Ventana de 4,0 s a 120 Hz, 40 clases | test/bal_acc 0,9732 (semilla 35); 0,9702 ± 0,0052 (3 semillas) | MIT | Checkpoint en Hugging Face (0,4 GB) |
| SSVEPNet original (Pan et al., 2022) | no disponible | No disponible (resultados por protocolo del articulo) | Valores numericos no disponibles en la informacion proporcionada | no disponible | Articulo en J. Neural Eng. (DOI 10.1088/1741-2552/ac8dc5) |
| SSVEP replications en NeuralBench (misma familia) | no disponible | Mismo protocolo NeuralBench | No disponible | MIT en la familia braindecode | Repositorios de braindecode/neuralbench |

No se dispone de resultados numericos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es un clasificador especializado en SSVEP; no es un modelo de lenguaje ni admite prompts en texto natural ni etiquetas think.
- La model card advierte explicitamente de que NeuralBench evalua con preprocesado estandarizado y splits cross-subject (o definidos por el estudio), por lo que sus resultados no son directamente comparables con experimentos within-subject o subject-dependent publicados en articulos.
- La diferencia entre validacion (val/bal_acc 0,8107) y test (test/acc 0,9732) sugiere una variabilidad relevante entre split/subject; conviene no extrapolar el mejor resultado como rendimiento tipico.
- Riesgo de sobreajuste a las condiciones de adquisicion del dataset Tsinghua (120 Hz, ventana de 4 s); no hay datos sobre robustez frente a otros sistemas de adquisicion, ruido o sujetos nuevos.
- Sesgos conocidos: no disponibles. No se documenta analisis de sesgo por sujeto, edad o condiciones de registro.
- Riesgo de alucinacion: no aplica al tipo de modelo, pero si existe riesgo de falsos positivos en la clasificacion de comandos SSVEP sin calibracion.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre datos EEG (informacion sensible) recae en el usuario; no se documentan restricciones especificas de uso comercial en la informacion disponible.
- No se publican resultados numericos de los benchmarks de comparacion del articulo, lo que limita la comparacion directa con la literatura original.
- Artefacto recien publicado (0 descargas, 0 likes) y sin validacion independiente en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/braindecode/ssvepnet-replicated-tsinghua
- Articulo de referencia SSVEPNet: https://doi.org/10.1088/1741-2552/ac8dc5
- Reproduccion externa citada (PMC12515880): https://pmc.ncbi.nlm.nih.gov/articles/PMC12515880/
- Codigo de la arquitectura: repositorio braindecode (`braindecode/braindecode#2027`), commit 7b062b84f0b71730967f36e7dde620da3a297d75
- Infraestructura NeuralBench / `neuraltrain`: commit a70d83f546228b706e474f8d3342e82c2894f63e
