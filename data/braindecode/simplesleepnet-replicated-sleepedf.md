# braindecode/simplesleepnet-replicated-sleepedf

## Resumen

SimpleSleepNet (replicated on Sleep-EDF, Kemp2000Analysis) es un checkpoint de replicación supervisada del modelo de clasificación de fases del sueño SimpleSleepNet, implementado en Braindecode (PR #2031) y entrenado con el framework NeuralBench sobre el conjunto de datos Sleep-EDF. Lo publica el colectivo Braindecode (MNE/Braindecode ecosystem) con fines de reproducibilidad de referencia dentro de NeuralBench. El modelo resuelve la tarea `_sleep_stage_seq2seq`: clasificación de secuencias de estadios de sueño a partir de señales EEG de 600 s a 100 Hz, con un split cross-subject (por sujeto, val=0,2 y test=0,2).

Es relevante ahora porque forma parte de una campaña de benchmarks estandarizados (NeuralBench) que fija protocolos de preprocesado y splits para comparar modelos de sueño de forma homogénea, algo poco habitual en la literatura de neurofisiología. El modelo es minúsculo (46.711 parámetros totales, 0,21 MB de checkpoint) y se entrena desde cero (inicialización aleatoria, sin pesos preentrenados), lo que lo convierte en una línea base rápida y honesta más que en un modelo listo para producción.

No hay datos sobre arquitectura detallada en la model card más allá de pertenecer a Braindecode y operar sobre secuencias de EEG con ventana de 600 s; el nombre de clase `SimpleSleepNet` sugiere un diseño convolucional/secuencial sencillo, pero esto no está confirmado en la información proporcionada. No hay información sobre licencia de uso comercial más allá de la etiqueta MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimpleSleepNet (Braindecode, PR #2031); detalles de capas no disponibles |
| Parametros totales | 46.711 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencia de 600,0 s por ventana a 100,0 Hz; número de pasos temporales en la sequence no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de señales, no generación de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 0,21 MB) |

## Arquitectura y entrenamiento

SimpleSleepNet es un modelo de clasificación de secuencias de estadios de sueño implementado en Braindecode. El entrenamiento se realizó desde cero (random initialization, sin cargar pesos preentrenados) sobre Sleep-EDF (Kemp2000Analysis), con la tarea `_sleep_stage_seq2seq`. El preprocesado utiliza una frecuencia de muestreo de 100,0 Hz, `start=0.0 s` y `duration=600.0 s` por ventana. El split es cross-subject mediante `SklearnSplit` por `subject` con val=0,2 y test=0,2.

La optimización se hizo con hasta 50 epochs y early stopping con paciencia 10 monitorizando `val/bal_acc`. El checkpoint subido es la mejor semilla (seed 34) de una ejecución de 3 semillas (33, 34, 35) en la tanda `wave2b-fix/simplesleepnet_seq2seq`. El checkpoint tiene 0,21 MB y se acompaña de `config.yaml` con la configuración completa NeuralBench/`exca`. Las versiones de referencia son `neuralbench`/`neuraltrain` commit `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` commit `7b062b84f0b71730967f36e7dde620da3a297d75`. No se especifica en la ficha el detalle de capas, funciones de activación ni estrategia de normalización.

## Capacidades

- Clasificación secuencia-a-secuencia de estadios de sueño (tarea `_sleep_stage_seq2seq`) sobre Sleep-EDF (Kemp2000Analysis).
- Procesado de señales EEG con `sfreq=100,0 Hz` y ventanas de 600,0 s.
- Entrenamiento y evaluación reproducibles en NeuralBench con protocolo cross-subject fijo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento, ni capacidades multilingües.
- No dispone de capacidades de visión, audio ni agentes.

## Casos de uso

- Línea base de referencia para investigación en clasificación de sueño: sirve para validar nuevas arquitecturas contra un resultado citable con protocolo NeuralBench fijo (split cross-subject, preprocesado estándar) y así evitar comparaciones entre configuraciones incomparables.
- Reproducción de resultados del PR #2031 de Braindecode: dado que se documentan commit exacto de Braindecode y NeuralBench, permite regenerar las métricas publicadas y auditar la reproducibilidad del pipeline.
- Docencia y tutoriales de neurociencia computacional: el modelo ocupa 0,21 MB y entrena desde cero en minutos, ideal para que estudiantes comprendan el flujo completo de preprocesado EEG, construcción de secuencias y evaluación con `bal_acc` y AUROC.
- Prototipado de pipelines de sueño en entornos con recursos limitados: al ser un modelo de 46.711 parámetros, puede ejecutarse en CPU sin requerimientos de GPU, útil para pruebas de integración en frameworks de MNE/Braindecode.
- Benchmarking de modelos fundacionales de EEG: NeuralBench lo propone como línea base para medir si los modelos de nueva generación superan realmente a un modelo entrenado desde cero en condiciones controladas.
- Evaluación de fallos y sesgos metodológicos: su bajo rendimiento en accuracy (0,39) y macro-F1 (0,46) pese a un AUROC de 0,87 sirve como caso de estudio sobre métricas engañosas en problemas con desbalance de clases en sueño.

## Benchmarks y rendimiento

| Metric | Uploaded Seed (34) | 3-Seed Mean ± Std |
|---|---:|---:|
| test/acc | 0,3903 | 0,4048 ± 0,0816 (n=3) |
| test/bal_acc | 0,6218 | 0,6100 ± 0,0116 (n=3) |
| test/f1_score_macro | 0,4574 | 0,4602 ± 0,0401 (n=3) |
| test/f1_score_micro | 0,3903 | 0,4048 ± 0,0816 (n=3) |
| test/auroc | 0,8731 | 0,8676 ± 0,0057 (n=3) |
| test/auprc | 0,6199 | 0,6105 ± 0,0131 (n=3) |
| test/loss | 1,5219 | 1,5417 ± 0,0219 (n=3) |
| val/bal_acc | 0,6510 | 0,6421 ± 0,0112 (n=3) |

Los benchmarks del paper (DOD-H, DOD-O, MASS SS3) aparecen en la model card sin valores numéricos, por lo que no se pueden listar. La model card advierte que NeuralBench evalúa con preprocesado estandarizado y splits cross-subject, por lo que estos resultados no son directamente comparables con configuraciones within-subject o subject-dependent del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 46.711 parámetros y checkpoint de 0,21 MB, la huella es de pocos MB; cabe en CPU sin problema y cabría en cualquier GPU consumer (RTX 3060 o superior, y en la práctica en cualquier GPU con más de 1 GB de VRAM).
- GPU recomendadas: no se requieren GPU específicas; A100, H100, RTX 4090 o incluso una Raspberry Pi son sobradas para inferencia.
- Cabe en GPU consumer: sí, en todas las alternativas actuales (y en CPU).
- Opciones de despliegue: PyTorch Lightning es la vía natural al ser el formato del checkpoint (`best.ckpt`); el preprocesado se apoya en Braindecode y MNE; no se documentan conversiones a ONNX, GGUF ni servidores tipo vLLM (no aplica, no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento NeuralBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleSleepNet (replicado, este) | 46.711 | 600 s a 100 Hz | test/bal_acc 0,6218; AUROC 0,8731 (seed 34) | MIT | Hugging Face (braindecode) |
| Otros modelos NeuralBench | no disponible | no disponible | no disponible | no disponible | parcial |
| SimpleSleepNet original (paper Dreem Open Datasets) | no disponible | no disponible | no documentado en la ficha | no disponible | no disponible |

No se dispone de datos comparativos suficientes sobre modelos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en accuracy (0,3903) y macro-F1 (0,4574) para la tarea de clasificación de sueño; aun con AUROC de 0,8731, las métricas de decisión sugieren un descalibrado importante o un modelo aún no competitivo frente a enfoques supervisados maduros.
- Advertencia del autor: los resultados no son comparables con configuraciones within-subject o subject-dependent del paper; el protocolo NeuralBench es cross-subject y estandarizado.
- El modelo se entrenó desde cero sin pesos preentrenados, lo que limita su rendimiento y lo hace inadecuado como modelo listo para producción clínica.
- Sesgos conocidos: no se documentan sesgos específicos en la model card; el entrenamiento cross-subject sobre Sleep-EDF (Kemp2000Analysis) no garantiza generalización a otras poblaciones, dispositivos o clínicas.
- Limitaciones de idioma/contexto: no aplica en el sentido lingüístico, pero la ventana fija de 600 s a 100 Hz y el preprocesado específico sexual limitan la aplicación a señales con otras frecuencias o duraciones.
- Licencia MIT: permite uso comercial siempre que se mantengan avisos de copyright; aun así, no se debe usar como dispositivo médico sin validación regulatoria.
- En producción: hay que fijar las versiones exactas de `braindecode` (commit `7b062b84f0b71730967f36e7dde620da3a297d75`) y `neuralbench`/`neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`) porque el comportamiento puede variar entre versiones.
- Las métricas del paper citadas (DOD-H, DOD-O, MASS SS3) están vacías en la model card, lo que impide contrastar el rendimiento con la publicación original.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/simplesleepnet-replicated-sleepedf
- PR de Braindecode: https://github.com/braindecode/braindecode/pull/2031
- Paper de referencia (Dreem Open Datasets): https://doi.org/10.1109/TNSRE.2020.3011181
