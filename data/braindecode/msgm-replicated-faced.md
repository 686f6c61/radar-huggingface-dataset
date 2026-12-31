# braindecode/msgm-replicated-faced

## Resumen

MSGM (Replicated on FACED) es un checkpoint de replicación supervisada del modelo MSGM (Multi-Scale Spatio-Temporal Graph Mamba), publicado por el equipo de braindecode dentro del ecosistema NeuralBench. Su propósito es servir como referencia reproducible para la tarea de reconocimiento de emociones a partir de señales EEG del dataset FACED (variante Chen2023Large), evaluada con un protocolo estandarizado de división predefinida entre sujetos.

El modelo se entrena desde cero con inicialización aleatoria, sin pesos preentrenados. Con solo 220.608 parámetros, es un modelo muy pequeño orientado a investigación, no a producción. La ventana de entrada es de 20 segundos a 200 Hz, y el resultado publicado es un `test/bal_acc` de 0,1644 para la semilla subyacente (media de 0,1415 ± 0,0214 en tres semillas), lo que indica un rendimiento cercano al azar en el protocolo cross-subject.

Su relevancia actual es metodológica: forma parte de una batería de replicaciones de NeuralBench que permite comparar arquitecturas EEG bajo un mismo pipeline de preprocesado y evaluación, y documenta explícitamente las diferencias entre los resultados del paper original y los obtenidos en evaluación estandarizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MSGM: Multi-Scale Spatio-Temporal Graph Mamba (grafo espacio-temporal + Mamba, según el paper referenciado) |
| Parametros totales | 220.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 20 s a 200 Hz (4.000 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (señales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 0,90 MB) + `config.yaml` |

## Arquitectura y entrenamiento

MSGM combina procesamiento multi-escala de señales EEG con grafos espacio-temporales y bloques tipo Mamba para modelar dependencias temporales, según describe el paper de referencia (Frontiers in Neuroscience, 2026). La entrada es una ventana de 20 segundos a 200 Hz, y la salida corresponde a la clasificación de emociones en el dataset FACED.

El entrenamiento de esta replicación se realizó desde cero con inicialización aleatoria, sin cargar pesos preentrenados, durante hasta 30 épocas con parada temprana (paciencia 10) monitorizando `val/bal_acc`. La semilla subyacente es la 33, mejor checkpoint de una ejecución de tres semillas (33, 34, 35) en `wave2-cpu/msgm_faced`. El pipeline utiliza la división train/val/test predefinida del estudio y los commits de `neuralbench`/`neuraltrain` `a70d83f...` y `braindecode` `7b062b...`.

## Capacidades

- Clasificación de emociones a partir de señales EEG multicanal (tarea `emotion` del dataset FACED).
- Procesamiento de ventanas de señal de 20 s a 200 Hz con preprocesado estandarizado de NeuralBench.
- Inferencia ligera: 220.608 parámetros, apta para ejecución en CPU.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente o multilingües.

## Casos de uso

- Evaluación reproducible de arquitecturas EEG: el checkpoint permite reproducir la métrica publicada de MSGM sobre FACED bajo el protocolo NeuralBench, útil para validar pipelines de investigación.
- Línea base para modelos de BCI emocional: sirve como referencia con la que comparar arquitecturas más grandes o preentrenadas en tareas de reconocimiento de emociones.
- Integración en pipelines de braindecode: los archivos `best.ckpt` y `config.yaml` se cargan directamente con las utilidades de braindecode y NeuralBench para pruebas de regresión.
- Estudio de generalización cross-subject: permite analizar el comportamiento de un modelo entrenado desde cero cuando los sujetos de test no aparecen en entrenamiento.
- Docencia y prototipado en neurotecnología: ejemplo completo y ligero de un flujo de trabajo que abarca datos EEG, configuración de entrenamiento y métricas.
- Auditoría metodológica de publicaciones: facilita contrastar los resultados del paper original (configuración subject-independent con rPSD multiescala) con la replica estandarizada de NeuralBench.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre FACED (Chen2023Large, tarea `emotion`):

| Metrica | Semilla subyacente (33) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,1644 | 0,1415 ± 0,0214 |
| `test/bal_acc` | 0,1644 | 0,1415 ± 0,0214 |
| `test/f1_score_macro` | 0,1476 | 0,1267 ± 0,0180 |
| `test/f1_score_micro` | 0,1644 | 0,1415 ± 0,0214 |
| `test/auroc` | 0,5478 | 0,5390 ± 0,0090 |
| `test/auprc` | 0,1446 | 0,1407 ± 0,0034 |
| `test/loss` | 2,2712 | 2,2751 ± 0,0331 |
| `val/bal_acc` | 0,2644 | 0,2594 ± 0,0065 |

No se han publicado resultados de benchmarks del paper original en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia; el checkpoint ocupa 0,90 MB.
- GPU recomendadas: no requiere GPU; ejecución en CPU es suficiente dado el tamaño del modelo.
- Cabe en cualquier GPU de consumo, integrada o incluso en CPU.
- Opciones de despliegue: PyTorch Lightning / braindecode con el checkpoint `best.ckpt` y `config.yaml`; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado resultados de modelos comparables en la información disponible. El paper de referencia menciona evaluaciones de MSGM en SEED y THU-EP además de FACED, pero sin valores numéricos en la información suministrada. Alternativas como EEGNet, LaBraM, BIOT o Conformer EEG serían candidatas naturales en la misma categoría (EEG, emociones, cross-subject), pero no hay datos que permitan compararlas aquí.

## Limitaciones y advertencias

- Rendimiento cercano al azar: `test/bal_acc` de 0,1644 (0,1415 ± 0,0214 en tres semillas) y AUROC de 0,5478; no apto para uso clínico ni aplicación real sin reentrenamiento y validación.
- Los resultados de NeuralBench no son directamente comparables con los del paper (evaluación subject-independent con rPSD multiescala frente a configuraciones within-subject o subject-dependent).
- Entrenado desde cero sin pesos preentrenados: la model card advierte explícitamente que los modelos fundacionales entrenados desde cero sin pesos liberados suelen rendir cerca del azar en este protocolo.
- Sesgos conocidos: no documentados; sin embargo, FACED proviene de un conjunto limitado de sujetos y grabaciones, lo que introduce riesgo de sobreajuste a la idiosincrasia de la cohorte.
- Riesgo de alucinación: no aplica en el sentido generativo; sí existe riesgo de falsas predicciones de emoción sin calibración.
- Licencia MIT: permite uso comercial y modificación, sin restricciones adicionales documentadas; el autor no ofrece garantías.
- Caveats para producción: sin cuantizaciones publicadas, sin benchmarks en tareas distintas de FACED y sin validación externa; es un artefacto de investigación.
- Fecha de creación y actualización del repositorio: 31 de diciembre de 2026, sin descargas ni likes por el momento.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/msgm-replicated-faced
- Repositorio braindecode (issue/PR #2130): https://github.com/braindecode/braindecode/pull/2130
- Paper MSGM (Frontiers in Neuroscience, 2026): https://doi.org/10.3389/fnins.2026.1665145
