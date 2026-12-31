# braindecode/fnirscnn2a-replicated-shin2017-ma

## Resumen

FNIRSCNN2a es una red neuronal convolucional para la clasificación de señales de espectroscopía funcional de infrarrojo cercano (fNIRS) en tareas de aritmética mental. Lo desarrolla el proyecto BrainDecode (organización `braindecode` en Hugging Face) como checkpoint de replicación supervisada de la clase `FNIRSCNN2a` incluida en el repositorio BrainDecode (PR #2028). El modelo se entrena desde cero con el framework NeuralBench sobre el conjunto de datos Shin 2017 fNIRS Mental Arithmetic (Shin2017OpenFnirs), con una tarea binaria de aritmética mental.

Con 95.714 parámetros totales y una ventana de 10 segundos muestreada a 5 Hz, se trata de un modelo muy ligero orientado a la investigación en interfaces cerebro-computadora (BCI) y neurociencia, no a generación de texto ni a tareas de lenguaje. Su relevancia radica en que sirve como referencia reproducible y estandarizada (split cross-subject, métricas de NeuralBench) para comparar arquitecturas de clasificación fNIRS; se publica bajo licencia MIT y con semilla fija para facilitar la replicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (FNIRSCNN2a, clase BrainDecode; detalles de capas no disponibles) |
| Parametros totales | 95.714 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 10,0 s a 5,0 Hz (50 muestras por ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de clasificación de señales, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 0,39 MB) + `config.yaml` de NeuralBench/`exca` |

## Arquitectura y entrenamiento

La arquitectura es `FNIRSCNN2a`, una red convolucional definida en BrainDecode (PR #2028), con 95.714 parámetros totales. El modelo se entrenó desde cero, con inicialización aleatoria y sin pesos preentrenados, mediante el framework NeuralBench. La tarea es clasificación de aritmética mental sobre el dataset Shin 2017 fNIRS Mental Arithmetic (Shin2017OpenFnirs), con ventanas de 10,0 s a una frecuencia de muestreo de 5,0 Hz.

El protocolo de evaluación usa un split cross-subject (`SklearnSplit` por `subject`, con val=0,2 y test=0,2). El entrenamiento se extendió hasta 100 épocas con early stopping de paciencia 20 sobre `val/bal_acc`. El checkpoint publicado corresponde a la semilla 35, la mejor de una ejecución de 3 semillas (33, 34, 35) en `wave2a-fix/fnirscnn2a_ma`. No se indica en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación binaria de señales fNIRS para la tarea de aritmética mental (mental_arithmetic).
- Procesamiento de ventanas de señal de 10 segundos a 5 Hz.
- Evaluación estandarizada bajo el framework NeuralBench (accuracy, balanced accuracy, F1 macro/micro, AUROC, AUPRC, loss).
- Entrenamiento reproducible con semilla fija y config completa (`config.yaml`).
- No dispone de capacidades de generación de texto, razonamiento multimodal, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en BCI: usar el checkpoint como línea base reproducible para tareas de aritmética mental con fNIRS y comparar nuevas arquitecturas bajo el mismo protocolo cross-subject de NeuralBench.
- Clasificación de carga cognitiva en laboratorio: el modelo procesa ventanas de 10 s a 5 Hz, adecuadas para detectar cambios de carga mental durante tareas aritméticas en entornos experimentales controlados.
- Evaluación de arquitecturas CNN ligeras: con 95.714 parámetros sirve como referencia de bajo coste para medir el impacto de arquitecturas más grandes en el mismo dataset.
- Reproducción de experimentos: el `config.yaml` y los commits fijados de `neuralbench`/`neuraltrain` y `braindecode` permiten reproducir exactamente el entrenamiento (semilla 35).
- Integración en pipelines de neurociencia con BrainDecode: el checkpoint es cargable desde la librería BrainDecode, lo que facilita su uso dentro de flujos de preprocesado y evaluación estándar.
- Docencia y formación en decodificación fNIRS: como ejemplo mínimo, reproducible y bajo licencia MIT para ilustrar el flujo completo de entrenamiento y evaluación de un modelo CNN en señales cerebrales.

## Benchmarks y rendimiento

Resultados de NeuralBench reportados en la model card para la tarea `mental_arithmetic` (Shin 2017 fNIRS Mental Arithmetic), split cross-subject:

| Metrica | Semilla 35 (publicada) | Media ± desv. (3 semillas) |
|---|---:|---:|
| test/acc | 0,6639 | 0,6472 ± 0,0242 |
| test/bal_acc | 0,6639 | 0,6472 ± 0,0242 |
| test/f1_score_macro | 0,6614 | 0,6403 ± 0,0315 |
| test/f1_score_micro | 0,6639 | 0,6472 ± 0,0242 |
| test/auroc | 0,7171 | 0,7116 ± 0,0114 |
| test/auprc | 0,7021 | 0,6998 ± 0,0172 |
| test/loss | 0,6430 | 0,6515 ± 0,0074 |
| val/bal_acc | 0,6917 | 0,6870 ± 0,0080 |

No se han publicado resultados de benchmarks de modelos comparables en la información disponible; la model card menciona un benchmark del paper (LABNIRS Motor Execution, 34 pares de optodos, HbO+HbR apilados = 68 canales, ventana de 10 s = 257 muestras), pero no incluye el valor numérico.

## Requisitos de hardware

- VRAM estimada: despreciable; el checkpoint ocupa 0,39 MB y el modelo tiene 95.714 parámetros, por lo que cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU (cualquier portátil actual) y en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no se necesita.
- Cabe en consumer GPU: sí, con enorme margen (peso del modelo en memoria del orden de megabytes).
- Opciones de despliegue: inferencia con PyTorch Lightning / BrainDecode; no se reportan exportaciones a GGUF, ONNX ni vLLM/TGI (no disponibles en la información).
- Latencia y throughput: no disponibles; con 95.714 parámetros sobre ventanas de 50 muestras se espera latencia mínima en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible. La ficha solo referencia la propia arquitectura `FNIRSCNN2a` de BrainDecode (PR #2028) y el paper original de CNN para fNIRS (Biomed. Opt. Express, 2017), sin métricas comparativas de otros modelos bajo el mismo protocolo.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| FNIRSCNN2a (replicated, Shin2017-ma) | 95.714 | 10,0 s @ 5,0 Hz | MIT | Hugging Face (braindecode) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Campo de aplicación muy restringido: clasificación binaria de aritmética mental con fNIRS; no es un modelo de lenguaje ni multimodal.
- Los resultados de NeuralBench se obtienen con preprocesado estandarizado y split cross-subject, por lo que no son directamente comparables con configuraciones within-subject o subject-dependent del paper original.
- Según la propia model card, los modelos entrenados desde cero sin pesos preentrenados publicados a menudo rinden cerca del azar; el rendimiento (~0,65 de balanced accuracy) debe interpretarse con cautela.
- Riesgo de sobreajuste a las condiciones experimentales del dataset Shin 2017 y a la ventana fija de 10 s a 5 Hz.
- No se reportan sesgos, evaluación demográfica ni robustez fuera de las condiciones del estudio.
- Licencia MIT: permite uso comercial, pero no hay declaraciones de idoneidad clínica; no debe usarse en aplicaciones médicas o diagnósticas sin validación adicional.
- El tamaño del repo indicado es 0,0 GB (aunque se reporta un checkpoint de 0,39 MB) y las descargas/likes son 0; el modelo no tiene validación independiente en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/fnirscnn2a-replicated-shin2017-ma
- Paper de referencia (Biomed. Opt. Express 8(9), 4169-4187, 2017): https://pmc.ncbi.nlm.nih.gov/articles/PMC5599227/
- Pull request de BrainDecode para `FNIRSCNN2a`: https://github.com/braindecode/braindecode/pull/2028
- Commit de BrainDecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de neuralbench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
