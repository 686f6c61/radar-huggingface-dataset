# braindecode/neural2speech2-replicated-bci2a

## Resumen

Neural2Speech2 (replicated on BCI2a) es un checkpoint supervisado de replicación del modelo Neural2Speech2, publicado por el equipo de BrainDecode dentro del marco de evaluación NeuralBench. Se trata de un modelo de decodificación de señales EEG para tareas de imaginería motora sobre el conjunto de datos BCI Competition IV-2a (Tangermann2012Review), inspirado en la arquitectura del paper Neural2Speech (eLife 2025), que propone vías duales acústica y lingüística para decodificación de habla a partir de ECoG.

El checkpoint se ha entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) con 3.416.580 parámetros totales y evaluado con un esquema de validación cruzada entre sujetos (`SklearnSplit` por `subject`, val=0.2, test=0.2). El resultado es una referencia reproducible y reproducible de línea base más que un modelo listo para producción: la precisión balanceada de test es de 0,3628 (frente a 0,25 esperado por azar en una tarea de 4 clases), lo que refleja la dificultad intrínseca del protocolo cross-subject.

Es relevante ahora porque NeuralBench estandariza el preprocesado y las particiones para comparar foundation models de neurociencia de forma justa, y este repo documenta explícitamente los commits, semillas y métricas para reproducibilidad. No obstante, el propio autor advierte de que los resultados no son directamente comparables con configuraciones del paper dentro de cada sujeto (within-subject).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para EEG basada en Neural2Speech (vías duales acústica y lingüística según el paper original); detalles internos no disponibles en la model card |
| Parametros totales | 3.416.580 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de entrada: 3,0 s a 50 Hz (150 muestras), con inicio en 2,5 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de decodificación neural, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 13,69 MB) y `config.yaml` de NeuralBench / `exca` |

## Arquitectura y entrenamiento

El modelo replica Neural2Speech2, cuya arquitectura original (Neural2Speech, eLife 2025) combina dos vías paralelas —acústica y lingüística— para decodificar habla desde señales cerebrales. En esta réplica el objetivo es diferente: se aplica sobre señales EEG del dataset BCI Competition IV-2a para una tarea de imaginería motora (clasificación de 4 clases). La model card no detalla el número de capas, dimensiones ocultas ni mecánica de atención interna.

El entrenamiento se realizó desde cero (sin pesos preentrenados), con optimización de hasta 50 épocas y parada temprana con paciencia de 10 sobre `val/bal_acc`. El preprocesado sigue el protocolo de NeuralBench con `sfreq=50,0 Hz`, ventana de 3,0 s iniciada en 2,5 s, y partición cruzada entre sujetos (`SklearnSplit` por `subject`). Se ejecutaron 3 semillas (33, 34, 35) en `wave2b/neural2speech2_bci2a` y se subió el mejor checkpoint (semilla 35). El commit de `neuralbench`/`neuraltrain` es `a70d83f546228b706e474f8d3342e82c2894f63e` y el de `braindecode` es `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificación de señales EEG en tareas de imaginería motora (4 clases en BCI Competition IV-2a).
- Procesamiento de ventanas de 3,0 s a 50 Hz como entrada canónica.
- Diseñado para evaluación estandarizada bajo NeuralBench, no para inferencia interactiva.
- No hay capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo discriminativo de EEG.
- No hay soporte multilingüe (no es un modelo de lenguaje).

## Casos de uso

- Investigación reproducible en BCI: sirve como línea base de referencia para comparar nuevos métodos de decodificación de EEG sobre BCI2a bajo protocolo NeuralBench, con particiones y preprocesado ya fijados.
- Validación de frameworks: comprobar la integración de `braindecode` y `neuralbench` reproduciendo las métricas de la semilla 35 y contrastándolas con la media de 3 semillas.
- Pruebas de pipelines de evaluación: usar el checkpoint como entrada para testear scripts de evaluación, logging en MLflow/hydra o análisis de métricas (AUROC, AUPRC, F1 macro/micro).
- Estudio de generalización cross-subject: analizar el rendimiento de modelos entrenados desde cero frente a modelos preentrenados en tareas de neurociencia, siguiendo la advertencia de la model card sobre modelos from-scratch cerca del azar.
- Prototipado académico: servir de semilla para adaptación a otros datasets EEG de imaginería motora o para experimentos de fine-tuning en nuevos sujetos.
- Enseñanza de neurotecnología: ilustrar el flujo completo de datos EEG (ventaneo, normalización, particionado por sujeto) con un modelo pequeño (3,4 M de parámetros) y ejecutable en CPU.

## Benchmarks y rendimiento

Métricas reportadas en la model card sobre BCI Competition IV-2a, semilla subida (35) y media de 3 semillas:

| Metrica | Semilla 35 (subida) | Media 3 semillas ± std (n=3) |
|---|---:|---:|
| `test/acc` | 0,3628 | 0,3539 ± 0,0081 |
| `test/bal_acc` | 0,3628 | 0,3539 ± 0,0081 |
| `test/f1_score_macro` | 0,3103 | 0,3050 ± 0,0106 |
| `test/f1_score_micro` | 0,3628 | 0,3539 ± 0,0081 |
| `test/auroc` | 0,6513 | 0,6377 ± 0,0128 |
| `test/auprc` | 0,3866 | 0,3729 ± 0,0119 |
| `test/loss` | 1,3589 | 1,4033 ± 0,0489 |
| `val/bal_acc` | 0,4757 | 0,4560 ± 0,0214 |

La model card indica que el paper original (Neural2Speech, eLife 2025) reporta benchmark sobre UCSF High-Density ECoG (9 pacientes epilépticos, 499 frases TIMIT, ~20 min/sujeto) con adaptadores personalizados within-subject, pero no se proporcionan los valores numéricos de esos benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precisión FP32 dado el tamaño del modelo (3,4 M de parámetros y checkpoint de 13,69 MB); se puede ejecutar holgadamente en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es sobrada; también funciona en CPU y en GPUs de cómputo como A100/H100 sin necesidad real de ellas.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: carga del checkpoint PyTorch Lightning con `braindecode`/`neuralbench`; no hay pesos GGUF ni conversiones oficiales para llama.cpp, Ollama, vLLM o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada, pero por el tamaño del modelo se espera inferencia en milisegundos en CPU y en microsegundos a decenas de milisegundos en GPU para procesar ventanas de 3 s.

## Comparativa con modelos similares

No se dispone de datos detallados de modelos comparables en la información proporcionada. La referencia natural es el propio Neural2Speech original (eLife 2025) sobre ECoG, pero las condiciones del paper (within-subject, adaptadores personalizados) no son comparables con la evaluación cross-subject de NeuralBench. Otra referencia posible es el checkpoint original `wave2b/neural2speech2_bci2a` del que se deriva esta réplica, pero sus métricas no se incluyen en la información disponible.

## Limitaciones y advertencias

- Precisión cercana al azar: la precisión balanceada de test es ~0,36 en una tarea de 4 clases (azar = 0,25); el propio autor advierte de que modelos entrenados desde cero sin pesos preentrenados suelen rendir cerca del azar en protocolos cross-subject.
- Los resultados no son comparables con experimentos del paper Neural2Speech dentro de cada sujeto (within-subject); la evaluación es cross-subject bajo preprocesado estandarizado de NeuralBench.
- Solo se ha subido una semilla (35); las métricas de las semillas 33 y 34 no están disponibles como checkpoints, aunque se aporta la media de 3 semillas.
- No es un modelo de lenguaje: no tiene capacidades generativas, de tool calling ni multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada; en EEG, los sesgos suelen estar asociados a los sujetos y sesiones de entrenamiento, pero no se documentan aquí.
- Riesgo de alucinación: no aplica directamente al ser un modelo discriminativo; el riesgo real es sobreajuste a la distribución de los sujetos de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el checkpoint está pensado para investigación y benchmarking.
- Uso en producción: no se recomienda como sistema clínico ni BCI en producción sin reentrenamiento y validación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/neural2speech2-replicated-bci2a
- Pull request de Neural2Speech2 en BrainDecode: https://github.com/braindecode/braindecode/pull/2171
- Paper de referencia: Neural2Speech: Dual acoustic and linguistic pathways for ECoG speech decoding (eLife 2025), DOI: https://doi.org/10.7554/eLife.109400
- Repositorio BrainDecode: https://github.com/braindecode/braindecode
- Dataset de referencia: BCI Competition IV-2a (Tangermann2012Review) — enlaces específicos no disponibles en la información proporcionada.
