# braindecode/fast-replicated-bci2a

## Resumen

`braindecode/fast-replicated-bci2a` es un checkpoint de replicacion supervisada del modelo FAST (Functional Areas Spatio-Temporal Transformer), publicado por el proyecto BrainDecode dentro del marco de evaluacion NeuralBench. El modelo aborda una tarea de decodificacion de senales EEG de imagenes motoras (motor imagery) sobre el conjunto BCI Competition IV-2a (Tangermann2012Review), un benchmark clasico de interfaces cerebro-computador. El problema que resuelve es la clasificacion de clases a partir de ventanas de EEG de 3 segundos muestreadas a 200 Hz.

El modelo es un transformer espaciotemporal pequeno: 403.844 parametros totales, entrenado desde cero (sin pesos preentrenados) con hasta 100 epocas y parada temprana con paciencia 20 sobre `val/bal_acc`. Pertenece a la familia de modelos de referencia de NeuralBench, cuyo objetivo es estandarizar el preprocesado y los splits de evaluacion en EEG para que los resultados sean reproducibles y comparables entre arquitecturas.

Su relevancia ahora es metodologica: se publica como punto de referencia reproducible (split por sujeto cruzado, semilla 34 de una ejecucion de tres semillas) para medir el rendimiento de arquitecturas tipo transformer en BCI bajo condiciones estandarizadas. El propio autor advierte de que los modelos entrenados desde cero en estos protocolos suelen quedar cerca del azar, y los resultados obtenidos (exactitud de 0,4384, AUROC de 0,7282) se ofrecen como referencia honesta del rendimiento real del protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espaciotemporal (FAST, Functional Areas Spatio-Temporal Transformer) |
| Parametros totales | 403.844 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de entrada fija de 3,0 s a 200 Hz (inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible (se distribuye en precisión completa, checkpoint PyTorch) |
| Idiomas soportados | no disponible (señal EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 1,65 MB, SHA256 `9e11d6b12962939e633348f385d6ccb128ca8db6f533aafd0b3eb95b70040ade`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FAST descrita en el articulo "Decoding Covert Speech from EEG by Functional Areas Spatio-Temporal Transformer" (IEEE JBHI 2026), adaptada aqui a la tarea de imagenes motoras de BCI Competition IV-2a. Se trata de un transformer espaciotemporal que procesa ventanas de EEG con muestreo a 200 Hz, inicio en 2,5 s y duracion de 3,0 s. No se carga ningun peso preentrenado: el entrenamiento parte de inicializacion aleatoria.

El protocolo de NeuralBench emplea un split cruzado entre sujetos (SklearnSplit por `subject`, con 20 % para validacion y 20 % para test) y optimiza hasta 100 epocas con parada temprana de paciencia 20 sobre `val/bal_acc`. El checkpoint publicado corresponde a la semilla 34, seleccionada como mejor checkpoint de una ejecucion de tres semillas (33, 34, 35) en `wave2-cpu/fast_bci2a`. No se documentan detalles de RLHF, DPO ni composicion del dataset mas alla del propio conjunto BCI Competition IV-2a. Los commits de referencia son `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificacion de ventanas de EEG de imagenes motoras en el conjunto BCI Competition IV-2a.
- Procesamiento de senal EEG en formato ventana fija (3,0 s a 200 Hz, inicio en 2,5 s).
- Inferencia reproducible bajo el protocolo estandarizado de NeuralBench.
- Evaluacion con metricas balanceadas: exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y perdida.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un clasificador de senales, no un modelo de lenguaje.
- Capacidades multilingues no aplicables (entrada de senal, no de texto).

## Casos de uso

- Reproduccion de resultados en BCI: el checkpoint permite verificar las metricas de referencia de NeuralBench para FAST sobre BCI Competition IV-2a con una semilla concreta y un protocolo fijado.
- Comparacion de arquitecturas EEG: sirve como linea base cuantitativa (exactitud 0,4384; AUROC 0,7282) frente a otras arquitecturas evaluadas con el mismo split cruzado entre sujetos.
- Validacion de pipelines de preprocesado: al fijar muestreo a 200 Hz, inicio en 2,5 s y duracion de 3,0 s, permite comprobar que una nueva tuberia de preprocesado produce resultados consistentes.
- Investigacion en interfaces cerebro-computador: punto de partida para experimentos de decodificacion de imagenes motoras con particiones por sujeto, sin fuga de informacion entre sujetos.
- Auditoria metodologica de benchmarks: util para ilustrar la advertencia del autor de que los modelos entrenados desde cero sin pesos publicados suelen quedar cerca del azar bajo protocolos estandarizados.
- Docencia y formacion en decodificacion de EEG: ejemplo pequeno (403.844 parametros, checkpoint de 1,65 MB) y ligero para demostrar el ciclo completo de entrenamiento y evaluacion en PyTorch Lightning.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre BCI Competition IV-2a con split cruzado entre sujetos:

| Metrica | Semilla publicada (34) | Media ± desviacion de 3 semillas (n=3) |
|---|---:|---:|
| `test/acc` | 0.4384 | 0.4303 ± 0.0133 |
| `test/bal_acc` | 0.4384 | 0.4303 ± 0.0133 |
| `test/f1_score_macro` | 0.4368 | 0.4240 ± 0.0154 |
| `test/f1_score_micro` | 0.4384 | 0.4303 ± 0.0133 |
| `test/auroc` | 0.7282 | 0.7251 ± 0.0037 |
| `test/auprc` | 0.4782 | 0.4666 ± 0.0101 |
| `test/loss` | 1.3969 | 1.3465 ± 0.0440 |
| `val/bal_acc` | 0.5130 | 0.5208 ± 0.0166 |

El autor no publica en la model card resultados de los benchmarks del articulo (NTU Multi-Utterance Covert Speech EEG, Tablas II y III). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB, dado que el modelo tiene 403.844 parametros y un checkpoint de 1,65 MB; la VRAM real vendra determinada sobre todo por el tamano del lote de ventanas de entrada.
- GPU recomendadas: cualquier GPU consumer es suficiente; el propio autor indica que el entrenamiento se ejecuto en CPU (`wave2-cpu/fast_bci2a`).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, y tambien en CPU.
- Opciones de despliegue: PyTorch / PyTorch Lightning para cargar `best.ckpt`; `config.yaml` de NeuralBench/`exca` para reconstruir la configuracion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de EEG).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `braindecode/fast-replicated-bci2a` | 403.844 | Ventana de 3,0 s a 200 Hz | `test/acc` 0.4384 (semilla 34); AUROC 0.7282 | MIT | Hub de Hugging Face |
| Otros checkpoints de FASTA en BCI2A dentro de NeuralBench | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria y mismo protocolo, mas alla de las medias de tres semillas del propio modelo.

## Limitaciones y advertencias

- El autor advierte de que NeuralBench evalua con preprocesado estandarizado y splits cruzados entre sujetos; los resultados no son directamente comparables con configuraciones dentro del sujeto o dependientes del sujeto del articulo original.
- Los modelos entrenados desde cero y sin pesos publicados suelen quedar cerca del azar bajo estos protocolos; la exactitud de 0,4384 y la exactitud balanceada de 0,4384 reflejan ese rendimiento limitado.
- Los resultados del articulo sobre NTU Multi-Utterance Covert Speech EEG no se han reproducido en la model card, por lo que no hay evidencia publicada de generalizacion a otras tareas.
- El checkpoint es una unica semilla (34) de una ejecucion de tres semillas; se recomienda usar la media ± desviacion para comparaciones rigurosas.
- La licencia MIT permite uso comercial y modificaciones, siempre que se conserve el aviso de copyright y la licencia.
- No es un modelo de lenguaje: no deben esperarse capacidades de generacion, razonamiento textual ni soporte multilingue.
- Riesgo de sobreajuste y dependencia del sujeto: el propio protocolo cruzado entre sujetos esta disenado para mitigarlo, pero las metricas muestran senal debil.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/fast-replicated-bci2a
- Articulo FAST (IEEE JBHI 2026): https://doi.org/10.1109/JBHI.2026.3653025
- Issue de BrainDecode con la implementacion de FAST: https://github.com/braindecode/braindecode/issues/2138
