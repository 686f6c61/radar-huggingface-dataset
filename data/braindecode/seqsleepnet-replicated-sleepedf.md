# braindecode/seqsleepnet-replicated-sleepedf

## Resumen

SeqSleepNet (Replicated on Sleep-EDF, Kemp2000Analysis) es un checkpoint de replicacion supervisada del modelo SeqSleepNet, publicado por el proyecto braindecode dentro del marco de evaluacion NeuralBench. No es un modelo de lenguaje: es una red neuronal recurrente jerarquica de extremo a extremo disenada para el estadiaje automatico del sueno, es decir, la clasificacion de epocas de senal EEG/EOG/EMG en fases de sueno (secuencia a secuencia).

El modelo se ha entrenado desde cero (inicializacion aleatoria) sobre el conjunto Sleep-EDF en su variante Kemp2000Analysis, con una tarea `_sleep_stage_seq2seq`, ventanas de 600 s a 100 Hz y una particion cruzada por sujeto (20 % validacion, 20 % test). Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para comparar arquitecturas de estadiaje del sueno bajo un protocolo estandarizado.

Es un modelo muy pequeno (675.589 parametros) con licencia MIT y checkpoint en PyTorch Lightning de 2,74 MB. Por sus caracteristicas, su interes se limita al ambito de investigacion en neuroingenieria y procesado de biosenales, no al procesamiento de lenguaje natural ni a tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SeqSleepNet (red recurrente jerarquica de extremo a extremo, secuencia a secuencia) |
| Parametros totales | 675.589 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 600 s a 100 Hz) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante de PyTorch Lightning) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 2,74 MB) |

## Arquitectura y entrenamiento

SeqSleepNet es una red neuronal recurrente jerarquica de extremo a extremo propuesta en el articulo publicado en IEEE TNSRE (2019) para estadiaje automatico del sueno secuencia a secuencia. Procesa epocas de senal de forma secuencial y agrega informacion temporal mediante capas recurrentes, produciendo una etiqueta de fase de sueno por epoca. Esta replicacion concreta se ha entrenado desde cero, sin cargar pesos preentrenados, con el framework NeuralBench sobre Sleep-EDF (Kemp2000Analysis).

El protocolo de entrenamiento emplea `sfreq=100.0 Hz`, ventana de `start=0.0 s` y `duration=600.0 s`, con particion cruzada por sujeto (`SklearnSplit`, val=0.2, test=0.2). La optimizacion se extendio hasta 50 epocas con parada temprana (paciencia 10) sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 33, seleccionada como mejor resultado de una ejecucion de tres semillas (33, 34, 35) en la rama `wave2b-fix/seqsleepnet_seq2seq`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de clasificacion de senales.

## Capacidades

- Clasificacion secuencia a secuencia de fases de sueno a partir de ventanas de senal de 600 s a 100 Hz.
- Procesamiento de entradas multimodales de biosenales segun el protocolo Sleep-EDF (canales EEG, EOG y EMG en el articulo original; la configuracion concreta de canales de este checkpoint no se detalla en la informacion disponible).
- Prediccion por epoca con dependencia temporal gracias a la estructura recurrente jerarquica.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues ni generativas de texto.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de vision o audio generales.

## Casos de uso

- Investigacion reproducible en estadiaje del sueno: el checkpoint permite reproducir la linea base de SeqSleepNet bajo el protocolo NeuralBench con particion cruzada por sujeto, facilitando comparaciones justas entre arquitecturas.
- Evaluacion comparativa de arquitecturas: al estar integrado en NeuralBench y braindecode, se puede usar como referencia para medir el impacto de cambios arquitectonicos o de preprocesado en tareas `_sleep_stage_seq2seq`.
- Desarrollo de pipelines de analisis de polisomnografia: el modelo puede integrarse en flujos de procesado de registros Sleep-EDF para etiquetar automaticamente secuencias de epocas y validar resultados frente a anotaciones expertas.
- Docencia y formacion en neuroingenieria: su tamano reducido (675.589 parametros) y su licencia MIT lo hacen adecuado para ilustrar el entrenamiento de modelos recurrentes jerarquicos sobre biosenales en entornos academicos.
- Prototipado de sistemas de monitorizacion del sueno: sirve como punto de partida para experimentar con clasificacion de fases antes de escalar a conjuntos de datos mayores como MASS.
- Validacion de infraestructura de entrenamiento: el checkpoint y su configuracion (`config.yaml`, commits de `neuralbench`/`neuraltrain` y `braindecode`) permiten verificar la reproducibilidad de pipelines de entrenamiento en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Semilla subida (33) | Media 3 semillas ± desviacion |
|---|---:|---:|
| `test/acc` | 0,7279 | 0,7049 ± 0,0239 (n=3) |
| `test/bal_acc` | 0,7182 | 0,7135 ± 0,0042 (n=3) |
| `test/f1_score_macro` | 0,6574 | 0,6431 ± 0,0192 (n=3) |
| `test/f1_score_micro` | 0,7279 | 0,7049 ± 0,0239 (n=3) |
| `test/auroc` | 0,9004 | 0,8946 ± 0,0054 (n=3) |
| `test/auprc` | 0,7302 | 0,7198 ± 0,0104 (n=3) |
| `test/loss` | 1,4278 | 1,4352 ± 0,0067 (n=3) |
| `val/bal_acc` | 0,7572 | 0,7576 ± 0,0023 (n=3) |

Nota del autor: NeuralBench evalua con preprocesado estandarizado y particiones cruzadas por sujeto (o predefinidas por el estudio); estos resultados no son directamente comparables con configuraciones within-subject o subject-dependent del articulo original. La model card menciona benchmarks del paper sobre MASS (200 sujetos, 3 canales a 100 Hz, L=10, 20, 30 epocas) pero no incluye las cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 2,74 MB y el modelo tiene 675.589 parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria (GTX 1050, RTX 2060, RTX 4090, A100, H100). No requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: carga directa mediante PyTorch Lightning o braindecode; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeqSleepNet (esta replicacion, Sleep-EDF) | 675.589 | Ventana de 600 s a 100 Hz | `test/bal_acc` 0,7182 (semilla 33) | MIT | Hugging Face (braindecode) |
| SeqSleepNet original (paper, MASS) | no disponible en la informacion | L=10, 20, 30 epocas (300, 600, 900 s) | Cifras del paper no incluidas en la informacion | no disponible | Articulo IEEE TNSRE (2019) |
| Otras arquitecturas de NeuralBench | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables bajo el mismo protocolo NeuralBench, por lo que la comparativa cuantitativa con alternativas queda limitada a la referencia del articulo original.

## Limitaciones y advertencias

- Modelo de clasificacion de biosenales, no un modelo de lenguaje: no genera texto, no soporta idiomas ni tool calling.
- Los resultados con particion cruzada por sujeto no son comparables con configuraciones within-subject o subject-dependent del articulo original.
- Entrenado desde cero y sin pesos preentrenados; la model card advierte que los modelos de fundacion entrenados desde cero sin pesos liberados suelen rendir cerca del azar en algunos protocolos.
- El checkpoint corresponde a una unica semilla (33); la variabilidad entre semillas es apreciable en `test/acc` (desviacion de 0,0239 en n=3).
- La configuracion concreta de canales de entrada de este checkpoint no se detalla en la informacion disponible; debe verificarse en `config.yaml` antes de usarlo con datos propios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en fases de sueno poco representadas, reflejado en el `f1_score_macro` (0,6574) inferior a la exactitud.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el uso clinico real requiere validacion adicional y no esta respaldado por el autor.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la poblacion de Sleep-EDF.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/seqsleepnet-replicated-sleepedf
- Articulo SeqSleepNet (IEEE TNSRE, 2019): https://doi.org/10.1109/TNSRE.2019.2896659
- Issue de braindecode con la implementacion: `braindecode/braindecode#1997`
- Repositorio braindecode: https://github.com/braindecode/braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`)
- Framework NeuralBench / neuraltrain (commit `a70d83f546228b706e474f8d3342e82c2894f63e`; sin URL directa en la informacion disponible)
- Archivos del repo: `best.ckpt` (SHA256 `a10804344ef837bf24c20b2c2bb1cfceab7b8e447bd8d06e60e9c5977d6aa088`), `config.yaml`
