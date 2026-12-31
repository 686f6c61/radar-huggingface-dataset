# braindecode/mhanet-replicated-bci2a

## Resumen

MHANet (Replicated on BCI Competition IV-2a) es un checkpoint de replicación supervisada del modelo MHANet, una red de atención híbrida multi-escala propuesta originalmente para detección de atención auditiva (paper IJCAI 2025). Este checkpoint en concreto se ha entrenado desde cero con la librería NeuralBench sobre el dataset BCI Competition IV-2a, una tarea clásica de imaginería motora con señales EEG, y lo publica el proyecto braindecode dentro de la implementación correspondiente a la PR `braindecode/braindecode#2141`.

No es un modelo de lenguaje ni un modelo generativo: es un clasificador de señales EEG de tamaño muy reducido (5.636 parámetros totales) orientado a investigación en interfaces cerebro-computador (BCI). Su relevancia es metodológica: sirve como referencia reproducible de una arquitectura reciente aplicada a un protocolo estandarizado de NeuralBench, con split cruzado entre sujetos y métricas públicas.

El modelo se entrenó con 60 épocas máximas, parada temprana con paciencia 15 sobre `val/bal_acc`, ventana de 3,0 s a 128 Hz con inicio en 2,5 s, y se sube el mejor checkpoint de 3 semillas (semilla 33). Los resultados quedan cerca del azar en precisión (0,47 en el mejor seed, 0,43 de media), algo que el propio autor advierte por el régimen de entrenamiento desde cero y evaluación cross-subject.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MHANet (Multi-Scale Hybrid Attention Network) |
| Parametros totales | 5.636 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de ventanas EEG de 3,0 s a 128 Hz) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning, ~0,05 MB) |
| Idiomas soportados | no disponible (modelo no lingüístico; tarea de EEG) |
| Licencia | MIT |
| Formato de pesos | `best.ckpt` (PyTorch Lightning); config en `config.yaml` |

## Arquitectura y entrenamiento

MHANet es una red de atención híbrida multi-escala según el paper de referencia (IJCAI 2025) sobre detección de atención auditiva. En esta replicación se aplica a la tarea de imaginería motora del dataset BCI Competition IV-2a (referencia Tangermann2012Review). El modelo se inicializa aleatoriamente desde cero, sin cargar pesos preentrenados, y se entrena con NeuralBench con un split cruzado por sujeto (`SklearnSplit` por `subject`, con `val=0.2` y `test=0.2`). Las señales se procesan a 128 Hz, con ventana de 3,0 s que comienza en 2,5 s.

La optimización se realizó hasta 60 épocas con parada temprana de paciencia 15 monitorizando `val/bal_acc`. Se ejecutaron tres semillas (33, 34 y 35); el checkpoint subido corresponde a la mejor ejecución (semilla 33). La replicación está vinculada a la PR `braindecode/braindecode#2141` y a los commits de `neuralbench`/`neuraltrain` (`a70d83f...`) y `braindecode` (`7b062b8...`). No hay datos publicados aquí sobre volumen de datos, composición del dataset ni técnicas de regularización específicas más allá de las que aporta NeuralBench.

## Capacidades

- Clasificación multiclase de señales EEG de imaginería motora (4 clases en BCI Competition IV-2a: mano izquierda, mano derecha, pies, lengua).
- Procesamiento de ventanas de 3,0 s a 128 Hz con inicio en 2,5 s; el modelo devuelve puntuaciones de clase.
- Integración en flujos de NeuralBench / braindecode para evaluación reproducible.
- Checkpoint compatible con PyTorch Lightning (`best.ckpt`).
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni decodificación especulativa.

## Casos de uso

- Reproducción de experimentos en BCI: el checkpoint permite validar el pipeline de NeuralBench sobre BCI Competition IV-2a tanto en configuración como en métricas, útil para investigaciones comparativas en interfaces cerebro-computador.
- Línea base para comparación de arquitecturas: al ser una replicación cross-subject, sirve como referencia para contrastar nuevos modelos cerebro-computador bajo el mismo protocolo y split.
- Investigación sobre atención híbrida multi-escala aplicada a señales biomédicas: los pesos muestran cómo se comporta MHANet reentrenado desde cero en un dominio distinto al del paper original (auditivo vs. imaginería motora).
- Experimentos reproducibles en CI: dado el tamaño mínimo (~0,05 MB) y la licencia MIT, el checkpoint se puede usar como test de integración en pipelines que validen braindecode y NeuralBench.
- Educación sobre evaluación rigurosa en BCI: el ejemplo ilustra claramente la diferencia entre métricas near-chance en cross-subject y lo que reportan papers con splits within-subject.
- Prototipado en laboratorio: por su reducido número de parámetros, encaja como modelo de partida para adaptación a nuevos datasets EEG con fine-tuning, sin requisitos de hardware relevantes.

## Benchmarks y rendimiento

| Metrica | Seed subida (33) | Media ± desviacion (3 seeds) |
|---|---:|---:|
| `test/acc` | 0,4705 | 0,4280 ± 0,0379 |
| `test/bal_acc` | 0,4705 | 0,4280 ± 0,0379 |
| `test/f1_score_macro` | 0,4626 | 0,4048 ± 0,0502 |
| `test/f1_score_micro` | 0,4705 | 0,4280 ± 0,0379 |
| `test/auroc` | 0,7399 | 0,6996 ± 0,0372 |
| `test/auprc` | 0,4953 | 0,4480 ± 0,0432 |
| `test/loss` | 1,3407 | 1,4841 ± 0,1423 |
| `val/bal_acc` | 0,6510 | 0,5923 ± 0,0677 |

Los resultados del paper original sobre KUL, DTU y AVED (ventanas de decisión de 0,1 s, 1 s y 2 s, tabla 2) figuran sin valores numéricos en la información disponible, por lo que no se pueden contrastar con esta replicación en igualdad de condiciones. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible (el checkpoint mide ~0,05 MB y tiene 5.636 parámetros; el uso de VRAM en inferencia será mínimo).
- GPU recomendadas: no aplica realmente; CPU es suficiente para inferencia y entrenamiento de este tamaño de modelo. Cualquier GPU con PyTorch funcionará (A100, H100, RTX 4090, RTX 3090, T4 o consumo).
- Consumer GPU: cabe en cualquier GPU consumer actual y en la mayoría de portátiles con PyTorch; también en CPU.
- Despliegue: PyTorch / PyTorch Lightning; el flujo previsto es a través de braindecode y NeuralBench. No hay soporte específico documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador EEG de este tamaño).
- Latencia y throughput: no disponible. El autor advierte que en regímenes cross-subject desde cero los modelos foundations presentados sin pesos preentrenados se quedan cerca del azar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHANet replicated (este) | 5.636 | EEG, imaginería motora (3,0 s a 128 Hz) | test/acc 0,4705 (seed 33); 0,4280 ± 0,0379 (3 seeds) | MIT | HF (`braindecode/mhanet-replicated-bci2a`) |
| MHANet original (paper IJCAI 2025) | no disponible | Detección de atención auditiva (KUL, DTU, AVED) | Valores no disponibles en esta información | no disponible | no disponible |
| Otras replicaciones NeuralBench EEG | no disponible | EEG, tareas similares | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de valores comparables en la información proporcionada para otros checkpoints de la misma categoría; se recomienda comparar dentro del propio benchmark NeuralBench bajo el mismo protocolo.

## Limitaciones y advertencias

- Resultados cerca del azar en cross-subject (acc media 0,4280 sobre 4 clases) evidencian que el entrenamiento desde cero en este protocolo no produce un modelo utilizable en producción.
- Las métricas no son directamente comparables con las del paper original, que evalúa con splits within-subject o dependientes del sujeto y carga preprocesados distintos.
- Checkpoint altamente específico: ventana de 2,5 s a 5,5 s y sampling de 128 Hz. Cambiar frecuencia o desplazamiento requiere reentrenamiento o reajuste.
- Sin información de sesgos, robustez frente a artefactos o variabilidad entre sujetos más allá de la evaluación reportada.
- Riesgo de sobreajuste al dataset BCI Competition IV-2a; no hay garantía de generalización a otros datasets EEG.
- No es un modelo generativo, ni lenguaje, ni multimodal: no admite entradas de texto, tool calling ni agentes.
- Licencia MIT permite uso comercial, pero el uso clínico o en productos sanitarios requeriría validación regulatoria que excede lo que este checkpoint documenta.
- El autor indica explícitamente que el modelo se entrenó con solo 3 semillas, por lo que las desviaciones reportadas tienen baja potencia estadística.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/mhanet-replicated-bci2a
- Paper MHANet (IJCAI 2025): https://doi.org/10.24963/ijcai.2025/465
- PR braindecode: `braindecode/braindecode#2141` (MHANet)
- Repositorio braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`): no disponible URL directa en la información
- NeuralBench / neuraltrain (commit `a70d83f546228b706e474f8d3342e82c2894f63e`): no disponible URL directa en la información
