# braindecode/sumo-replicated-pc18-arousal

## Resumen

SUMO (Replicated on PhysioNet 2018 Sleep Arousal) es un checkpoint de replicación supervisada del modelo SUMO, una red neuronal para la identificación de husos de sueño (sleep spindles) publicada originalmente en Scientific Reports (2022). Lo desarrolla el equipo de BrainDecode y se distribuye a través de su organización en Hugging Face. En esta variante concreta, el modelo se ha reentrenado desde cero con el framework NeuralBench sobre la tarea de detección de arousal en sueño del dataset PhysioNet 2018 (Ghassemi2018You), con una ventana de 30 segundos a 100 Hz.

El interés de esta ficha no reside en el rendimiento —los resultados obtenidos son equivalentes al azar (AUPRC 0.0000, event IoU F1 0.0000)— sino en su valor como artefacto reproducible: documenta de forma exhaustiva el protocolo de entrenamiento (split por sujeto, filtro de subconjunto, épocas, paciencia de early stopping, seed) y las versiones exactas de `braindecode`, `neuralbench` y `neuraltrain`. Es un modelo de 70.321 parámetros, pensado para investigación en electrofisiología del sueño, no para despliegue en producción.

La relevancia actual es metodológica: ilustra cómo modelos pequeños entrenados desde cero bajo particiones cross-subject estandarizadas pueden quedar en el nivel de azar cuando no se dispone de pesos preentrenados, lo que subraya la importancia de la inicialización y de la comparabilidad de protocolos en benchmarks de señales biomédicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de una red de la librería BrainDecode; arquitectura SUMO del paper de referencia, detalles internos no especificados en la model card) |
| Parametros totales | 70.321 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 30,0 s a 100,0 Hz (segmentación de señales) |
| Tipos de cuantizacion | No disponible (se distribuye en precisión de entrenamiento, checkpoint PyTorch Lightning) |
| Idiomas soportados | No disponible (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 0,32 MB) y `config.yaml` |

## Arquitectura y entrenamiento

El modelo corresponde al checkpoint de replicación de SUMO, la arquitectura propuesta en «Advanced sleep spindle identification with neural networks» (Scientific Reports 12, 7686, 2022) para la detección de husos de sueño en señales EEG. La arquitectura interna concreta de esta copia no se detalla en la model card; se especifica el número total de parámetros (70.321), coherente con un modelo compacto orientado a clasificación de segmentos de señal.

El entrenamiento se realizó desde cero con inicialización aleatoria, sin cargar los pesos originales del paper, sobre la tarea `sleep_arousal_seg` del dataset PhysioNet 2018 Sleep Arousal (Ghassemi2018You). Se aplicó un split cross-subject mediante `SklearnSplit` por `subject` (val = 0,2, test = 0,2) y un filtro de subconjunto de sujetos entre `Ghassemi2018You/tr03-0241` y `Ghassemi2018You/tr03-0434`. La ventana de entrada es de 30,0 s a 100,0 Hz. La optimización se extendió hasta 8 épocas con early stopping de paciencia 3 sobre `val/auprc`. El checkpoint subido corresponde al seed 34, mejor resultado de una ejecución con tres seeds (33, 34 y 35) en `wave2-arousal-fast5/sumo_arousal_s2`. No se menciona uso de RLHF, DPO ni entrenamiento preferencial; es entrenamiento supervisado estándar.

## Capacidades

- Clasificación de segmentos de señal EEG de 30 s a 100 Hz para la tarea de detección de arousal del dataset PhysioNet 2018.
- Producción de probabilidades por segmento para la métrica `auprc` y para `event_iou_f1` a nivel de evento.
- Inferencia en formato PyTorch Lightning compatible con la librería BrainDecode.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modos especiales como thinking mode o decodificación especulativa.

## Casos de uso

- Reproducción de experimentos de NeuralBench: el checkpoint y el `config.yaml` permiten reproducir exactamente la ejecución del seed 34 con las versiones fijadas de `braindecode` (`7b062b84`) y `neuralbench`/`neuraltrain` (`a70d83f5`), útil para validar pipelines de evaluación.
- Línea base negativa (near-chance baseline): sirve como referencia de rendimiento de un modelo entrenado desde cero bajo protocolo cross-subject, contra el que comparar futuras inicializaciones preentrenadas en tareas de arousal.
- Auditoría metodológica de benchmarking: estudiar cómo particiones, filtros de sujetos y ventanas afectan la comparabilidad de métricas en tareas de segmentación de sueño.
- Docencia en electrofisiología computacional: ejemplo mínimo (70.321 parámetros) de flujo completo de entrenamiento con BrainDecode y PyTorch Lightning sobre señales EEG.
- Pruebas de integración de pipelines de datos: validar la carga de datasets PhysioNet 2018, la segmentación a 30 s y 100 Hz, y la lógica de splits por sujeto en entornos de desarrollo.
- Control de calidad de infraestructura de entrenamiento: el checkpoint puede utilizarse para comprobar determinismo y reproducibilidad de seeds en clústeres antes de lanzar experimentos más costosos.

## Benchmarks y rendimiento

| Metrica | Seed 34 (uploaded) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/auprc` | -0.0000 | 0.0000 ± 0.0000 |
| `test/event_iou_f1` | 0.0000 | 0.0000 ± 0.0000 |
| `test/loss` | 0.6934 | 0.7173 ± 0.0346 |
| `val/auprc` | -0.0000 | 0.0000 ± 0.0000 |

No se han incluido valores numéricos MODA del paper de referencia en la model card (las tres líneas aparecen vacías). No hay resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) por tratarse de un modelo de señales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos (el checkpoint ocupa 0,32 MB), por lo que el consumo real está dominado por los datos de entrada y el overhead de PyTorch Lightning; cabe en CPU sin problema.
- GPU recomendada: cualquier GPU con soporte PyTorch; para esta magnitud de modelo la GPU es irrelevante frente a la CPU.
- Cabe en tarjetas consumer, desde GPUs integradas hasta cualquier RTX, y también en ejecución solo CPU.
- Opciones de despliegue: carga directa con PyTorch Lightning y BrainDecode. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la documentación; por el tamaño (70.321 parámetros) se espera que la inferencia sea dominada por la E/S y el preprocesado de la señal más que por el cómputo del modelo.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La referencia más próxima es el SUMO original del paper (Scientific Reports 2022) con pesos publicados en el repositorio `dslaborg/sumo` (licencia MIT), pero no se ofrecen sus métricas MODA en esta model card, por lo que no es posible establecer una comparación numérica fiable.

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SUMO replicacion (este) | 70.321 | 30 s a 100 Hz | AUPRC 0.0000, IoU F1 0.0000 | MIT | Hugging Face (braindecode/sumo-replicated-pc18-arousal) |
| SUMO original (paper) | No disponible | No disponible | No disponible en la model card | MIT | GitHub dslaborg/sumo |
| Otras variantes replicadas de NeuralBench | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento equivalente al azar: AUPRC 0.0000 y event IoU F1 0.0000 en todos los seeds evaluados (n=3). El modelo no es utilizable para detección real de arousal.
- No se cargaron pesos preentrenados: al entrenar desde cero, el modelo no hereda capacidades de identificación de husos de sueño del SUMO original.
- Divergencia de tarea: el paper original aborda identificación de husos de sueño con métrica MODA; este checkpoint se evalúa sobre tarea de arousal con AUPRC e IoU, por lo que los números no son comparables directamente con las cifras publicadas.
- Protocolo cross-subject: NeuralBench evalúa con preprocesado estandarizado y splits por sujeto, no comparables con configuraciones within-subject del paper original.
- Sesgos: no documentados explícitamente; al ser un modelo entrenado sobre un subconjunto filtrado de sujetos (`Ghassemi2018You/tr03-0241` a `tr03-0434`), la generalización fuera de ese rango no está garantizada.
- Alucinación: no aplica en el sentido de texto generado, pero sí existe el riesgo de falsos positivos/negativos en la detección de eventos, especialmente dados los resultados nulos.
- Idiomas: no aplica; es un modelo de señales EEG, sin capacidades lingüísticas.
- Licencia MIT: permite uso comercial y modificación con obligación de mantener el aviso de copyright; no obstante, el uso en producción clínica o diagnóstica está desaconsejado por los resultados nulos y por la ausencia de validación regulatoria.
- Fecha y versión: el artefacto está ligado a commits concretos de `braindecode` y `neuralbench`; cambios en esas librerías pueden romper la compatibilidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/sumo-replicated-pc18-arousal
- Paper de referencia: https://doi.org/10.1038/s41598-022-11210-y
- Pesos originales de SUMO (MIT): https://github.com/dslaborg/sumo/blob/1f1a61c1f576245cb82be39e7548fba4fda79db5/output/final.ckpt
- Issue/PR de BrainDecode referenciado: https://github.com/braindecode/braindecode/pull/2005
- Repositorio BrainDecode (commit `7b062b84`): https://github.com/braindecode/braindecode/tree/7b062b84f0b71730967f36e7dde620da3a297d75
- Dataset PhysioNet 2018 Sleep Arousal (Ghassemi2018You): no disponible en los enlaces de la model card
- Demo o espacio de inferencia: no disponible
