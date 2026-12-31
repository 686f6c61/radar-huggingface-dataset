# braindecode/deepsyncnet-replicated-bci2a

## Resumen

DeepSyncNet (Replicated on BCI Competition IV-2a) es un checkpoint de replicación supervisada del modelo DeepSyncNet, publicado por el proyecto braindecode dentro del marco de evaluación NeuralBench. Se trata de un modelo de deep learning para decodificación de señales EEG en tareas de imaginación motora (motor imagery), entrenado y evaluado sobre el conjunto de datos BCI Competition IV-2a (Tangermann2012Review).

El modelo se entrenó desde cero (inicialización aleatoria, sin pesos preentrenados) con un protocolo estandarizado de NeuralBench: ventana de 3,0 s con inicio en 2,5 s, frecuencia de muestreo de 120,0 Hz y partición cross-subject (SklearnSplit por sujeto, con val=0,2 y test=0,2). El checkpoint subido corresponde a la semilla 35, la mejor de una ejecución de 3 semillas (33, 34, 35).

Su relevancia es metodológica: sirve como referencia reproducible de una replicación bajo condiciones estandarizadas de NeuralBench, donde los resultados no son directamente comparables con configuraciones del paper original (within-subject o dependientes del sujeto). El modelo tiene 148.171.476 parámetros totales y el repositorio ocupa aproximadamente 0,6 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSyncNet (red de fusión sincronizada profunda para BCI; detalles internos no disponibles en la model card) |
| Parametros totales | 148.171.476 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada EEG con ventana de 3,0 s, inicio en 2,5 s, sfreq 120,0 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de señales EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 592,88 MB) + `config.yaml` |

## Arquitectura y entrenamiento

DeepSyncNet es una red de fusión sincronizada profunda propuesta en el paper "DeepSyncNet: Deep Synchronized Fusion Network for EEG-fNIRS Multimodal BCI" (Biomed. Signal Process. Control 2026, DOI 10.1016/j.bspc.2025.109100). La model card no detalla la arquitectura interna (capas, mecanismos de atención o bloques de fusión), por lo que no se dispone de esa información.

El entrenamiento se realizó desde cero con inicialización aleatoria y sin pesos preentrenados, usando NeuralBench y `exca` sobre BCI Competition IV-2a en tarea de motor imagery. Se optimizó hasta 8 épocas con early stopping de paciencia 3 sobre `val/bal_acc`. La partición fue cross-subject (SklearnSplit por sujeto, val=0,2, test=0,2). Commits de referencia: `neuralbench`/`neuraltrain` en `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` en `7b062b84f0b71730967f36e7dde620da3a297d75`. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de señales EEG en tareas de imaginación motora (motor imagery) sobre BCI Competition IV-2a.
- Procesamiento de ventanas EEG de 3,0 s a 120,0 Hz con inicio en 2,5 s.
- Evaluación cross-subject bajo protocolo estandarizado de NeuralBench.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Replicación y verificación de resultados: el checkpoint permite reproducir las métricas publicadas de NeuralBench para DeepSyncNet sobre BCI Competition IV-2a con la semilla 35, facilitando la auditoría de experimentos.
- Línea base en investigación de BCI: sirve como referencia cross-subject para comparar nuevos modelos de decodificación de imaginación motora bajo el mismo protocolo de preprocesado y partición.
- Desarrollo de pipelines de evaluación estandarizados: el `config.yaml` y los commits fijados permiten integrar el modelo en flujos reproducibles de NeuralBench/exca.
- Estudio de generalización cross-subject: al estar entrenado con partición por sujeto, es útil para analizar el rendimiento de modelos entrenados desde cero sin pesos preentrenados.
- Docencia y formación en decodificación EEG: ejemplo práctico de entrenamiento y evaluación de una red profunda sobre un dataset BCI de referencia.
- Punto de partida para fine-tuning: al ser un checkpoint PyTorch Lightning con licencia MIT, puede reutilizarse como inicialización en experimentos posteriores (no verificado en la model card).

## Benchmarks y rendimiento

Métricas obtenidas en NeuralBench sobre BCI Competition IV-2a (motor imagery), semilla 35 y media de 3 semillas:

| Metrica | Semilla 35 (subida) | Media ± desv. (n=3) |
|---|---:|---:|
| `test/acc` | 0,3880 | 0,3643 ± 0,0346 |
| `test/bal_acc` | 0,3880 | 0,3643 ± 0,0346 |
| `test/f1_score_macro` | 0,3750 | 0,3509 ± 0,0387 |
| `test/f1_score_micro` | 0,3880 | 0,3643 ± 0,0346 |
| `test/auroc` | 0,6882 | 0,6813 ± 0,0207 |
| `test/auprc` | 0,4167 | 0,3980 ± 0,0266 |
| `test/loss` | 1,3186 | 1,3740 ± 0,1304 |
| `val/bal_acc` | 0,3672 | 0,3912 ± 0,0239 |

La model card incluye una sección de benchmarks del paper (TU Berlin Open-Access EEG+fNIRS, Shin et al. 2017, 29 sujetos, within-subject / 5-fold CV, Tabla 2) pero los valores no aparecen en la información proporcionada. Además, se advierte que los resultados de NeuralBench no son directamente comparables con configuraciones within-subject o dependientes del sujeto del paper.

## Requisitos de hardware

- Tamaño del checkpoint: 592,88 MB en `best.ckpt`; repositorio de 0,6 GB. Con 148,17 M de parámetros, la inferencia en precisión completa requiere aproximadamente 0,6 GB de VRAM solo para pesos, más activaciones.
- VRAM estimada para inferencia: alrededor de 1-2 GB en FP32 según tamaño de lote (estimación, no publicada en la model card).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente (estimación).
- Cabe en GPU consumer: sí, por tamaño de parámetros (estimación); no confirmado por el autor.
- Opciones de despliegue: PyTorch Lightning (formato nativo del checkpoint); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint está pensado para compararse con otros modelos de decodificación EEG bajo el protocolo NeuralBench, pero no se ofrecen resultados de terceros.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSyncNet (BCI2a, semilla 35) | 148.171.476 | ventana EEG 3,0 s a 120 Hz | test/acc 0,3880; AUROC 0,6882 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento cercano al azar: la propia model card advierte que los modelos fundacionales entrenados desde cero y sin pesos liberados suelen rendir cerca del azar; el `test/acc` de 0,3880 y el `test/bal_acc` de 0,3643 indican un rendimiento limitado.
- No comparabilidad con el paper: los resultados de NeuralBench usan preprocesado estandarizado y particiones cross-subject, por lo que no son directamente comparables con los resultados within-subject del paper original.
- Modelo de dominio específico: solo clasifica señales EEG de imaginación motora en BCI Competition IV-2a; no es un modelo de lenguaje ni generalista.
- Sin información de arquitectura interna: la model card no describe capas ni mecanismos, lo que dificulta su interpretación técnica.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no se especifican restricciones adicionales ni garantías.
- Checkpoint de una única semilla: la subida corresponde a la semilla 35; la variabilidad entre semillas es apreciable (desviación estándar de hasta 0,0387 en F1 macro).
- Sin datos de sesgos, alucinación ni robustez fuera del dataset evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/deepsyncnet-replicated-bci2a
- Paper de referencia: DeepSyncNet: Deep Synchronized Fusion Network for EEG-fNIRS Multimodal BCI (Biomed. Signal Process. Control 2026), DOI 10.1016/j.bspc.2025.109100
- PR de braindecode: braindecode/braindecode#2162
- Dataset: BCI Competition IV-2a (Tangermann2012Review)
- Repositorio braindecode (commit 7b062b84f0b71730967f36e7dde620da3a297d75): no disponible como URL en la información proporcionada
- NeuralBench / neuraltrain (commit a70d83f546228b706e474f8d3342e82c2894f63e): no disponible como URL en la información proporcionada
