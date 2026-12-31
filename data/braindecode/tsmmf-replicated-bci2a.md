# braindecode/tsmmf-replicated-bci2a

## Resumen
TSMMF (replicated on BCI Competition IV-2a) es un checkpoint de replicacion supervisada del modelo TSMMF, una arquitectura de transformer bidireccional con fusion temporal y espacial propuesta para representaciones de EEG-fNIRS en interfaces cerebro-computadora afectivas. Lo distribuye el proyecto braindecode dentro del marco NeuralBench, y corresponde a un entrenamiento desde cero (sin pesos preentrenados) sobre la tarea de imaginería motora del conjunto BCI Competition IV-2a (Tangermann2012Review).

El modelo tiene 645.319 parametros totales y se evalua con una separacion cruzada por sujeto (val=0.2, test=0.2), ventana de 3,0 s a partir del segundo 2,5 y frecuencia de muestreo de 100 Hz. Se optimiza hasta 50 epocas con parada temprana por paciencia de 15 sobre `val/bal_acc`; el checkpoint publicado corresponde a la semilla 34 de una ejecucion de tres semillas.

Su relevancia es metodologica: sirve como referencia reproducible de NeuralBench para comparar resultados bajo un protocolo estandarizado de preprocesado y division, y advierte explicitamente que estos resultados no son comparables con configuraciones within-subject ni con los resultados del articulo original. El rendimiento en test es bajo (accuracy 0,4080; AUROC 0,6942), coherente con modelos entrenados desde cero sin pesos preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal bidireccional con fusion temporal y espacial (TSMMF, segun articulo de referencia) |
| Parametros totales | 645.319 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de entrada de 3,0 s a 100 Hz (inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre senales EEG, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 2,72 MB) |

## Arquitectura y entrenamiento
TSMMF es un modelo de transformer bidireccional con fusion temporal y espacial, segun la referencia del articulo "A bidirectional cross-modal transformer representation learning model for EEG-fNIRS multimodal affective BCI" (Expert Syst. Appl. 2025, DOI 10.1016/j.eswa.2024.126081). En este checkpoint concreto se aplica a una unica modalidad (EEG) sobre la tarea de imaginería motora de BCI Competition IV-2a, con una ventana de 3,0 s que comienza en el segundo 2,5 y senales muestreadas a 100 Hz.

El entrenamiento parte de inicializacion aleatoria, sin cargar pesos preentrenados de versiones anteriores. La optimizacion se ejecuta durante un maximo de 50 epocas con parada temprana (paciencia de 15) monitorizando `val/bal_acc`. La division es cross-subject mediante `SklearnSplit` por `subject`, con 20 % de validacion y 20 % de test. El checkpoint publicado es el mejor de la semilla 34 dentro de una ejecucion de tres semillas (33, 34 y 35) en el experimento `wave2a-fix/tsmmf_bci2a`. No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias, que no aplican a esta modalidad. Los commits de referencia son `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades
- Clasificacion de imaginería motora a partir de senales EEG en ventanas de 3,0 s a 100 Hz.
- Extraccion de representaciones con fusion temporal y espacial (segun la arquitectura TSMMF del articulo).
- Evaluacion estandarizada dentro de NeuralBench con metricas de accuracy, balanced accuracy, F1 macro/micro, AUROC, AUPRC y loss.
- Reproducibilidad de protocolo: configuracion completa (`config.yaml`) e identificadores de commit incluidos en el repositorio.
- No dispone de generacion de texto, razonamiento simbolico, codigo ni capacidades conversacionales.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.
- No se documenta soporte de vision, audio ni multimodalidad EEG-fNIRS en este checkpoint (aunque el articulo original combina EEG y fNIRS).

## Casos de uso
- Reproduccion de experimentos de NeuralBench: el checkpoint y su `config.yaml` permiten replicar exactamente la evaluacion cross-subject sobre BCI Competition IV-2a y verificar las metricas publicadas (accuracy 0,4080, AUROC 0,6942 en la semilla 34).
- Linea base en investigacion de BCI: util como referencia de rendimiento de un modelo entrenado desde cero sobre imaginería motora, para comparar frente a modelos preentrenados o enfoques within-subject.
- Validacion de pipelines de preprocesado EEG: al fijar `sfreq=100.0 Hz`, `start=2.5 s` y `duration=3.0 s`, sirve para comprobar que un pipeline de carga, filtrado y segmentacion produce entradas compatibles con NeuralBench.
- Estudio de la brecha cross-subject: sus metricas (accuracy 0,4080 frente a `val/bal_acc` 0,4340 en la semilla 34) son utiles para analizar la degradacion al generalizar entre sujetos en imaginería motora.
- Docencia y formacion en BCI: ejemplo pequeno (645.319 parametros, 2,72 MB) y de codigo abierto (MIT) para ilustrar el ciclo completo de entrenamiento con PyTorch Lightning sobre senales biomedicas.
- Auditoria de protocolos de evaluacion: permite contrastar resultados publicados en articulos (por ejemplo, los de TMVED-3 en el articulo de TSMMF) con una evaluacion estandarizada, evidenciando la diferencia entre configuraciones within-subject y cross-subject.
- Integracion en pruebas de regresion de librerias: al incluir hashes y commits, puede usarse como caso de prueba para detectar cambios de comportamiento en `braindecode` o `neuraltrain`.

## Benchmarks y rendimiento
Metricas de NeuralBench sobre BCI Competition IV-2a (Tangermann2012Review), tarea `motor_imagery`, division cross-subject:

| Metrica | Semilla publicada (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,4080 | 0,3872 ± 0,0218 (n=3) |
| `test/bal_acc` | 0,4080 | 0,3872 ± 0,0218 (n=3) |
| `test/f1_score_macro` | 0,3373 | 0,3342 ± 0,0273 (n=3) |
| `test/f1_score_micro` | 0,4080 | 0,3872 ± 0,0218 (n=3) |
| `test/auroc` | 0,6942 | 0,6781 ± 0,0166 (n=3) |
| `test/auprc` | 0,4321 | 0,4220 ± 0,0147 (n=3) |
| `test/loss` | 1,4186 | 1,7471 ± 0,2926 (n=3) |
| `val/bal_acc` | 0,4340 | 0,5130 ± 0,0711 (n=3) |

El articulo de referencia reporta resultados en TMVED-3 (30 sujetos, 3 clases de emocion: positiva, neutra y negativa) con fusion temporal y espacial EEG+fNIRS, pero la informacion disponible no incluye las cifras concretas de esas tablas. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos bajo el mismo protocolo de NeuralBench.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en inferencia, dado el tamano del modelo (645.319 parametros) y el checkpoint de 2,72 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria, incluidas GTX 1050 Ti, RTX 3050 o superiores; para entrenamiento con lotes grandes, RTX 4090, A100 o H100 aceleran la convergencia, aunque el cuello de botella suele estar en la carga de datos EEG.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia.
- Opciones de despliegue: el checkpoint es de PyTorch Lightning (`best.ckpt`), por lo que se carga con `torch` o `braindecode`; no hay pesos en formato GGUF, ONNX ni TensorRT documentados. vLLM, llama.cpp, Ollama y TGI no son aplicables a este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera latencia de milisegundos por ventana en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares
No hay datos de otros modelos bajo el mismo protocolo de NeuralBench en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia contextual:

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Metricas disponibles |
|---|---|---|---|---|---|
| TSMMF (replicated, BCI2a) | 645.319 | 3,0 s a 100 Hz | Imaginería motora | MIT | Accuracy 0,4080 (semilla 34), media 3 semillas 0,3872 |
| TSMMF original (articulo, EEG+fNIRS) | no disponible | no disponible | Emocion en TMVED-3 (3 clases) | no disponible | Cifras no incluidas en la informacion disponible |
| Otros modelos de braindecode/neuralbench | no disponible | no disponible | Imaginería motora y otras tareas | no disponible | no disponible |

## Limitaciones y advertencias
- Rendimiento bajo: accuracy 0,4080 en test (media 0,3872 en tres semillas) y F1 macro 0,3373, indicativo de capacidad limitada para generalizar entre sujetos con entrenamiento desde cero.
- La propia model card advierte de que los resultados de NeuralBench usan preprocesado estandarizado y divisiones cross-subject (o predefinidas por el estudio), y no son comparables con configuraciones within-subject ni con los resultados del articulo original.
- Los modelos fundacionales entrenados desde cero y sin pesos publicados suelen rendir cerca del azar; este checkpoint debe interpretarse en ese contexto.
- El articulo de referencia evalua EEG+fNIRS en TMVED-3, mientras que este checkpoint se entrena solo en BCI Competition IV-2a (motor_imagery); no deben extrapolarse capacidades multimodales.
- No se proporciona informacion sobre sesgos demograficos, de sujetos o de dispositivo de adquisicion; al ser un modelo especifico de un conjunto concreto, la transferencia a otros montajes EEG no esta garantizada.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no hay garantia de idoneidad clinica ni de seguridad en aplicaciones medicas.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB segun el dato de Hugging Face (el checkpoint declarado es de 2,72 MB), lo que sugiere que la visibilidad y validacion por la comunidad son minimas.
- No es un modelo de lenguaje y no tiene idiomas ni generacion de texto; su uso fuera de tareas de clasificacion de senales no es adecuado.

## Enlaces
- Hugging Face: https://huggingface.co/braindecode/tsmmf-replicated-bci2a
- Pull request de referencia en braindecode: `braindecode/braindecode#2173`
- Articulo de TSMMF: "A bidirectional cross-modal transformer representation learning model for EEG-fNIRS multimodal affective BCI", Expert Systems with Applications (2025), DOI: https://doi.org/10.1016/j.eswa.2024.126081
- Conjunto de datos: BCI Competition IV-2a (Tangermann2012Review)
- Repositorio braindecode (commit de referencia `7b062b84f0b71730967f36e7dde620da3a297d75`): no se proporciona URL directa en la informacion disponible
- Marco NeuralBench / neuraltrain (commit de referencia `a70d83f546228b706e474f8d3342e82c2894f63e`): no se proporciona URL directa en la informacion disponible
