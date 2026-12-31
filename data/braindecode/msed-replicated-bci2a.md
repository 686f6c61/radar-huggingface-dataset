# braindecode/msed-replicated-bci2a

## Resumen

MSED (Replicated on BCI Competition IV-2a) es un checkpoint de replicación supervisada del modelo MSED, un detector de eventos de sueño multimodal publicado originalmente en IEEE Transactions on Biomedical Engineering (2023) por el grupo de Neergaard. En esta variante, el modelo se ha reentrenado desde cero con el framework NeuralBench sobre el conjunto de datos BCI Competition IV-2a (Tangermann2012Review), una tarea de imaginación motora con señales EEG.

El modelo forma parte del proyecto BrainDecode, una biblioteca open source para decodificación de señales neuronales. El checkpoint contiene 2.859.370 parámetros totales y se distribuye en formato PyTorch Lightning (`best.ckpt`, 11,51 MB) junto con la configuración completa de NeuralBench en `config.yaml`. La relevancia de este artefacto es metodológica: documenta una replicación reproducible con protocolo estandarizado de preprocesado y partición cruzada por sujeto (val=0,2, test=0,2), lo que permite auditar el rendimiento real de la arquitectura MSED fuera del entorno del paper original.

El resultado obtenido es bajo: precisión de test de 0,3455 (media de 3 semillas: 0,3084 ± 0,0322) sobre 4 clases, lo que sitúa al modelo cerca del azar en este protocolo. La propia model card advierte de que los resultados no son comparables con configuraciones intra-sujeto del paper y que los modelos entrenados desde cero sin pesos preentrenados liberados suelen rendir cerca del azar.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MSED (detector de eventos basado en redes neuronales para señales fisiológicas; detalles de capas no disponibles) |
| Parámetros totales | 2.859.370 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (señales EEG: ventana de 3,0 s a 120 Hz, inicio en 2,5 s) |
| Tipos de cuantización | no disponible (checkpoint PyTorch Lightning en precisión original) |
| Idiomas soportados | no disponible (modelo sobre señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`) y `config.yaml` |

## Arquitectura y entrenamiento

MSED es una arquitectura de detección de eventos diseñada para análisis clínico de sueño, con soporte multimodal según el paper de referencia (IEEE TBME 2023). En esta replicación concreta, el modelo se ha entrenado desde cero con inicialización aleatoria, sin cargar los pesos preentrenados del repositorio upstream (disponibles en GitHub bajo licencia MIT). La tarea adaptada es imaginación motora sobre BCI Competition IV-2a.

El protocolo de entrenamiento utiliza NeuralBench con una partición cruzada por sujeto (`SklearnSplit` sobre `subject`, val=0,2, test=0,2), ventana de 3,0 s con inicio en 2,5 s a `sfreq=120,0 Hz`, hasta 40 épocas y early stopping con paciencia 10 sobre `val/bal_acc`. Se sube el mejor checkpoint de una ejecución de 3 semillas (33, 34, 35), concretamente la semilla 35. Los commits de referencia son `neuralbench`/`neuraltrain` en `a70d83f5...` y `braindecode` en `7b062b84...`.

## Capacidades

- Clasificación de señales EEG en 4 clases de imaginación motora (dataset BCI Competition IV-2a).
- Detección de eventos sobre ventanas temporales de 3,0 s a 120 Hz.
- Inferencia reproducible con configuración estandarizada de NeuralBench.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación reproducible en decodificación EEG: el checkpoint sirve como línea base auditable para comparar arquitecturas sobre BCI Competition IV-2a bajo el mismo preprocesado y partición.
- Auditoría de protocolos de evaluación: permite verificar el impacto de particiones cruzadas por sujeto frente a configuraciones intra-sujeto.
- Desarrollo de interfaces cerebro-computadora (BCI): punto de partida para experimentar con imaginación motora en entornos controlados de laboratorio, aunque el rendimiento actual (0,3455 de precisión en 4 clases) limita su uso directo.
- Benchmarking de frameworks: útil para validar el pipeline NeuralBench/BrainDecode con un modelo pequeño (2,86 M de parámetros) y un checkpoint de 11,51 MB.
- Docencia y formación: ejemplo práctico de entrenamiento de modelos sobre señales fisiológicas con PyTorch Lightning y particiones reproducibles.
- Estudio de brechas de generalización: la diferencia entre los resultados del paper (configuración intra-sujeto) y esta replicación (cross-subject) sirve para analizar el efecto del protocolo en el rendimiento.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el test de BCI Competition IV-2a:

| Métrica | Semilla 35 (subida) | Media ± desv. (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3455 | 0,3084 ± 0,0322 |
| `test/bal_acc` | 0,3455 | 0,3084 ± 0,0322 |
| `test/f1_score_macro` | 0,3448 | 0,3073 ± 0,0325 |
| `test/f1_score_micro` | 0,3455 | 0,3084 ± 0,0322 |
| `test/auroc` | 0,6283 | 0,5845 ± 0,0391 |
| `test/auprc` | 0,3488 | 0,3149 ± 0,0297 |
| `test/loss` | 1,3446 | 1,4325 ± 0,1272 |
| `val/bal_acc` | 0,3290 | 0,3235 ± 0,0088 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. La model card menciona benchmarks del paper original sobre MrOS Sleep Study (Tabla IV) pero los valores no aparecen en el contenido disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (checkpoint de 11,51 MB, 2,86 M de parámetros); cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; CPU suficiente para inferencia. Cualquier GPU desde GTX 10xx o superior es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer actual e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch Lightning (formato nativo del checkpoint), BrainDecode; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de imaginación motora sobre BCI Competition IV-2a) con métricas o configuración equivalentes.

## Limitaciones y advertencias

- Rendimiento cercano al azar: con 4 clases, una precisión de 0,3084 ± 0,0322 en la media de 3 semillas indica capacidad discriminativa muy limitada en el protocolo cross-subject.
- Los resultados no son comparables con los del paper original (configuración intra-sujeto o dependiente del sujeto).
- El modelo se entrenó desde cero, sin cargar los pesos preentrenados de MSED; la model card advierte de que este tipo de modelos sin pesos preentrenados rinden habitualmente cerca del azar.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo.
- No se han publicado análisis de sesgos ni de robustez frente a artefactos EEG.
- Es un artefacto de investigación y replicación, no un modelo listo para producción clínica.
- Licencia MIT: permite uso comercial, pero con las cautelas de rendimiento y validación clínica señaladas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/msed-replicated-bci2a
- Paper MSED: https://doi.org/10.1109/TBME.2023.3252368
- Pesos upstream (GitHub): https://github.com/neergaard/msed/blob/9b6eedc59affb737a4ac49df888b2ae64ad7a209/models/splitstream/weights.pth
- Issue/PR de referencia BrainDecode: https://github.com/braindecode/braindecode/pull/2011
