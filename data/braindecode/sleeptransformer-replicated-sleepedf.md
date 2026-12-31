# braindecode/sleeptransformer-replicated-sleepedf

## Resumen

SleepTransformer es una arquitectura de Transformer diseñada para la clasificación automática de fases del sueño a partir de señales EEG. Este repositorio contiene un checkpoint de replicación supervisada entrenado con el framework NeuralBench sobre el conjunto de datos Sleep-EDF (variante Kemp2000Analysis), dentro del proyecto BrainDecode. El modelo resuelve el problema de la estadificación automática del sueño (sleep staging), una tarea clínica en la que cada época de registro EEG debe asignarse a una fase concreta (despierto, N1, N2, N3, REM).

El checkpoint se ha entrenado desde cero con inicialización aleatoria, sin pesos preentrenados, y cuenta con 7.668.997 parámetros totales. La ventana de entrada es de 600 segundos a 100 Hz, y la evaluación se realiza con una partición cross-subject (validación 0,2, test 0,2). Su relevancia radica en que sirve como referencia reproducible y auditable del pipeline NeuralBench para la tarea `_sleep_stage_seq2seq`, con métricas documentadas y trazabilidad completa de commits y configuración.

La ficha describe un artefacto de investigación recién publicado (31 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta. No es un modelo de lenguaje: es un modelo de series temporales biomédicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SleepTransformer, seq2seq de estadificación del sueño) |
| Parametros totales | 7.668.997 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 600,0 s a 100 Hz (60.000 muestras EEG por entrada) |
| Tipos de cuantizacion | No disponible (checkpoint en precisión nativa de PyTorch Lightning) |
| Idiomas soportados | No aplica (señal EEG; el campo de idiomas no está informado) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 30,76 MB); configuración en `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SleepTransformer descrita en el artículo de IEEE Transactions on Biomedical Engineering (2022), orientada a la estadificación del sueño con interpretabilidad y cuantificación de incertidumbre. Opera sobre secuencias de épocas EEG: con `sfreq=100.0 Hz`, `start=0.0 s` y `duration=600.0 s`, cada entrada cubre una ventana de 600 segundos. La tarea configurada en NeuralBench es `_sleep_stage_seq2seq`, es decir, una salida secuencial de fases del sueño.

El entrenamiento se realizó **desde cero** con inicialización aleatoria, sin cargar pesos preentrenados de ningún modelo previo. La optimización empleó hasta 50 épocas con early stopping de paciencia 10 monitorizando `val/bal_acc`. La partición de datos es cross-subject, mediante `SklearnSplit` agrupando por `subject` con validación 0,2 y test 0,2. El checkpoint subido corresponde a la semilla 34, seleccionada como la mejor de una ejecución de tres semillas (33, 34, 35) en el experimento `wave2b-fix/sleeptransformer_seq2seq`. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO, que en cualquier caso no aplican a esta tarea supervisada.

## Capacidades

- Clasificación secuencial de fases del sueño sobre señales EEG (tarea `_sleep_stage_seq2seq`).
- Procesamiento de ventanas largas de 600 segundos a 100 Hz.
- Inferencia con estimación de incertidumbre, capacidades heredadas de la arquitectura SleepTransformer original.
- Evaluación estandarizada bajo partición cross-subject.
- Reproducibilidad completa: commits de `neuralbench`/`neuraltrain` y `braindecode` documentados, más `config.yaml` con la configuración íntegra.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- **Investigación en estadificación del sueño**: punto de partida reproducible para comparar arquitecturas bajo el protocolo NeuralBench. El checkpoint incluye configuración y métricas por semilla, lo que permite auditar experimentos.
- **Línea base en nuevos datasets EEG**: usar este checkpoint como referencia al evaluar otros conjuntos de datos clínicos con protocolos de partición controlados.
- **Estudios de robustez cross-subject**: la partición cross-subject por `subject` hace que el modelo sea adecuado para medir generalización entre pacientes, un escenario habitual en validación clínica.
- **Evaluación de pipelines de preprocessing**: al estar fijados `sfreq`, `start` y `duration`, el modelo sirve para validar la coherencia del tratamiento de señales en pipeline de electroencefalografía.
- **Análisis de incertidumbre en clasificación biomédica**: la arquitectura base incorpora cuantificación de incertidumbre, útil en estudios donde es crítico detectar fases ambiguas.
- **Control de deriva en modelos fundacionales**: la nota de protocolo advierte de que los modelos entrenados desde cero sin pesos liberados suelen rendir cerca del azar; este checkpoint sirve como control frente a modelos preentrenados.
- **Reproducción de experimentos de investigación**: el SHA256 del checkpoint y los commits concretos permiten reproducir exactamente la evaluación descrita.

## Benchmarks y rendimiento

Métricas obtenidas en NeuralBench sobre Sleep-EDF (Kemp2000Analysis), split cross-subject:

| Metrica | Semilla subida (34) | Media ± desviación típica (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,7145 | 0,7316 ± 0,0148 |
| `test/bal_acc` | 0,7339 | 0,7289 ± 0,0062 |
| `test/f1_score_macro` | 0,6696 | 0,6671 ± 0,0048 |
| `test/f1_score_micro` | 0,7145 | 0,7316 ± 0,0148 |
| `test/auroc` | 0,9168 | 0,9192 ± 0,0028 |
| `test/auprc` | 0,7371 | 0,7467 ± 0,0121 |
| `test/loss` | 2,4044 | 2,3857 ± 0,0339 |
| `val/bal_acc` | 0,7601 | 0,7622 ± 0,0045 |

La model card menciona referencias a benchmarks del artículo original sobre SHHS (5.791 sujetos, EEG C4-A1 a 100 Hz, L=21 épocas) y SleepEDF-78 (78 sujetos, Fpz-Cz a 100 Hz, desde cero frente a preentrenado con SHHS), pero no se han incluido números concretos de esas tablas en la información proporcionada.

## Requisitos de hardware

- **Inferencia**: el checkpoint ocupa 30,76 MB; con 7,7 millones de parámetros es viable en la inmensa mayoría de GPUs, incluida T4, RTX 3060 o superiores.
- **Entrenamiento**: la ventana de 60.000 muestras por entrada hace que el coste memoria dependa del batch; model card no indica requisitos explícitos, por lo que se recomienda GPU de 16 GB o superior (V100, A10, RTX 4080) para reproducir el entrenamiento completo.
- **Despliegue**: al tratarse de un checkpoint de PyTorch Lightning, el despliegue natural es vía PyTorch. No se documentan opciones como ONNX, GGUF, vLLM ni llama.cpp, que en general no aplican a un modelo Biomédico de series temporales.
- **Latencia y throughput**: no disponibles.
- **Cabe en GPU consumer**: sí, con 30,76 MB de peso y ~7,7 M parámetros la inferencia debe ser muy ligera; sin medidas experimentales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepTransformer replicado (este) | 7.668.997 | 600 s a 100 Hz | `test/bal_acc` 0,7339 (semilla 34) | MIT | Repositorio HF |
| SleepTransformer original | No disponible | L=21 epochs (630 s) | Referencias del paper no incluidas con números | No disponible | Paper (DOI TBME 2022) |
| Modelos NeuralBench para la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card solo cita el artículo original y los datasets de referencia; no incluye comparativas con otros modelos equivalentes de la misma tarea o mismo tamaño. Por tanto, no disponible comparativa detallada.

## Limitaciones y advertencias

- **Modelo de investigación, no de producción**: entrenado desde cero en un único benchmark, con métricas de test por debajo de la precisión habitual en entornos clínicos supervisados; la model card solo describe métricas `acc`, `bal_acc` y métricas derivadas.
- **Comparabilidad limitada**: NeuralBench emplea pipelines de preprocessing estandarizados y particiones cross-subject; la model card advierte explícitamente que los resultados no son comparables con configuraciones within-subject o dependientes de sujeto del artículo original.
- **Sobreajuste al dominio**: la tarea `_sleep_stage_seq2seq` asume 100 Hz y ventanas de 600 s; aplicaciones con otra frecuencia de muestreo o duración requieren rediseño.
- **Número de semillas bajo**: la evaluación se basa en 3 semillas, por lo que la desviación típica reportada no da intervalos de confianza amplios.
- **Sin pesos preentrenados**: la inicialización aleatoria significa que este modelo no incorpora capacidades transferidas; la model card indica que los modelos entrenados desde cero sin pesos liberados suelen rendir cerca del azar en contextos evaluados.
- **Cero métricas publicadas en el repo**: descargas y likes nulos al momento de la consulta; no hay evidencia de uso externo.
- **Licencia MIT**: permite uso comercial y modificación sin restricciones significativas, con atribución y sin garantía.
- **Naturaleza de los datos**: se trata de señal EEG biomédica; su uso en cualquier decisión clínica requiere validación regulatoria externa que no cubre el repositorio.

## Enlaces

- Repositorio: https://huggingface.co/braindecode/sleeptransformer-replicated-sleepedf
- Paper original: https://doi.org/10.1109/TBME.2022.3147187
- PR de BrainDecode asociado: https://github.com/braindecode/braindecode/pull/1997 (según identificación `braindecode/braindecode#1997`)
- Commits de referencia en la model card: `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain), `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode)
- Archivos del estado del arte: no se han encontrado más enlaces en la información disponible.
